"""Sound affine-relational exclusion for small exact Boolean factors.

The affine equations over-approximate the exact circuit. A consistent fixpoint
is never labelled SAT. Nonlinear support rows are retained and revisited.
"""
from collections import defaultdict
from dataclasses import dataclass
from functools import lru_cache
from time import perf_counter
import resource


@dataclass(frozen=True)
class Factor:
    scope: tuple[int, ...]
    rows: frozenset[int]


@dataclass
class Limits:
    seconds: float = 10.0
    work: int = 80_000_000
    passes: int = 12
    basis_words: int = 4_000_000
    normal_form_mode: str = "scalar"


class Stop(Exception):
    pass


class Inconsistent(Exception):
    pass


class Meter:
    def __init__(self, limits):
        self.limits = limits
        self.start = perf_counter()
        self.stats = defaultdict(int)
        self.phase = "initialization"
        self.reason = None

    def spend(self, phase, amount=1):
        self.phase = phase
        if perf_counter() - self.start >= self.limits.seconds:
            self.reason = "TIME"
            raise Stop
        if self.stats["work_units"] + amount > self.limits.work:
            self.reason = "WORK"
            raise Stop
        self.stats["work_units"] += amount
        self.stats["work_" + phase] += amount


def words(integer):
    return max(1, (integer.bit_length() + 63) // 64)


class Basis:
    def __init__(self, meter):
        self.rows = {}
        self.meter = meter
        self.storage_words = 0

    def reduce(self, mask, rhs=0):
        remainder = 0
        while mask:
            pivot = mask.bit_length() - 1
            known = self.rows.get(pivot)
            if known is None:
                bit = 1 << pivot
                remainder |= bit
                mask ^= bit
                self.meter.spend("normal_form", words(mask | remainder))
            else:
                value, bit = known
                self.meter.spend("gaussian_xor", words(mask | value))
                self.meter.stats["gaussian_xors"] += 1
                mask ^= value
                rhs ^= bit
        return remainder, rhs

    def add(self, mask, rhs):
        self.meter.spend("equation_insert", words(mask))
        # Echelon insertion only reduces existing pivots. Smaller pivot columns
        # are retained in the new row; reduce() later computes full normal form.
        while mask:
            pivot = mask.bit_length() - 1
            known = self.rows.get(pivot)
            if known is None:
                used = words(mask)
                if self.storage_words + used > self.meter.limits.basis_words:
                    self.meter.reason = "BASIS_STORAGE"
                    raise Stop
                self.rows[pivot] = (mask, rhs)
                self.storage_words += used
                self.meter.stats["equations_added"] += 1
                self.meter.stats["basis_storage_words"] = self.storage_words
                return True
            value, bit = known
            self.meter.spend("gaussian_xor", words(mask | value))
            self.meter.stats["gaussian_xors"] += 1
            mask ^= value
            rhs ^= bit
        if rhs:
            raise Inconsistent("affine equations imply 0=1")
        return False

    def shared_unit_forms(self, variables):
        """Exact DAG substitution; each pivot row has only lower columns."""
        cache = {}
        cache_words = 0
        def retain(variable, value, rhs):
            nonlocal cache_words
            used = words(value)
            self.meter.spend("normal_form_cache_write", used)
            if self.storage_words + cache_words + used > self.meter.limits.basis_words:
                self.meter.reason = "BASIS_AND_CACHE_STORAGE"
                raise Stop
            cache[variable] = (value, rhs)
            cache_words += used
            self.meter.stats["peak_normal_form_cache_words"] = max(
                self.meter.stats["peak_normal_form_cache_words"], cache_words)
        for variable in sorted(variables):
            known = self.rows.get(variable)
            if known is None:
                value = 1 << variable
                self.meter.spend("normal_form_dag", words(value))
                retain(variable, value, 0)
                continue
            mask, rhs = known
            mask ^= 1 << variable
            result = 0
            while mask:
                bit = mask & -mask
                column = bit.bit_length()-1
                if column >= variable or column not in cache:
                    raise AssertionError("non-topological echelon dependency")
                part, offset = cache[column]
                self.meter.spend("normal_form_dag", words(result | part))
                self.meter.stats["shared_form_xors"] += 1
                result ^= part
                rhs ^= offset
                mask ^= bit
            retain(variable, result, rhs)
        self.meter.stats["shared_unit_forms"] += len(cache)
        return cache


def lift(mask, scope):
    return sum(1 << v for i, v in enumerate(scope) if (mask >> i) & 1)


def hull_equations(width, rows, meter):
    """A basis of ALL equations valid on a local nonempty support, width <= 5."""
    if not rows:
        raise Inconsistent("empty exact support")
    # Per-call cache is managed by affine_refute so no target reuse is hidden.
    origin = rows[0]
    basis = {}
    for mask in range(1, 1 << width):
        valid = True
        for row in rows:
            meter.spend("local_hull", 1)
            if ((row ^ origin) & mask).bit_count() & 1:
                valid = False
                break
        if not valid:
            continue
        value = mask
        while value:
            pivot = value.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = value
                break
            value ^= basis[pivot]
    return tuple((mask, (mask & origin).bit_count() & 1) for mask in basis.values())


def local_projection(scope, global_basis, unit_cache, meter):
    """Equations defining the projection of the global affine solution set."""
    local_basis = {}
    equations = []
    for index, variable in enumerate(scope):
        meter.spend("projection_columns")
        if variable not in unit_cache:
            unit_cache[variable] = global_basis.reduce(1 << variable)
        mask, rhs = unit_cache[variable]
        combination = 1 << index
        while mask:
            pivot = mask.bit_length() - 1
            if pivot not in local_basis:
                local_basis[pivot] = (mask, rhs, combination)
                break
            known_mask, known_rhs, known_combination = local_basis[pivot]
            meter.spend("projection_xor", words(mask | known_mask))
            mask ^= known_mask
            rhs ^= known_rhs
            combination ^= known_combination
        if not mask:
            equations.append((combination, rhs))
    return equations


def affine_refute(factors, fixed=None, limits=None, return_equations=False):
    limits = limits or Limits()
    if limits.normal_form_mode not in ("scalar", "dag"):
        raise ValueError("normal_form_mode")
    meter = Meter(limits)
    basis = Basis(meter)
    current = []
    result = {"status": "UNKNOWN_BUDGET", "reason": None, "excluded": False}
    cache = {}
    try:
        meter.spend("validation")
        for factor in factors:
            scope, rows = tuple(factor.scope), frozenset(factor.rows)
            if len(set(scope)) != len(scope) or any(v < 0 for v in scope):
                raise ValueError("canonical distinct nonnegative variable IDs required")
            if len(scope) > 5 or any(row < 0 or row >= 1 << len(scope) for row in rows):
                raise ValueError("pilot factors have at most five Boolean columns")
            meter.spend("validation", 1 + len(scope) + len(rows))
            if not rows:
                raise Inconsistent("empty input factor")
            current.append(Factor(scope, rows))
        for variable, value in sorted((fixed or {}).items()):
            if variable < 0 or value not in (0, 1):
                raise ValueError("invalid fixed bit")
            basis.add(1 << variable, value)

        def hull(factor):
            key = (len(factor.scope), tuple(sorted(factor.rows)))
            if key not in cache:
                cache[key] = hull_equations(*key, meter)
                meter.stats["hull_cache_misses"] += 1
            else:
                meter.spend("hull_cache_hits")
            return cache[key]

        # Initial hulls precede iterative filtering. No nonlinear support is lost.
        for factor in current:
            for mask, rhs in hull(factor):
                basis.add(lift(mask, factor.scope), rhs)
        meter.stats["initial_affine_rank"] = len(basis.rows)
        variables = set(v for f in current for v in f.scope) | set(fixed or {})

        for iteration in range(limits.passes):
            meter.stats["passes_started"] += 1
            unit_cache = basis.shared_unit_forms(variables) if limits.normal_form_mode == "dag" else {}
            pending = []
            changed_rows = 0
            # basis is frozen during this pass, hence unit-cache values remain valid.
            for index, factor in enumerate(current):
                meter.spend("factor_visits")
                equations = local_projection(factor.scope, basis, unit_cache, meter)
                survivors = []
                for row in sorted(factor.rows):
                    meter.spend("support_rows", max(1, len(equations)))
                    meter.stats["support_rows_tested"] += 1
                    if all(((mask & row).bit_count() & 1) == rhs for mask, rhs in equations):
                        survivors.append(row)
                if not survivors:
                    result["local_empty_factor"] = {"index": index, "scope": list(factor.scope),
                                                    "rows_before": len(factor.rows),
                                                    "projected_equations": equations}
                    raise Inconsistent("affine projection excludes every exact factor row")
                if len(survivors) < len(factor.rows):
                    changed_rows += len(factor.rows) - len(survivors)
                    factor = Factor(factor.scope, frozenset(survivors))
                    current[index] = factor
                    pending.extend((lift(mask, factor.scope), rhs) for mask, rhs in hull(factor))
            meter.stats["support_rows_deleted"] += changed_rows
            rank_before = len(basis.rows)
            for mask, rhs in pending:
                basis.add(mask, rhs)
            meter.stats["passes_completed"] += 1
            if len(basis.rows) == rank_before:
                result.update(status="UNKNOWN_FIXPOINT", reason="no new independent affine consequence")
                break
        else:
            meter.reason = "PASSES"
            raise Stop
    except Inconsistent as exc:
        result.update(status="EXCLUDED", reason=str(exc), excluded=True)
    except Stop:
        result.update(status="UNKNOWN_BUDGET", reason=meter.reason, stopped_phase=meter.phase)
    except MemoryError:
        result.update(status="UNKNOWN_BUDGET", reason="MEMORY", stopped_phase=meter.phase)
    result.update(stats=dict(meter.stats), rank=len(basis.rows),
                  residual_factor_rows=sum(len(f.rows) for f in current),
                  elapsed_seconds=perf_counter() - meter.start,
                  peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  compact_proof_trace_produced=False)
    if return_equations:
        result["equations"] = list(basis.rows.values())
    return result
