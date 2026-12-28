# DengueMap — Mobile Wireframe Prototype

A Streamlit implementation based on the supplied eight-screen mobile wireframe compilation.

## Screens included
1. Home Dashboard
2. Dengue Activity Map
3. Dengue Map empty state (search `Area Z`)
4. Report Observation
5. Review Report
6. Report Submitted
7. Campaigns
8. Prevention Guide

## Run locally
```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

python -m pip install -r requirements.txt
streamlit run app.py
```

## Deploy
Push this folder to a GitHub repository. On Streamlit Community Cloud, create a new app, select the repository and branch, and set the main file path to `app.py`.

## Prototype limitations
- All counts, map markers, areas, campaigns and reports are illustrative demo content.
- The map is a schematic wireframe-style map, not a geographic or official surveillance map.
- Report submission is simulated in the current session only; no backend or authority integration exists.
- Do not enter real personal or sensitive information during peer testing.
