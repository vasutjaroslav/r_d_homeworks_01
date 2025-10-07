# Import knihoven
import pandas as pd
import seaborn as sns
import plotly.express as px
import matplotlib.pyplot as plt


PATH = "datasets/cnc_mill_tool_wear/experiment_01.csv"

# Nacteni Dat
dataset = pd.read_csv(PATH)
print(dataset.head())

# Rename columns for easier access
dataset.rename(
    columns={
        "X1_ActualPosition": "X_Act_pos",
        "X1_ActualVelocity": "X_Act_Velo",
        "X1_ActualAcceleration": "X_ActAcc",
        "X1_OutputCurrent": "Xdrive_Current",
        "Y1_CurrentFeedback": "Y_current",
    },
    inplace=True,
)

# Set variables for plotting
x_axis = "X_Act_pos"
y_axis = "X_Act_Velo"


#LinePlot prubeh rychlosti a polohy
# plt.figure(figsize=(10, 6))
# sns.lineplot(x=x_axis, y=y_axis, data=dataset)  #
# plt.title("Rychlost vs. poloha osy X(Seaborn)")
# plt.xlabel(x_axis)
# plt.ylabel(y_axis)
# plt.show()

#lineplot prubeh proudu v case
plt.figure(figsize=(10, 6))
y_axis = "Y_current"
dataset["cas"] = dataset.index #simulace casu
sns.lineplot(data=dataset, x="cas", y=y_axis)
plt.title("Prubeh proudu v case na ose Y")
plt.xlabel("Cas [INDEX]")
plt.ylabel(y_axis)
plt.show()