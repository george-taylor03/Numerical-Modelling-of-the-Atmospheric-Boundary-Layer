import xarray as xr
import matplotlib.pyplot as plt
import numpy as np
import scipy as sp

#First t[0] = 60 as LES starts at 60
modelTime = np.array([    0.,  1800.,  3600.,  5400.,  7200.,  9000., 10800., 12600., 14400.,
       16200., 18000., 19800., 21600., 23400., 25200., 27000., 28800., 30600.,
       32400., 34200., 36000., 37800., 39600., 41400., 43200., 45000., 46800.,
       48600., 50400., 52200.])

LESTime = np.array([    60.,  1800.,  3600.,  5400.,  7200.,  9000., 10800., 12600., 14400.,
       16200., 18000., 19800., 21600., 23400., 25200., 27000., 28800., 30600.,
       32400., 34200., 36000., 37800., 39600., 41400., 43200., 45000., 46800.,
       48600., 50400.])

#Initial data
initData = xr.open_dataset(f'diagnostics_ts_1200.nc')

initData.data_vars

#Times for every half hour
halfTime = np.arange(2400,52200,3600)

#Times for every hour
hourTime = np.arange(3600,52200,3600)

#Index for half hour times
halfIndex = 9

#Index for hour times
hourIndex = -1

xrds = xr.Dataset(
    coords = dict(
        z = initData.z,
        zn = initData.zn,
        time = LESTime
    ),
    data_vars= dict(
        theta_mean = (("time", "zn"),np.full((len(LESTime), len(initData.zn)), np.nan)),
        u_wind_mean = (("time", "zn"),np.full((len(LESTime), len(initData.zn)), np.nan)),
        v_wind_mean = (("time", "zn"),np.full((len(LESTime), len(initData.zn)), np.nan)),
        vapour_mmr_mean = (("time", "zn"),np.full((len(LESTime), len(initData.zn)), np.nan)),
        h_bl_arr = (("time"),np.full((len(LESTime)), np.nan)),
        h_Cloudbase_arr = (("time"),np.full((len(LESTime)), np.nan))
    )
)
xrds["theta_mean"][0,:] = initData.theta_mean[0]
xrds["u_wind_mean"][0,:] = initData.u_wind_mean[0]
xrds["v_wind_mean"][0,:] = initData.v_wind_mean[0]
xrds["vapour_mmr_mean"][0,:] = initData.vapour_mmr_mean[0]

#Get boundary layer height (Using Boundary Layer Meteorology lit chapt 11, 11.2.1 Mixed Layer Mean Characteristics)
wtheta_arr = initData.wtheta_ad_mean[0]
bl_index = np.where(wtheta_arr == min(initData.wtheta_ad_mean[0]).data)[0][0]
xrds["h_bl_arr"][0] = initData.z[bl_index].data
# print(np.where(initData.liquid_mmr_mean[0] > 0))
    #Get LCL
try:
    LCL_index = np.where(initData.liquid_mmr_mean[0] > 1e-8)[0][0]
    xrds["h_Cloudbase_arr"][0] = initData.z[LCL_index].data
except:
    xrds["h_Cloudbase_arr"][0] = None

for timeIndex in range(len(hourTime)):
    dshalfIndex = 2*(timeIndex+1) - 1
    dshourIndex = 2*(timeIndex+1) 

    #Add half hour data
    data = xr.open_dataset(f'diagnostics_ts_{halfTime[timeIndex]}.nc')
    xrds["theta_mean"][dshalfIndex,:] = data.theta_mean[halfIndex]
    xrds["u_wind_mean"][dshalfIndex,:] = data.u_wind_mean[halfIndex]
    xrds["v_wind_mean"][dshalfIndex,:] = data.v_wind_mean[halfIndex]
    xrds["vapour_mmr_mean"][dshalfIndex,:] = data.vapour_mmr_mean[halfIndex]
    #Get boundary layer height
    wtheta_arr = data.wtheta_ad_mean[halfIndex]
    bl_index = np.where(wtheta_arr == min(data.wtheta_ad_mean[halfIndex]).data)[0][0]
    xrds["h_bl_arr"][dshalfIndex] = data.z[bl_index].data
    #Get LCL
    try:
        LCL_index = np.where(data.liquid_mmr_mean[halfIndex] > 1e-8)[0][0]
        xrds["h_Cloudbase_arr"][dshalfIndex] = data.z[LCL_index].data
    except:
        xrds["h_Cloudbase_arr"][dshalfIndex] = None


    #Add hour data
    data = xr.open_dataset(f'diagnostics_ts_{hourTime[timeIndex]}.nc')
    xrds["theta_mean"][dshourIndex,:] = data.theta_mean[hourIndex]
    xrds["u_wind_mean"][dshourIndex,:] = data.u_wind_mean[hourIndex]
    xrds["v_wind_mean"][dshourIndex,:] = data.v_wind_mean[hourIndex]
    xrds["vapour_mmr_mean"][dshourIndex,:] = data.vapour_mmr_mean[hourIndex]
    #Get boundary layer height
    wtheta_arr = data.wtheta_ad_mean[hourIndex]
    bl_index = np.where(wtheta_arr == min(data.wtheta_ad_mean[hourIndex]).data)[0][0]
    xrds["h_bl_arr"][dshourIndex] = data.z[bl_index].data

    #Get LCL
    try:
        LCL_index = np.where(data.liquid_mmr_mean[hourIndex] > 1e-8)[0][0]
        xrds["h_Cloudbase_arr"][dshourIndex] = data.z[LCL_index].data
    except:
        xrds["h_Cloudbase_arr"][dshourIndex] = None


# print(xrds["h_bl_arr"].data)
xrds.to_netcdf("LESdata.nc")