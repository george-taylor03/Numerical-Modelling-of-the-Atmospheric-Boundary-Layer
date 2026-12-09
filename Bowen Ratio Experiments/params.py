"""Model Parameters"""

# Bowen ratio values
# 0.1 = sea
# 0.2 = marshlands
# 0.5 = grasslands
# 1.0 = drier mixed 
# 2.0 = semi-arid

bowen_ratio = 0.2 # change for each bowen ratio experiment


# Intial moisture factor: dry = 0.8, baseline = 1, moist = 1.2
intial_moisture = 1  

# Numerical Solver
dt = 1.0 # Time step (s)
gamma = 0.5 # Implicit - Explicit weights (gamma  = 0.5 -> Crank-Nicolson)
run_length = 52400.0 # Integration length (s)

f_0 = 0.85e-4 # Coriolis parameter
u_g = 10.0 # U geostrophic wind component
th_ref = 299.0 # theta reference profile
rho_0 = 1.0 # Density of air
c_p = 1005.0 # scecific heat capacity at constant Pressure
g = 9.81 # Gravitational accelaration constant
smallp = 10e-12 # Just a very small number
kar = 0.4
ri_c = 0.25  # critical  Richardson number
ri_cr = 0.25
z_0 = 0.1  # Roughness length momentum
z_0h = 0.01 # Roughness length heat
lambda_const = 50.0 # Mixing length value

# Sample the initial state and every freq_out seconds to this NetCDF file.
write_netcdf = True
freq_out = 1800.0
netcdf_filename = "scm_output_arm.nc"

a_hb = 7.2
b_hb = 8.5
c_1_hb = 0.6
a_brgr = 5.4
k_sl = 10 # Surface layer temperature z level

# Lower-boundary momentum exchange. "resolved" uses the Weng-Taylor-grid
# local shear. "most" follows Businger-Dyer MOST
surface_layer_scheme = "resolved"
mo_gamma = 16.0
mo_b = 5.0
mo_iterations = 10

#Particle Model
dispersion_on=False #Flag for dispersion
n_part = 4
C0 = 3
