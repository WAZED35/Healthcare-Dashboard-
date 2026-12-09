# CareScope — CPS4003 Healthcare Dashboard

A Python 3.12+ desktop application for exploring synthetic healthcare admissions. The assessment report is deliberately **not** included.

## Start on Windows

1. Install Python 3.12 or later, including Tcl/Tk and pip.
2. Extract the ZIP fully. Open the `Healthcare-Dashboard` folder in PyCharm or a terminal.
3. Create a virtual environment: `py -3.12 -m venv .venv`
4. Install plotting support: `.venv\Scripts\python -m pip install -r requirements.txt`
5. Start: `.venv\Scripts\python main.py`

In PyCharm select that environment as the project interpreter and run `main.py`. The batch launcher uses a globally installed Python 3.12; the commands above are preferred for a virtual environment.

On macOS/Linux use `python3` in place of `py -3.12` and `.venv/bin/python` instead of `.venv\Scripts\python`. Linux requires OS-provided Tk support (often `python3-tk`) and a graphical desktop. No server, database, API key or Internet connection is needed after dependency installation.

## Dataset

The university's `healthcare_dataset.csv` was **not supplied** with the brief. `data/demo_healthcare.csv` contains 500 reproducible, fabricated demonstration records, with no real patient information. These are not the assessment records. Use **Load CSV** to select the actual supplied file before evaluating or submitting the project. **Load demo** makes the application immediately demonstrable. Regenerate it with `python generate_demo.py`.

Required headers are defined in `healthcare/data.py`. The brief's misspellings `Data of Admission` and `Dischard Date` are accepted alongside the canonical headers. Dates accept ISO `YYYY-MM-DD` or British `DD/MM/YYYY`. The importer reads UTF-8 (with or without BOM) and Windows-1252. Billing accepts plain numbers and UK-formatted amounts such as `£18,856.28`. Negative bills are rejected and listed under **Data quality**. Random capitalisation in patient names (the supplied file has it in almost every row) is normalised for display, search and duplicate detection. A blank Doctor, Hospital, Insurance Provider or Medication is recorded as `Unknown` with a warning rather than discarding the row. Unknown extra columns are ignored. Duplicate canonical headers and missing required columns reject the file; malformed records are rejected individually, with source line and reason.

## Explore

- **Start-up:** if `data/healthcare_dataset.csv` exists it is loaded automatically; otherwise the app opens on Home. **Load CSV** (file dialog opens in `data/`) loads any other file.
- **Home:** Welcome Studio opens first. Choose **Load a CSV** or **Try the demo** to open the Overview, or use the shortcuts to explore the other pages.
- **Overview:** counts, age and billing statistics (mean, median, range and sample standard deviation), total billing, test-result counts and percentages, stay and billing/day statistics, comparisons and frequencies across seven categories.
- **Records:** all valid records with source line IDs and derived columns. Scroll horizontally; click a heading to sort ascending/descending; double-click a row for details.
- **Filters:** click **Show filters** above the analysis tabs to reveal controls for all 15 CSV fields. Search by partial patient name, set inclusive ranges for age, admission date, discharge date or billing amount, enter an exact room number, search doctor or hospital by partial text (they are almost unique per record, so a dropdown would be unusable), or select gender, blood type, medical condition, insurance provider, admission type, medication or test result. Load a CSV or the demo to populate the dropdowns. Blank means all values. Press Apply or Enter after typing. Dropdown selections immediately apply the current filters. Reset clears all filters. Data quality always covers the whole imported file.
- **Charts (9):** condition frequency, age histogram, monthly admissions (total and by admission type), mean billing and mean stay by condition and by admission type, test-result counts, and billing/stay scatter. Bar labels show `n=` so small groups are visible. Charts update with filters and explain empty cohorts.
- **Data quality:** rejection reasons, duplicate warnings, and same-day stay warnings across the entire loaded file.
- **Outlier review:** upper/lower Tukey IQR flags on billing and stay, recalculated for the filtered cohort. No rows are silently removed.
- **Exports:** use each page's export button after loading data: records CSV (names replaced by default), analysis JSON and grouped CSV on Overview, quality CSV, outlier CSV, or chart PNG.

## Tests

Run `python -m unittest discover -v` from this folder. 61 tests; the 8 that need a display or the supplied CSV skip themselves when unavailable. Tests require Matplotlib. `evidence/automated-tests.txt` contains actual captured execution. `evidence/verification.md` separates automated verification from desktop checks requiring a local graphical session.

## Methods and limitations

Length of stay is the calendar-day difference, with same-day stays equal to zero. Billing/day is undefined for zero-day stays and excluded from the rate mean; bills remain included in overall totals. Billing uses **dataset units**, because no currency is established. Exact duplicates are retained but flagged rather than assuming repeat admissions are accidental.

Outliers use inclusive quartiles and fences `[Q1 − 1.5 × IQR, Q3 + 1.5 × IQR]`, with strictly outside values flagged, at least four records required. A zero IQR can flag any deviation. Small cohorts and mixed conditions can make flags unstable. Cohort size and fences support review; these are not diagnoses or evidence of misconduct.

Monthly series includes zero-count months between first and last observed admission. Comparisons report record counts so small groups can be recognised. Counts are admissions, not distinct people; no reliable patient identifier is supplied. Synthetic associations do not establish clinical causation or actual service demand.

Names-only replacement is **not full anonymisation**: dates, hospitals and demographic combinations remain. Export responsibly. CSV strings beginning with spreadsheet formula characters are prefixed with an apostrophe; numeric fields remain numeric. Files stay local; existing exports can be overwritten after the save dialog's confirmation. The GUI loads synchronously; designed for the brief's 500 rows rather than millions.

## Assessment and ownership

The brief assesses the separate report, development process, individual ownership and ability to explain code, as well as software. This package cannot guarantee a grade. Read `GENAI_DECLARATION.md`, understand and adapt the application, run it with the supplied dataset, and maintain your own honest development evidence. Included technical notes are supporting documentation, **not an 1800-word report**. Do not invent development history or claim generated code as unaided work.
