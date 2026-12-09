import params as pa
import numpy as np

def set_fluxes(t):
    """
    Interpolate sensible (h, W/m^2) and latent (q, kg/m^2/s) heat fluxes.
    Always returns plain Python floats.
    """
    times = [0.0, 14400.0, 23400.0, 27000.0, 36000.0, 45000.0, 52200.0]
    shf = [-10.0, 90.0, 140.0, 140.0, 100.0, 1.0, -10.0] # original sensible heat flux
    lhf= [5.0, 250.0, 450.0, 500.0, 420.0, 180.0, 0.0] # original latent heat flux

    # Bowen ratio - from params.py
    B = pa.bowen_ratio

    # checking the daytime Bowen ratio
    if B <= 0:
        raise ValueError("bowen ratio must be positive") 

    # start with the original fluxes
    shf_new = shf.copy()
    lhf_new = lhf.copy()

    # change daytime heat partition only 
    for i in range(1, len(times) - 1):
        # calculate original total turbulent heat flux
        F = shf[i] + lhf[i] 

        shf_new[i] = B * F / (1.0 + B) # new sensible heat flux
        lhf_new[i] = F / (1.0 + B) #new latent heat flux

    # interpolate fluxes to the current time
    h = np.interp(t, times, shf_new)
    le = np.interp(t, times, lhf_new)

    # convert latent heat to water mass flux
    q = le / 2.5e6

    return float(h), float(q)