# Hospital Appointment and Resource Management System

Group 8 - Python Final Project

## 1. Project Description

This project is designed to help hospital staff manage patient appointments and hospital resources. We use Python and publicly available datasets to simulate daily hospital management operations.

### Appointment Management

- Load and clean hospital data.
- Create, cancel, and search appointments.
- Validate patient IDs, doctor IDs, and appointment dates.
- Check for scheduling conflicts.
- Filter appointments by status.
- Save updated appointment records to a CSV file.

### Resource Management and Data Analysis

- Admit a patient to a free bed, reject duplicate admissions and discharge a patient. A blank patient ID marks a free bed.
- Count completed visits and no-shows. Of 1,000 source appointments, 846 were completed and 42 were missed. The 112 cancellations are excluded. The no-show rate is 42 / 888 = 4.73%.
- Compare average minutes from check-in to visit start. The simulated AM and PM groups average 13 and 23 minutes respectively.

### Data sources and cleaning

The four original CSVs (appointments, patients, doctors and departments) come from the [Hospital Sample Database](https://databasesample.com/datasets/hospital-sample-database), described in our proposal as synthetic CC0 data. Missing notes become empty strings. Attendance uses original records, normalizes status, drops missing IDs/statuses and duplicate ID/status pairs, rejects conflicting outcomes and counts only completed and no_show.

Two **AI-generated demonstration files** supplement the sample. demo_beds.csv assigns six fictional beds using sample patient IDs. demo_waits.csv contains eight independent fictional visits. No clinic records are linked to hospital patients. The original files lack check-in and visit-start timestamps. The proposed Kaggle and GoMask sources are unused. Wait analysis drops missing or invalid timestamps, negative durations and exact duplicates, then excludes ambiguous visit IDs. Check-ins before noon count as AM. The wait comparison illustrates the calculation only.

## 2. Project File Structure

- data/: Original datasets.
- main.ipynb: Main program and demonstration.
- appointment.py: Appointment class.
- hospital_manager.py: HospitalManager class.
- validation.py: ID and date validation functions.
- appointment_utils.py: Appointment search, filtering, and export functions.
- test_appointment.py: Pytest tests.
- README.md: Project documentation.
- .gitignore: Excludes unnecessary files.

- beds.py, attendance.py, waiting.py and charts.py handle ward changes, outcome rates, visit delays and visual reports.
- test_reports.py covers ward errors, attendance, waiting and booking conflicts.
- requirements.txt lists installation dependencies.

## 3. Dependencies and environment

Use Python 3.12, 3.13 or 3.14 from [python.org](https://www.python.org/downloads/). The commands below use 3.12. Use VS Code for modules and Jupyter Notebook for main.ipynb. Python supplies datetime and unittest. Install pandas, Matplotlib, pytest, notebook and ipykernel as follows.

Download Code → Download ZIP on GitHub and extract it. Open the folder containing main.ipynb in VS Code, then choose Terminal → New Terminal. Confirm README.md and data are visible in this folder.

**macOS (Terminal)**

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

**Windows (Command Prompt)**

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

Keep the same terminal open for section 5.

## 4. Project Requirements

### Part 1

1. Classes: Appointment and HospitalManager. HospitalManager contains Appointment objects, demonstrating composition.
2. Functions: validate_id(), validate_date(), search_appointments(), and save_appointments().
3. Libraries: Pandas for data processing. Matplotlib compares outcome percentages and mean waiting minutes.
4. Exceptions and Pytest: Invalid IDs, invalid dates, and scheduling conflicts are handled. Pytest collects two appointment tests and five additional regression tests. attendance.py also handles file loading errors.
5. Data I/O: Read original CSV files and export updated appointment records.
6. Loops and conditions: For loops and if statements are used to process and validate appointments.
7. Data types: Lists, dictionaries, strings, and integers.
8. Special methods: __str__() displays appointment details, and __len__() returns the number of appointments.
9. Documentation: Docstrings and comments explain the code.
10. The __name__ guard in attendance.py runs a standalone summary only when invoked directly.

### Part 2

1. List comprehension: Process and select appointment records.
2. Built-in module: Use datetime to process and validate dates.
3. Generator: Use yield in appointments_by_status().
4. Set operations: Use sets and set intersection to process patient IDs.

### Grading Rubrics

- Correctness: Appointment functions are tested with valid and invalid inputs.
- Part 1 and Part 2: Explained above.
- Code quality: Separate modules, clear variable names, and docstrings.
- README: Project description, setup, and running instructions.
- Presentation (5 + 7 points) requires a user pitch followed by a live notebook run. See section 8.

## 5. Run and verify

From the activated environment run each command in order.

```sh
python -m ipykernel install --user --name group8 --display-name "Python 3 (Group 8)"
python -m pytest -q
python attendance.py
python -m notebook
```

1. Expect seven passing tests and a standalone summary of 95.27% completed and 4.73% missed.
2. In the browser open main.ipynb. Choose Kernel → Change Kernel → Python 3 (Group 8). Restart the kernel and run all cells in order.
3. Sections 1–6 load data and exercise bookings. Printed validation errors are intentional. The new booking is cancelled and updated_appointments.csv should have 1,001 rows.
4. Section 7 admits patient 2 to C02 and discharges patient 1 from C01. Expect three free beds. To try another patient, rerun the ward setup cell first, edit the admit call and run the following cells. To resume a saved ward, change data/demo_beds.csv to updated_beds.csv in the setup cell.
5. Sections 8–9 show summaries and two charts. Check updated_beds.csv, attendance_summary.csv, wait_summary.csv and hospital_report.png beside the notebook. Each run overwrites these reports and leaves data/ unchanged.

## 6. Group Members

Bohan Jiang
- Email: bjiang15@stevens.edu
- Stevens ID:20044488

Zhihao Zhang
- Email: zzhang110@stevens.edu
- Stevens ID:20043790

## 7. Main Contributions

### Bohan Jiang

- GitHub repository setup.
- Data loading and preprocessing.
- Appointment and HospitalManager classes.
- Appointment creation, cancellation, and search.
- ID and date validation.
- Exception handling.
- Appointment filtering and CSV export.
- Python modules and Pytest tests.
- README documentation.

### Zhihao Zhang

- Assigned scope with AI assistance: ward simulation, attendance and wait analysis, charts, regression tests, notebook integration and documentation.

## 8. Project Video

YouTube Unlisted link pending team recording and upload.
