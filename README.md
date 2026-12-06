# Heart Disease Data Project

This project explores the processed Cleveland Heart Disease dataset from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/45/heart+disease). A notebook cleans the data and saves it to CSV and SQLite; a Flask website displays patient records and charts based on the database.

## Data and database

The source dataset has 303 records. After rows with missing values are removed, the current database contains 297 records in the `patients` table in `database/project.db`. The table has 16 columns: `patient_id`, `age`, `gender`, `sex`, `cp`, `trestbps`, `chol`, `fbs`, `restecg`, `thalach`, `exang`, `oldpeak`, `slope`, `ca`, `thal`, and `goal`. The `goal` column records heart disease status: 0 indicates absence and 1–4 indicate presence.

The website's records table displays five columns: patient ID, age, gender, chest pain type (`cp`), and resting blood pressure (`trestbps`, in mm Hg).

## Website features

- **Show Records** retrieves and displays all patient records from SQLite.
- **View Analysis** displays patient counts by gender and by age group, calculated from the database.
- The records table scrolls, and an empty table displays a message.

The charts use Chart.js from a CDN, so an internet connection is needed to display them.

Python 3.10 or later is required. Dependencies, including Flask and pandas, are listed in `requirements.txt`; SQLite is included with Python.

## Setup and run (PowerShell)

From the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python website/app.py
```

Open <http://localhost:5000>. Flask runs in debug mode for local development.

## Run the data processing notebook

To regenerate the cleaned CSV and database, start Jupyter from the project root:

```powershell
jupyter lab
```

Open `data_processing/week_2.ipynb`, select the environment's Python kernel, and run all cells in order. Alternatively, start Jupyter in `data_processing`; the notebook supports both working directories. `data_processing/project.ipynb` contains the same processing workflow.

The notebook downloads the source from UCI on each run. It writes `data/cleaned_dataset.csv` and `database/project.db` under the project root, replacing the CSV and the `patients` table on each run. These outputs are regenerated; keep a separate copy before running if you need to preserve changes to them. The download depends on the source remaining available, so results can change if the upstream dataset changes.

## Contributor

Okechi Ukandu — Student number: 0888952

## Screenshots

Add screenshots of the home page and the records page after clicking Show Records before submission.
