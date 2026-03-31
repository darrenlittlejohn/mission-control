# Mission Control Dashboard

This project is a local browser-based dashboard UI for managing agentic workflows and projects.

![Mission Control Screenshot](docs/mission-control-screenshot.jpg)

## Overview

- Inspired by the reference video and snapshots provided by Darren Littlejohn.
- Supports screencasting, displaying tools, skills, agents, and activity.
- Displays project statuses and agent progress in a clear mission control style.
- Initially local-only, backed by a Python service.
- Future enhancements to include Discord integration for multi-agent topics.

## Project Structure

- `src/`: Frontend UI sources (Vue.js)
- `backend/`: Python Flask backend service
- `agents/`: Agent scripts and configurations
- `docs/`: Documentation resources
- `tests/`: Test suites

## Getting Started

1. Clone the repository
2. Navigate to `backend` and install dependencies with `pip install flask`
3. Run the backend service using `python app.py`
4. Navigate to `src` and run the frontend with `npm install` and `npm run dev`
5. Open the local browser interface at `http://localhost:3000`

## Goals

- Demonstrate how to harness OpenClaw and agents for data and project management
- Build an intuitive mission control dashboard tailored to Darren's workflow
- Fully document the build process and source code

## Contributions

Pull requests and suggestions welcome.

---

Created by Darren Littlejohn using OpenClaw assistant support.