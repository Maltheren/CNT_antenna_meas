import numpy as np
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
from scipy import optimize






###Lets fit a model to this
###power in milliwatts
###Resistance in oohm
###CUrrent in mA
def model(P, R, I_q):
    # I = SQRT(P/R) + I_q
    return np.sqrt(np.divide(P,R))+I_q


# Takes
# I current vector in mA
# P power in mW
def fitcurve(I, P):
    return optimize.curve_fit(model, P, I)

#progression i bølgelængder
#phi fasedrejet fra start af
# A amplituden
def swr_model(lbda, phi, A, B):
    return np.abs(np.sin(lbda*2*np.pi+ phi))*A+B


if __name__ == "__main__":
    power = [0,0,0,0,0,0,0, 0, 0, 0, 0]

    power[0] = pd.read_csv("Raw/Simulated_antennas/Test_Term_16ohm.csv", comment="#")
    power[1] = pd.read_csv("Raw/Simulated_antennas/Test_Term_50ohm.csv", comment="#")
    power[2] = pd.read_csv("Raw/Simulated_antennas/Test_Term_150ohm.csv", comment="#")
    power[7] = pd.read_csv("Raw/Simulated_antennas/Test_Term_150ohm_25cm.csv", comment="#")
    power[8] = pd.read_csv("Raw/Simulated_antennas/Test_Term_16ohm_25cm.csv", comment="#")
    power[9] = pd.read_csv("Raw/Simulated_antennas/Test_Term_16ohm_100cm.csv", comment="#")
    power[10] = pd.read_csv("Raw/Simulated_antennas/Test_Term_150ohm_100cm.csv", comment="#")
    

    power[3] = pd.read_csv("Raw/PPK2/V2_ant4.csv", comment="#") #50 ohm termination for reference


    power[4] = pd.read_csv("Raw/PPK2/V2_ant1.csv", comment="#") # Antenna 1
    power[5] = pd.read_csv("Raw/PPK2/V2_ant2.csv", comment="#") # Antenna 2
    power[6] = pd.read_csv("Raw/PPK2/V2_ant3.csv", comment="#") # Antenna 3

    power[0]["pwr"] = 10**((power[0]["pwr"]-1.5)/10)
    power[1]["pwr"] = 10**((power[1]["pwr"]-1.5)/10)
    power[2]["pwr"] = 10**((power[2]["pwr"]-1.5)/10)
    power[7]["pwr"] = 10**((power[7]["pwr"]-1.5)/10)
    power[8]["pwr"] = 10**((power[8]["pwr"]-1.5)/10)
    power[9]["pwr"] = 10**((power[9]["pwr"]-1.5)/10)
    power[10]["pwr"] = 10**((power[10]["pwr"]-1.5)/10)





    model1, _ = fitcurve(power[0]["I_avg [mA]"], power[0]["pwr"]) #16 OHM
    model2, _ = fitcurve(power[1]["I_avg [mA]"], power[1]["pwr"]) #50 ohm
    model3, _ = fitcurve(power[2]["I_avg [mA]"], power[2]["pwr"]) #150 OHM
    model4, _ = fitcurve(power[7]["I_avg [mA]"], power[7]["pwr"]) #150 ohm + 25cm
    model5, _ = fitcurve(power[8]["I_avg [mA]"], power[8]["pwr"]) #16 ohm + 25cm
    model6, _ = fitcurve(power[9]["I_avg [mA]"], power[9]["pwr"]) #16 ohm + 100cm
    model7, _ = fitcurve(power[10]["I_avg [mA]"], power[10]["pwr"]) #150 ohm + 100cm


    #y = np.array([
    #    max(power[0]["I_avg [mA]"]),
    #    max(power[2]["I_avg [mA]"]),
    #    max(power[7]["I_avg [mA]"]),
    #    max(power[8]["I_avg [mA]"]),
    #    max(power[9]["I_avg [mA]"]),
    #    max(power[10]["I_avg [mA]"])
    #    ])

    ##Index null er lidt vores tilvækst i strøm osver hele rækkevidden
    y = np.array([model1[0],model3[0],model4[0], model5[0], model6[0], model7[0]])

    #Den tilsvarende bølgendelængdes afstand for paramteren
    
    offset_lambda = 0.547 
    offset_lambda2 = 1.88
    x = np.array([0, 0.25, 0.25+offset_lambda, offset_lambda, offset_lambda2, offset_lambda2+0.25])
    x = x%0.5
    results, _  = optimize.curve_fit(swr_model, x, y)
    
    plt.scatter(x,y)

    x = np.linspace(0, 4, 300)
    y = swr_model(x, results[0], results[1], results[2])
    max_R = np.max(y)
    min_R = np.min(y)
    plt.plot(x,y)

    plt.xlabel("Power setting [mW]")

    plt.legend(title="Antennas")
    plt.show()




    print(f"fitted resistances: {model1[0]}, {model2[0]}, {model3[0]}, {model4[0]}")
    print(f"fitted offsets: {model1[1]}, {model2[1]}, {model3[1]}, {model4[1]}")


    b = np.mean([model1[1],model2[1],model3[1],model4[1]])




    #Simulated antennas
    sns.lineplot(data=power[0], x="pwr", y="I_avg [mA]", label="16ohm mismatch")
    sns.lineplot(data=power[1], x="pwr", y="I_avg [mA]", label="50ohm")
    sns.lineplot(data=power[2], x="pwr", y="I_avg [mA]", label="150ohm mismatch")
    sns.lineplot(data=power[7], x="pwr", y="I_avg [mA]", label="25cm 150ohm")
    sns.lineplot(data=power[8], x="pwr", y="I_avg [mA]", label="25cm 16ohm")
    sns.lineplot(data=power[9], x="pwr", y="I_avg [mA]", label="100cm 16ohm")
    sns.lineplot(data=power[10], x="pwr", y="I_avg [mA]", label="100cm 150ohm")




    plt.xlabel("Power setting [mW]")




    #Fitted model
#    sns.lineplot(x=np.linspace(0, 50), y=model(np.linspace(0, 50), model1[0], model1[1]))
#    sns.lineplot(x=np.linspace(0, 50), y=model(np.linspace(0, 50), model2[0], model2[1]))
#    sns.lineplot(x=np.linspace(0, 50), y=model(np.linspace(0, 50), model3[0], model3[1]))
#    sns.lineplot(x=np.linspace(0, 50), y=model(np.linspace(0, 50), model4[0], model4[1]))

    sns.lineplot(x=np.linspace(0, 50), y=model(np.linspace(0, 50), max_R, b), linewidth=3, label="fitted min") ##switched around on purpose
    sns.lineplot(x=np.linspace(0, 50), y=model(np.linspace(0, 50), min_R, b), linewidth=3, label="fitted max")






    

    #Reference measurement
    #sns.lineplot(data=power[3], x="pwr", y="I_avg [mA]", label="50ohm termination reference")

    #Real antennas
    #sns.lineplot(data=power[4], x="pwr", y="I_avg [mA]", label="ant1")
    #sns.lineplot(data=power[5], x="pwr", y="I_avg [mA]", label="ant2")
    #sns.lineplot(data=power[6], x="pwr", y="I_avg [mA]", label="ant3")







    plt.show()


