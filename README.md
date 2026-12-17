# Hospital Appointment and Resource Management System

Group 8 | Python Final Project

## 1. Project Description

We built this Python program to help hospital staff manage appointments and check which beds are available. Staff can also see how often patients miss appointments and compare morning and afternoon waiting times.

### Appointment Management

- Create, cancel and search for appointments.
- Check patient IDs, doctor IDs and appointment dates.
- Prevent double bookings for doctors and patients.
- Filter appointments by status and save the results to a CSV file.

### Bed Management and Reports

- Check available beds, admit patients and process discharges.
- Prevent two patients from sharing a bed or one patient from taking two beds.
- Calculate attendance and no-show rates.
- Compare average waiting times by check-in time.
- Save the updated bed list, summary tables and charts.

### Data Sources and Cleaning

We used four files from the [Hospital Sample Database](https://databasesample.com/datasets/hospital-sample-database) — `appointments.csv`, `patients.csv`, `doctors.csv` and `departments.csv`. We filled in missing appointment notes with empty strings.

For attendance, we cleaned up the status labels and removed rows with missing IDs or statuses. We counted each ID and status pair once. If one ID has conflicting statuses, the program reports an error.

Of the 1,000 appointments, 846 were completed, 42 were missed and 112 were cancelled. We left out cancellations, so the no-show rate was 42 out of 888, or **4.73%**.

We used AI-generated data for six beds (`demo_beds.csv`) and eight separate clinic visits (`demo_waits.csv`). Only the bed records use patient IDs from the hospital sample.

We measured waiting time from check-in to the start of the visit. We removed incomplete records, invalid times, negative waits and duplicate rows. We also skipped visit IDs with conflicting records. We grouped visits by whether patients checked in before noon or at noon and later.

## 2. Project Files

| File or folder | Purpose |
| --- | --- |
| `main.ipynb` | Runs the program and shows the results |
| `data/` | Stores the four hospital files and two sample files |
| `appointment.py` | Defines the Appointment class |
| `hospital_manager.py` | Manages bookings and checks for conflicts |
| `validation.py` | Checks IDs and dates |
| `appointment_utils.py` | Searches, filters and exports appointments |
| `beds.py` | Updates bed availability |
| `attendance.py` | Calculates attendance and no-show rates |
| `waiting.py` | Calculates average waiting times |
| `charts.py` | Creates two bar charts |
| `test_appointment.py` | Tests appointment creation and cancellation |
| `test_reports.py` | Tests bed changes, reports and booking conflicts |
| `requirements.txt` | Lists the packages to install |
| `.gitignore` | Keeps local settings and generated reports out of Git |
| `README.md` | Explains how to set up and run the project |

## 3. Setup

We used VS Code for the Python files and Jupyter Notebook for the main program. The project uses pandas, Matplotlib, pytest, notebook and ipykernel. Python includes datetime and unittest.

1. Install [Python](https://www.python.org/downloads/) and [VS Code](https://code.visualstudio.com/). The course allows Python 3.12, 3.13 and 3.14. The commands below use 3.13. If you use another version, change the version number in the first command.
2. On GitHub, select **Code → Download ZIP** and extract the ZIP file.
3. In VS Code, select **File → Open Folder**. Open the folder containing `main.ipynb` and `requirements.txt`.
4. Select **Terminal → New Terminal**. On Windows, choose **Command Prompt** from the terminal menu.
5. Run the commands for your computer. Keep this terminal open for Section 5.

### macOS

```sh
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Windows (Command Prompt)

```bat
py -3.13 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

## 4. Project Requirements

### Part 1

1. **Classes and composition** — Each `HospitalManager` stores a list of `Appointment` objects.
2. **Functions** — `validate_id()` checks IDs and `search_appointments()` finds a patient's bookings.
3. **Libraries** — We use pandas to clean and summarize data and Matplotlib to draw charts.
4. **Exceptions and tests** — The program handles invalid bookings and file errors. We use pytest to run seven tests.
5. **Data input and output** — We read CSV files and save updated records and reports.
6. **Loops and conditions** — We use `for` loops and `if` statements to check bookings and find conflicts.
7. **Data types** — We use lists and dictionaries for records, strings for statuses and integers for IDs.
8. **Special methods** — `__str__()` shows appointment details and `__len__()` counts appointments.
9. **Documentation** — Docstrings describe the modules, classes and functions. Comments explain key decisions.
10. **Program entry** — The `if __name__ == "__main__":` check in `attendance.py` prints a report only when we run the file directly.

### Part 2

1. **List comprehension** — We collect appointment IDs to find the next available ID.
2. **Built-in module** — We use `datetime` to check appointment dates.
3. **Generator** — `appointments_by_status()` uses `yield` to return one matching appointment at a time.
4. **Set operations** — We use `intersection()` to find patients with both completed and cancelled appointments.

### Grading Rubrics

- **Correctness and requirements (50 points)** — Parts 1 and 2 explain where we used each Python feature. Section 5 lists the tests and expected results.
- **Code quality (20 points)** — We grouped related functions into separate files and used descriptive names, docstrings and comments.
- **Documentation and presentation (20 points)** — Sections 2–5 cover the files, setup and program output. Section 8 is for the project introduction and live demo.

## 5. How to Run the Project

In the terminal from Section 3, run these commands one at a time.

```sh
python -m ipykernel install --user --name group8 --display-name "Python 3 (Group 8)"
python -m pytest -q
python attendance.py
python -m notebook
```

The tests should show **7 passed**. The attendance report should show **95.27% completed** and **4.73% no-shows**. The last command starts Jupyter Notebook.

1. Open `main.ipynb` in the browser.
2. Choose **Kernel → Change Kernel → Python 3 (Group 8)**.
3. Restart the kernel and run all cells from top to bottom.

### Expected Results

| Notebook sections | What you should see |
| --- | --- |
| 1–6 | The program creates and cancels a booking. The exported file has 1,001 rows. Some examples show error messages for invalid bookings. |
| 7 | Patient 2 moves into bed C02 and patient 1 leaves bed C01. Three beds are available. |
| 8–9 | Two charts show appointment outcomes and sample waiting times. The average wait is 13 minutes in the morning and 23 minutes in the afternoon. |

To try a different admission, rerun the first code cell in Section 7 to reset the beds. Change the bed and patient ID in `ward.admit()`, then run the remaining cells.

The program saves five files next to `main.ipynb` and replaces them on each run. The input files in `data/` stay unchanged.

- `updated_appointments.csv`
- `updated_beds.csv`
- `attendance_summary.csv`
- `wait_summary.csv`
- `hospital_report.png`

## 6. Group Members

| Name | Email | Stevens ID |
| --- | --- | --- |
| Bohan Jiang | bjiang15@stevens.edu | 20044488 |
| Zhihao Zhang | zzhang110@stevens.edu | 20043790 |

## 7. Main Contributions

### Bohan Jiang

- Set up the GitHub repository and prepared the hospital data.
- Built the appointment classes and added ID, date and booking checks.
- Added search, filtering, CSV export and two appointment tests.
- Wrote the first version of the README.

### Zhihao Zhang

- Responsible for bed management, including admissions and discharges.
- Responsible for attendance reports, waiting time analysis and charts.
- Set up the Python environment and ran the full notebook and all seven tests.
- Checked the charts and exported CSV files.

## 8. Project Video

YouTube (Unlisted) — https://youtu.be/OVgzSPLL0go
Duration: 3 minutes and 32 seconds.
