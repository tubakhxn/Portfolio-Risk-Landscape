@echo off
REM Launch Portfolio Risk Landscape Streamlit app in virtual environment
cd /d "%~dp0"
".venv\Scripts\python.exe" -m streamlit run portfolio_risk_landscape.py
pause
