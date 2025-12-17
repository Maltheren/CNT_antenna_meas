import numpy as np
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
from scipy import optimize



def swr_model(lbda, z_0, z_l, phi):
    
    z_in = z_0* (z_l + 1j*np.tan(lbda*2*np.pi+phi)*z_0)/(z_0+1j*np.tan(lbda*2*np.pi+phi)*z_l)
    return np.real(1/z_in)
    




def get_min_max_model():
    models = pd.read_csv("Curve_fits.csv")
    models["y"] = 1/models["z"]
    swr_fit, stats = optimize.curve_fit(swr_model, models["offsets"], models["y"])

    offset = np.linspace(0, 3, 1000)
    swr_model_res = swr_model(offset, swr_fit[0], swr_fit[1], swr_fit[2])

    i_min = np.argmin(swr_model_res)
    i_max = np.argmax(swr_model_res)
    power = np.linspace(0, 10**(17/10), 1000)

    min_max_curve = [np.sqrt(power* swr_model_res[i_min]), np.sqrt(power* swr_model_res[i_max])]
    return power, min_max_curve


if __name__ == "__main__":

    models = pd.read_csv("Curve_fits.csv")
    models["y"] = 1/models["z"]
    swr_fit, stats = optimize.curve_fit(swr_model, models["offsets"], models["y"])

    sns.scatterplot(x=models["offsets"], y=models["y"])
    offset = np.linspace(0, 3, 1000)
    swr_model_res = swr_model(offset, swr_fit[0], swr_fit[1], swr_fit[2])
    
    
    sns.lineplot(x=offset, y=swr_model_res)
    i_min = np.argmin(swr_model_res)
    i_max = np.argmax(swr_model_res)



    plt.annotate("Highest Admittance",(offset[i_max], swr_model_res[i_max]))
    plt.scatter(x=offset[i_max], y=swr_model_res[i_max], marker="x")

    plt.annotate("Lowest Admittance",(offset[i_min], swr_model_res[i_min]))
    plt.scatter(x=offset[i_min], y=swr_model_res[i_min], marker="x")
    
    plt.grid(True)
    plt.ylabel("Y*η, Admittance and eta")
    plt.xlabel("Distance to load in wavelengths")
    plt.show()


    power = np.linspace(0, 100, 1000)
    curve_fits = []
    for _, model in models.iterrows():
        res = np.sqrt(power* model["y"])
        curve_fits.append(res)

    for i in range( len(curve_fits)):
        sns.lineplot(x= power, y=curve_fits[i])

    min_max_curve = [np.sqrt(power* swr_model_res[i_min]), np.sqrt(power* swr_model_res[i_max])]

    plt.plot(power, min_max_curve[0], linewidth=4, label="Theoretical max")
    plt.plot(power, min_max_curve[1], linewidth=4, label="Theoretical min")
    

    
    plt.show()
