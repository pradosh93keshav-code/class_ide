import numpy as np
import matplotlib.pyplot as plt

# Load data
l, TT_lcdm, EE_lcdm, TE_lcdm, BB_lcdm, PP_lcdm = \
    np.loadtxt("output/lcdm_cmb00_cl.dat", unpack=True)

l2, TT_ide, EE_ide, TE_ide, BB_ide, PP_ide = \
    np.loadtxt("output/ide_cmb00_cl.dat", unpack=True)

# Relative difference
rel = (TT_ide - TT_lcdm) / TT_lcdm

plt.figure(figsize=(6,4))
plt.plot(l, rel, lw=1)
plt.axhline(0, color='k', ls='--', lw=0.8)
plt.xlim(2, 200)
plt.xlabel(r'$\ell$')
plt.ylabel(r'$\Delta C_\ell^{TT}/C_\ell^{TT}$')
plt.title('CMB TT: IDE vs ΛCDM')
plt.tight_layout()
plt.show()
