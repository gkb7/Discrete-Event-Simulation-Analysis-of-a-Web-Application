import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/results_thread_summary.csv")

# Response Time vs Max Threads
plt.errorbar(df["max_threads"],
             df["response_time"],
             yerr=df["ci"],
             marker='o',
             linestyle='-',
             capsize = 5,
             capthick=2,
             markersize=6,
             ecolor='red')

plt.xlabel("Max Threads")
plt.ylabel("Avg Response Time (s)")
plt.title("Response Time vs Max Threads")
plt.grid(True)
plt.savefig("results/thread_response_time.png")
plt.show()


#throughput vs Max Threads  
plt.plot(df["max_threads"], df["throughput"], marker='o')
plt.xlabel("Max Threads")
plt.ylabel("Throughput (req/s)")
plt.title("Throughput vs Max Threads")
plt.grid(True)
plt.savefig("results/thread_throughput.png")
plt.show()


# goodput vs Max Threads
plt.plot(df["max_threads"], df["goodput"], marker='o')
plt.xlabel("Max Threads")
plt.ylabel("Goodput (req/s)")
plt.title("Goodput vs Max Threads")
plt.grid(True)
plt.savefig("results/thread_goodput.png")
plt.show()


# Badput vs Max Threads
plt.plot(df["max_threads"], df["badput"], marker='o')
plt.xlabel("Max Threads")
plt.ylabel("Badput (req/s)")
plt.title("Badput vs Max Threads")
plt.grid(True)
plt.savefig("results/thread_badput.png")
plt.show()


#Drop Rate vs Max Threads
plt.plot(df["max_threads"], df["drop_rate"], marker='o')
plt.xlabel("Max Threads")
plt.ylabel("Drop Rate (fraction)")
plt.title("Drop Rate vs Max Threads")
plt.grid(True)
plt.savefig("results/thread_drop_rate.png")
plt.show()


# utilization vs Max Threads
plt.plot(df["max_threads"], df["utilization"], marker='o')
plt.xlabel("Max Threads")
plt.ylabel("Core Utilization")
plt.title("Core Utilization vs Max Threads")
plt.grid(True)
plt.savefig("results/thread_utilization.png")
plt.show()