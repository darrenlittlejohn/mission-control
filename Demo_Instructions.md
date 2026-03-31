# Mission Control Dashboard Demo Instructions

## Overview
This is a local demo version of the Mission Control dashboard. It includes a Python backend service and a Vue.js frontend UI.

## Prerequisites
- Python 3.8 or later
- pip package manager
- Node.js and npm (recommend latest LTS version)

## Setup

### Backend Setup
1. Navigate to the `backend` folder:
   ```bash
   cd MissionControl/backend
   ```
2. Install dependencies:
   ```bash
   pip install flask
   ```
3. Start the backend service:
   ```bash
   python app.py
   ```
   The backend will run on http://localhost:5000

### Frontend Setup
1. Navigate to the `src` folder:
   ```bash
   cd ../src
   ```
2. Install npm dependencies:
   ```bash
   npm install
   ```
3. Start the frontend development server:
   ```bash
   npm run dev
   ```
4. Open your browser and go to http://localhost:3000

## Features
- Project cards with live status and progress
- Agent task panels with current task display
- Backend APIs simulate dynamic updates
- Auto refreshes every few seconds
- Styled with mission control dashboard theme

## Next Steps
- Explore the dashboard UI
- Review code to customize and extend
- Provide feedback for iteration

---

Thank you for testing the Mission Control demo!
