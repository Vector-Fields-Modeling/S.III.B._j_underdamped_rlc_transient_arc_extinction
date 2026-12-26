import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# 1. SYSTEM PARAMETERS (Scales 2, 3, and 4)
# =============================================================================
V0 = 50.0e3                    # Initial operational voltage (V)

# Underdamped RLC Circuit (R=10 Ohm, L=2 uH, C=100 pF)
R, L, C = 10.0, 2.0e-6, 100.0e-12
alpha = R / (2 * L)            # 2.5e6 s^-1 (tau_env = 0.4 us)
w0 = 1.0 / np.sqrt(L * C)      # 7.0711e7 rad/s
wd = np.sqrt(w0**2 - alpha**2) # 7.0666e7 rad/s (11.25 MHz)
Z0 = np.sqrt(L / C)            # 141.42 Ohm
tp_ns = (np.arctan(wd / alpha) / wd) * 1e9 # 21.73 ns
I_peak_A = (V0 / (wd * L)) * np.exp(-alpha * (tp_ns * 1e-9)) * np.sin(wd * (tp_ns * 1e-9))

# Scale 3: Ballistic ion transit impact at t = 383 ns
t_imp_us = 0.383
V_imp_kV = (V0 * np.exp(-alpha * 383e-9) * (
    np.cos(wd * 383e-9) + (alpha / wd) * np.sin(wd * 383e-9)
)) / 1e3

# Scale 4: Confinement (5*tau_env = 2.0 us) & Arc Extinction (3.0 us, < 28 V)
V_ext_V = V0 * np.exp(-alpha * 3.0e-6) # 27.65 V

print(f"Scale 2 - RLC Current Peak (21.73 ns): {I_peak_A:.1f} A")
print(f"Scale 3 - Voltage at Ion Impact (383ns): {V_imp_kV:.2f} kV")
print(f"Scale 4 - Envelope at 3.0 us: {V_ext_V:.2f} V (< 28 V threshold)")

# =============================================================================
# 2. FIGURE 2 (300 DPI Print Quality)
# =============================================================================
plt.rcParams['savefig.dpi'] = 300
fig, ax2 = plt.subplots(figsize=(7.2, 5.2), dpi=100)

t_us = np.linspace(0.0, 3.0, 3000)
t_s = t_us * 1e-6

V_sub_kV = (V0 * np.exp(-alpha * t_s) * (np.cos(wd * t_s) + (alpha / wd) * np.sin(wd * t_s))) / 1e3
V_env_kV = (V0 * np.exp(-alpha * t_s)) / 1e3

ax2.plot(t_us, V_sub_kV, color='#111111', linewidth=1.35,
         label=r'Electrode Voltage $V_{sub}(t)$ (Eq. S. I. 58, $11.25$ MHz)')
ax2.plot(t_us, V_env_kV, color='#d62728', linestyle='--', linewidth=1.15,
         label=r'Decay Envelope $\pm V_0 e^{-\alpha t}$ ($\tau_{env} = 0.4\ \mu\mathrm{s}$)')
ax2.plot(t_us, -V_env_kV, color='#d62728', linestyle='--', linewidth=1.15)

V_tp_kV = (V0 * np.exp(-alpha * (tp_ns * 1e-9)) * (
    np.cos(wd * (tp_ns * 1e-9)) + (alpha / wd) * np.sin(wd * (tp_ns * 1e-9))
)) / 1e3

ax2.scatter([tp_ns * 1e-3], [V_tp_kV], color='#e67e22', marker='^', s=55, zorder=6,
            label=f'Scale 2: RLC Current Peak $t_p = {tp_ns:.2f}$ ns ($I_{{peak}} = {I_peak_A:.1f}$ A)')
ax2.scatter([t_imp_us], [V_imp_kV], color='#0077b6', s=55, zorder=6,
            label=f'Scale 3: Anodic Ion Impact $t = 383$ ns ($V = {V_imp_kV:.2f}$ kV)')
ax2.axvline(2.0, color='#2a9d8f', linestyle=':', linewidth=1.6,
            label=r'Scale 4a: Confinement $5\tau_{env} = 2.0\ \mu\mathrm{s}$ ($\pm 336.9$ V)')
ax2.scatter([3.0], [0.0], color='#6a4c93', marker='s', s=45, zorder=6,
            label=f'Scale 4b: Arc Extinction $t = 3.0\\ \\mu$s ($|V_{{env}}| = {V_ext_V:.2f}$ V < 28 V)')

ax2.set_title('Scales 2–4: Underdamped RLC Transient & Arc Extinction (0 – 3.0 $\\mu$s)\n' +
              r'($R = 10\ \Omega$, $L = 2\ \mu\mathrm{H}$, $C = 100\ \mathrm{pF}$, $Z_0 = 141.42\ \Omega$)',
              fontsize=10.5, weight='bold', pad=10)
ax2.set_xlabel(r'Elapsed Time $t$ ($\mu\mathrm{s}$)', fontsize=10.5)
ax2.set_ylabel('Inter-Electrode Voltage (kV)', fontsize=10.5)

ax2.set_xlim(-0.05, 3.08)
ax2.set_ylim(-55, 55)
ax2.grid(True, linestyle=':', alpha=0.55)
ax2.legend(loc='upper right', fontsize=7.8, framealpha=0.96)

plt.tight_layout()
plt.show()
