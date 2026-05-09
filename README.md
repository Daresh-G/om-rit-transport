# RITIANS TRANSPORT — RIT CHENNAI Smart Transport Management System

## Overview
A production-grade AI-powered Smart College Transport Management System for Rajalakshmi Institute of Technology (RIT) Chennai.

### Features
*   **Face Recognition AI:** Continuous scanning for automatic attendance.
*   **Live GPS Tracking:** High-accuracy tracking with Leaflet.js maps.
*   **ETA Prediction:** Real-time distance-based arrival estimates.
*   **SOS Emergency System:** One-click safety alerts with location sharing.
*   **Role-Based Portals:** Dedicated dashboards for Admins, Drivers, and Students.
*   **Automated Reset:** Midnight archival logic for daily attendance data.

## Tech Stack
*   **Backend:** Python (Flask), SQLAlchemy (SQLite)
*   **AI:** OpenCV (Headless)
*   **Frontend:** HTML5, CSS3 (Rajdhani & DM Sans typography), JS (Vanilla + Leaflet)
*   **Deployment:** Gunicorn / WSGI ready

## Setup
1.  `pip install -r requirements.txt`
2.  Initialize Database: `python3 scripts/seed_db.py`
3.  Run Server: `python3 run.py`

## Credentials (Default)
*   **Admin:** admin / admin123
*   **Student:** student1 / password123
*   **Driver:** driver1 / driver123

## Verification
Run `python3 scripts/test_ai.py` to verify AI logic or `scripts/verify_system.py` for API flows.
