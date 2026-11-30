# Heart disease data project

The Week 2 notebook cleans the UCI Heart Disease dataset and exports a CSV and SQLite database. Python 3.10 or later and an internet connection are needed to retrieve the source data.

## Setup and run (PowerShell)

From the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter lab
```

Open `data_processing/week_2.ipynb`, select the environment's Python kernel, and run all cells in order. Alternatively, start Jupyter in `data_processing`; the notebook supports both working directories. `data_processing/project.ipynb` contains the same processing workflow.

The notebook downloads the source from UCI on each run. It writes `data/cleaned_dataset.csv` and `database/project.db` under the project root, replacing the CSV and the `patients` table on each run. These outputs are regenerated; keep a separate copy before running if you need to preserve changes to them. The download depends on the source remaining available, so results can change if the upstream dataset changes.
