import xarray as xr #xarray packgae is required to read net CDF files
import numpy as np
import matplotlib.pyplot as plt
from rompsfunction import LCL_height

# Constants ############################################################################################

R_a = 287.04 #specific gas constant of dry air
g = 9.81 #gravitational constant
p0 = 97000 # near surface pressure
k = 5 #choosing which parcel 

#Functions #############################################################################################


#finding the difference between the abl and lcl 

def difference(zabl, zlcl):
    z = zlcl - zabl # calculating the difference
    return z # return  difference
    
#creating a pressure profile using the hydrostatic balance equation and ideal gas 

def pressure(z, model):
    T_init = float(model.th[k,0])# using the initial near surface temperature from the 1dbl model
    return p0 * np.exp(-(g*z)/(R_a*T_init)) #hydrostatic balance equation
    
# Baseline Experiment #############################################################################################
print("BASELINE")

model_original = xr.open_dataset("scm_output_arm_original.nc") # open baseline dataset

times_original = model_original.time.values #taking the respective time values from the data so they match up in the plot
zlcl_vals_model_original = [] #creating an empty list for z values we can add to 
rel_humid_vals_original = []

model_original_pressures = pressure(model_original.z.values, model_original) #creates pressure profile for the 1dbl model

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
for t in range(len(times_original)): #setting up the for loop to calculate the z values

    #### Changed to model.th[1,t] not model.th[t,1] as for 1d model data is organised as [height,time]####

    theta = model_original.th[k,t] #take value from timestep t, vertical height 1 of the theta values   
    qv = model_original.qv[k,t] #take value from timestep t, vertical height 1 of the moisture level values     
    p = model_original_pressures[k]
    z = model_original.z[k] #assuming the parcel starts at height level 1
    
    zlcl_model_original, tlcl_model_original, relhumids_original = LCL_height(theta, p, qv, z) #using the romps definition to find the temperature and height values 

    zlcl_vals_model_original.append(zlcl_model_original) #adding the heights to the list to plot them 
    max_zlcl_original = np.max(zlcl_vals_model_original) # max height of lcl
    
    rel_humid_vals_original.append(relhumids_original) # humidity
"""
print(model_original.h_bl_arr.values) # printing ABL
print(zlcl_vals_model_original) # PRINTING lcl 
"""
# Get the ABL height at each saved model time
zabl_original = model_original.h_bl_arr.values

# Convert the calculated LCL heights into a NumPy array
zlcl_original = np.array(zlcl_vals_model_original)

# Calculate LCL height minus ABL height at each time
dif_original = difference(zabl_original, zlcl_original)
"""
# Print the difference between the two heights - for eddy
print(" Difference between LCL and ABL height:")
print(dif_original)
"""


# Find the smallest difference during the simulation
minimum_difference = np.min(dif_original)

"""
print("Original Relative Humidity:")
print(rel_humid_vals_original)
"""


#finding max height of LCL
max_zlcl_original = np.max(zlcl_vals_model_original)
max_index_original = np.argmax(zlcl_vals_model_original)
max_time = [max_index_original]


## Sea experiment ###########################################################################################
print("SEA")
model_sea = xr.open_dataset("scm_output_arm_sea.nc") 

times_sea = model_sea.time.values
zlcl_vals_model_sea = [] 

model_sea_pressures = pressure(model_sea.z.values, model_sea) 

rel_humid_vals_sea = [] 

#Find LCL height for model data
for t in range(len(times_sea)): #setting up the for loop to calculate the z values
   
    #### Changed to model.th[1,t] not model.th[t,1] as for 1d model data is organised as [height,time]####

    theta = model_sea.th[k,t] #take value from timestep t, vertical height 1 of the theta values   
    qv = model_sea.qv[k,t] #take value from timestep t, vertical height 1 of the moisture level values     
    p = model_sea_pressures[k]
    z = model_sea.z[k] #assuming the parcel starts at height level 1
    
    zlcl_model_sea, tlcl_model_sea, relhumids_sea = LCL_height(theta, p, qv, z) #using the romps definition to find the temperature and height values 
    
    zlcl_vals_model_sea.append(zlcl_model_sea) #adding the heights to the list to plot them 

    rel_humid_vals_sea.append(relhumids_sea)

print("Sea Relative Humidity:")
print(rel_humid_vals_sea)

# Get the ABL height at each saved model time
zabl_sea = model_sea.h_bl_arr.values

# Convert the calculated LCL heights into a NumPy array
zlcl_sea = np.array(zlcl_vals_model_sea)

# Calculate LCL height minus ABL height at each time
dif_sea = difference(zabl_sea, zlcl_sea)


# Marsh experiment ################################################################################################
print("MARSHLANDS")
model_marsh = xr.open_dataset("scm_output_arm_marshlands.nc")

times_marsh = model_marsh.time.values
zlcl_vals_model_marsh = [] 

model_marsh_pressures = pressure(model_marsh.z.values, model_marsh) 

rel_humid_vals_marsh = [] 

#Find LCL height for model data
for t in range(len(times_marsh)): #setting up the for loop to calculate the z values

    #### Changed to model.th[1,t] not model.th[t,1] as for 1d model data is organised as [height,time]####

    theta = model_marsh.th[k,t] #take value from timestep t, vertical height 1 of the theta values   
    qv = model_marsh.qv[k,t] #take value from timestep t, vertical height 1 of the moisture level values     
    p = model_marsh_pressures[k]
    z = model_marsh.z[k] #assuming the parcel starts at height level 1
    
    zlcl_model_marsh, tlcl_model_marsh, relhumids_marsh= LCL_height(theta, p, qv, z) #using the romps definition to find the temperature and height values 

    zlcl_vals_model_marsh.append(zlcl_model_marsh) #adding the heights to the list to plot them 

    rel_humid_vals_marsh.append(relhumids_marsh)

print("Marsh Relative Humidity:")
print(rel_humid_vals_marsh)

# Get the ABL height at each saved model time
zabl_marsh = model_marsh.h_bl_arr.values

# Convert the calculated LCL heights into a NumPy array
zlcl_marsh = np.array(zlcl_vals_model_marsh)

# Calculate LCL height minus ABL height at each time
dif_marsh = difference(zabl_marsh, zlcl_marsh)


# Grass experiment ############################################################################################
print("GRASSLANDS")

model_grass = xr.open_dataset("scm_output_arm_grasslands.nc")

times_grass = model_grass.time.values
zlcl_vals_model_grass = [] 

model_grass_pressures = pressure(model_grass.z.values, model_grass) 

rel_humid_vals_grass = [] 

#Find LCL height for model data
for t in range(len(times_grass)): #setting up the for loop to calculate the z values

    #### Changed to model.th[1,t] not model.th[t,1] as for 1d model data is organised as [height,time]####

    theta = model_grass.th[k,t] #take value from timestep t, vertical height 1 of the theta values   
    qv = model_grass.qv[k,t] #take value from timestep t, vertical height 1 of the moisture level values     
    p = model_grass_pressures[k]
    z = model_grass.z[k] #assuming the parcel starts at height level 1
    
    zlcl_model_grass, tlcl_model_grass, relhumids_grass = LCL_height(theta, p, qv, z) #using the romps definition to find the temperature and height values 

    zlcl_vals_model_grass.append(zlcl_model_grass) #adding the heights to the list to plot them 

    rel_humid_vals_grass.append(relhumids_grass)

# Get the ABL height at each saved model time
zabl_grass = model_grass.h_bl_arr.values

# Convert the calculated LCL heights into a NumPy array
zlcl_grass = np.array(zlcl_vals_model_grass)

# Calculate LCL height minus ABL height at each time
dif_grass = difference(zabl_grass, zlcl_grass)



# Dry-Mixed experiment #############################################################################################
print("DRY-MIXED")
model_dry = xr.open_dataset("scm_output_arm_drymixed.nc")

times_dry = model_dry.time.values
zlcl_vals_model_dry = [] 

model_dry_pressures = pressure(model_dry.z.values, model_dry) 

rel_humid_vals_dry = [] 

#Find LCL height for model data
for t in range(len(times_dry)): #setting up the for loop to calculate the z values
 
    #### Changed to model.th[1,t] not model.th[t,1] as for 1d model data is organised as [height,time]####

    theta = model_dry.th[k,t] #take value from timestep t, vertical height 1 of the theta values   
    qv = model_dry.qv[k,t] #take value from timestep t, vertical height 1 of the moisture level values     
    p = model_dry_pressures[k]
    z = model_dry.z[k] #assuming the parcel starts at height level 1
    
    zlcl_model_dry, tlcl_model_dry, relhumids_dry = LCL_height(theta, p, qv, z) #using the romps definition to find the temperature and height values 

    zlcl_vals_model_dry.append(zlcl_model_dry) #adding the heights to the list to plot them 

    rel_humid_vals_dry.append(relhumids_dry)

# Get the ABL height at each saved model time
zabl_dry = model_dry.h_bl_arr.values

# Convert the calculated LCL heights into a NumPy array
zlcl_dry = np.array(zlcl_vals_model_dry)

# Calculate LCL height minus ABL height at each time
dif_dry = difference(zabl_dry, zlcl_dry)


    
# Semi arid experiment ###########################################################################################
print("SEMI-ARID")
model_arid = xr.open_dataset("scm_output_arm_semiarid.nc")

times_arid = model_arid.time.values
zlcl_vals_model_arid = [] 

model_arid_pressures = pressure(model_arid.z.values, model_arid) 


rel_humid_vals_arid = [] 

#Find LCL height for model data
for t in range(len(times_arid)): #setting up the for loop to calculate the z values
  #  k = 1 #using the first level parcel

    #### Changed to model.th[1,t] not model.th[t,1] as for 1d model data is organised as [height,time]####

    theta = model_arid.th[k,t] #take value from timestep t, vertical height 1 of the theta values   
    qv = model_arid.qv[k,t] #take value from timestep t, vertical height 1 of the moisture level values     
    p = model_arid_pressures[k]
    z = model_arid.z[k] #assuming the parcel starts at height level 1
    
    zlcl_model_arid, tlcl_model_arid, relhumids_arid= LCL_height(theta, p, qv, z) #using the romps definition to find the temperature and height values 

    zlcl_vals_model_arid.append(zlcl_model_arid) #adding the heights to the list to plot them 

    rel_humid_vals_arid.append(relhumids_arid)

# Get the ABL height at each saved model time
zabl_arid = model_arid.h_bl_arr.values

# Convert the calculated LCL heights into a NumPy array
zlcl_arid = np.array(zlcl_vals_model_arid)

# Calculate LCL height minus ABL height at each time
dif_arid = difference(zabl_arid, zlcl_arid)




#### PLots ##########################################################################################################

# 1st parcel
if k == 1:
    plt.figure(figsize = (10,6)) 
    plt.plot(times_sea/3600, zlcl_vals_model_sea, label = "LCL Sea", color = "tab:blue")
    plt.plot(times_sea/3600,model_sea.h_bl_arr, label = "ABL Sea", color = "tab:blue", linestyle = "--")
    plt.plot(times_original/3600,model_original.h_bl_arr, label = "ABL Original", color = "tab:purple", linestyle = "--")
    plt.plot(times_original/3600, zlcl_vals_model_original, label = "LCL Original", color = "tab:purple")
    plt.xlabel("Time (hours)") #time on the x axis
    plt.ylabel("Height (m)") #height of the LCL on the y axis
    plt.title("Predicted Cloud Base Height of Sea")
    plt.legend()
    plt.grid(True)
    plt.savefig("seavsoriginal_ABL_LCL.png", dpi=180, bbox_inches="tight")
    plt.show()


    #Plotting the Relative temperature of Sea and Baseline at parcel 1
    plt.figure(figsize=(10, 6))
    plt.plot(times_sea/3600, np.array(rel_humid_vals_sea) * 100, label="Sea", color="tab:blue")
    plt.plot(times_original/3600, np.array(rel_humid_vals_original) * 100, label="Original", color = "tab:purple")
    plt.xlabel("Time (hours)")
    plt.ylabel("Relative Humidity (%)")
    plt.title("Relative Humidity Against Time")
    plt.legend()
    plt.grid(True)
    plt.savefig("rel_humid_sea.png", dpi = 100, bbox_inches="tight")
    plt.show()

#5th parcel
if k==5:

    bowen = [0.1,0.2,0.5, 1.0, 2.0] 
    times = [8856.3, 13088.9, 10394.7, 8683.5, 7218.7] # taken from graph before converting into hours
    times_h = np.array(times) / 3600
    print(times_h)
    height = [162.8, 416.5, 709.5, 811.6, 841.7] # taken from graph
    c = ["tab:blue", "tab:brown", "tab:green", "tab:orange", "tab:red"]
    names = ["Sea", "Marshlands", "Grasslands", "Dry-Mixed", "Semi-Arid"]

    
    #plotting the relative humidity of all Bowen ratios at parcel 5

    plt.figure(figsize = (10,6))
    plt.plot(times_sea/3600, np.array(rel_humid_vals_sea) * 100, label="Sea", color="tab:blue")
    plt.plot(times_original/3600, np.array(rel_humid_vals_original) * 100, label="Original", color = "tab:purple")
    plt.plot(times_marsh/3600, np.array(rel_humid_vals_marsh) * 100, label="Marshlands", color = "tab:brown")
    plt.plot(times_grass/3600, np.array(rel_humid_vals_grass) * 100, label="Grasslands", color = "tab:green")   
    plt.plot(times_dry/3600, np.array(rel_humid_vals_dry) * 100, label="Dry-Mixed", color = "tab:orange")
    plt.plot(times_arid/3600, np.array(rel_humid_vals_arid) * 100, label="Semi-Arid", color = "tab:red")
    plt.xlabel("Time (hours)")
    plt.ylabel("Relative Humidity (%)")
    plt.title("Relative Humidity Against Time")
    plt.legend()
    plt.grid(True)
    plt.savefig("rel_humid_bowen_ratio.png", dpi = 100, bbox_inches="tight")
    plt.show()


    #plotting the ABL and LCL heights against time
    plt.figure(figsize = (10,6))
   #plt.plot(times_original,model_original.h_bl_arr, label = "ABL Original", color = "tab:purple", linestyle = "--")
    plt.plot(times_sea/3600,model_sea.h_bl_arr, label = "ABL Sea", color = "tab:blue", linestyle = "--")
    plt.plot(times_marsh/3600,model_marsh.h_bl_arr, label = "ABL Marshlands", color = "tab:brown", linestyle = "--")
    plt.plot(times_grass/3600,model_grass.h_bl_arr, label = "ABL Grasslands", color = "tab:green", linestyle = "--")
    plt.plot(times_dry/3600,model_dry.h_bl_arr, label = "ABL Drier mixed", color = "tab:orange", linestyle = "--")
    plt.plot(times_arid/3600,model_arid.h_bl_arr, label = "ABL Semi-arid", color = "tab:red", linestyle = "--")
    #plt.plot(times_original, zlcl_vals_model_original, label = "LCL Original", color = "tab:purple") #plotting the height against time
    plt.plot(times_sea/3600, zlcl_vals_model_sea, label = "LCL Sea", color = "tab:blue")
    plt.plot(times_marsh/3600, zlcl_vals_model_marsh, label = "LCL Marshlands", color = "tab:brown")
    plt.plot(times_grass/3600, zlcl_vals_model_grass, label = "LCL Grasslands", color = "tab:green")
    plt.plot(times_dry/3600, zlcl_vals_model_dry, label = "LCL Drier mixed", color = "tab:orange")
    plt.plot(times_arid/3600, zlcl_vals_model_arid, label = "LCL Semi-arid", color = "tab:red")
    for i in range(len(times)): # plotting the points of intersection between the lcl and abl
        plt.scatter(times[i]/3600, height[i], color = c[i])
    plt.xlabel("Time (hours)") #time on the x axis
    plt.ylabel("Height (m)") #height of the LCL on the y axis
    plt.title("Predicted Cloud Base Height")
    plt.legend()
    plt.grid(True)
    plt.savefig("ABL_LCL_Bowen_Ratio.png", dpi = 200, bbox_inches="tight")
    plt.show()

    plt.figure(figsize = (10,6))
    plt.plot(times_original/3600, dif_original, label = " Original", color ="tab:purple") #plot for eddy, not sure if it is needed
    plt.plot(times_sea/3600, dif_sea, label = " Sea", color ="tab:blue")
    plt.plot(times_marsh/3600, dif_marsh, label = " Marshlands", color ="tab:brown")
    plt.plot(times_grass/3600, dif_grass, label = " Grasslands", color ="tab:green")
    plt.plot(times_dry/3600, dif_dry, label = " Dry-Mixed", color ="tab:orange")
    plt.plot(times_arid/3600, dif_arid, label = " Semi-Arid", color ="tab:red")
    plt.title("Difference of LCL and ABL")
    plt.xlabel("Times (hours)")
    plt.ylabel("Height (m)")
    plt.legend()
    plt.grid(True)
    plt.savefig("Difference_Bowen_Ratio_ABL-LCL.png", dpi = 200, bbox_inches = "tight")
    plt.show()

    #plotting timings of cloud formation
    plt.figure(figsize = (10,6))
    plt.yticks(np.arange(2, 5, 0.5))
    plt.plot(bowen, times_h, linestyle = "--")
    for i in range(len(bowen)):
        plt.scatter(bowen[i], times[i]/3600, color = c[i], label = names[i])
    plt.xlabel("Bowen Ratio") 
    plt.ylabel("Time (hours)") 
    plt.title("Time clouds start to form")
    plt.legend()
    plt.grid(True)
    plt.savefig("time_clouds_form.png", dpi=200, bbox_inches="tight")
    plt.show()

    #plotting heights of cloud formation
    plt.figure(figsize = (10,6))
    plt.plot(bowen, height, linestyle = "--")
    for i in range(len(bowen)):
        plt.scatter(bowen[i], height[i], color = c[i], label = names[i])
    plt.xlabel("Bowen Ratio") 
    plt.ylabel("Height (m)") 
    plt.title("Height clouds start to form")
    plt.legend()
    plt.grid(True)
    plt.savefig("height_clouds_form.png", dpi=200, bbox_inches="tight")
    plt.show()



