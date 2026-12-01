# Reproduce the checks

Start with `./workbench setup` from the repository root. It installs the Python
dependencies and builds the native Lean executables. The commands below assume
that setup has completed. They distinguish checking the introduction, checking
retained evidence, and rerunning the computations.

## Check the main guide

```bash
.venv/bin/python scripts/check_readme.py
```

This extracts every fenced Lean block from `README.md`, concatenates them in
reading order, builds the `Historical` library, and asks Lean to check the
result. Warnings are errors, so an unfinished proof is not accepted. The
examples assert exact results, including the complete candidate lists.

The checker uses the toolchain recorded by workspace setup, or the version in
`lean/lean-toolchain` if there is no recorded workspace build. To select one:

```bash
.venv/bin/python scripts/check_readme.py --toolchain leanprover/lean4:v4.19.0
```

The [README example workflow](../.github/workflows/readme-examples.yml) checks
both Lean 4.19.0 and 4.34.1. Lean 4.34.1 is the default. The older version is
the compatibility path for macOS 10; setup selects it automatically there.
Running one version locally does not establish that the other version passed.

## Check the existing records

These commands verify retained inputs, hashes, library records, and delivery
criteria. They do not constitute a fresh historical evaluation.

```bash
source .venv/bin/activate
python scripts/verify_library.py
python scripts/check_plan.py
python scripts/import_cldf.py --check
python scripts/build_materials.py --check
python scripts/build_m2_fixtures.py --check
python scripts/build_m3_fixtures.py --check
python scripts/build_m4_fixtures.py --check
python scripts/build_research_examples.py --check
python scripts/build_m7_fixtures.py --check
python scripts/verify_m2.py --check-report
python scripts/verify_m3.py --check-report
python scripts/verify_m4.py --check-report
python scripts/verify_m5.py --check-report
python scripts/verify_m6.py --check-report
python scripts/verify_m7.py --check-report
python scripts/verify_workspace.py --check-report
```

The bibliography and attribution notices are generated. To check that they
still match their source metadata:

```bash
python scripts/build_catalogue.py
git diff --exit-code -- bibliography/README.md bibliography/references.bib library/THIRD_PARTY_NOTICES.md
```

## Run the application and reconstruction tests

With the virtual environment active and the native executables built:

```bash
python -m unittest discover -s tests -v
python scripts/verify_explorer.py --check
python scripts/verify_research.py --check
python scripts/verify_m7.py --check
python scripts/verify_pruning.py --output /tmp/comparative-contextual-pruning.json
```

The reconstruction checks compare complete small inverse sets with independent
enumeration and exercise rejection of invalid certificates. The pruning check
also runs the recorded synthetic scale control. These test cases do not measure
historical accuracy on independently reviewed language data.

To run real-browser checks, install the browser-test dependencies and provide
Chrome or Chromium as described by the verifier's `--help` output:

```bash
python -m pip install -r requirements-ui-test.txt
python scripts/verify_workspace.py --output /tmp/comparative-workspace-checks
python scripts/verify_ui.py --output /tmp/comparative-analysis-checks
python scripts/verify_m7_ui.py --output /tmp/comparative-reconstruction-checks
```

Using temporary output directories keeps a new local run separate from the
committed screenshots and verification records.

## Audit the Lean proofs

With the bundled toolchain manager installed by setup, run from the repository
root. On macOS 10, substitute `v4.19.0` for `v4.34.1` in both commands.

```bash
export ELAN_HOME="$PWD/.tools/elan"
cd lean
../.tools/elan/bin/lake +leanprover/lean4:v4.34.1 build
../.tools/elan/bin/lake +leanprover/lean4:v4.34.1 env lean Audit.lean > /tmp/comparative-axioms.txt
cd ..
.venv/bin/python scripts/check_proofs.py /tmp/comparative-axioms.txt
```

If setup used `--use-installed-elan`, use your installed `lake` command and
its existing environment instead. The audit permits Lean's standard logical
axioms and rejects project axioms, proof placeholders, and `native_decide`.
The README's finite examples use `by decide`, which produces proofs checked by
Lean's kernel.

The complete delivery checks are specified in the
[core workflow](../.github/workflows/ci.yml) and
[application workflow](../.github/workflows/exploration.yml). They include the
earlier evidence, rule, alignment, and case-study checks as well as the current
application checks. Consult the run for the exact commit being evaluated;
retained reports describe the inputs and versions recorded in those reports.

## Restore locally retained publications

Only publications with recorded permission for redistribution are in the public
checkout. To attempt retrieval of the remaining acquired files:

```bash
python scripts/fetch_library.py --available --workers 4
python scripts/verify_library.py --local
```

The fetcher skips matching cached files and checks downloads against recorded
hashes. It fails on changed content or inaccessible sources; availability is not
guaranteed. It does not update the committed acquisition snapshot unless the
explicit maintenance option `--record` is supplied. See the
[library guide](../library/README.md) and
[research method](06-research-method.md) for acquisition scope and reading notes.
