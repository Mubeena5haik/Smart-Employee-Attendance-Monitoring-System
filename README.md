# Smart Employee Attendance & Monitoring System

An AI-powered **Python + Streamlit + OpenCV** web application for automated employee attendance management, facial recognition verification, anti-spoofing heuristics, real-time monitoring, interactive analytics, and downloadable **Excel / PDF** reports.

## Key Features

- **Unified Role-Based Authentication**: Secure `bcrypt`-hashed Admin & Employee login with Streamlit session routing.
- **Employee Management & Biometric Registration**: Add, edit, search, and delete employees; manage departments; capture 1–5 webcam or uploaded face photos; store **embeddings only** (never raw facial image blobs) with explicit consent tracking.
- **Face Recognition & Liveness Engine**:
  - Automatically uses `face_recognition` (`dlib` 128-D embeddings) when installed (safely loaded without package-name shadowing).
  - Ships with a **zero-C++-build OpenCV fallback** (`CLAHE + HOG + Spatial LBP` descriptor) so it runs immediately on Windows without compiling `dlib`.
  - Includes multi-signal anti-spoofing heuristics (sharpness/blur, color saturation naturalness, glare detection, framing ratio, eye detection, and optional inter-frame motion verification).
  - Optional consent-based head orientation note (measures coarse pose/movement only—never proof of attentiveness).
- **Automated Attendance Rules**: Check-in/check-out logging, duplicate session prevention, check-in cooldown guard, late arrival alerts, early departure detection, half-day classification, and work-hour calculation.
- **Interactive Dashboards & Analytics**: Daily KPI cards, 7-day trend, status distribution donut, department punctuality comparison, arrival-time histogram, and employee leaderboard powered by **Plotly**.
- **Downloadable Reports**: One-click styled **Excel (`.xlsx`)** via `OpenPyXL` and landscape **PDF (`.pdf`)** via `ReportLab`, plus CSV export on attendance history.
- **Database Flexibility**: Defaults to zero-config **SQLite** (`data/attendance.db`) and switches seamlessly to **MySQL** by setting `DATABASE_URL` in `.env`.

## Folder Structure

```text
Smart_Employee_Attendance/
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── .streamlit/config.toml
├── pages/
│   ├── admin_dashboard.py
│   ├── employee_dashboard.py
│   ├── employee_registration.py
│   ├── attendance_monitoring.py
│   ├── attendance_history.py
│   ├── analytics.py
│   └── reports.py
├── authentication/
│   ├── login.py
│   └── security.py
├── face_recognition/
│   ├── face_detection.py
│   ├── face_encoding.py
│   ├── face_matching.py
│   └── liveness_detection.py
├── attendance/
│   ├── check_in.py
│   ├── check_out.py
│   ├── attendance_tracking.py
│   └── attendance_rules.py
├── database/
│   ├── connection.py
│   ├── models.py
│   ├── queries.py
│   └── seed_data.py
├── reports/
│   ├── excel_report.py
│   └── pdf_report.py
├── utils/
│   ├── email_notifications.py
│   ├── helpers.py
│   └── ui_theme.py
└── assets/images/
```

## Quick Start (Windows / macOS / Linux)

```bash
cd Smart_Employee_Attendance

# 1. Create and activate a virtual environment
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. (Optional) Copy environment config to customize MySQL, timezone, shifts, or SMTP
copy .env.example .env

# 4. Run the Streamlit app
streamlit run app.py
```

## Default Demo Credentials

On first launch (with `ENABLE_DEMO_SEED=true`), the database automatically creates:

- **Admin:** `admin` / `Admin@123`
- **Employee:** `EMP001` (or `EMP001`–`EMP008`) / `Employee@123`

> Change default credentials immediately via `.env` before deploying in production.

## Switching from SQLite to MySQL

1. Install the MySQL driver:
   ```bash
   pip install PyMySQL
   ```
2. Create an empty database in MySQL:
   ```sql
   CREATE DATABASE smart_attendance CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```
3. Set `DATABASE_URL` in `.env`:
   ```env
   DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/smart_attendance
   ```
4. Restart `streamlit run app.py` — SQLAlchemy creates all tables automatically.

## Optional High-Accuracy Upgrade (`dlib` / `face_recognition`)

If you want `dlib`'s 128-D ResNet embeddings instead of the built-in OpenCV descriptor:
1. Ensure CMake and C++ Build Tools are installed on Windows (or use conda/precompiled wheels).
2. Run `pip install face-recognition`.
3. Re-enroll employee faces under **Employees & Face Reg** so embeddings are tagged with `dlib_128d`.

## Privacy & Anti-Spoofing Disclaimer

- Only mathematical embedding vectors are stored—raw captured webcam frames are discarded after processing.
- Biometric enrollment requires explicit employee consent.
- Single-frame OpenCV liveness heuristics help deter casual photo/screen spoofing, but are not equivalent to a certified Presentation Attack Detection (PAD) neural network or active challenge-response video liveness system.
- Head orientation tracking is optional and measures coarse head position/movement only, not employee attentiveness or productivity.
