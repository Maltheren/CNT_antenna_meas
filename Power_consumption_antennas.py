import numpy as np
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt



if __name__ == "__main__":


    s1 = [0,0,0,0]

    s1[0] = pd.read_csv("Raw/PPK2/V2_ant1.csv", comment="#")
    s1[1] = pd.read_csv("Raw/PPK2/V2_ant2.csv", comment="#")
    s1[2] = pd.read_csv("Raw/PPK2/V2_ant3.csv", comment="#")
    s1[3] = pd.read_csv("Raw/PPK2/V2_ant4.csv", comment="#")


    sns.lineplot(data=s1[0], x="pwr", y="I_avg [mA]", label="ant1")
    sns.lineplot(data=s1[1], x="pwr", y="I_avg [mA]", label="ant2")
    sns.lineplot(data=s1[2], x="pwr", y="I_avg [mA]", label="ant3")
    sns.lineplot(data=s1[3], x="pwr", y="I_avg [mA]", label="50-ohm")
    plt.legend(title="Antennas")

    plt.grid(True)
    plt.show()
