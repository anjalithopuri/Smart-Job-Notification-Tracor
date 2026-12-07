# Smart Job Notification Tracker

A beginner-friendly Python + Streamlit project to save job notifications, search them, check basic eligibility against entered criteria, and track application progress.

## Features
- Add job notifications with company, role, qualification, location, deadline and official link
- Search by company or role and filter by location/status
- Basic eligibility comparison using qualification, CGPA and 12th percentage
- Track status: Not Applied, Applied, Interview, Rejected, Selected
- Store data locally in SQLite
- Delete saved notifications

## Tech stack
Python, Streamlit, SQLite, Pandas, pytest (for tests).

## Run locally
1. Install Python 3.10 or newer.
2. Download/clone this repository.
3. Open a terminal in the project folder.
4. Create and activate a virtual environment (recommended):
   - Windows: `python -m venv .venv`
   - Windows PowerShell: `.venv\Scripts\Activate.ps1`
5. Install dependencies: `pip install -r requirements.txt`
6. Start the app: `streamlit run app.py`

The app opens in your browser. The database file `jobs.db` is created automatically.

## Tests
Run: `python -m unittest discover -s tests -v`

## Important limitation
This version does **not** automatically collect jobs from websites. Users add notifications manually and provide official application links. Automatic job feeds/API integrations can be added in a future version. Always verify eligibility and deadlines on the employer's official website.

## Resume description
**Smart Job Notification Tracker | Python, Streamlit, SQLite, Pandas**
- Developed a web app to organize job notifications and track application progress.
- Implemented keyword/location/status filters and a basic eligibility checker.
- Used SQLite for persistent local storage and Streamlit for the user interface.
