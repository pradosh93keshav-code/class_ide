import numpy as np
import matplotlib.pyplot as plt

z1, D_lcdm = np.loadtxt("D_LCDM.dat", unpack=True)
z2, D_ide  = np.loadtxt("D_IDE.dat", unpack=True)

# Sort (CLASS outputs decreasing z)
idx1 = np.argsort(z1)
idx2 = np.argsort(z2)

z1, D_lcdm = z1[idx1], D_lcdm[idx1]
z2, D_ide  = z2[idx2], D_ide[idx2]

plt.figure(figsize=(6,4))
plt.plot(z1, D_lcdm, label=r"$\Lambda$CDM", lw=2)
plt.plot(z2, D_ide, "--", label="IDE", lw=2)

plt.xlabel(r"$z$")
plt.ylabel(r"Growth factor $D(z)$")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("growth_factor_comparison.pdf")
plt.show()
# Interpolate IDE onto LCDM z-grid
D_ide_interp = np.interp(z1, z2, D_ide)

ratio = (D_ide_interp / D_lcdm) - 1

plt.figure(figsize=(6,4))
plt.plot(z1, ratio)
plt.axhline(0, color='k', ls=':')
plt.xlabel(r"$z$")
plt.ylabel(r"$\Delta D / D_{\Lambda\mathrm{CDM}}$")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("growth_factor_ratio.pdf")
plt.show()
