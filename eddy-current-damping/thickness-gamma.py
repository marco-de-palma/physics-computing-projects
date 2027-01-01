import numpy as np
import matplotlib.pyplot as plt

# Data
d = [0.00, 1.50, 3.00, 4.50, 6.00]
d_err = [0.00, 0.005, 0.010, 0.015, 0.020]

gamma = [0.00434, 0.0470, 0.0918, 0.1380, 0.1870]
gamma_err = [0.00017, 0.0005, 0.0010, 0.0010, 0.0020]

# Line of Best Fit
m_best, c_best = np.polyfit(d, gamma, 1)

# Extreme corners and lines
BL = (d[0] + d_err[0], gamma[0] - gamma_err[0])
TR = (d[-1] - d_err[-1], gamma[-1] + gamma_err[-1])
m_steep =  (TR[1] - BL[1]) / (TR[0] - BL[0])
c_steep = BL[1] - m_steep * BL[0]

TL = (d[0] - d_err[0], gamma[0] + gamma_err[0])
BR = (d[-1] + d_err[-1], gamma[-1] - gamma_err[-1])
m_shallow = (BR[1] - TL[1]) / (BR[0] - TL[0])
c_shallow = TL[1] - m_shallow * TL[0]

# Gradient and intercept uncertainties
delta_m = abs(m_steep - m_shallow) / 2
delta_c = abs(c_steep - c_shallow) / 2

# Graph Generation
# Error bars & points
plt.errorbar(d, gamma, xerr=d_err, yerr=gamma_err, fmt="o", ms=1, color="black", elinewidth=0.8, capsize=1, label="Data Points")

# Best, Steepest, Shallowest Lines
x_points = np.linspace(-0.5, 6.5, 100)
plt.plot(x_points, m_best * x_points + c_best, "b-", linewidth=0.5, label=f"Best Fit: $\gamma = ({m_best:.4f} \\pm {delta_m:.4f})d + {c_best:.4f} \\pm {delta_c:.4f}$")
plt.plot(x_points, m_steep * x_points + c_steep, "r--", linewidth=0.5, label=f"Steepest: $\gamma = {m_steep:.4f}d + {c_steep:.4f}$")
plt.plot(x_points, m_shallow * x_points + c_shallow, "g--", linewidth=0.5, label=f"Shallowest: $\gamma = {m_shallow:.4f}d + {c_shallow:.4f}$")

# Labels and Text Formatting
plt.title(r"Amplitude Decay ($\gamma$) vs. Thickness ($d$)", fontsize=8)
plt.xlabel("Thickness $d$ (mm)", fontsize=5)
plt.ylabel(r"Amplitude decay coefficient $\gamma$ ($s^{-1}$)", fontsize=5)
plt.tick_params(axis="both", labelsize=5)

plt.legend(loc="upper left", fontsize=5)
plt.minorticks_on()
plt.grid(True, which="major", axis="both", color="#cccccc", linestyle="-", linewidth=0.6)
plt.grid(True, which="minor", axis="both", color="#e0e0e0", linestyle=":", linewidth=0.4)
plt.savefig("final_gamma_vs_d_graph.png", dpi=300)
