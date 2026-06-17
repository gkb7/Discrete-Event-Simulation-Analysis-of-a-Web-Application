import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("results/results_summary.csv")

# Response time vs Users
plt.errorbar(df["users"],
             df["response_time"],
             yerr=df["ci"],
             marker='o',
             linestyle='-',
             capsize = 5,
             capthick=2,
             markersize=6,
             ecolor='red')

plt.xlabel("Users")
plt.ylabel("Avg Response Time (s)")
plt.title("Response Time vs Users")
plt.grid(True)

plt.savefig("results/response_time.png")
plt.show()

#Throughput vs Users
plt.plot(df["users"], df["throughput"], marker='o')
plt.xlabel("Users")
plt.ylabel("Throughput (req/s)")
plt.title("Throughput vs Users")
plt.grid(True)

plt.savefig("results/throughput.png")
plt.show()


# goodput vs Users
plt.plot(df["users"], df["goodput"], marker='o')
plt.xlabel("Number of Users")
plt.ylabel("Goodput (req/s)")
plt.title("Goodput vs Number of Users")
plt.grid(True)

plt.savefig("results/goodput.png")
plt.show()


# Badput vs Users
plt.plot(df["users"], df["badput"], marker='o')
plt.xlabel("Number of Users")
plt.ylabel("Badput (req/s)")
plt.title("Badput vs Number of Users")
plt.grid(True)

plt.savefig("results/badput.png")
plt.show()


# drop Rate vs Users
plt.plot(df["users"], df["drop_rate"], marker='o')
plt.xlabel("Number of Users")
plt.ylabel("Drop Rate (fraction)")
plt.title("Request Drop Rate vs Users")
plt.grid(True)

plt.savefig("results/drop_rate.png")
plt.show()


#Core Utilization vs Users
plt.plot(df["users"], df["utilization"], marker='o')
plt.xlabel("Number of Users")
plt.ylabel("Core Utilization (fraction)")
plt.title("Average Core Utilization vs Users")
plt.grid(True)

plt.savefig("results/utilization.png")
plt.show()