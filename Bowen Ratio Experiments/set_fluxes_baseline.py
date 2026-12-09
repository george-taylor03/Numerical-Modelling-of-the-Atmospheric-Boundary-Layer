def set_fluxes(t):
    """
    Interpolate sensible (h, W/m^2) and latent (q, kg/m^2/s) heat fluxes.
    Always returns plain Python floats.
    """
    times = [0.0, 14400.0, 23400.0, 27000.0, 36000.0, 45000.0, 52200.0]
    shf   = [-10.0, 90.0, 140.0, 140.0, 100.0, 1.0, -10.0]
    lhf   = [5.0, 250.0, 450.0, 500.0, 420.0, 180.0, 0.0]

    if t < times[0]:
        h = shf[0]
        q = lhf[0] / 2.5e6
        return float(h), float(q)

    for i in range(len(times) - 1):
        if times[i] <= t < times[i + 1]:
            frac = (float(t) - times[i]) / (times[i + 1] - times[i])
            h = shf[i] + (shf[i + 1] - shf[i]) * frac
            q = (lhf[i] + (lhf[i + 1] - lhf[i]) * frac) / 2.5e6
            return float(h), float(q)

    # After last breakpoint
    h = shf[-1]
    q = lhf[-1] / 2.5e6
    return float(h), float(q)
