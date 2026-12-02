"""Continuity test: exterior multipole vs interior quadratic at the core boundary."""
import numpy as np
from check2 import Acoef, pot_int, moments, pot_ext, RC0, RCORE, RMANT, G

ec, es = 0.746, 0.950
ac, cc, A1c, A3c = Acoef(ec, RC0)
dr = RCORE-RMANT
Ml = moments(dr, ac, cc)
print(f"ac={ac/1e3:.1f} cc={cc/1e3:.1f} km  dr={dr:.0f}")
print(f"M0/(dr*V) = {Ml[0]/(dr*4/3*np.pi*RC0**3):.6f}  (should be 1)")
for th in [0, 30, 60, 90]:
    t = np.radians(th)
    x, z = ac*np.sin(t), cc*np.cos(t)
    pin = pot_int(dr, ac, cc, A1c, A3c, x, z)
    pex = pot_ext(Ml, x, z, ac)
    print(f"  theta={th:2d}  int={pin:.6e}  ext={pex:.6e}  diff/|int|={abs(pin-pex)/abs(pin):.2e}")
# J2 from quadrupole moment
J2 = -Ml[2]/Ml[0]
print(f"J2(core) from M2 = {J2:.5f}   analytic e^2/5 = {ec*ec/5:.5f}")
