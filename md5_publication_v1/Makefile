.PHONY: analysis verify paper package
analysis:
	python3 scripts/build_analysis.py
	python3 scripts/build_math_claims.py
verify:
	python3 scripts/verify_artifact.py --replay-case
paper:
	python3 scripts/build.py
package:
	python3 scripts/package_release.py

