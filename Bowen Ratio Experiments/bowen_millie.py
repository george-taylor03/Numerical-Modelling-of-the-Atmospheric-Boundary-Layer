#This is Millie code originally and I have edited it as a way of showing how i have coded my investigation of the bowen ratio
#she initially scaled the bowen ratio over the day
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Baseline flux table from set_fluxes.py (times in s, fluxes in W/m2)
times = [0, 14400, 23400, 27000, 36000, 45000, 52200]
shf   = [-10, 90, 140, 140, 100, 1, -10]     # sensible heat flux H
lhf   = [5, 250, 450, 500, 420, 180, 0]      # latent heat flux LE

t  = np.arange(1800, 45001, 90)             # every 90 seconds, 0.5 h to 12.5 h
H  = np.interp(t, times, shf)
LE = np.interp(t, times, lhf)
B_base = H / LE                              # baseline Bowen ratio, changes with time
total  = H + LE                              # total flux, identical in every run

# Where the typical value is anchored: baseline ratio at 7.5 h (peak total energy)
B_anchor = np.interp(27000, times, shf) / np.interp(27000, times, lhf)   # = 0.28

areas = {"Sea": 0.1, "Marshlands": 0.2, "Grasslands": 0.5, "Drier mixed": 1.0, "Semi-arid": 2.0}

colours = { # Adding the colours, for the tables so they match the other graphs - Bailey
    "Baseline": "tab:purple",
    "Sea": "tab:blue",
    "Marshlands": "tab:brown",
    "Grasslands": "tab:green",
    "Drier mixed": "tab:orange",
    "Semi-arid": "tab:red"}

# which times go in the printed table
table_step = 3600          # every 3600 s = 1 h. Use 1800 for every 30 min (includes 7.5 h)
rows = (t % table_step == 0)
H_table  = pd.DataFrame({"Baseline": H[rows]},      index=t[rows] / 3600)
LE_table = pd.DataFrame({"Baseline": LE[rows]},     index=t[rows] / 3600)
B_table  = pd.DataFrame({"Baseline": B_base[rows]}, index=t[rows] / 3600)

fig, ax = plt.subplots(1, 2, figsize=(12, 4.5), sharex=True)
ax[0].plot(t / 3600, B_base, "k--", lw=2, label="Baseline (ARM case)")
ax[1].plot(t / 3600, total, "k", lw=2, label="Total H + LE (all runs)")

for area, B_target in areas.items():
    colour = colours[area]
    k      = B_target / B_anchor
    B_new  = k * B_base
    H_new  = total * B_new / (1 + B_new)
    LE_new = total / (1 + B_new)

    print(area, np.allclose(H_new + LE_new, total), np.allclose(H_new / LE_new, B_new))

    # store this run's values for the table
    H_table[area]  = H_new[rows]
    LE_table[area] = LE_new[rows]
    B_table[area]  = B_new[rows]

    ax[0].plot(t / 3600, B_new, color=colour, label=f"{area} (B = {B_target} at 7.5 h)")
    ax[1].plot(t / 3600, H_new,  color=colour, label=f"{area} H")
    ax[1].plot(t / 3600, LE_new, color=colour, ls="--", label=f"{area} LE")

ax[0].axvline(7.5, color="grey", lw=0.8)
ax[0].set_title("Bowen ratio H / LE through the day")
ax[0].set_ylabel("Bowen ratio (H/LE)")
ax[1].set_title("H (solid) and LE (dashed), total fixed")
ax[1].set_ylabel("W/m2")
for a in ax:
    a.set_xlabel("Time (hours)")
    a.grid(alpha=0.3)
ax[0].legend(fontsize=8)
ax[1].legend(fontsize=7, ncol=2)
plt.savefig("bowen_millie.png")
plt.close()

# print the tables under the graph
for name, tbl, dp in [("Sensible heat flux H (W/m2)", H_table, 1),
                      ("Latent heat flux LE (W/m2)", LE_table, 1),
                      ("Bowen ratio (H/LE)", B_table, 2)]:
    tbl.index.name = "hour"
    print(name)
    print(tbl.round(dp).to_string())
    print()

# H and LE at the time of peak total flux
i_peak = np.argmax(total)                    # index of the largest H + LE
print(f"Peak total flux H + LE = {total[i_peak]:.0f} W/m2 at {t[i_peak] / 3600} h")

peak = [{"run": "Baseline", "H": H[i_peak], "LE": LE[i_peak],
         "H + LE": total[i_peak], "H/LE": B_base[i_peak]}]

for area, B_target in areas.items():
    B_new = (B_target / B_anchor) * B_base[i_peak]
    peak.append({"run": area,
                 "H":      total[i_peak] * B_new / (1 + B_new),
                 "LE":     total[i_peak] / (1 + B_new),
                 "H + LE": total[i_peak],
                 "H/LE":   B_new})

print(pd.DataFrame(peak).round(2).to_string(index=False))




# having a graph to show the bowen ratio going negative

times = [0, 14400, 23400, 27000, 36000, 45000, 52200]
shf   = [-10, 90, 140, 140, 100, 1, -10]     # sensible heat flux H
lhf   = [5, 250, 450, 500, 420, 180, 0]      # latent heat flux LE

# 12 h to 14.3 h, every 90 seconds (stop before LE reaches zero at 14.5 h)
t  = np.arange(43200, 51601, 90)
H  = np.interp(t, times, shf)
LE = np.interp(t, times, lhf)
B  = H / LE

fig, ax = plt.subplots(1, 2, figsize=(11, 4), sharex=True)

ax[0].plot(t / 3600, B,
           color=colours["Baseline"], ls="--") # Inputting colours
ax[0].axhline(0, color="k", lw=0.8)
ax[0].set_title("Baseline Bowen ratio after 12 h")
ax[0].set_ylabel("H / LE")

ax[1].plot(t / 3600, H,
           color=colours["Baseline"], label="H")
ax[1].plot(t / 3600, LE,
           color=colours["Baseline"], ls="--", label="LE") 
ax[1].axhline(0, color="k", lw=0.8)
ax[1].set_title("Baseline H and LE after 12 h")
ax[1].set_ylabel("W/m2")
ax[1].legend()

for a in ax:
    a.set_xlabel("time (h)")
    a.grid(alpha=0.3)
plt.close()



# 12 h to 14.3 h, every 90 seconds (stop before LE reaches zero at 14.5 h)
t_late  = np.arange(43200, 51601, 90)
H_late  = np.interp(t_late, times, shf)
LE_late = np.interp(t_late, times, lhf)
B_late  = H_late / LE_late

t_cross = np.interp(0, H_late[::-1], t_late[::-1])      # time H crosses zero (s)
print("H crosses zero at (h):", t_cross / 3600)
print("LE at that time (W/m2):", np.interp(t_cross, t_late, LE_late))
print("Last point: time (h), H, LE, B:", t_late[-1] / 3600, H_late[-1], LE_late[-1], B_late[-1])

#Using Millie code as a background, I plotted my method of calculating the bowen ratio over the day.

t_base = np.arange(0, 52201, 90)  # time array every 90s
H_base = np.interp(t_base, times, shf) # Sensible
LE_base = np.interp(t_base, times, lhf) #latent
total_base = H_base + LE_base # total flux
B_base = np.divide(H_base, LE_base, out = np.full_like(H_base, np.nan), where = LE_base != 0) # this causes division by 0 warnings but otherwise the code functions okay
plt.figure(figsize=(6, 5))
plt.plot(t_base / 3600, np.where(B_base >= 0, B_base, np.nan), color = "tab:purple", linestyle = "--", lw=2, label="Baseline (ARM case)")
plt.axhline(0, color="black", lw=0.8) # mark 0 axis
plt.axvline(7.5, color="grey", ls=":", # mark the point we take at 7.5 hours
            label="Peak total flux")
plt.title("Baseline Bowen ratio changing through the day")
plt.ylabel("Bowen ratio (H/LE)")
plt.xlabel("Time (hours)")
plt.legend()
plt.tight_layout()
plt.grid(True)
plt.savefig("baseline_bowen_ratio.png")
plt.show()



plt.figure(figsize=(6, 5))
plt.plot(t_base / 3600, H_base, label="Sensible heat flux (H)")
plt.plot(t_base / 3600, LE_base, label="Latent heat flux (LE)")
plt.plot(t_base / 3600, total_base,
         color="black", linestyle=":", label="Total Heat Flux")
plt.axhline(0, color="black", lw=0.8) # mark 0 axis
plt.axvline(7.5, color="grey", ls=":", # mark the point we take at 7.5 hours
            label="Peak total flux")
plt.xlabel("Time (hours)")
plt.ylabel("Surface heat flux (Wm$^{-2}$)")
plt.title("Baseline ARM surface heat fluxes")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("baseline_surface_fluxes.png", dpi=300)
plt.show()



#plotting bowen ratios
plt.figure(figsize=(6, 5))
plt.plot(t_base / 3600, # Only plot non-negative Bowen ratios
         np.where(B_base >= 0, B_base, np.nan), # if B<0 then dont plot
         color=colours["Baseline"], ls="--", lw=2,
         label="Baseline")

for area, B_target in areas.items(): #taken from set_fluxes_bowen_ratio.py
    # start with the original fluxes
    shf_new = shf.copy()
    lhf_new = lhf.copy()
    # change daytime heat partition only 
    for i in range(1, len(times) - 1):
        # calculate original total turbulent heat flux
        F = shf[i] + lhf[i]
        
        shf_new[i] = B_target * F / (1 + B_target) # new sensible heat flux
        lhf_new[i] = F / (1 + B_target) #new latent heat flux

    # interpolate fluxes to the current time
    h = np.interp(t_base, times, shf_new)
    le = np.interp(t_base, times, lhf_new)

    # calculate the actual Bowen ratio used in the model
    b = np.divide(h, le, out = np.full_like(h, np.nan), where = le != 0)


    #checks 
    
    print(area)
    print("total flux unchanged: ", np.allclose(h+le, total_base)) #chck total turbulence is constant

    i_peak = np.argmin(abs(t_base - 27000)) 
    print("target bowen ratio : ", np.isclose(b[i_peak], B_target)) # check bowen ratio at peak

    
    
    # only plot the non-negative values
    plt.plot(t_base / 3600,
             np.where(b >= 0, b, np.nan),
             color = colours[area],
             label = f"{area} (B = {B_target})")

plt.xlabel("Time (hours)")
plt.ylabel("Bowen ratio (H/LE)")
plt.axhline(0, color="black", lw=0.8) # mark 0 axis
plt.title("Bowen ratios used in the model simulations")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("model_bowen_ratio.png", dpi=300)
plt.show()

#plotting sensible and latent heat

plt.figure(figsize=(6, 5))
plt.plot(t_base / 3600, total_base, color="black", linestyle=":", label="Total Heat Flux")
plt.plot(t_base / 3600, H_base, color = "purple", label="Sensible heat flux")
plt.plot(t_base / 3600, LE_base, color = "purple", ls = "--", label="Latent heat flux")

for area, B_target in areas.items(): # from my code
    # start with the original fluxes
    shf_new = shf.copy()
    lhf_new = lhf.copy()
    # change daytime heat partition only 
    for i in range(1, len(times) - 1):
        # calculate original total turbulent heat flux
        F = shf[i] + lhf[i]
        
        shf_new[i] = B_target * F / (1 + B_target) # new sensible heat flux
        lhf_new[i] = F / (1 + B_target) #new latent heat flux

    # interpolate fluxes to the current time
    h = np.interp(t_base, times, shf_new)
    le = np.interp(t_base, times, lhf_new)

    
    plt.plot(t_base /3600, h, color = colours[area], label = f"{area} H")
    plt.plot(t_base/3600, le, color = colours[area], ls = "--",  label = f"{area} LE")


plt.xlabel("Time (hours)")
plt.ylabel("Surface Heat fluxes (Wm$^{-2}$)")
plt.axhline(0, color="black", lw=0.8) # mark 0 axis
plt.title("Surface heat fluxes for different Bowen ratios")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("model_heat_fluxes.png", dpi=300)
plt.show()
