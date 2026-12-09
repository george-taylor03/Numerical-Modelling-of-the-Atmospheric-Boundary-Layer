import xarray as xr #xarray packgae is required to read net CDF files
import numpy as np
import matplotlib.pyplot as plt
from rompsfunction import LCL_height

model = xr.open_dataset("scm_output_arm.nc") #opening the dataset containing the single column outputs, because we start with theta and qv from the single column model
LES = xr.open_dataset("LESdatawcb.nc") # LES data
R_a = 287.04 #specific gas constant of dry air
g = 9.81 #gravitational constant
p0 = 97000 # near surface pressure
times = model.time.values #taking the respective time values from the data so they match up in the plot
zlcl_vals_model = [] #creating an empty list for z values we can add to 
zlcl_vals_LES = [] #creating an empty list for z values we can add to 
relhumidvals = []
#creating a pressure profile using the hydrostatic balance equation and ideal gas law
def pressure(z):
    T_init = float(model.th[1,0]) # using the initial near surface temperature from the 1dbl model.
    return p0 * np.exp(-(g*z)/(R_a*T_init)) #hydrostatic balance equation

model_pressures = pressure(model.z.values) #creates pressure profile for the 1dbl model
LES_pressures = pressure(LES.z.values) #creates pressure profile for the LES model

#sanity check to see that the pressure is decreasing in height
'''
for k in range(10):
    print(
        f"k={k:2d} "
        f"z={model.z.values[k]:6.2f} m "
        f"p={model_pressures[k]:8.1f} Pa"
    )
  '''  
#Find LCL height for model data
for t in range(len(times)): #setting up the for loop to calculate the z values
    k = 1 #k=1 corresponds to an air parcel starting at the surface

    #### Changed to model.th[1,t] not model.th[t,1] as for 1d model data is organised as [height,time]####

    theta = model.th[k,t] #take value from timestep t, vertical height k of the theta values   
    qv = model.qv[k,t] #take value from timestep t, vertical height k of the moisture level values     
    p = model_pressures[k]
    z = model.z[k] #assuming the parcel starts at height level k
    
    zlcl_model, tlcl_model, relhumids = LCL_height(theta, p, qv, z) #using the romps definition to find the temperature and height values
    zlcl_vals_model.append(zlcl_model) #adding the heights to the list to plot them 
    relhumidvals.append(relhumids)
print(relhumidvals)
    
#Find LCL height for LES data
for t in range(len(times)-1): #setting up the for loop to calculate the z values
    k = 1 #k=1 corresponds to an air parcel starting at the surface
    theta = LES.theta_mean[t,k] #take value from timestep t, vertical height k of the theta values   
    qv = LES.vapour_mmr_mean[t,k] #take value from timestep t, vertical height k of the moisture level values     
    p = LES_pressures[k]
    
    z = LES.z[k] #assuming the parcel starts at height level k
    
    zlcl_LES, tlcl_LES, relhumidsLES = LCL_height(theta, p, qv, z) #using the romps definition to find the temperature and height values

    zlcl_vals_LES.append(zlcl_LES) #adding the heights to the list to plot them 


####PLots LES and Model boundary layer height and LCL####
#Uncomment any figure not in use
plt.plot(times/3600, zlcl_vals_model, label = "1D LCL", color = "tab:blue") #plotting the height against time
#plt.plot(times[0:-1]/3600,zlcl_vals_LES, label = "LES LCL", color = "tab:orange")


#Add boundary layer height
plt.plot(times/3600,model.h_bl_arr, label = "1D BL", color = "tab:blue", linestyle = "--")
#plt.plot(times[0:-1],LES.h_bl_arr, label = "LES BL", color = "tab:orange", linestyle = "--")
#plt.plot(times[0:-1],LES.h_Cloudbase_arr, label = "LES Cloudbase", color = "tab:purple", linestyle = "--")

plt.xlabel("Time (Hours)") #time on the x axis
plt.ylabel("z (m)") #height of the LCL on the y axis
plt.title("Predicted Cloud Base Height With Baseline Moisture Levels")
plt.legend()
plt.grid(alpha = 0.5)
plt.show()

