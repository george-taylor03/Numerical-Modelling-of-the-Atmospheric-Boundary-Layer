import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Baseline flux table from set_fluxes.py 
times = [0, 14400, 23400, 27000, 36000, 45000, 52200]
shf   = [-10, 90, 140, 140, 100, 1, -10]     # sensible heat flux H
lhf   = [5, 250, 450, 500, 420, 180, 0]      # latent heat flux LE

t  = np.arange(1800, 45001, 900)             # every 15 min, 0.5 h to 12.5 h
H  = np.interp(t, times, shf)
LE = np.interp(t, times, lhf)
B_base = H / LE                              # baseline Bowen ratio, changes with time
total  = H + LE                              # total flux, identical in every run

# Where the typical value is anchored: baseline ratio at 7.5 h (peak total energy)
B_anchor = np.interp(27000, times, shf) / np.interp(27000, times, lhf)   # = 0.28

areas = {"sea": 0.1, "irrigated": 0.2, "grassland/forest": 0.5, "drier": 1.0, "dry": 2.0}

# which times go in the printed table
table_step = 3600          # every 3600 s = 1 h. Use 1800 for every 30 min (includes 7.5 h)
rows = (t % table_step == 0)
H_table  = pd.DataFrame({"baseline": H[rows]},      index=t[rows] / 3600)
LE_table = pd.DataFrame({"baseline": LE[rows]},     index=t[rows] / 3600)
B_table  = pd.DataFrame({"baseline": B_base[rows]}, index=t[rows] / 3600)

fig, ax = plt.subplots(1, 2, figsize=(12, 4.5), sharex=True)
ax[0].plot(t / 3600, B_base, "k--", lw=2, label="baseline (ARM case)")
ax[1].plot(t / 3600, total, "k", lw=2, label="total H + LE (all runs)")

for i, (area, B_target) in enumerate(areas.items()):
    colour = f"C{i}"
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
ax[0].set_ylabel("H / LE")
ax[1].set_title("H (solid) and LE (dashed), total fixed")
ax[1].set_ylabel("W/m2")
for a in ax:
    a.set_xlabel("time (h)")
    a.grid(alpha=0.3)
ax[0].legend(fontsize=8)
ax[1].legend(fontsize=7, ncol=2)
plt.show()

# print the tables under the graph
for name, tbl, dp in [("Sensible heat flux H (W/m2)", H_table, 1),
                      ("Latent heat flux LE (W/m2)", LE_table, 1),
                      ("Bowen ratio H/LE", B_table, 2)]:
    tbl.index.name = "hour"
    print(name)
    print(tbl.round(dp).to_string())
    print()

# H and LE at the time of peak total flux
i_peak = np.argmax(total)                    # index of the largest H + LE
print(f"Peak total flux H + LE = {total[i_peak]:.0f} W/m2 at {t[i_peak] / 3600} h")

peak = [{"run": "baseline", "H": H[i_peak], "LE": LE[i_peak],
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

# 12 h to 14.3 h, every 5 min (stop before LE reaches zero at 14.5 h)
t  = np.arange(43200, 51601, 300)
H  = np.interp(t, times, shf)
LE = np.interp(t, times, lhf)
B  = H / LE

fig, ax = plt.subplots(1, 2, figsize=(11, 4), sharex=True)

ax[0].plot(t / 3600, B)
ax[0].axhline(0, color="k", lw=0.8)
ax[0].set_title("Baseline Bowen ratio after 12 h")
ax[0].set_ylabel("H / LE")

ax[1].plot(t / 3600, H,  label="H")
ax[1].plot(t / 3600, LE, label="LE")
ax[1].axhline(0, color="k", lw=0.8)
ax[1].set_title("Baseline H and LE after 12 h")
ax[1].set_ylabel("W/m2")
ax[1].legend()

for a in ax:
    a.set_xlabel("time (h)")
    a.grid(alpha=0.3)
plt.show()



# 12 h to 14.3 h, every 5 min (stop before LE reaches zero at 14.5 h)
t_late  = np.arange(43200, 51601, 300)
H_late  = np.interp(t_late, times, shf)
LE_late = np.interp(t_late, times, lhf)
B_late  = H_late / LE_late

t_cross = np.interp(0, H_late[::-1], t_late[::-1])      # time H crosses zero (s)
print("H crosses zero at (h):", t_cross / 3600)
print("LE at that time (W/m2):", np.interp(t_cross, t_late, LE_late))
print("Last point: time (h), H, LE, B:", t_late[-1] / 3600, H_late[-1], LE_late[-1], B_late[-1])
