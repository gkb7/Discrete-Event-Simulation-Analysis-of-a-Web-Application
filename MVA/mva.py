import numpy as np
import pandas as pd
import os


def run_mva(
    users_list,
    think_time=6.0,      
    service_time=0.045,  
    cores=4              
):
    """
    MVA for a closed system.

    Assumptions:
    2 nodes, n0 and n1
    v0=1, v1=0
    B1=Bb=tau
    """


    results = []

    # effective service demand per core
    B = service_time
    B_eff = B / cores

    max_M = max(users_list)

    # Storage for computed values
    N_values = [0.0] * (max_M + 1)      # avg number in system
    R_values = [0.0] * (max_M + 1)      # respose time
    T_values = [0.0] * (max_M + 1)      # throughput

    N = 0.0  # N(0) = 0

    # MVA recursion
    for m in range(1, max_M + 1):

        R = (N + 1) * B_eff

        T = m / (think_time + R)

        N = T * R

        N_values[m] = N
        R_values[m] = R
        T_values[m] = T

    # taking only required user pts
    for M in users_list:
        results.append({
            "users": M,
            "response_time_mva": R_values[M],
            "throughput_mva": T_values[M],
            "utilization_mva": T_values[M] * B_eff      # utilization
        })

    return pd.DataFrame(results)


if __name__ == "__main__":

    os.makedirs("mva_results", exist_ok=True)

    users = [i for i in range(1, 702, 1)]

    df = run_mva(
        users_list=users,
        think_time=6.0,
        service_time=0.045,
        cores=4
    )

    df.to_csv("mva_results/mva_results.csv", index=False)

    print("\nMVA Results:\n")
    print(df)