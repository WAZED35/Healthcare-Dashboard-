# GenAI provenance

This project was generated with substantial assistance from OpenAI ChatGPT/Codex at the user's request on 7 October 2026, based on the uploaded CPS4003 assessment brief. AI assistance covered architecture, implementation, fabricated demonstration data, tests, documentation and packaging.

Automated test results are genuine tool execution from the generation session. No student-authored version history, independent evaluation, classroom feedback or manual desktop interaction is claimed. The official assessment CSV was not available. Demo observations must not be presented as results from the supplied assessment dataset.

Before submission, the student should review and adapt all code, test the actual CSV locally, verify interpretations with their teaching materials, retain their own changes and explain significant AI assistance under the module's requirements. Their report must describe what they actually verified and changed. This records provenance; it cannot establish individual ownership on the student's behalf.

## Later review (12–13 November 2026) — Anthropic Claude

At the student's request Claude reviewed the project twice. It ran the Tk window under a virtual display, found and fixed defects, and then re-checked the student's updated "Welcome Studio" version against the supplied `healthcare_dataset.csv` for the first time. Changes: input validation and error messages, name normalisation, partial-text Doctor/Hospital filters, frequency analysis, three extra charts, numeric sorting, rejected-row warning, splitting oversized GUI methods into Tk-free modules (`filters.py`, `report.py`), start-up auto-load of the supplied dataset, and additional tests (63 in total). Details and test mapping are in `evidence/verification.md`.

The student must read and understand every change, re-run the tests on their own machine, and describe in the report what they verified and changed themselves.
