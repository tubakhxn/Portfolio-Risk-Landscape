import streamlit as st
import numpy as np
import plotly.graph_objects as go

# --- Sidebar Controls ---
st.set_page_config(page_title="Portfolio Risk Landscape", page_icon="📈", layout="wide", initial_sidebar_state="expanded")
st.title("Portfolio Risk Landscape")
st.markdown("""
#### Visualize portfolio volatility and Sharpe ratio across asset weights
Elegant, interactive, and quant-focused.
""")

with st.sidebar:
    st.header("Portfolio Parameters")
    rf = st.slider("Risk-free rate (%)", min_value=0.0, max_value=10.0, value=2.0, step=0.1) / 100
    corr = st.slider("Asset Correlation", min_value=-1.0, max_value=1.0, value=0.2, step=0.01)
    st.subheader("Asset 1")
    mu1 = st.number_input("Expected Return (%)", min_value=-100.0, max_value=100.0, value=8.0, step=0.1) / 100
    sigma1 = st.number_input("Volatility (%)", min_value=0.0, max_value=100.0, value=15.0, step=0.1) / 100
    st.subheader("Asset 2")
    mu2 = st.number_input("Expected Return (%) ", min_value=-100.0, max_value=100.0, value=5.0, step=0.1) / 100
    sigma2 = st.number_input("Volatility (%) ", min_value=0.0, max_value=100.0, value=10.0, step=0.1) / 100

# --- Weight Grid ---
res = 101
w1 = np.linspace(0, 1, res)
w2 = np.linspace(0, 1, res)
W1, W2 = np.meshgrid(w1, w2)
mask = np.isclose(W1 + W2, 1, atol=1e-2)

# --- Portfolio Calculations ---
port_ret = W1 * mu1 + W2 * mu2
port_vol = np.sqrt(
    (W1 * sigma1) ** 2 + (W2 * sigma2) ** 2 + 2 * W1 * W2 * corr * sigma1 * sigma2
)
sharpe = np.where(
    mask & (port_vol > 1e-8),
    (port_ret - rf) / port_vol,
    np.nan
)

# --- Find Maximum Sharpe Ridge ---
max_sharpe = np.nanmax(sharpe)
max_idx = np.where(sharpe == max_sharpe)
max_w1 = W1[max_idx][0]
max_w2 = W2[max_idx][0]

# --- 3D Surface Plot ---
fig = go.Figure()
fig.add_trace(
    go.Surface(
        x=W1,
        y=W2,
        z=sharpe,
        colorscale="Viridis",
        showscale=True,
        opacity=0.95,
        hovertemplate="Weight 1: %{x:.2f}<br>Weight 2: %{y:.2f}<br>Sharpe: %{z:.2f}<extra></extra>",
    )
)
fig.add_trace(
    go.Scatter3d(
        x=[max_w1],
        y=[max_w2],
        z=[max_sharpe],
        mode="markers",
        marker=dict(size=8, color="#FF4136", symbol="diamond"),
        name="Max Sharpe",
        hovertemplate="Max Sharpe<br>Weight 1: %{x:.2f}<br>Weight 2: %{y:.2f}<br>Sharpe: %{z:.2f}<extra></extra>",
    )
)

# --- Styling ---
fig.update_layout(
    title="Sharpe Ratio Surface",
    scene=dict(
        xaxis_title="Weight Asset 1",
        yaxis_title="Weight Asset 2",
        zaxis_title="Sharpe Ratio",
        xaxis=dict(backgroundcolor="#222", gridcolor="#444", zerolinecolor="#888"),
        yaxis=dict(backgroundcolor="#222", gridcolor="#444", zerolinecolor="#888"),
        zaxis=dict(backgroundcolor="#222", gridcolor="#444", zerolinecolor="#888"),
        camera_eye=dict(x=1.5, y=1.5, z=1.5),
    ),
    margin=dict(l=0, r=0, b=0, t=40),
    paper_bgcolor="#181818",
    font=dict(color="#E0E0E0", family="Roboto, monospace", size=14),
)

# --- Smooth Rotating Camera Animation ---
frames = []
for angle in np.linspace(0, 2 * np.pi, 60):
    frames.append(go.Frame(
        layout=dict(
            scene_camera_eye=dict(
                x=2 * np.cos(angle),
                y=2 * np.sin(angle),
                z=1.5
            )
        )
    ))
fig.frames = frames
fig.update_layout(
    updatemenus=[
        dict(
            type="buttons",
            showactive=False,
            buttons=[
                dict(
                    label="Rotate",
                    method="animate",
                    args=[None, dict(frame=dict(duration=50, redraw=True), fromcurrent=True, mode="immediate")],
                )
            ],
            x=0.1,
            y=0.05,
        )
    ]
)

# --- Display ---
st.plotly_chart(fig, use_container_width=True)

st.markdown("""
<small>Professional quant aesthetic. Powered by Streamlit, NumPy, and Plotly.</small>
""", unsafe_allow_html=True)
