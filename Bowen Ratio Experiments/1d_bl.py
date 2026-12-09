""" A code to solve a 1D single column model for the boundary layer
   on a Philips-Charney grid"""

import numpy as np
import matplotlib.pyplot as plt

import params as pa
import grid as gd
import implicit_solver as imp
import implicit_solver_bc as impbc
import diffs as df
import set_fluxes_baseline as flx # if im running the original simulation or initial moisture
#import set_fluxes_bowen_ratio as flx # if im running the bowen ratios simulation
import init_profile as pw_th
import surf_exch as sx
from netcdf_output import SCMNetCDFWriter

import dispersion as di
import turb_funcs as tf

# from netCDF4 import Dataset
from itertools import cycle


kkp=gd.kkp
zn=gd.zn
z=gd.z

th_ref=pa.th_ref

dt=pa.dt
ntim=int(pa.run_length/dt)  # no. of timesteps
n_out=int(pa.freq_out/dt) # Frequency of output in timestep
if n_out < 1:
    raise ValueError("freq_out must be greater than or equal to dt")
if pa.surface_layer_scheme not in {"resolved", "most"}:
    raise ValueError(
        "surface_layer_scheme must be either 'resolved' or 'most'"
    )
t_n=np.arange(ntim+1)*dt
n_part=pa.n_part # No. of particles


""" Define 1D prognostic variables """
u = np.zeros((kkp,2))
v = np.zeros((kkp,2))
th = np.zeros((kkp,2))
qv = np.zeros((kkp,2))

n_plots=int(ntim/n_out)
th_plot=np.zeros((kkp,n_plots+1))

k_m=np.zeros(kkp)
k_h=np.zeros(kkp)
th_init=np.zeros(kkp)
wth_imp=np.zeros(kkp)
ww=np.zeros(kkp)
d_ww_dz=np.zeros(kkp)
eps=np.zeros(kkp)

heat_f = np.zeros(ntim+1)

# Particle arrays
x_p=np.zeros((n_part, ntim+1))
z_p=np.zeros((n_part, ntim+1))
w_p=np.zeros((n_part, ntim+1))

z_p[:,0]=10.0 #Initial particle height

h_bl_arr=np.zeros(ntim+1)
""" Intialise profiles"""

u[1:,0]=pa.u_g
u[0,0]=-u[1,0]

# Potential temperature and water vapour are independent transported scalars.
# Both live on the z/w levels of the Charney-Phillips grid.
th = pw_th.init_profile(z)
qv = pw_th.init_qv_profile(z)

th_plot[:,0]=th[:,0]

th_init[:]=th[:,0]
th_top=th[-1,0]
qv_top=qv[-1,0]

k_m, k_h, ri= df.diff_local(u[:,0], v[:,0], th[:,0])
uw, vw, wth, u_star=df.calc_fluxes(u[:,0], v[:,0], th[:,0], k_m, k_h)
w_m = u_star

delta=100.0
t=0
index=0
h_bl = 10.0
h_bl_arr[0] = h_bl
H_0, Q_0 = flx.set_fluxes(0.0)

surface = None
if pa.surface_layer_scheme == "most":
    surface = sx.surface_exchange_flux(
        u[1,0], v[1,0], th[1,0],
        H_0/(pa.rho_0*pa.c_p), zn[1], z[1],
    )
    u_star = surface.u_star
    k_m[0] = surface.k_m_surface
    k_h[0] = surface.k_h_surface
    uw[0], vw[0], wth[0] = surface.uw, surface.vw, surface.wtheta
    th[0,0] = surface.theta_surface

nc_writer = None
if pa.write_netcdf:
    nc_writer = SCMNetCDFWriter(
        pa.netcdf_filename, z, zn, n_records=n_plots+1
    )
    nc_writer.append(
        0.0, u[:,0], v[:,0], th[:,0], k_m, k_h, h_bl,
        qv=qv[:,0],
    )
# Time stepping
for n in range(1, ntim+1):

    # As in the Fortran driver, the early surface-layer and BL-depth
    # diagnostics use the forcing retained from the previous timestep.
    wth0=H_0/(pa.rho_0*pa.c_p)
    wqv0=Q_0/pa.rho_0
    wb0= pa.g*wth0/pa.th_ref

    #local diffusion
    k_m, k_h, ri= df.diff_local(u[:,0], v[:,0], th[:,0])
    uw, vw, wth, u_star=df.calc_fluxes(u[:,0], v[:,0], th[:,0], k_m, k_h)

    if pa.surface_layer_scheme == "most":
        # MOST is called at the lowest physical model values
        # every step. It supplies boundary fluxes but does not replace the
        # column model's locally calculated diffusivity profiles. Provides u_*
        surface = sx.surface_exchange_flux(
            u[1,0], v[1,0], th[1,0], wth0, zn[1], z[1]
        )
        u_star = surface.u_star
        L_obuk = surface.obukhov_length
        th_surf = surface.theta_surface
        k_m[0] = surface.k_m_surface
        k_h[0] = surface.k_h_surface
        uw[0], vw[0], wth[0] = surface.uw, surface.vw, surface.wtheta
        w_star = (
            (pa.g*h_bl*wth0/pa.th_ref)**(1.0/3.0)
            if wth0 > 0.0 else 0.0
        )
    else:
        if wth0 > 0.0:
            # Parcel-ascent surface temperature diagnosis.
            L_obuk= -th_ref*u_star**3/(pa.kar*pa.g*wth0+pa.smallp)
            phi_m=(1-15*zn[1]/L_obuk)**(-1.0/3.0)
            w_m=u_star/phi_m
            th_surf=th[pa.k_sl-1,0] + pa.b_hb*wth0/w_m
        else:
            th_surf=th[pa.k_sl-1,0]
            w_star=0.0

    h_bl_parcel = df.bl_depth(th[:,0], th_surf, wth0, ri)
    h_bl = h_bl_parcel
    if pa.surface_layer_scheme == "resolved":
        L_obuk= -th_ref*u_star**3/(pa.kar*pa.g*wth0+pa.smallp)

    if wth0>0:
        w_star= (wb0 * h_bl)**(1/3)
        k_m, k_h, w_m, pr=df.diff_cbl(
            u_star, w_star, h_bl, L_obuk, k_m, k_h
        )

    h_bl_arr[n]=h_bl

    uw, vw, wth, diagnosed_u_star=df.calc_fluxes(
        u[:,0], v[:,0], th[:,0], k_m, k_h
    )
    if pa.surface_layer_scheme == "resolved":
        u_star = diagnosed_u_star
    else:
        # For MOST, overwrite closure fluxes at the surface.
        uw[0], vw[0], wth[0] = surface.uw, surface.vw, surface.wtheta
        u_star = surface.u_star

    # The Fortran model refreshes the forcing here in convective conditions,
    # after h_bl, w_star and the CBL diffusivities have been diagnosed, and
    # uses the refreshed values in the non-local tendencies.
    if wth0 > 0.0:
        H_0, Q_0 = flx.set_fluxes(t)
        wth0 = H_0/(pa.rho_0*pa.c_p)
        wqv0 = Q_0/pa.rho_0
        wth[0] = wth0

    # Turbulence for SL model
#    if pa.dispersion_on==True:
    for k in range(kkp):

        if k == 0:
            ww_prev=0
            z_prev=-0.1
        else:
            ww_prev=ww[k-1]
            z_prev=z[k-1]
        # `p
        ww[k], d_ww_dz[k]=tf.ww(u_star, w_star, h_bl, z[k], ww_prev, z_prev, wth0)
        eps[k]=tf.epsilon(u_star, w_star, h_bl, z[k], wth0)


    if wth0 > 0:
        du_dt_ng, dv_dt_ng, dth_dt_ng = df.non_gradient(
            u_star, w_star, wth0, h_bl, k_m, k_h
        )
        dqv_dt_ng = df.non_gradient_water_vapour(
            u_star, w_star, wqv0, h_bl, k_h
        )
    else:
        du_dt_ng = np.zeros(kkp)
        dv_dt_ng = np.zeros(kkp)
        dth_dt_ng = np.zeros(kkp)
        dqv_dt_ng = np.zeros(kkp)

    # The Fortran driver calls set_fluxes again immediately before the
    # implicit scalar solvers. This also refreshes the forcing in stable
    # conditions, where the convective block above is skipped.
    H_0, Q_0 = flx.set_fluxes(t)
    heat_f[n] = H_0
    wth0 = H_0/(pa.rho_0*pa.c_p)
    wqv0 = Q_0/pa.rho_0

    th[:,1]=impbc.implicit_solver_bc(
        th[:,0], k_h, H_0, th_top, u[1,0], v[1,0], flux_bc=1
    )
    qv[:,1]=impbc.implicit_solver_qv(
        qv[:,0], k_h, Q_0,
        qv_top, u[1,0], v[1,0]
    )
    if pa.surface_layer_scheme == "most":
        u[:,1] = imp.implicit_solver_surface_flux(
            u[:,0], k_m, surface.uw, pa.u_g
        )
        v[:,1] = imp.implicit_solver_surface_flux(
            v[:,0], k_m, surface.vw, 0.0
        )
    else:
        u[:,1]=imp.implicit_solver(u[:,0], k_m, 0.0, pa.u_g, flux_bc=0)
        v[:,1]=imp.implicit_solver(v[:,0], k_m, 0.0, 0.0, flux_bc=0)

    #Coriolis
    u[:,1] += pa.f_0 * v[:,0] * dt
    v[:,1] -= pa.f_0 * (u[:,0] - pa.u_g) * dt

    u[:,1] += dt*du_dt_ng
    v[:,1] += dt*dv_dt_ng
    th[:,1] += dt*dth_dt_ng
    qv[:,1] += dt*dqv_dt_ng
    qv[:,1] = np.maximum(qv[:,1], 0.0)

    if pa.surface_layer_scheme == "most":
        # Level zero is diagnostic. Re-evaluate MOST with the updated lowest
        # model values.
        updated_surface = sx.surface_exchange_flux(
            u[1,1], v[1,1], th[1,1], wth0, zn[1], z[1]
        )
        th[0,1] = updated_surface.theta_surface
        u[0,1] = -u[1,1]
        v[0,1] = -v[1,1]

    #Calculate implicit flux
    wth_imp[0]=wth0
    for k in range(1, kkp-1):
        control_depth = zn[k+1] - zn[k]
        wth_imp[k] = (
            wth_imp[k-1]
            - control_depth*(th[k,1]-th[k,0])/dt
        )
    # The top theta value is prescribed rather than prognosed
    wth_imp[-1] = wth_imp[-2]

    # Swap prognostic and diagnosed fields for the new step.
    th[:,0]=th[:,1]
    qv[:,0]=qv[:,1]
    u[:,0]=u[:,1]
    v[:,0]=v[:,1]

    t +=dt #Update time
    if pa.dispersion_on == True:
        """ Update particle positions """
        di.sl(u_star, w_star, h_bl, x_p, z_p, w_p, n, ww, d_ww_dz, eps)

    # Output u, v, th at certain frequency
    if n%n_out==0:
        index=int(n/n_out)
        th_plot[:,index]=th[:,1]
        if nc_writer is not None:
            nc_writer.append(
                t, u[:,0], v[:,0], th[:,0], k_m, k_h, h_bl,
                qv=qv[:,0],
            )

        print('Timestep number', n)
        print('Simulation Time (s)',t)
        print('Heat Flux',H_0)
        print("mean th over BL change due to flux ",
      pa.run_length * H_0/(pa.rho_0*pa.c_p*h_bl) )

if nc_writer is not None:
    nc_writer.close()
