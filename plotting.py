import os
import pandas as pd
import matplotlib.pyplot as plt

# Setup folders
plot_folder = 'plots'
os.makedirs(plot_folder, exist_ok=True)
data_folder = 'data'

# Helper to load .tr files 
def load_tr(path):
    return pd.read_csv(path, header=None)[0]

# Load all required data
max_temp = load_tr(os.path.join(data_folder, "maxTemp.tr"))
min_temp = load_tr(os.path.join(data_folder, "minTemp.tr"))
dry_temp = load_tr(os.path.join(data_folder, "dryTemp.tr"))
hum = load_tr(os.path.join(data_folder, "humidity.tr"))
rain = load_tr(os.path.join(data_folder, "rain.tr"))

#Function to save and check plots
def save_and_check(output_file):
    plt.savefig(output_file)
    plt.clf()
    if os.path.exists(output_file):
        print(f"SUCCESS: {output_file} created")
    else:
        print(f"ERROR: {output_file} not created")

# Graph 1: Max & Min Temperature
plt.plot(max_temp, label="Max Temp")
plt.plot(min_temp, label="Min Temp")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")
plt.title("Minimum and Maximum Temperature")
plt.legend()
save_and_check(os.path.join(plot_folder, "min_max_temperature.png"))

#Graph 2
plt.plot(dry_temp, label="Dry Temp")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")
plt.title("Dry Temperature")
plt.legend()
save_and_check(os.path.join(plot_folder, "dry_temperature.png"))

#Graph 3
plt.plot(hum, label="Humidity")
plt.xlabel("Day")
plt.ylabel("Humidity (%)")
plt.title("Humidity")
plt.legend()
save_and_check(os.path.join(plot_folder, "humidity.png"))

#Graph 4
plt.plot(rain, label="Rain")
plt.xlabel("Day")
plt.ylabel("Rain (mm)")
plt.title("Rain")
plt.legend()
save_and_check(os.path.join(plot_folder, "rain.png"))
