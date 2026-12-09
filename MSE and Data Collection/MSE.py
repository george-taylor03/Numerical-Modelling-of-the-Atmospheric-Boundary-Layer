import xarray as xr
import matplotlib.pyplot as plt
import numpy as np

# def mean_square_error(arr1,arr2)

model = xr.open_dataset('scm_output_arm.nc')
model

LES = xr.open_dataset('LESdata.nc')
LES

#LES z goes to 4400 but model only to 4000, therefore need to compare values between 0m-4000m
# Hence we look at all LES data except the last 19 values as this is for 4000m+ hence -20 is used
LES_z = LES.z.data
model_z = model.z.data

totalTime_index = len(LES.time.data)

MSE = {
    "MSE_u" : np.full(totalTime_index, np.nan),
    "MSE_v" : np.full(totalTime_index, np.nan),
    "MSE_th" : np.full(totalTime_index, np.nan),
    "MSE_qv" : np.full(totalTime_index, np.nan),
    "MSE_h_bl" : np.full(totalTime_index, np.nan)
}


for i in range(totalTime_index):
    temp = np.interp(LES_z[0:-20],model_z,model["u"][:,i])
    temp = (temp - LES.u_wind_mean[i,0:-20])**2
    MSE["MSE_u"][i] = sum(temp) / len(temp)

    temp = np.interp(LES_z[0:-20], model_z,model["v"][:,i])
    temp = (temp - LES.v_wind_mean[0,0:-20])**2
    MSE["MSE_v"][i] = sum(temp) / len(temp)

    temp = np.interp(LES_z[0:-20],model_z,model["qv"][:,i])
    temp = (temp - LES.vapour_mmr_mean[0,0:-20])**2
    MSE["MSE_qv"][i] = sum(temp) / len(temp)

    #Interplote point to match LES
    temp = np.interp(LES_z[0:-20],model_z,model["th"][:,i])
    #Calculate MSE
    temp = (temp - LES.theta_mean[i,0:-20])**2
    MSE["MSE_th"][i] = sum(temp) / len(temp)

    MSE["MSE_h_bl"] = abs(model.h_bl_arr[:-1].data - LES.h_bl_arr.data)


time = [x / (60*60) for x in LES.time.data]

plt.title("Mean Squared Error of Potential Temperature (1D vs LES)")
plt.plot(time,MSE["MSE_th"])
plt.xlabel("Time (Hours)")
plt.ylabel("Mean Squared Error")
plt.savefig("MSE_th.png")
plt.show()


plt.title("Mean Squared Error of Eastward Wind (1D vs LES)")
plt.plot(time,MSE["MSE_u"])
plt.xlabel("Time (Hours)")
plt.ylabel("Mean Squared Error")
plt.savefig("MSE_u.png")
plt.show()

plt.title("Mean Squared Error of Northward Wind (1D vs LES)")
plt.plot(time,MSE["MSE_v"])
plt.xlabel("Time (Hours)")
plt.ylabel("Mean Squared Error")
plt.savefig("MSE_v.png")
plt.show()

plt.title("Mean Squared Error of Water Vapour Mixing Ratio (1D vs LES)")
plt.plot(time,MSE["MSE_qv"])
plt.xlabel("Time (Hours)")
plt.ylabel("Mean Squared Error")
plt.savefig("MSE_qv.png")
plt.show()

plt.title("Absolute Error of Boundary Layer Height (1D vs LES)")
plt.plot(time,MSE["MSE_h_bl"])
plt.xlabel("Time (Hours)")
plt.ylabel("Absolute error")
plt.savefig("MSE_h_bl.png")
plt.show()

# plt.plot(mod_ths,LES_z[0:-20], label = "1D model")
# plt.plot(LES.theta_mean[0,0:-20],LES_z[0:-20])
# plt.legend()
# plt.show()
# plt.plot(mod_ths,LES_z[0:-20], label = "1D Model")
# plt.plot(LES.theta_mean[28,0:-20],LES_z[0:-20])
# plt.legend()
# plt.show()