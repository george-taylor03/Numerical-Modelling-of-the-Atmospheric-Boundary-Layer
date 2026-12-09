import xarray as xr #xarray packgae is required to read net CDF files
import numpy as np
import matplotlib.pyplot as plt
from rompsfunction import LCL_height


#models - opening the dataset containing the single column outputs, because we start with theta and qv from the single column model
model_low = xr.open_dataset("scm_output_arm_lower_moisture.nc") 
model_orig = xr.open_dataset("scm_output_arm_original.nc") 
model_high = xr.open_dataset("scm_output_arm_higher_moisture.nc") 

R_a = 287.04 #specific gas constant of dry air
g = 9.81 #gravitational constant
p0 = 97000 # near surface pressure

#times - taking the respective time values from the data so they match up in the plot
times_low = model_low.time.values
times_orig = model_orig.time.values
times_high = model_high.time.values 

#lcl heights - creating an empty list for z values we can add to 
zlcl_vals_model_low = [] 
zlcl_vals_model_orig = [] 
zlcl_vals_model_high = [] 

#relative humidity
relhumidvals_low = []
relhumidvals_orig = []
relhumidvals_high = []

#creating a pressure profile using the hydrostatic balance equation and ideal gas law
def pressure(z):
    T_init = float(model_low.th[1,0]) # using the initial near surface temperature from the 1dbl model.
    return p0 * np.exp(-(g*z)/(R_a*T_init)) #hydrostatic balance equation

#pressures
model_pressures_low = pressure(model_low.z.values) #creates pressure profile for the 1dbl model
model_pressures_orig = pressure(model_orig.z.values)
model_pressures_high = pressure(model_high.z.values)

#sanity check to see that the pressure is decreasing in height
'''
for k in range(10):
    print(
        f"k={k:2d} "
        f"z={model.z.values[k]:6.2f} m "
        f"p={model_pressures[k]:8.1f} Pa"
    )
  '''  
#Find LCL height for model data - lower
for t in range(len(times_low)): #setting up the for loop to calculate the z values
    k = 1 #k=1 corresponds to an air parcel starting at the surface

    #### Changed to model.th[1,t] not model.th[t,1] as for 1d model data is organised as [height,time]####

    theta = model_low.th[k,t] #take value from timestep t, vertical height k of the theta values   
    qv = model_low.qv[k,t] #take value from timestep t, vertical height k of the moisture level values     
    p = model_pressures_low[k]
    z = model_low.z[k] #assuming the parcel starts at height level k
    
    zlcl_model, tlcl_model, relhumids = LCL_height(theta, p, qv, z) #using the romps definition to find the temperature and height values
    zlcl_vals_model_low.append(zlcl_model) #adding the heights to the list to plot them 
    relhumidvals_low.append(relhumids)

#print(relhumidvals_low) - not needed


#Find LCL height for model data - Baseline
for t in range(len(times_orig)): #setting up the for loop to calculate the z values
    k = 1 #k=1 corresponds to an air parcel starting at the surface

    #### Changed to model.th[1,t] not model.th[t,1] as for 1d model data is organised as [height,time]####

    theta = model_orig.th[k,t] #take value from timestep t, vertical height k of the theta values   
    qv = model_orig.qv[k,t] #take value from timestep t, vertical height k of the moisture level values     
    p = model_pressures_orig[k]
    z = model_orig.z[k] #assuming the parcel starts at height level k
    
    zlcl_model, tlcl_model, relhumids = LCL_height(theta, p, qv, z) #using the romps definition to find the temperature and height values
    zlcl_vals_model_orig.append(zlcl_model) #adding the heights to the list to plot them 
    relhumidvals_orig.append(relhumids)
#print(relhumidvals_orig)



#Find LCL height for model data - Higher
for t in range(len(times_high)): #setting up the for loop to calculate the z values
    k = 1 #k=1 corresponds to an air parcel starting at the surface

    #### Changed to model.th[1,t] not model.th[t,1] as for 1d model data is organised as [height,time]####

    theta = model_high.th[k,t] #take value from timestep t, vertical height k of the theta values   
    qv = model_high.qv[k,t] #take value from timestep t, vertical height k of the moisture level values     
    p = model_pressures_high[k]
    z = model_high.z[k] #assuming the parcel starts at height level k
    
    zlcl_model, tlcl_model, relhumids = LCL_height(theta, p, qv, z) #using the romps definition to find the temperature and height values
    zlcl_vals_model_high.append(zlcl_model) #adding the heights to the list to plot them 
    relhumidvals_high.append(relhumids)
#print(relhumidvals_high)




####PLots Model boundary layer height and LCL####

#Potential start for Cloud formations
int_moist = [0.8, 1.0, 1.2]
times = [20070.5, 11193.5, 659.8]
times_h = [20070.5/3600, 11193.5/3600, 659.8/3600]
height = [1221.1, 603.1, 25.8]
c = ["tab:green", "tab:orange", "tab:red"]
names = ["Dry", "Baseline", "Moist"]

#Uncomment any figure not in use
plt.plot(times_low/3600, zlcl_vals_model_low, label = "Dry", color = "tab:green") #plotting the height against time
plt.plot(times_orig/3600, zlcl_vals_model_orig, label = "Baseline", color = "tab:orange")
plt.plot(times_high/3600, zlcl_vals_model_high, label = "Moist", color = "tab:red")

#Add boundary layer height
plt.plot(times_orig/3600, model_orig.h_bl_arr, label = "ABL", color = "tab:blue", linestyle = "--")

#Plotting points of the start of cloud formation
for i in range(len(int_moist)):
    plt.scatter(times[i]/3600, height[i], color = c[i])

plt.xlabel("Time (Hours)") #time on the x axis
plt.ylabel("Height (m)") #height of the LCL on the y axis
plt.title("Predicted Cloud Base Height With Varied Moisture Levels")
plt.legend()
plt.grid(alpha = 0.5)
plt.show()


plt.plot(int_moist, times_h, linestyle = "--")
for i in range(len(int_moist)):
    plt.scatter(int_moist[i], times[i]/3600, color = c[i], label = names[i])
plt.xlabel("Intial Mositure") 
plt.ylabel("Time (hours)") 
plt.title("Time clouds start to form")
plt.legend()
plt.grid(True)
plt.savefig("moist_time_clouds_form.png", dpi=200, bbox_inches="tight")
plt.show()

plt.plot(int_moist, height, linestyle = "--")
for i in range(len(int_moist)):
    plt.scatter(int_moist[i], height[i], color = c[i], label = names[i])
plt.xlabel("Intial Moisture") 
plt.ylabel("Height (m)") 
plt.title("Height clouds start to form")
plt.legend()
plt.grid(True)
plt.savefig("moist_height_clouds_form.png", dpi=200, bbox_inches="tight")
plt.show()
