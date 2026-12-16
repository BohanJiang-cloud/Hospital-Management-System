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

To be completed.

### Data Sources

- Hospital Sample Database:
  https://databasesample.com/datasets/hospital-sample-database

- Medical Appointment No Shows:
  https://www.kaggle.com/datasets/joniarroba/noshowappointments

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

## 3. Dependencies and Environment

- Python 3.14
- Jupyter Notebook
- Visual Studio Code
- pandas
- matplotlib
- pytest
- datetime

Install Python from https://www.python.org/downloads/.

Install the required packages in Terminal (Mac) or Command Prompt (Windows):

    python -m pip install pandas matplotlib pytest notebook ipykernel

Register the Jupyter kernel:

    python -m ipykernel install --user --name python314 --display-name "Python 3.14"

Select Python 3.14 as the Jupyter Notebook kernel.

On Mac, use python3.14 instead of python if needed. On Windows, py -3.14 can also be used.

## 4. Project Requirements

### Part 1

1. Classes: Appointment and HospitalManager. HospitalManager contains Appointment objects, demonstrating composition.
2. Functions: validate_id(), validate_date(), search_appointments(), and save_appointments().
3. Libraries: Pandas for data processing. Matplotlib visualization is to be completed.
4. Exceptions and Pytest: Invalid IDs, invalid dates, and scheduling conflicts are handled. Two Pytest tests check appointment creation and cancellation.
5. Data I/O: Read original CSV files and export updated appointment records.
6. Loops and conditions: For loops and if statements are used to process and validate appointments.
7. Data types: Lists, dictionaries, strings, and integers.
8. Special methods: __str__() displays appointment details, and __len__() returns the number of appointments.
9. Documentation: Docstrings and comments explain the code.
10. Program entry (__name__): To be completed.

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
- Project pitch and demonstration: To be completed.

## 5. How to Run

1. Download the project from GitHub using Code > Download ZIP.
2. Extract the ZIP file.
3. Install Python and the required libraries.
4. Open Terminal or Command Prompt in the project folder.
5. Start Jupyter Notebook:

       python -m notebook

6. Open main.ipynb.
7. Select the Python 3.14 kernel.
8. Restart the kernel and run all cells.

To run the appointment tests:

    python -m pytest test_appointment.py -v

Expected result: 2 passed.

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

To be completed.

## 8. Project Video

YouTube Unlisted Link: To be added.
