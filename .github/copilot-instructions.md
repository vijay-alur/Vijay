<!-- .github/copilot-instructions.md - guidance for AI coding agents -->
# Copilot / AI agent instructions — data-processing demo

This repository is a small, single-script data-processing example. The instructions below describe discovered, actionable patterns to help an AI coding agent be productive immediately.

- **Big picture**: `test.py` is the main script. It creates `sample.json`, reads it into pandas, cleans and aggregates data, writes `sample_clean.json` and `sample_agg.json`, and produces `plots.png`.

- **Key files**:
  - `test.py` — single-entry data pipeline (read -> clean -> aggregate -> save -> plot).
  - `sample.csv`, `sample.json`, `sample_clean.json`, `sample_agg.json` — sample data artifacts in repo root.
  - `plots.png` — output visualization created by the script.

- **How to run**:
  - Environment: Python (this repo has been run with CPython 3.12 in developer sessions).
  - Run locally from the repository root:

    ```powershell
    python test.py
    ```

- **Observable patterns & conventions (from `test.py`)**:
  - Uses `pandas` for I/O and transformations and `matplotlib.pyplot` for plotting.
  - JSON exports use explicit options: `orient="records"` and `date_format="iso"` (preserve these unless intentionally changing output schema).
    - Example to preserve: `df.to_json("sample.json", orient="records", date_format="iso")`.
  - Dates are parsed with `pd.to_datetime(..., errors='coerce')` and rows with missing `value` are dropped via `dropna(subset=["value"])`.
  - Outputs are written to files in the current working directory; edits should avoid destructive writes to existing sample files unless tests or a new example are added.

- **Editing guidelines**:
  - Prefer adding small functions and tests rather than editing `test.py` in-place. If modifying `test.py`, keep the single-script flow clear (read → transform → save → plot).
  - Keep I/O behavior explicit. If you introduce CLI flags or parameters, ensure default behavior matches existing file names (`sample.json`, `sample_clean.json`, `sample_agg.json`, `plots.png`).
  - Preserve `orient` and `date_format` when changing serialization to avoid breaking downstream consumers.

- **Dependency notes**:
  - The script requires `pandas` and `matplotlib`. No packaging or requirements file is included — if you add one, use a minimal `requirements.txt` containing pinned versions.

- **Testing & CI**:
  - No tests or CI configuration found. If adding tests, keep them lightweight: run `test.py` in a temporary workspace and assert the presence and basic schema of generated `sample_clean.json` and `sample_agg.json`.

- **What an AI agent should avoid**:
  - Do not remove or overwrite sample data files without creating backups or test fixtures.
  - Avoid changing file names or JSON `orient` behavior silently — document any change in the commit message and README.

- **Useful examples for quick edits**:
  - To add a flag for output directory, wrap the main sequence in a function and accept a `dest` path; default to `.` so existing behavior is preserved.
  - When adding a unit of work, include a short inline comment referencing the location, e.g., `# cleaning: drop missing 'value' rows` so reviewers can find the change easily.

If anything here is unclear or you'd like the agent to expand any section (testing scaffold, `requirements.txt`, or CI), tell me which part to refine.
