"""Exact Boolean support tables, indexed joins, and reversible elimination."""

from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass, field
from heapq import heapify, heappop, heappush
from itertools import chain
from time import perf_counter


@dataclass(frozen=True)
class Factor:
    scope: tuple[int, ...]
    rows: frozenset[int]


@dataclass
class Choice:
    variable: int
    scope: tuple[int, ...]
    rows: dict[int, int]
    affine: tuple[int, int] | None = None


class Contradiction(Exception):
    """An exact factor or domain is empty."""


class BudgetStop(Exception):
    def __init__(self, status, phase, detail):
        super().__init__(status, phase, detail)
        self.status = status
        self.phase = phase
        self.detail = detail


@dataclass
class Budget:
    max_rows: int = 1 << 17
    max_ops: int = 28_000_000
    time_seconds: float = 15.0
    max_resident_rows: int = 800_000
    start: float = field(default_factory=perf_counter)
    metrics: dict = field(default_factory=lambda: defaultdict(int))
    active_bucket: dict | None = None

    def spend(self, phase, units=0):
        if perf_counter() - self.start >= self.time_seconds:
            raise BudgetStop("STOP_TIME", phase, {"charged_operations": self.metrics["operations"]})
        if self.metrics["operations"] + units > self.max_ops:
            raise BudgetStop("STOP_OPS", phase, {
                "charged_operations": self.metrics["operations"],
                "requested_next_operations": units,
                "limit": self.max_ops,
            })
        self.metrics["operations"] += units
        self.metrics["operations_" + phase] += units

    def table(self, phase, rows, resident):
        if rows > self.max_rows or resident > self.max_resident_rows:
            raise BudgetStop("STOP_SIZE", phase, {
                "table_rows": rows, "table_row_limit": self.max_rows,
                "resident_entries": resident, "resident_entry_limit": self.max_resident_rows,
            })
        self.metrics["peak_table_rows"] = max(self.metrics["peak_table_rows"], rows)
        self.metrics["peak_resident_entries"] = max(self.metrics["peak_resident_entries"], resident)


def positions(scope, variables):
    index = {v: i for i, v in enumerate(scope)}
    return tuple(index[v] for v in variables)


def extract(row, columns):
    return sum(((row >> column) & 1) << i for i, column in enumerate(columns))


def scatter(row, columns):
    return sum(((row >> i) & 1) << column for i, column in enumerate(columns))


def normalize_factor(scope, raw_rows):
    """Sort columns and discard rows inconsistent with repeated variables."""
    canonical = tuple(sorted(set(scope)))
    columns = positions(canonical, scope)
    rows = set()
    for raw in raw_rows:
        if not isinstance(raw, int):
            raw = sum(bit << i for i, bit in enumerate(raw))
        row = 0
        known = 0
        for i, column in enumerate(columns):
            bit = (raw >> i) & 1
            if known & (1 << column) and ((row >> column) & 1) != bit:
                break
            known |= 1 << column
            row |= bit << column
        else:
            rows.add(row)
    return Factor(canonical, frozenset(rows))


def satisfies(factor, assignment):
    return sum(assignment[v] << i for i, v in enumerate(factor.scope)) in factor.rows


def _nontrivial(factor):
    if not factor.rows:
        raise Contradiction(f"empty factor over {factor.scope}")
    return len(factor.rows) != 1 << len(factor.scope)


def _gac(factors, fixed, budget, retained_rows):
    domains = {v: 1 << bit for v, bit in fixed.items()}
    incident = defaultdict(list)
    for index, factor in enumerate(factors):
        budget.spend("gac_incidence", 1 + len(factor.scope))
        for v in factor.scope:
            incident[v].append(index)
    queue = deque(range(len(factors)))
    queued = set(queue)
    active = list(factors)
    initial_rows = retained_rows + sum(len(f.rows) for f in factors)
    changed_rows = 0
    while queue:
        index = queue.popleft()
        queued.remove(index)
        factor = active[index]
        width = len(factor.scope)
        budget.spend("gac_support", 1 + (2 * width + 1) * len(factor.rows))
        allowed = tuple(domains.get(v, 3) for v in factor.scope)
        if all(mask == 3 for mask in allowed):
            rows = factor.rows
        else:
            rows = frozenset(row for row in factor.rows if all(
                mask & (1 << ((row >> i) & 1)) for i, mask in enumerate(allowed)
            ))
        if not rows:
            raise Contradiction(f"GAC emptied factor {index} over {factor.scope}")
        if rows != factor.rows:
            if factor is not factors[index]:
                changed_rows -= len(factor.rows)
            changed_rows += len(rows)
            budget.table("gac_support", len(rows), initial_rows + changed_rows)
            active[index] = Factor(factor.scope, rows)
            budget.metrics["gac_deleted_supports"] += len(factor.rows) - len(rows)
        budget.metrics["gac_revisions"] += 1
        supports = [0] * width
        for row in rows:
            for i in range(width):
                supports[i] |= 1 << ((row >> i) & 1)
        for v, support, former in zip(factor.scope, supports, allowed):
            if support == former:
                continue
            domains[v] = support
            budget.spend("gac_incidence", len(incident[v]))
            for other in incident[v]:
                if other != index and other not in queued:
                    queue.append(other)
                    queued.add(other)
    return active, {v: mask >> 1 for v, mask in domains.items() if mask in (1, 2)}, changed_rows


def _strip_fixed(factors, fixed, budget, other_rows):
    result = []
    seen = set()
    output_rows = 0
    for factor in factors:
        budget.spend("substitution", 1 + len(factor.scope))
        scope = tuple(v for v in factor.scope if v not in fixed)
        if scope != factor.scope:
            columns = positions(factor.scope, scope)
            budget.spend("substitution", len(factor.rows) * (1 + len(columns)))
            rows = frozenset(extract(row, columns) for row in factor.rows)
            factor = Factor(scope, rows)
            budget.table("substitution", len(rows), other_rows + output_rows + len(rows))
            added = len(rows)
        else:
            added = 0
        if _nontrivial(factor) and factor not in seen:
            seen.add(factor)
            result.append(factor)
            output_rows += added
    return result


class _Parity:
    def __init__(self):
        self.parents = {}

    def root(self, v):
        path = []
        current = v
        parity = 0
        while current in self.parents:
            parent, delta = self.parents[current]
            path.append((current, delta))
            parity ^= delta
            current = parent
        suffix = parity
        for item, delta in path:
            self.parents[item] = (current, suffix)
            suffix ^= delta
        return current, parity

    def merge(self, u, v, parity):
        left, a = self.root(u)
        right, b = self.root(v)
        relation = parity ^ a ^ b
        if left == right:
            if relation:
                raise Contradiction("inconsistent binary parity cycle")
            return
        low, high = sorted((left, right))
        self.parents[high] = (low, relation)


def _aliases(factors, budget):
    parity = _Parity()
    for factor in factors:
        budget.spend("alias_detection", 1 + len(factor.rows))
        if len(factor.scope) == 2 and factor.rows in ({0, 3}, {1, 2}):
            parity.merge(*factor.scope, int(0 not in factor.rows))
    return {v: parity.root(v) for v in parity.parents}


def _replace_aliases(factors, aliases, budget, other_rows):
    result = []
    output_rows = 0
    seen = set()
    for factor in factors:
        budget.spend("alias_substitution", 1 + len(factor.scope))
        mapped = tuple(aliases.get(v, (v, 0)) for v in factor.scope)
        if any(v != root for v, (root, _) in zip(factor.scope, mapped)):
            flip = sum(p << i for i, (_, p) in enumerate(mapped))
            budget.spend("alias_substitution", len(factor.rows) * (1 + len(mapped)))
            factor = normalize_factor(tuple(v for v, _ in mapped), (row ^ flip for row in factor.rows))
            budget.table("alias_substitution", len(factor.rows), other_rows + output_rows + len(factor.rows))
            added = len(factor.rows)
        else:
            added = 0
        if _nontrivial(factor) and factor not in seen:
            seen.add(factor)
            result.append(factor)
            output_rows += added
    return result


def simplify(factors, fixed, budget, use_aliases=True):
    """Return exact residual factors, all assigned bits, and reverse alias batches."""
    factors = list(factors)
    fixed = dict(fixed)
    if any(bit not in (0, 1) for bit in fixed.values()):
        raise Contradiction("empty or invalid Boolean domain")
    originals = {id(f): len(f.rows) for f in factors}
    original_rows = sum(originals.values())
    alias_batches = []
    while True:
        initial_rows = sum(len(f.rows) for f in factors)
        retained_rows = original_rows - sum(originals.get(id(f), 0) for f in factors)
        budget.table("gac_input", max((len(f.rows) for f in factors), default=0), initial_rows + retained_rows)
        revised, fixed, added = _gac(factors, fixed, budget, retained_rows)
        factors = _strip_fixed(revised, fixed, budget, initial_rows + retained_rows + added)
        del revised
        if not use_aliases:
            return factors, fixed, alias_batches
        aliases = _aliases(factors, budget)
        if not aliases:
            return factors, fixed, alias_batches
        retained_rows = original_rows - sum(originals.get(id(f), 0) for f in factors)
        factors = _replace_aliases(factors, aliases, budget, retained_rows + sum(len(f.rows) for f in factors))
        alias_batches.append(aliases)
        budget.metrics["binary_aliases"] += len(aliases)


def join(left, right, budget, resident_rows=0, stage=None):
    """Hash join on common columns. Count its exact size before output construction."""
    if stage is None:
        stage = {}
    scope = tuple(sorted(set(left.scope) | set(right.scope)))
    shared = tuple(v for v in left.scope if v in right.scope)
    stage.update({
        "left_scope": list(left.scope), "right_scope": list(right.scope),
        "left_rows": len(left.rows), "right_rows": len(right.rows),
        "combined_bits": len(scope), "common_bits": len(shared), "dense_rows": 1 << len(scope),
    })
    if len(left.rows) > len(right.rows):
        left, right = right, left
    left_key = positions(left.scope, shared)
    right_key = positions(right.scope, shared)
    index = defaultdict(list)
    budget.metrics["join_attempts"] += 1
    budget.table("join_index", 0, resident_rows + len(left.rows))
    for row in left.rows:
        budget.spend("join_index", 1 + len(left_key))
        index[extract(row, left_key)].append(row)
        budget.metrics["join_index_rows"] += 1
    matched = 0
    for row in right.rows:
        budget.spend("join_count", 1 + len(right_key))
        matched += len(index.get(extract(row, right_key), ()))
        budget.metrics["join_count_rows"] += 1
    stage["exact_matching_pairs"] = matched
    budget.metrics["join_exact_matching_pairs_all_counted"] += matched
    # A matching pair fixes every column of the union; this map is injective.
    budget.table("join_result", matched, resident_rows + len(left.rows) + 2 * matched)
    left_out = positions(scope, left.scope)
    right_out = positions(scope, right.scope)
    rows = set()
    try:
        for row in right.rows:
            budget.spend("join_emit", 1 + len(right_key) + len(right_out))
            base = scatter(row, right_out)
            for partner in index.get(extract(row, right_key), ()):
                budget.spend("join_emit", 1 + len(left_out))
                rows.add(base | scatter(partner, left_out))
                budget.metrics["join_emitted_rows"] += 1
    except BudgetStop:
        stage["partial_emitted_rows"] = len(rows)
        raise
    if len(rows) != matched:
        raise AssertionError("non-injective matching-pair encoding")
    budget.metrics["joins_completed"] += 1
    stage["emitted_rows"] = len(rows)
    return Factor(scope, frozenset(rows))


def eliminate_bucket(bucket, variable, budget, resident_rows=0):
    """Replace the bucket by its exact existential projection if completed."""
    remaining = list(bucket)
    if not remaining:
        return None, Choice(variable, (), {0: 0})
    diagnostic = {
        "variable": variable,
        "factors": [{"scope": f.scope, "rows": len(f.rows)} for f in remaining],
        "joined_scope_bits": len(set(chain.from_iterable(f.scope for f in remaining))),
        "stages": [],
    }
    budget.active_bucket = diagnostic
    budget.metrics["bucket_attempts"] += 1
    remaining.sort(key=lambda f: (len(f.rows), len(f.scope), f.scope))
    combined = remaining.pop(0)
    if not combined.rows:
        raise Contradiction(f"empty bucket factor at {variable}")
    is_intermediate = False
    while remaining:
        other = min(remaining, key=lambda f: (
            len(f.rows) << (len(combined.scope) - len(set(combined.scope).intersection(f.scope))),
            len(f.scope), f.scope,
        ))
        budget.spend("join_selection", len(remaining) * (1 + len(combined.scope)))
        remaining.remove(other)
        stage = {}
        diagnostic["stages"].append(stage)
        combined = join(
            combined, other, budget, resident_rows + (len(combined.rows) if is_intermediate else 0), stage,
        )
        is_intermediate = True
        if not combined.rows:
            raise Contradiction(f"empty exact join at {variable}")
    scope = tuple(v for v in combined.scope if v != variable)
    columns = positions(combined.scope, scope)
    column = combined.scope.index(variable)
    choices = {}
    budget.table(
        "projection", 0, resident_rows + (len(combined.rows) if is_intermediate else 0) + 2 * len(combined.rows),
    )
    for row in combined.rows:
        budget.spend("projection", 1 + len(columns))
        projected = extract(row, columns)
        bit = (row >> column) & 1
        choices[projected] = min(choices.get(projected, bit), bit)
        budget.metrics["projection_source_rows"] += 1
    projected = Factor(scope, frozenset(choices))
    budget.metrics["projected_rows"] += len(choices)
    budget.metrics["buckets_completed"] += 1
    budget.metrics["largest_completed_bucket_bits"] = max(
        budget.metrics["largest_completed_bucket_bits"], len(combined.scope),
    )
    budget.metrics["completed_bucket_dense_rows"] += 1 << len(combined.scope)
    budget.active_bucket = None
    return projected if _nontrivial(projected) else None, Choice(variable, scope, choices)


def eliminate(factors, variable, budget):
    """Small-instance API; the full runner indexes buckets instead of scanning."""
    factors = list(factors)
    bucket = [f for f in factors if variable in f.scope]
    rest = [f for f in factors if variable not in f.scope]
    if any(not f.rows for f in rest):
        raise Contradiction("empty factor outside bucket")
    projected, choice = eliminate_bucket(bucket, variable, budget, sum(len(f.rows) for f in factors))
    if projected is not None:
        rest.append(projected)
    return rest, choice


def compress_choice(choice, budget):
    """Exact affine witness on its supported rows; no factor is relaxed."""
    basis = {}
    budget.metrics["witness_compression_attempts"] += 1
    width = len(choice.scope) + 1
    for row, value in choice.rows.items():
        budget.spend("witness_affine_fit", 1 + width)
        vector, rhs = 1 | (row << 1), value
        while vector:
            pivot = vector.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = (vector, rhs)
                break
            known_vector, known_rhs = basis[pivot]
            budget.spend("witness_affine_fit", 1 + width)
            vector ^= known_vector
            rhs ^= known_rhs
        if not vector and rhs:
            budget.metrics["witness_nonaffine_tables"] += 1
            return choice
    coefficients = 0
    for pivot in sorted(basis):
        vector, rhs = basis[pivot]
        budget.spend("witness_affine_fit", 1 + width)
        if rhs ^ ((vector & coefficients).bit_count() & 1):
            coefficients |= 1 << pivot
    mask, constant = coefficients >> 1, coefficients & 1
    # A second, direct check makes the storage replacement conditional on
    # agreement with every original witness entry, including restricted support.
    for row, value in choice.rows.items():
        budget.spend("witness_affine_verify", 1 + width)
        if constant ^ ((mask & row).bit_count() & 1) != value:
            raise AssertionError("invalid affine witness certificate")
    budget.metrics["witness_affine_tables"] += 1
    budget.metrics["witness_affine_rows_replaced"] += len(choice.rows)
    return Choice(choice.variable, choice.scope, {}, (mask, constant))


def choice_storage(choice):
    return 2 if choice.affine is not None else len(choice.rows)


def reconstruct(trace, fixed=None, alias_batches=(), variables=(), seed=None):
    assignment = dict(seed or {})
    assignment.update(fixed or {})
    pivots = {choice.variable for choice in trace}
    aliases = {v for batch in alias_batches for v in batch}
    for variable in chain(variables, (v for choice in trace for v in choice.scope),
                          (root for batch in alias_batches for root, _ in batch.values())):
        if variable not in pivots and variable not in aliases:
            assignment.setdefault(variable, 0)
    for choice in reversed(trace):
        row = sum(assignment[v] << i for i, v in enumerate(choice.scope))
        if choice.affine is None:
            assignment[choice.variable] = choice.rows[row]
        else:
            mask, constant = choice.affine
            assignment[choice.variable] = constant ^ ((mask & row).bit_count() & 1)
    for batch in reversed(alias_batches):
        for variable, (root, parity) in batch.items():
            assignment[variable] = assignment[root] ^ parity
    return assignment


def contract(factors, budget, order="min_degree", retained_factors=(), compress_witnesses=False):
    """Run indexed existential elimination with a min-degree or fixed-ID order."""
    if order not in ("min_degree", "creation", "reverse"):
        raise ValueError(order)
    factors = tuple(factors)
    active = dict(enumerate(factors))
    next_id = len(active)
    incident = defaultdict(set)
    trace = []
    trace_rows = 0
    live_rows = 0
    # Both the caller's original factors and this input tuple remain reachable
    # after factors are removed from active. Count their identity union for the
    # entire contraction, without pretending that row entries measure bytes.
    retained = {id(f): f for f in chain(retained_factors, factors)}
    retained_ids = set(retained)
    retained_rows = sum(len(f.rows) for f in retained.values())
    for key, factor in tuple(active.items()):
        if not _nontrivial(factor):
            del active[key]
            continue
        budget.spend("ordering", 1 + len(factor.scope))
        if id(factor) not in retained_ids:
            live_rows += len(factor.rows)
        for variable in factor.scope:
            incident[variable].add(key)

    def priority(variable):
        keys = incident[variable]
        budget.spend("ordering", 1 + sum(len(active[k].scope) for k in keys))
        if order == "min_degree":
            return len(set(chain.from_iterable(active[k].scope for k in keys))) - 1, variable
        return 0, -variable if order == "reverse" else variable

    heap = [(priority(v), v) for v in incident]
    heapify(heap)
    budget.metrics["retained_input_rows"] = retained_rows
    budget.metrics["current_live_rows"] = sum(len(f.rows) for f in active.values())
    budget.metrics["current_active_variables"] = len(incident)
    budget.metrics["current_active_factors"] = len(active)
    shared_rows = budget.metrics["current_live_rows"] - live_rows
    while incident:
        budget.spend("ordering", 1)
        key, variable = heappop(heap)
        if variable not in incident or key != priority(variable):
            continue
        keys = sorted(incident[variable])
        bucket = [active[k] for k in keys]
        projected, choice = eliminate_bucket(bucket, variable, budget, retained_rows + live_rows + trace_rows)
        if compress_witnesses:
            budget.table("witness_fit_workspace", 0,
                         retained_rows + live_rows + trace_rows + len(choice.rows)
                         + (len(projected.rows) if projected else 0) + len(choice.scope) + 3)
            choice = compress_choice(choice, budget)
        trace.append(choice)
        trace_rows += choice_storage(choice)
        adj = set()
        for item in keys:
            factor = active.pop(item)
            if id(factor) in retained_ids:
                shared_rows -= len(factor.rows)
            else:
                live_rows -= len(factor.rows)
            budget.spend("ordering", 1 + len(factor.scope))
            for v in factor.scope:
                incident[v].remove(item)
                adj.add(v)
        if projected is not None:
            active[next_id] = projected
            live_rows += len(projected.rows)
            for v in projected.scope:
                incident[v].add(next_id)
            next_id += 1
        for v in sorted(adj):
            if incident[v]:
                heappush(heap, (priority(v), v))
            else:
                del incident[v]
        budget.metrics["current_live_rows"] = live_rows + shared_rows
        budget.metrics["current_reconstruction_rows"] = trace_rows
        budget.metrics["current_active_variables"] = len(incident)
        budget.metrics["current_active_factors"] = len(active)
    return trace
