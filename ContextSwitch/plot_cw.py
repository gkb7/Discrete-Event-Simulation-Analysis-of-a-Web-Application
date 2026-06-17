import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/results_cw_summary.csv")

# Response Time vs context switch time (with CI)
plt.errorbar(df["context switch time"],
             df["response_time"],
             yerr=df["ci"],
             marker='o',
             linestyle='-',
             capsize = 5,
             capthick=2,
             markersize=6,
             ecolor='red')

plt.xlabel("Context Switch Time (ms)")
plt.ylabel("Avg Response Time (s)")
plt.title("Response Time vs Context Switch Time")
plt.grid(True)
plt.savefig("results/cw_response_time.png")
plt.show()


# throughput vs Context Switch Time
plt.plot(df["context switch time"], df["throughput"], marker='o')
plt.xlabel("Context Switch Time (ms)")
plt.ylabel("Throughput (req/s)")
plt.title("Throughput vs Context Switch Time")
plt.grid(True)
plt.savefig("results/cw_throughput.png")
plt.show()


#Goodput vs Context Switch Time
plt.plot(df["context switch time"], df["goodput"], marker='o')
plt.xlabel("Context Switch Time (ms)")
plt.ylabel("Goodput (req/s)")
plt.title("Goodput vs Context Switch Time")
plt.grid(True)
plt.savefig("results/cw_goodput.png")
plt.show()


# Badput vs Context Switch Time
plt.plot(df["context switch time"], df["badput"], marker='o')
plt.xlabel("Context Switch Time (ms)")
plt.ylabel("Badput (req/s)")
plt.title("Badput vs Context Switch Time")
plt.grid(True)
plt.savefig("results/cw_badput.png")
plt.show()


# drop Rate vs Context Switch Time
plt.plot(df["context switch time"], df["drop_rate"], marker='o')
plt.xlabel("Context Switch Time (ms)")
plt.ylabel("Drop Rate (fraction)")
plt.title("Drop Rate vs Context Switch Time")
plt.grid(True)
plt.savefig("results/cw_drop_rate.png")
plt.show()


# Utilization vs Context Switch Time
plt.plot(df["context switch time"], df["utilization"], marker='o')
plt.xlabel("Context Switch Time (ms)")
plt.ylabel("Core Utilization")
plt.title("Core Utilization vs Context Switch Time")
plt.grid(True)
plt.savefig("results/cw_utilization.png")
plt.show()