# VH5024 Evri Robot Dashboard website

The Evri Robot dashboard website is an internal web application built with Python and the Flask framework, to give visibility to the current deployment of robots across the organisation.

## Business Problem
As the Innovation team keeps trialling and proving the capability of robots and automation across all areas of the parcel journey, more teams are getting involved leading to a bottleneck in the democratisation of information. By creating a central repository of robot information, anyone can access and read information without the need to contact the Innovation Team.

## Solution
The website replaces fragmented news reports and Confluence articles with a single source of truth centred around the deployment of robots. The website ingests telemetry data from the robots whilst internal operations teams can update information such as completing maintenance logs, Leading to a single view of all robot data.

## Key Features
- Robot Fleet overview Catalogue
- KPI dashboard powered by SQL aggregations
- Full CRUD system- Create new robots, Read data, Update maintenance logs as resolved, Delete existing robots
- Authentication to handle RBAC
- Custom 404 and 500 pages
- Local error logging


**Live URL:**
https://vh5024-evri-robot-dashboard.onrender.com/login

### Demo Account Information
| Role    | Username | Password   |
| :------ | :------: | ---------: |
| Admin   |   admin   | admin123  |
| Viewer  |   viewer  | viewer123 |


## Installation:
1. Clone the Repository and navigate into the project directory
```bash
git clone https://github.com/Chxche/VH5024-Evri-Robot-Dashboard.git
cd VH5024-Evri-Robot-Dashboard
```

2. Create and activate the Python virtual environment:
```bash
python -m venv venv
# Windows:
venv/Scripts/activate
# MacOS / Linux
source venv/bin/activate

```
3. Install dependencies:
```bash
pip install -r requirements.txt

```

4. Run the project locally,
   evri_robots.db auto seeds on first run:
```bash
python run.py

```
Open http://127.0.0.1:5000 in your browser to view the project.

5. To run the automated testing:
```bash
python -m pytest -v

```
