import numpy as np
import params as pa

def init_profile(zn):
    """
    Build a piecewise-linear theta profile on levels z.

    Parameters
    ----------
    zn : sequence of numbers
        Vertical levels.

    Returns
    -------
    th_n : list of float
        Theta values at each z level.
    """
    # Breakpoints (m) and corresponding scalar profile values (K, g/g)
    z_lev = [0.0, 350.0, 650.0, 700.0, 1300.0, 2500.0, 4400.0]
    theta_n = [299.0, 302.5, 303.53, 303.7, 307.13, 314.0, 330.2]

    kkp = len(zn)
    th = np.zeros((kkp, 2), dtype=float)
    for k, z in enumerate(zn):
        if z < z_lev[0]:
            th[k, 0] = theta_n[0]
        elif z >= z_lev[-1]:
            th[k, 0] = theta_n[-1]
        else:
            for i in range(len(z_lev) - 1):
                if z_lev[i] <= z < z_lev[i + 1]:
                    frac = (z - z_lev[i]) / (z_lev[i + 1] - z_lev[i])
                    th[k, 0] = theta_n[i] + (theta_n[i + 1] - theta_n[i]) * frac
                    break
    return th


def init_qv_profile(z):
    """Initial water-vapour profile"""
    z_lev = np.array(
        [0.0, 50.0, 350.0, 650.0, 700.0, 1300.0, 2500.0, 4400.0]
    ) 
    q_lev = pa.intial_moisture * np.array(
        [15.2e-3, 15.17e-3, 14.98e-3, 14.8e-3,
         14.7e-3, 13.5e-3, 3.0e-3, 3.0e-3]
    ) 
    values = np.interp(np.asarray(z, dtype=float), z_lev, q_lev)
    qv = np.zeros((len(values), 2), dtype=float)
    qv[:, 0] = values
    return qv
