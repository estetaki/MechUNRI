import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
from mechlab.beam import rect_I, circ_I, compute_beam_response
from mechlab.vibration import simulate_1d
from mechlab.montecarlo import run_monte_carlo

st.set_page_config(page_title="MechLab", layout="wide")

st.title("MechLab — Streamlit Starter")

module = st.sidebar.selectbox("Module", ["BeamLab", "ShakeScope", "ProbLab"]) 

if module == "BeamLab":
    st.header("BeamLab — simply-supported beam")
    L = st.number_input("Length (m)", value=2.0, min_value=0.01)
    section = st.selectbox("Section", ["Rectangle", "Circle"]) 
    if section == "Rectangle":
        b = st.number_input("b (m)", value=0.05)
        h = st.number_input("h (m)", value=0.10)
        I = rect_I(b,h)
        ymax = h/2
    else:
        d = st.number_input("d (m)", value=0.06)
        I = circ_I(d)
        ymax = d/2
    E = st.number_input("E (Pa)", value=200e9, format="%.6e")
    cols = st.columns(2)
    with cols[0]:
        n_points = st.number_input("# point loads", min_value=0, max_value=5, value=1)
        point_loads = []
        for i in range(int(n_points)):
            xp = st.number_input(f"x{i+1}", value=L/2 if i==0 else L*(i+1)/(n_points+1))
            P = st.number_input(f"P{i+1} (N)", value=100.0)
            point_loads.append((xp, P))
    with cols[1]:
        add_udl = st.checkbox("Add uniform q (N/m)")
        q = st.number_input("q (N/m)", value=0.0) if add_udl else 0.0
        n_nodes = st.number_input("nodes", min_value=101, max_value=2001, value=501)
        if st.button("Compute"):
            def wfunc(xarr):
                return np.full_like(xarr, q)
            x, V, M, y = compute_beam_response(L, point_loads, wfunc, E, I, n=int(n_nodes))
            st.metric("Max deflection (m)", f"{np.max(np.abs(y)):.6e}")
            st.plotly_chart(px.line(x=x,y=M,labels={'x':'x (m)','y':'M (N·m)'}), use_container_width=True)
            df = pd.DataFrame({'x':x, 'Shear':V, 'Moment':M, 'Deflection':y})
            st.download_button("Download CSV", df.to_csv(index=False), file_name='beam_results.csv')

if module == "ShakeScope":
    st.header("ShakeScope — 1-DOF")
    m = st.number_input("m (kg)", value=1.0)
    k = st.number_input("k (N/m)", value=1000.0)
    c = st.number_input("c (N s/m)", value=1.0)
    x0 = st.number_input("x0 (m)", value=0.1)
    v0 = st.number_input("v0 (m/s)", value=0.0)
    t_end = st.number_input("t_end (s)", value=5.0)
    dt = st.number_input("dt (s)", value=0.001)
    if st.button("Run"):
        t,xs,vs,xf,yf = simulate_1d(m,k,c,x0,v0,t_end,dt)
        st.plotly_chart(px.line(x=t,y=xs,labels={'x':'t (s)','y':'x (m)'}), use_container_width=True)
        st.plotly_chart(px.line(x=xf,y=yf,labels={'x':'Frequency (Hz)','y':'Magnitude'}), use_container_width=True)
        df = pd.DataFrame({'t':t,'x':xs,'v':vs})
        st.download_button('Download time history', df.to_csv(index=False), file_name='time_history.csv')

if module == "ProbLab":
    st.header("ProbLab — Monte Carlo")
    trials = st.number_input('trials', min_value=100, max_value=20000, value=2000)
    L = st.number_input('L (m)', value=2.0)
    b = st.number_input('b (m)', value=0.05)
    h = st.number_input('h (m)', value=0.10)
    E_mu = st.number_input('E mean', value=200e9, format="%.6e")
    E_sigma = st.number_input('E stdev', value=10e9, format="%.6e")
    P_mu = st.number_input('P mean (N)', value=100.0)
    P_sigma = st.number_input('P stdev (N)', value=10.0)
    q_mu = st.number_input('q mean (N/m)', value=0.0)
    q_sigma = st.number_input('q stdev (N/m)', value=0.0)
    if st.button('Run MC'):
        df = run_monte_carlo(trials, L, b, h, E_mu, E_sigma, P_mu, P_sigma, q_mu, q_sigma)
        st.write(df.describe().T)
        st.plotly_chart(px.histogram(df, x='max_deflection', nbins=50), use_container_width=True)
        st.download_button('Download MC CSV', df.to_csv(index=False), file_name='mc_results.csv')
