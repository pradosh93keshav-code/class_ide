import numpy as np

lcdm_file = "output/lcdm_ref11_pk.dat"
ide_file  = "output/ide_lcdm_test09_pk.dat"

k1, P1 = np.loadtxt(lcdm_file, unpack=True)
k2, P2 = np.loadtxt(ide_file, unpack=True)

# Ensure same k-grid
if not np.allclose(k1, k2):
    raise RuntimeError("k grids do not match!")

rel = (P2 - P1) / P1

print("P(k) max relative deviation:", np.max(np.abs(rel)))
print("P(k) mean relative deviation:", np.mean(np.abs(rel)))
print("P(k) min relative deviation:", np.min(np.abs(rel)))
