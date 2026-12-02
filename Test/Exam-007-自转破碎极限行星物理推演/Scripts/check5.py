"""Two-layer equilibrium with the core exterior potential computed by direct
3-D Gauss quadrature (no multipole truncation).  Also prints g_eff along the
Maclaurin sequence near the break-up point."""
import numpy as np
from gravgrid import integrals, R, RHO, G, M, shape, N_of
from check2 import RC0, RCORE, RMANT, pot_int

_LS, _WS = np.polynomial.legendre.leggauss(34)
_LM, _WM = np.polynomial.legendre.leggauss(34)
_LP, _WP = np.polynomial.legendre.leggauss(24)
S = 0.5*(_LS+1.0); WS = 0.5*_WS
MU = _LM; WM = _WM
PHI = np.pi*(_LP+1.0); WP = np.pi*_WP
S2, MU2, PHI2 = np.meshgrid(S, MU, PHI, indexing='ij')
W3 = (WS[:, None, None]*S2**2)*(WM[None, :, None])*(WP[None, None, :])
RHO2 = np.sqrt(1-MU2**2)
del _LS


def axes0(e_, R0):
    return R0*(1-e_*e_)**(-1/6.), R0*(1-e_*e_)**(1/3.)


def pot_ext_quad(dr, ac, cc, x, z):
    """exterior potential of a uniform spheroid (density dr, semi-axes ac,cc)"""
    X = ac*S2*RHO2*np.cos(PHI2)
    Y = ac*S2*RHO2*np.sin(PHI2)
    Z = cc*S2*MU2
    d = np.sqrt((x-X)**2 + Y*Y + (z-Z)**2)
    return -G*dr*ac*ac*cc*np.sum(W3/d)


def Acoef(e_, R0):
    a, c = axes0(e_, R0)
    I1, I2 = integrals(a, c)
    return a, c, a*a*c*I1, a*a*c*I2


def core_resid(ec, es, om):
    ac, cc, A1c, A3c = Acoef(ec, RC0)
    as_, cs, A1s, A3s = Acoef(es, R)
    k1 = np.pi*G*(RMANT*A1s + (RCORE-RMANT)*A1c)
    k3 = np.pi*G*(RMANT*A3s + (RCORE-RMANT)*A3c)
    return ((k1-0.5*om*om)*ac*ac - k3*cc*cc)/(k3*cc*cc)


def solve_core(es, om):
    lo, hi = 1e-9, 0.985
    flo = core_resid(lo, es, om)
    if flo*core_resid(hi, es, om) > 0:
        return None
    for _ in range(90):
        mid = 0.5*(lo+hi)
        if core_resid(mid, es, om)*flo <= 0:
            hi = mid
        else:
            lo, flo = mid, core_resid(mid, es, om)
    return 0.5*(lo+hi)


def pot_tot(ec, es, om, x, z):
    ac, cc, A1c, A3c = Acoef(ec, RC0)
    as_, cs, A1s, A3s = Acoef(es, R)
    return (pot_int(RMANT, as_, cs, A1s, A3s, x, z)
            + pot_ext_quad(RCORE-RMANT, ac, cc, x, z) + 0.5*om*om*x*x)


def surf_resid(es, om):
    ec = solve_core(es, om)
    if ec is None:
        return None, np.nan
    as_, cs, _, _ = Acoef(es, R)
    return ec, pot_tot(ec, es, om, as_, 0)-pot_tot(ec, es, om, 0, cs)


NORM = np.pi*G*RHO*R*R
if __name__ == '__main__':
    print(f"rho_c={RCORE:.0f} rho_m={RMANT:.0f}")
    # --- validation: quadrature vs analytic interior at the core surface
    ec, es = 0.746, 0.950
    ac, cc, A1c, A3c = Acoef(ec, RC0)
    dr = RCORE-RMANT
    for th in [0, 90]:
        t = np.radians(th)
        x, z = ac*np.sin(t), cc*np.cos(t)
        pin = pot_int(dr, ac, cc, A1c, A3c, x, z)
        pex = pot_ext_quad(dr, ac, cc, x, z)
        print(f"  cont theta={th:2d}: int={pin:.6e} quad={pex:.6e} rel={abs(pin-pex)/abs(pin):.1e}")
    for tag, om in [('Earth', 2*np.pi/86164.0), ('P=2.70h', 2*np.pi/(2.70*3600.0))]:
        es = 0.3
        ec, sr = surf_resid(es, om)
        print(f"\n[{tag}] trial es=0.3 -> ec={ec if ec is None else round(ec,5)} resid={sr:.3e} (norm {NORM:.3e})")
        # scan
        for eso in [0.05, 0.15, 0.3, 0.5, 0.7, 0.85]:
            ec, sr = surf_resid(eso, om)
            print(f"   es={eso:.2f} ec={ec if ec is None else round(ec,4)} F={sr/NORM:+.4f}")
