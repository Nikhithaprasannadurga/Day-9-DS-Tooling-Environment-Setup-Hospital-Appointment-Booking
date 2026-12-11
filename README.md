# Hospital Appointment Booking — Day 9 DS Tooling Setup

A small Python project demonstrating a hospital appointment booking workflow and a reproducible data-science environment.

## Features
- Create appointments with patient/doctor/date validation.
- Reject overlapping appointments for the same doctor; adjacent appointments are allowed.
- Keep settings outside source code in `config/settings.json`.
- Build a pandas report; use NumPy and SciPy for summary statistics and scikit-learn for numeric feature scaling.
- Unit tests cover normal flow, invalid input, overlap and empty-report edge cases.

## Requirements
Python 3.10+ and pip. Libraries: pandas, numpy, scipy, scikit-learn.

## Setup (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```
If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` once in that terminal, then activate again.

## Run the project
```powershell
python src/hospital_booking.py
```

## Run tests
```powershell
python -m unittest discover -s tests -v
```

## Timing measurement
Measure setup/install, application run and tests on your own laptop (timings vary by CPU, internet, Python and cached packages):
```powershell
Measure-Command { pip install -r requirements.txt }
Measure-Command { python src/hospital_booking.py }
Measure-Command { python -m unittest discover -s tests -v }
```
For an easy recorded result, copy the `TotalSeconds` value from each command into the table below. Do not treat sample values as universal.

| Task | Your measured time (seconds) |
|---|---:|
| Dependency installation | Fill after running |
| Application execution | Fill after running |
| Unit tests | Fill after running |

## Design notes
- `src/hospital_booking.py` contains validation, booking rules and reporting.
- `config/settings.json` keeps hospital name and defaults separate from code.
- `tests/` contains automated checks.
- This is an educational demo; it does not store patient data permanently and is not intended for clinical use.

## Error handling and edge cases
Invalid names, doctor names, date formats and durations raise `BookingError`. A doctor cannot have overlapping appointments. A booking that starts exactly when the previous one ends is accepted. Empty reports return a valid empty DataFrame and zero totals.

## CI / tests on every push
A suggested GitHub Actions workflow:
1. Checkout repository.
2. Set up Python.
3. Install `requirements.txt`.
4. Run `python -m unittest discover -s tests -v`.
Add this workflow as `.github/workflows/tests.yml` when pushing to GitHub.

## Push to GitHub
```powershell
git init
git add .
git commit -m "Day 9 hospital appointment booking project"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```


## Measured run in the package-build environment

- Application execution: **5.2243 seconds**.
- Unit tests: **5.0931 seconds**.
- These are measurements from the environment used to assemble this ZIP; rerun the commands above to measure your own laptop.
