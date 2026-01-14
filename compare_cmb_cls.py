import numpy as np
import matplotlib.pyplot as plt

# Load spectra
lcdm = np.loadtxt("output/lcdm_cmb00_cl.dat")
ide  = np.loadtxt("output/ide_cmb01_cl.dat")

# Multipoles
ell = lcdm[:,0]

# Spectra
TT_lcdm = lcdm[:,1]
EE_lcdm = lcdm[:,2]
PP_lcdm = lcdm[:,5]   # phi-phi

TT_ide = ide[:,1]
EE_ide = ide[:,2]
PP_ide = ide[:,5]

# Relative deviations
dTT = (TT_ide - TT_lcdm) / TT_lcdm
dEE = (EE_ide - EE_lcdm) / EE_lcdm
dPP = (PP_ide - PP_lcdm) / PP_lcdm

# Plot
plt.figure(figsize=(7,8))

plt.subplot(3,1,1)
plt.plot(ell, dTT)
plt.axhline(0, ls='--', c='k')
plt.xlim(2,2000)
plt.ylabel(r'$\Delta C_\ell^{TT}/C_\ell^{TT}$')

plt.subplot(3,1,2)
plt.plot(ell, dEE)
plt.axhline(0, ls='--', c='k')
plt.xlim(2,2000)
plt.ylabel(r'$\Delta C_\ell^{EE}/C_\ell^{EE}$')

plt.subplot(3,1,3)
plt.plot(ell, dPP)
plt.axhline(0, ls='--', c='k')
plt.xlim(2,2000)
plt.xlabel(r'$\ell$')
plt.ylabel(r'$\Delta C_\ell^{\phi\phi}/C_\ell^{\phi\phi}$')

plt.tight_layout()
plt.savefig("TT_ratio_IDE_vs_LCDM.png", dpi=300)
plt.show()
