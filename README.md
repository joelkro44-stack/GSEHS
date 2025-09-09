# GSEHS School Management — GitHub-ready repository

This repository contains the School Management desktop app for Good Shepherd English High School.

**Contents**
- `app.py` — main application (full GUI recommended; packaged version present)
- `requirements.txt` — Python dependencies
- `assets/logo.png` — placeholder logo (replace with your official logo)
- `starter_db.sqlite3` — prepopulated database with 370 students, fees and results
- `.github/workflows/build.yml` — GitHub Actions workflow that builds a single EXE artifact
- `sample_data.csv` — CSV template / sample

## How to use (quick)
1. Create a new GitHub repository (public or private).
2. Upload all files from this project (or push via git).
3. Go to the **Actions** tab → run the **Build Windows EXE** workflow (or push to `main` branch).
4. After the workflow completes, download the artifact **GSEHS-School-Management-EXE** which contains `GSEHS-School-Management.exe`.

## Default credentials (in starter DB)
- Admin: `admin` / `admin123`
- Teacher: `teacher` / `teacher123`

## Branding
The app displays the school name **Good Shepherd English High School** on the login screen and top bar. Replace `assets/logo.png` with your official logo to show it in the app.
