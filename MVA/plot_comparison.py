import pandas as pd
import matplotlib.pyplot as plt
import os

# paths
BASE_DIR = os.path.dirname(__file__)

SIM_PATH = os.path.join(BASE_DIR, "..", "USERS", "exp", "results_summary.csv")      #change as required
MVA_PATH = os.path.join(BASE_DIR, "mva_results","mva_results.csv")

OUT_DIR = os.path.join(BASE_DIR, "results")
os.makedirs(OUT_DIR, exist_ok=True)

# measured
MEAS_PATH = os.path.join(BASE_DIR, "..", "USERS", "results", "measured.csv")        



df_sim = pd.read_csv(SIM_PATH)
df_mva = pd.read_csv(MVA_PATH)

try:
    df_meas = pd.read_csv(MEAS_PATH)
    has_measured = True
except:
    has_measured = False


# response time
plt.figure()

plt.plot(df_sim["users"], df_sim["response_time"], marker='o', label="Simulation")

plt.plot(df_mva["users"], df_mva["response_time_mva"], marker='.', label="MVA")

if has_measured:
    plt.plot(df_meas["users"], df_meas["response_time"], marker='s', label="Measured")

# CI
plt.errorbar(df_sim["users"],
             df_sim["response_time"],
             yerr=df_sim["ci"],
             fmt='none', capsize=3)

plt.xlabel("Users")
plt.ylabel("Response Time (s)")
plt.title("Response Time: MVA vs Simulation")
plt.legend()
plt.grid(True)

plt.savefig(os.path.join(OUT_DIR, "compare_response_time.png"))
plt.show()


# throughput
plt.figure()

plt.plot(df_sim["users"], df_sim["throughput"], marker='o', label="Simulation")

plt.plot(df_mva["users"], df_mva["throughput_mva"], marker='.', label="MVA")

if has_measured:
    plt.plot(df_meas["users"], df_meas["throughput"], marker='s', label="Measured")

plt.xlabel("Users")
plt.ylabel("Throughput (req/s)")
plt.title("Throughput: MVA vs Simulation")
plt.legend()
plt.grid(True)

plt.savefig(os.path.join(OUT_DIR, "compare_throughput.png"))
plt.show()


# utilization
plt.figure()

plt.plot(df_sim["users"], df_sim["utilization"], marker='o', label="Simulation")

plt.plot(df_mva["users"], df_mva["utilization_mva"], marker='.', label="MVA")

if has_measured:
    plt.plot(df_meas["users"], df_meas["utilization"], marker='s', label="Measured")

plt.xlabel("Users")
plt.ylabel("Utilization (fraction)")
plt.title("Utilization: MVA vs Simulation")
plt.legend()
plt.grid(True)

plt.savefig(os.path.join(OUT_DIR, "compare_utilization.png"))
plt.show()