"""
MechUNRI Lab — part of MechUNRI Lab (revisi/ganti dari MechLab)
Dikembangkan oleh Mahasiswa Teknik Mesin Universitas Riau (UNRI)
Contact: Abdillah Taqiyuddin — NIM: 2007113863
"""

import streamlit as st
import pandas as pd
from modules.beam_lab import render as render_beam_lab
from modules.shake_scope import render as render_shake_scope
from modules.prob_lab import render as render_prob_lab
from modules.fluid_lab import render as render_fluid_lab
from modules.heat_exchanger_lab import render as render_heat_exchanger_lab
from modules.material_lab import render as render_material_lab
from modules.thermo_lab import render as render_thermo_lab
from modules.buckling_lab import render as render_buckling_lab

# Initialize session state for users
if 'users' not in st.session_state:
    st.session_state['users'] = []

st.set_page_config(page_title="MechUNRI Lab", layout="wide")

# Header with branding
st.image("assets/logo_unri.png", width=100)  # Placeholder for UNRI logo
st.title("MechUNRI Lab")
st.subheader("Toolkit Interaktif Teknik Mesin Universitas Riau")

# Sidebar with login gimmick
st.sidebar.header("Login Gimmick")
name = st.sidebar.text_input("Nama")
nim = st.sidebar.text_input("NIM")
if st.sidebar.button("Login"):
    if name and nim:
        import datetime
        st.session_state['users'].append({
            'name': name,
            'nim': nim,
            'timestamp': datetime.datetime.now().isoformat(),
            'scenario': 'Logged in'
        })
        st.sidebar.success("Logged in!")
    else:
        st.sidebar.error("Masukkan Nama dan NIM")

# Admin view for users
if st.sidebar.button("Show User Log"):
    st.sidebar.write("User Log:")
    for user in st.session_state['users']:
        st.sidebar.write(f"{user['name']} ({user['nim']}) - {user['timestamp']}")

# Module selection
module = st.sidebar.selectbox("Module", ["BeamLab", "ShakeScope", "ProbLab", "FluidLab", "HeatExchangerLab", "MaterialLab", "ThermoLab", "BucklingLab", "OptimizationLab"])

if module == "BeamLab":
    render_beam_lab()
elif module == "ShakeScope":
    render_shake_scope()
elif module == "ProbLab":
    render_prob_lab()
elif module == "FluidLab":
    render_fluid_lab()
elif module == "HeatExchangerLab":
    render_heat_exchanger_lab()
elif module == "MaterialLab":
    render_material_lab()
elif module == "ThermoLab":
    render_thermo_lab()
elif module == "BucklingLab":
    render_buckling_lab()
else:
    st.write(f"Module {module} is under development.")
