# Unitary Discrimination Framework Dashboard

An interactive **Streamlit** application for visualizing and comparing **quantum unitary discrimination circuits**, inspired by the **Deutsch–Jozsa algorithm**.  
This dashboard provides a hands-on interface for exploring how different unitary operators (constant vs. balanced) behave under various configurations of qubits and measurement shots.

---

## Features

- **Interactive controls** for:
  - Number of qubits
  - Number of measurement shots  
- **Circuit visualization** for constant and balanced unitaries
- **Measurement results** displayed as bar charts
- **Real-time simulation** using [Qiskit](https://qiskit.org)

---

## Tech Stack

- [Python 3.9+](https://www.python.org/)
- [Streamlit](https://streamlit.io/)
- [Qiskit](https://qiskit.org/)
- [Matplotlib](https://matplotlib.org/) for visualization

---

## Installation

Clone this repository and install the dependencies:

```bash
git clone https://github.com/akarshvn/unitary_discrimination_framework_app_dj.git unitary-discrimination-framework
cd unitary-discrimination-framework
```

Create and activate a virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate      # On macOS/Linux
venv\Scripts\activate         # On Windows
```

Install required packages:

```bash
pip install -r requirements.txt
```

---

## Running the App

Launch the Streamlit dashboard:

```bash
streamlit run dj_unitary_discrimination_app.py
```

Then open your browser and navigate to:

```
http://localhost:8501
```

You’ll see the **Unitary Discrimination Framework Dashboard**, where you can adjust:
- **Number of Qubits**
- **Number of Shots**

to observe how circuit behaviour and measurement results change dynamically.

---