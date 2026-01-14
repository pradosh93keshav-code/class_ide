import numpy as np
import matplotlib.pyplot as plt

lcdm = np.loadtxt("output/lcdm_cmb01_cl.dat")
ide  = np.loadtxt("output/ide_cmb02_cl.dat")

l = lcdm[:,0]
TT_lcdm = lcdm[:,1]
TT_ide  = ide[:,1]

plt.figure(figsize=(7,5))
plt.loglog(l, TT_lcdm, label=r"$\Lambda$CDM", lw=2)
plt.loglog(l, TT_ide, "--", label="IDE", lw=2)

plt.xlabel(r"$\ell$")
plt.ylabel(r"$\ell(\ell+1)C_\ell^{TT}/2\pi$")
plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("TT_spectrum_IDE_vs_LCDM.pdf")
plt.savefig("TT_spectrum_IDE_vs_LCDM.png", dpi=300)
plt.show()
