# TODO

The loop in Lesson 7 works through this list **one unchecked item per round**, top to bottom.
Each item must update `docs/SPEC.md` (when it adds a rule), add tests, and leave `.venv/bin/python -m pytest -q` green.

- [ ] 1. Add `pulse_pressure(sbp, dbp)` to `clinic/vitals.py`: SBP minus DBP, in mmHg. Add it to the spec as section 6.
- [ ] 2. Add a `hypothermia` flag (temp_c < 35.0). Put it right after `fever` in the spec table and in the code.
- [ ] 3. Add `load_patients(path)` in a new file `clinic/records.py`. It reads `data/patients.csv` and returns a
      list of dicts in which every column except `patient_id` is converted to a number.
- [ ] 4. Add `summarize(patient)` to `clinic/triage.py`. It returns one line such as
      `P002 | YELLOW | tachycardia, tachypnea` (flags joined by ", ", or `none` when there are no flags).
