import xarray as xr # for reading and analysing the dataset(from NetCDF)
import numpy as np
import matplotlib.pyplot as plt


#take each experiment output
experiments = {
    "Baseline": "scm_output_arm_original.nc",
    "Sea (B=0.1)": "scm_output_arm_sea.nc",
    "Marshlands (B=0.2)": "scm_output_arm_marshlands.nc",
    "Grasslands (B=0.5)": "scm_output_arm_grasslands.nc",
    "Drier mixed (B=1.0)": "scm_output_arm_drymixed.nc",
    "Semi-arid (B=2.0)": "scm_output_arm_semiarid.nc",

}

#Colours for each experiment
colours = {
    "Baseline": "tab:purple",
    "Sea (B=0.1)": "tab:blue",
    "Marshlands (B=0.2)": "tab:brown",
    "Grasslands (B=0.5)": "tab:green",
    "Drier mixed (B=1.0)": "tab:orange",
    "Semi-arid (B=2.0)": "tab:red"
}
"""
#finding the variables
with xr.open_dataset("scm_output_arm_original.nc") as ds:
    print(ds)
"""
#atmsopheric boundary layers, throughout the day

#Plotting the ABL height throughout the day
plt.figure(figsize=(10, 6))
for label, filename in experiments.items(): # selecting each experiment
    with xr.open_dataset(filename) as ds: # reads each experiment
        time_s = ds.time.values # seconds
        hours = time_s / 3600 # seconds -> hours
        h = ds.h_bl_arr.values # height

        max_height = np.max(h) # find max heights
        max_index = np.argmax(h)
        max_time = hours[max_index]
        
        print(f"{label}:") # print the max height for each Bowen Ratio
        print(f" maximum ABL height = {max_height:.1f} m")
        print(f" time of maximum = {max_time:.2f} hours")
        print()

        
        plt.plot(hours, h, label=label, color=colours[label], linewidth=2, linestyle="--" if label == "Baseline" else "-")

plt.xlabel("Time since model start (hours)")
plt.ylabel("Boundary-layer height (m)")
plt.title("Boundary-layer growth for different Bowen ratios")
plt.grid(True)
plt.legend()
plt.grid(True)
plt.savefig("bowen_ratios_bl_height.png", dpi=200, bbox_inches="tight")
plt.show()




# times in day for plots
plot_hr = [4, 8, 12]


#find the nearest time output to the time we watn for the plot
def nearest_time(time_array_s, target_hr):
    target_s = target_hr * 3600.0
    return np.abs(time_array_s - target_s).argmin()


# potential temperature profiles ####

for target_hr in plot_hr: # seperate graph for each time

    plt.figure(figsize=(8, 6))

    for label, filename in experiments.items(): # add the temperature profile

        with xr.open_dataset(filename) as ds:
            time_s = ds.time.values # get time
            z = ds.z.values # get height
            idx = nearest_time(time_s, target_hr) # outputs at 4, 8, 12 hours

            th_prof = ds.th.values[:, idx] # potential temp at each

            plt.plot(th_prof, z, label=label, color=colours[label], linewidth=2) # temp vs height

    plt.xlabel("Potential temperature, θ (K)")
    plt.ylabel("Height (m)")
    plt.title(f"Potential temperature profiles at {target_hr} hours")
    plt.grid(True)
    plt.legend()
    plt.savefig(f"theta_profiles_{target_hr}h.png", dpi=200, bbox_inches="tight")
    plt.close()
    print(f"completed temp prof: {target_hr}")


#  water vapour mixing profiles - repeat of temp with water vapur ####

for target_hr in plot_hr: # seperate graph for each time

    plt.figure(figsize=(8, 6))

    for label, filename in experiments.items():

        with xr.open_dataset(filename) as ds:
            time_s = ds.time.values
            z = ds.z.values
            idx = nearest_time(time_s, target_hr)

            qv_profile = ds.qv.values[:, idx] * 1000.0 # convert into g/kg

            plt.plot(qv_profile, z, label=label, color=colours[label], linewidth=2)

    plt.xlabel("Water vapour mixing ratio, qv (g kg$^{-1}$)")
    plt.ylabel("Height (m)")
    plt.title(f"Water vapour profiles at {target_hr} hours")
    plt.grid(True)
    plt.legend()
    plt.savefig(f"qv_profiles_{target_hr}h.png", dpi=200, bbox_inches="tight")
    plt.close()
    print(f"completed water vapour mixing pofile: {target_hr}")


