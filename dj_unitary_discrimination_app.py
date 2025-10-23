import streamlit as st
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram, circuit_drawer
import matplotlib.pyplot as plt
import time
import random

# --------------------------
st.set_page_config(page_title="Deutsch-Jozsa Visualizer", layout="wide")
st.title("Unitary Discrimination Framework Dashboard")

# --------------------------
# Sidebar controls
st.sidebar.header("Settings")
n = st.sidebar.slider("Number of qubits", 1, 5, 3)
shots = st.sidebar.slider("Number of shots", 128, 4096, 1024)

# --------------------------
# Probe state |+>^n
def prepare_probe(n):
    qc = QuantumCircuit(n)
    qc.h(range(n))
    return qc

# --------------------------
# Constant oracle
def oracle_constant(n, val=0):
    qc = QuantumCircuit(n)
    if val == 1:
        qc.z(range(n))
    return qc

# --------------------------
# Correct balanced oracle (phase flips half of states)
def oracle_balanced(n):
    qc = QuantumCircuit(n)
    if n == 1:
        qc.z(0)
    elif n == 2:
        qc.cz(0,1)
    else:
        for i in range(n):
            qc.cz(i, (i + 1) % n)
    return qc




# --------------------------
# Discrimination circuit
def discriminate_unitary(n, oracle_qc):
    qc = prepare_probe(n)
    qc.append(oracle_qc.to_gate(), range(n))
    qc.h(range(n))
    qc.measure_all()
    return qc

# --------------------------
# Run simulation with progress bar
def run_simulation(n, shots):
    progress_bar = st.sidebar.progress(0)
    time.sleep(0.1)

    oracle_C = oracle_constant(n, val=0)
    oracle_B = oracle_balanced(n)
    
    progress_bar.progress(20)
    circ_C = discriminate_unitary(n, oracle_C)
    circ_B = discriminate_unitary(n, oracle_B)
    
    sim = AerSimulator()
    compiled_C = transpile(circ_C, sim)
    compiled_B = transpile(circ_B, sim)
    
    progress_bar.progress(60)
    res_C = sim.run(compiled_C, shots=shots).result()
    res_B = sim.run(compiled_B, shots=shots).result()
    
    progress_bar.progress(100)
    time.sleep(0.2)
    progress_bar.empty()
    
    return circ_C, circ_B, res_C.get_counts(), res_B.get_counts()

# --------------------------
# Execute
circ_C, circ_B, counts_C, counts_B = run_simulation(n, shots)

# --------------------------
# Layout side-by-side visualization
st.subheader("Circuit Comparison")
col1, col2 = st.columns(2)

with col1:
    st.markdown("**Constant Unitary Circuit**")
    st.pyplot(circuit_drawer(circ_C, output='mpl', fold=20))
with col2:
    st.markdown("**Balanced Unitary Circuit**")
    st.pyplot(circuit_drawer(circ_B, output='mpl', fold=20))

st.subheader("Measurement Results")
col1, col2 = st.columns(2)

with col1:
    st.markdown("**Constant Unitary Counts**")
    fig_C = plot_histogram(counts_C, title="Constant Unitary")
    st.pyplot(fig_C)
with col2:
    st.markdown("**Balanced Unitary Counts**")
    fig_B = plot_histogram(counts_B, title="Balanced Unitary")
    st.pyplot(fig_B)

# --------------------------
# Dynamic interpretation
st.markdown("---")
st.markdown("""
###Interpretation

- **Constant Unitary:** All measurement outcomes are `0...0`.  
- **Balanced Unitary:** Measurements are **spread across different bitstrings**, due to constructive and destructive interference.  

> The Deutsch-Jozsa algorithm distinguishes constant vs balanced unitaries **in a single evaluation**.
""")
