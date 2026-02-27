## Creator/Dev: tubakhxn

# Portfolio Risk Landscape

## Project Overview
Portfolio Risk Landscape is a professional Streamlit app for visualizing portfolio volatility and Sharpe ratio across asset weights. It provides interactive controls for risk-free rate, asset correlation, expected returns, and volatilities, enabling users to explore the risk-return landscape of a two-asset portfolio in real time.

## Features
- Sidebar controls for risk-free rate, correlation, expected returns, and volatilities
- 3D surface plot of Sharpe ratio using Plotly
- Maximum Sharpe ridge highlighted
- Smooth camera rotation and interactive hover
- Dark theme and quant-style aesthetics

## Files
- `portfolio_risk_landscape.py`: Main Streamlit app
- `run_portfolio_risk_landscape.bat`: Batch file to launch the app
- `README.md`: Project documentation

## How to Fork and Run
1. Fork this repository to your own GitHub account.
2. Clone your fork locally:
   ```
   git clone <your-fork-url>
   ```
3. Navigate to the project folder:
   ```
   cd "Portfolio Risk Landscape"
   ```
4. (Optional) Create a virtual environment and install dependencies:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install streamlit numpy plotly
   ```
5. Run the app:
   - Double-click `run_portfolio_risk_landscape.bat` (Windows)
   - Or run in terminal:
     ```
     streamlit run portfolio_risk_landscape.py
     ```

Enjoy exploring portfolio risk visually!
