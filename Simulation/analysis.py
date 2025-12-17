import pandas as pd
import SENparser
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

if __name__ == "__main__":
    file = SENparser.file_fetch("mismatch2.log")

    I_max_16 = SENparser.file_get_meas("ipeak_16", file)
    I_max_150 = SENparser.file_get_meas("ipeak_150", file)
    phi = SENparser.file_get_meas("phaseshift", file)

    data = pd.DataFrame()
    data["150ohm"] = I_max_150
    data["16ohm"] = I_max_16
    data["phi"] = phi



    sns.lineplot(x=data["phi"], y=data["150ohm"])
    sns.lineplot(x=data["phi"], y=data["16ohm"])
    plt.grid(True)
    plt.show()
