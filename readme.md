# Discrete Event Simulation Analysis of a Web Application

This Folder contains a set of discrete-event simulation experiments (and accompanying analysis) focused on CPU scheduling / system performance metrics. The codebase is organized into separate experiments for **context switching**, **time quantum**, **thread count**, **user load**, and a **mean value analysis (MVA)** comparison.

---

## Folder Structure

```
readme.md
DES_slides.pdf      # summary of Results and observations
USERS/              # Vary number of users in the system
ContextSwitch/      # Vary context-switch overhead
ThreadCount/        # Vary thread pool size
TimeQuantum/        # Vary Time quantum
MVA/                # Mean Value Analysis comparison
```

Each experimental folder contains:
- A `simulator.py` implementing the discrete-event simulator
- A `run_*.py` driver script that executes the experiment sweep and writes results to `results/`
- A `plot_*.py` script to generate plots from the result CSVs
- A `results/` folder with generated `.csv` (and `.png`) outputs

---

## Experiments Overview

### 1) User Load  (`USERS/`)

This experiment sweeps the number of **concurrent users**, producing data used for MVA comparison.

- Driver: `USERS/run_user_exp.py`
- Inputs:
  - `dist`: `exp`, `const`, or `uniform`
- Outputs:
  - `USERS/results/results_summary.csv`
  - `USERS/results/results_runs.csv`
- Plotting: `USERS/plot_users.py`


### 2) Context Switch Impact (`ContextSwitch/`)

This experiment measures how **context switch overhead** affects response time, throughput, goodput/badput, drop rate, and utilization.

- Driver: `ContextSwitch/run_cw_experiments.py`
- Inputs:
  - `dist` (service time distribution): `exp`, `const`, or `uniform`
- Outputs:
  - `ContextSwitch/results/results_cw_summary.csv`
  - `ContextSwitch/results/results_cw_runs.csv`
- Plotting: `ContextSwitch/plot_cw.py` generates PNGs into `ContextSwitch/results/`


### 3) Max Thread Count (`ThreadCount/`)

This experiment explores how **Thread Pool Size** affects system performance.

- Driver: `ThreadCount/run_thread_exp.py`
- Inputs:
  - `dist`: `exp`, `const`, or `uniform`
- Outputs:
  - `ThreadCount/results/results_thread_summary.csv`
  - `ThreadCount/results/results_thread_runs.csv`
- Plotting: `ThreadCount/plot_thread.py`

### 4) Time Quantum (`TimeQuantum/`)

This experiment measures the effect of **time quantum** (RR scheduling) on the same set of performance metrics.

- Driver: `TimeQuantum/run_q_experiments.py`
- Inputs:
  - `dist`: `exp`, `const`, or `uniform`
- Outputs:
  - `TimeQuantum/results/results_quantum_summary.csv`
  - `TimeQuantum/results/results_quantum_runs.csv`
- Plotting: `TimeQuantum/plot_quantum.py`

### 5) Mean Value Analysis Comparison (`MVA/`)

This module runs a **closed system MVA model** and compares it against the simulation output from `USERS/`.

- Driver: `MVA/mva.py` (no command-line args)
- Outputs:
  - `MVA/mva_results/mva_results.csv`
- Plotting: `MVA/plot_comparison.py` (reads simulation output from `USERS/uniform/results_summary.csv` by default)

---

##  How to Run an Experiment

### 1) Install dependencies

```bash
python3 -m pip install --upgrade pip
python3 -m pip install numpy pandas matplotlib
```

>  If you prefer, create a virtual environment:
>
> ```bash
> python3 -m venv .venv
> source .venv/bin/activate
> python -m pip install --upgrade pip
> python -m pip install numpy pandas matplotlib
> ```

### 2) Run an Experiment

From the repository root, pick the experiment folder and pass a service distribution:

```bash
cd "$(pwd)"  # ensure you are in the repo root

# Example: context-switch experiment with exponential service times
python ContextSwitch/run_cw_experiments.py exp

# Example: time quantum experiment with uniform service times
python TimeQuantum/run_q_experiments.py uniform

# Example: user load experiment with constant service time
python USERS/run_user_exp.py const
```

> Valid service distributions: `exp`, `const`, `uniform`
>
>`exp` : exponential distribution with avarage 45 ms
>
>`const` : constant service time of 45 ms
>
>`uniform` : uniform distribution of 30ms to 60 ms, avarage of 45 ms 


### 3) Generate plots

After running a sweep, run the corresponding plotting script in that folder:

```bash
python ContextSwitch/plot_cw.py
python TimeQuantum/plot_quantum.py
python ThreadCount/plot_thread.py
python USERS/plot_users.py
python MVA/plot_comparison.py
```

Plots are saved to the `results/` folder within each experiment directory.

---

##  Notes / Customization

- All experiments use a fixed number of cores (4) and a fixed number of runs (10) for averaging.
- The simulator implementation is in `*/simulator.py` (shared across experiments). It supports service time distributions and basic queueing semantics.
- To change experiment parameters (e.g., number of users, cores, quantum, context switch cost), edit the corresponding `run_*_experiments.py` script.

---

##  Outputs

Each experiment produces two CSVs:

- `*_summary.csv`: aggregated results averaged over multiple runs.
- `*_runs.csv`: raw results per simulation run.

Use these files for further analysis, plotting, or comparison.

---
