# Job Application Tracker

A desktop application built to manage job applications during the job search process.
Instead of juggling spreadsheets, I wanted a tool I built myself — combining a Flask backend with PyWebView so the whole thing runs as a single `.exe` with no installation required.

---

## Features

- Add, edit, and delete job applications
- Filter applications by status (Applied / Interview / Offer / Rejected)
- Status summary cards on the dashboard
- Notes field for referrals, interview details, deadlines, etc.
- Local SQLite storage — no internet connection required
- Runs as a single `.exe` file (no Python installation needed)

---

## Tech Stack

| Role | Technology |
|---|---|
| Backend | Python, Flask |
| Database | SQLite |
| Desktop wrapper | PyWebView |
| Frontend | HTML, CSS (Jinja2 templates) |
| Packaging | PyInstaller |

---

## Project Structure

```
job-application-tracker/
├── app.py              # Flask routes and database logic
├── desktop.py          # PyWebView entry point
├── static/
│   └── style.css
├── templates/
│   ├── base.html
│   ├── index.html      # Dashboard
│   ├── add.html
│   └── edit.html
├── database/
│   └── schema.sql
└── dist/
    └── JobApplicationTracker.exe
```

---

## Getting Started

### Run the executable
Just run `dist/JobApplicationTracker.exe` — no Python required.

> On first launch, `applications.db` is automatically created in the same directory.

### Run from source
```bash
pip install flask pywebview pyinstaller
python app.py
```

### Rebuild the .exe
```bash
pyinstaller JobApplicationTracker.spec --noconfirm
```

---

## Design Decisions & Takeaways

- **Flask + PyWebView** — Wanted to build a desktop app without the overhead of Electron. Python alone was enough.
- **PyInstaller packaging** — The key challenge was correctly referencing bundled resources (templates, static files) at runtime using `sys._MEIPASS`.
- **Single-file `.exe`** — Gained hands-on experience packaging a Python app into a self-contained distributable with no external dependencies.

---

## Environment

- Python 3.13
- Windows 11
