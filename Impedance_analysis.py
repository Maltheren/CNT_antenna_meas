import numpy as np
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt


def get_complex():
    impedance = [0,0,0,0]
    impedance[0] = pd.read_csv("Raw/VNA_V2/1-V2-Z.CSV", comment="#")
    impedance[1] = pd.read_csv("Raw/VNA_V2/2-V2-Z.CSV", comment="#")
    impedance[2] = pd.read_csv("Raw/VNA_V2/3-V2-Z.CSV", comment="#")
    impedance[3] = pd.read_csv("Raw/VNA_V2/4-V2-Z.CSV", comment="#")


    impedance[0]["Z"] = impedance[0]["R"] + 1j*impedance[0]["X"]
    impedance[1]["Z"] = impedance[1]["R"] + 1j*impedance[1]["X"]
    impedance[2]["Z"] = impedance[2]["R"] + 1j*impedance[2]["X"]
    impedance[3]["Z"] = impedance[3]["R"] + 1j*impedance[3]["X"]




    return impedance




if __name__ == "__main__":

    s1 = [0,0,0,0]

    s1[0] = pd.read_csv("Raw/VNA_V2/1-V2-S1.CSV", comment="#")
    s1[1] = pd.read_csv("Raw/VNA_V2/2-V2-S1.CSV", comment="#")
    s1[2] = pd.read_csv("Raw/VNA_V2/3-V2-S1.CSV", comment="#")
    s1[3] = pd.read_csv("Raw/VNA_V2/4-V2-S1.CSV", comment="#")


    


    impedance = get_complex()

    impedance[0]["Reflection_coef"] = np.abs((impedance[0]["Z"] - 50)/(impedance[0]["Z"] + 50))
    impedance[1]["Reflection_coef"] = np.abs((impedance[1]["Z"] - 50)/(impedance[1]["Z"] + 50))
    impedance[2]["Reflection_coef"] = np.abs((impedance[2]["Z"] - 50)/(impedance[2]["Z"] + 50))
    impedance[3]["Reflection_coef"] = np.abs((impedance[3]["Z"] - 50)/(impedance[3]["Z"] + 50))


    fig, axes = plt.subplots(3, 1, figsize=(8, 10), sharex=True)
    
    
    for i in range(4):
        sns.lineplot(
            data=impedance[i], x="Frequency", y="Reflection_coef",
            errorbar=None, ax=axes[0]
        )

    axes[0].set_ylim([0,1.2])
    # --- Second subplot: S1 ---
    for i in range(4):
        sns.lineplot(
            data=s1[i], x="Frequency", y="mag",
            errorbar=None, ax=axes[1]
        )

    ##Plot the VSWR
    for i in range(4):
        linear = 20**(s1[i]["mag"]/20)
        s1[i]["VSWR"] = (1+linear)/(1-linear)


        sns.lineplot(
            data=s1[i], x="Frequency", y="VSWR",
            errorbar=None, ax=axes[2]
        )


    axes[1].set_title("S1 Magnitude")
    axes[1].legend(["Ant1", "Ant2", "Ant3", "50-ohm"])
    axes[1].set_xlabel("Frequency")


    axes[2].set_ylim([0, 10])


    plt.tight_layout()
    plt.show()
