import numpy as np
from scipy.special import lambertw #Lambert W function required for the LCL temperature equation
import matplotlib.pyplot as plt

#Defining constants, all are quoted in the literature
R_v = 461 #specific gas constant for water vapour
R_a = 287.04 #specific gas constant of dry air
C_va = 719 #specific heat capacity of dry air
C_vv = 1418 #specific heat capacity of water vapour at constant volume
C_vl = 4119 #specific heat capacity of liquid water
T_trip = 273.16 #triple-point temperature
P_trip = 611.65 #triple-point vapour pressure
E_0v = 2.3740e6 #difference in specific internal energy between water vapour and liquid at the triple point
g = 9.81 #gravitational constant
C_pa = C_va + R_a #specific heat capacity for dry air at constant pressure
C_pv = C_vv + R_v #specific heat capacity for water vapour at constant pressure
p0 = 97000 #initial surface pressure 

def abstemp(theta, p): #absolute temperature conversion to convert potential to absolute temperature (equation is from the overleaf document).
    return theta * (p/100000)**(R_a/C_pa) 


#saturation vapour pressure pv* (Romps equation 4)
def pvstar(T):
    term1 = P_trip*((T/ T_trip)**((C_pv - C_vl)/R_v)) #first term of the equation
    expterm = ((E_0v - (C_vv - C_vl)*T_trip)/R_v)*(1/T_trip - 1/T) #exponential term of the equation
    return term1 * np.exp(expterm) #combining both terms of the equation


#exact LCL temperature (Romps equation 22a)
def LCL_temp(T, p, qv):
    R_m = (1 - qv)*R_a + qv*R_v #air parcels specific gas constant
    pv = (R_v * qv / R_m) * p  #actual vapour pressure
    RH = pv / pvstar(T) #relative humidity 
    
    
    C_pm = (1 - qv)*C_pa + qv*C_pv #air parcels specific heat capacity 

    #Romps parameters
    a = (C_pm / R_m) + (C_vl - C_pv)/R_v
    b = - ((E_0v - (C_vv - C_vl)*T_trip)/(R_v*T))
    c = b/a

    TLCL = np.real((c * T) / (lambertw((RH**(1/a))*c*np.exp(c),-1))) #LCL temperature calculation (Romps equation 22a)
    return TLCL


#now to find ZLCL - height at which cloud base forms
def LCL_height(theta, p, qv, z):
    T = abstemp(theta, p) #Converting the potential temperature to absolute temperature using the function defined earlier
    R_m = (1 - qv)*R_a + qv*R_v #air parcels specific gas constant
    pv = (R_v * qv / R_m) * p  #actual vapour pressure
    C_pm = (1 - qv)*C_pa +qv*C_pv #air parcels specific heat capacity
    RH = pv / pvstar(T) #relative humidity 
    
    TLCL = LCL_temp(T, p, qv)
    
    ZLCL = z + (C_pm/g) * (T - TLCL) #LCL height calculation (Romps equation 22c)
    
    return float(ZLCL), float(TLCL), float(RH) #Returns a float because the Lambert W function would give complex answers, so the float ensures we only get the real part.













