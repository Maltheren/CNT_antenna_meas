import numpy as np
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

if __name__ == "__main__":
    V_LM = pd.read_csv("Raw/Supply_LM.csv", comment="#")

    

    V_PPK = pd.read_csv("Raw/Supply_PPK.csv", comment="#")


    V_LM = V_LM[(V_LM["Time"] >= V_PPK["Time"].min()) & (V_LM["Time"] <= V_PPK["Time"].max())]


    fig, ax = plt.subplots()

    sns.lineplot(
        data=V_LM, 
        x="Time", 
        y="Ampl", 
        ax=ax, 
        label="LM3940",
        errorbar="ci",
        linewidth=0.4,
        alpha=0.5
    )
    sns.lineplot(
        data=V_PPK, 
        x="Time", 
        y="Ampl", 
        ax=ax, 
        label="PPK2",
        errorbar="ci",
        linewidth=0.4,
        alpha=0.5
    )

    
    plt.ylim([3, 4])
    ax.legend()
    plt.show()
