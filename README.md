# Environmental Consent Fee Portal
```
python -m venv venv
venv\Scripts\activate        # Windows  (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
python app.py                # open http://127.0.0.1:5000
python -m unittest tests/test_calculations.py   # run tests
```
Troubleshooting: "No module named flask" → activate the venv and re-run pip install. Port busy → change port in app.py.

## Developer data record (Excel)
Every calculation is also appended to `database/records.xlsx` (not visible to website users). Close the file in Excel before using the site, or rebuild it any time with `python export_excel.py`.
