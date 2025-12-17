import numpy as np
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
from SWR_model import get_min_max_model



if __name__ == "__main__":


    s1 = [0,0,0,0]

    s1[0] = pd.read_csv("Raw/PPK2/V2_ant1.csv", comment="#")
    s1[1] = pd.read_csv("Raw/PPK2/V2_ant2.csv", comment="#")
    s1[2] = pd.read_csv("Raw/PPK2/V2_ant3.csv", comment="#")
    s1[3] = pd.read_csv("Raw/PPK2/V2_ant4.csv", comment="#")

    for i, current_s1 in enumerate(s1):
        s1[i]["pwr"] = 10**(s1[i]["pwr"]/10)

    sns.lineplot(data=s1[0], x="pwr", y="I_avg [mA]", label="ant1")
    sns.lineplot(data=s1[1], x="pwr", y="I_avg [mA]", label="ant2")
    sns.lineplot(data=s1[2], x="pwr", y="I_avg [mA]", label="ant3")
    sns.lineplot(data=s1[3], x="pwr", y="I_avg [mA]", label="50-ohm")

    power, model = get_min_max_model() #power i milliwatt, og modellerne


    #plt.plot(power, model[0] + 16, linewidth=4, label="Theoretical min")
    #plt.plot(power, model[1] + 22, linewidth=4, label="Theoretical max")
    plt.fill_between(
    power,
    model[0] *0.9+ 16,
    model[1]*1.1 + 22,
    color="gray",
    alpha=0.3,
    label="Expected range for VSWR < 3"
    )
    plt.legend(title="Antennas")
    plt.xlabel("power setting [mW]")

    plt.grid(True)
    plt.show()
