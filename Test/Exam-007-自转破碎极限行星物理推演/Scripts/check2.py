"""Two-layer equilibrium, hybrid & consistent.
Core boundary : exact quadratic equipotential condition (interior/coefficient form).
Surface       : rho_m interior formula (surface lies on that spheroid) +
                exact exterior multipoles of the core (density jump drho) +
                centrifugal term.
"""
import numpy as np
from gravgrid import integrals, R, RHO, G, M

RC0, MCF0 = 3.480e6, 0.325
VC = 4/3*np.pi*RC0**3
RCORE = MCF0*M/VC
RMANT = (M-MCF0*M)/(4/3*np.pi*R**3-VC)
LMAX = 60
_XG, _WG = np.polynomial.legendre.leggauss(400)
_MU = _XG
_MU[0] += 1e-12


def axes0(e_, R0):
    return R0*(1-e_*e_)**(-1/6.), R0*(1-e_*e_)**(1/3.)


def Acoef(e_, R0):
    a, c = axes0(e_, R0)
    I1, I2 = integrals(a, c)
    return a, c, a*a*c*I1, a*a*c*I2


def pot_int(rho, a, c, A1, A3, x, z):
    return -np.pi*G*rho*(2*a*a*A1 + c*c*A3 - A1*x*x - A3*z*z)


def moments(rho, a, c):
    """scaled multipoles q_l = 2 pi rho/(l+3) int P_l (rmax/a)^(l+3) dmu
    (dimensionless; pot_ext re-multiplies by a^2 (a/r)^(l+1))
    Actually returns 2 pi rho * int ... so that units stay rho."""
    st = np.sqrt(1-_MU*_MU)
    rm = 1.0/np.sqrt(st**2/a**2 + _MU**2/c**2)
    rr = rm/a
    out = np.zeros(LMAX+1)
    P0 = np.ones_like(_MU); P1 = _MU.copy()
    out[0] = 2*np.pi*rho/3.0*np.sum(_WG*P0*rr**3)
    out[1] = 2*np.pi*rho/4.0*np.sum(_WG*P1*rr**4)
    for l in range(2, LMAX+1):
        Pn = ((2*l-1)*_MU*P1-(l-1)*P0)/l
        out[l] = 2*np.pi*rho/(l+3.0)*np.sum(_WG*Pn*rr**(l+3))
        P0, P1 = P1, Pn
    return out


def pl_eval(mu):
    out = np.zeros(LMAX+1); out[0] = 1.0; out[1] = mu
    for l in range(2, LMAX+1):
        out[l] = ((2*l-1)*mu*out[l-1]-(l-1)*out[l-2])/l
    return out


def pot_ext(Ml, x, z, a=RC0):
    r = np.hypot(x, z)
    P = pl_eval(z/r)
    q = a/r
    return -G*a*a*np.sum(Ml*q**np.arange(1, LMAX+2)*P)


NORM = np.pi*G*RHO*R*R


def resid(v, om):
    ec, es = v
    ac, cc, A1c, A3c = Acoef(ec, RC0)
    as_, cs, A1s, A3s = Acoef(es, R)
    k1 = np.pi*G*(RMANT*A1s + (RCORE-RMANT)*A1c)
    k3 = np.pi*G*(RMANT*A3s + (RCORE-RMANT)*A3c)
    r_core = ((k1-0.5*om*om)*ac*ac - k3*cc*cc)/(k3*cc*cc)
    Ml = moments(RCORE-RMANT, ac, cc)
    P_eq = pot_int(RMANT, as_, cs, A1s, A3s, as_, 0) + pot_ext(Ml, as_, 0) + 0.5*om*om*as_**2
    P_po = pot_int(RMANT, as_, cs, A1s, A3s, 0, cs) + pot_ext(Ml, 0, cs)
    return np.array([r_core, (P_eq-P_po)/NORM])


def solve(om, guess, tol=1e-13):
    v = np.array(guess, float)
    r = 9.9
    for _ in range(100):
        f0 = resid(v, om); r = float(np.max(np.abs(f0)))
        if r < tol:
            break
        J = np.zeros((2, 2))
        for j in range(2):
            dv = np.zeros(2); dv[j] = 2e-6
            J[:, j] = (resid(v+dv, om)-resid(v-dv, om))/4e-6
        try:
            st = np.linalg.solve(J, -f0)
        except np.linalg.LinAlgError:
            break
        lam = 1.0
        for _ in range(40):
            if np.max(np.abs(resid(v+lam*st, om))) < r:
                break
            lam *= 0.5
        v = np.clip(v+lam*st, 1e-8, 0.965)
    return v, r


def report(tag, v, om):
    ec, es = v
    ac, cc, A1c, A3c = Acoef(ec, RC0)
    as_, cs, A1s, A3s = Acoef(es, R)
    print(f"\n[{tag}] e_core={ec:.5f} e_surf={es:.5f}")
    print(f"  surf a={as_/1e3:.1f} c={cs/1e3:.1f} km f={1-cs/as_:.4f} (1/{1/max(1e-12,1-cs/as_):.1f})")
    print(f"  core a={ac/1e3:.1f} c={cc/1e3:.1f} km f_c={1-cc/ac:.4f}")
    dk = 2*np.pi*G*(RCORE-RMANT); km = 2*np.pi*G*RMANT
    Ml = moments(RCORE-RMANT, ac, cc)
    rows = []
    for lat in [0, 15, 30, 45, 60, 75, 90]:
        th = np.radians(90-lat)
        x, z = as_*np.sin(th), cs*np.cos(th)
        gx = -(km*A1s*x + dk*A1c*x) + om*om*x
        gz = -(km*A3s*z + dk*A3c*z)
        g = np.hypot(gx, gz)
        rows.append((lat, g))
        print(f"  lat {lat:2d}: g={g:7.4f} m/s2  {g/9.80665:.4f} gE")
    print(f"  g_p/g_e = {rows[-1][1]/rows[0][1]:.4f}")
    # equipotential quality along the surface
    devs = []
    for lat in [10, 20, 35, 50, 65, 80]:
        th = np.radians(90-lat)
        x, z = as_*np.sin(th), cs*np.cos(th)
        P = pot_int(RMANT, as_, cs, A1s, A3s, x, z) + pot_ext(Ml, x, z) + 0.5*om*om*x*x
        devs.append(P)
    print(f"  equipotential spread over mid-latitudes: {max(devs)-min(devs):.3e} m2/s2")


if __name__ == '__main__':
    print(f"rho_c={RCORE:.0f} rho_m={RMANT:.0f}")
    omE = 2*np.pi/86164.0
    v = np.array([1e-3, 1e-3]); r = 9
    for om_ in np.linspace(omE/400, omE, 40):
        v, r = solve(om_, v)
    print(f"[Earth] resid={r:.1e}")
    report('Earth', v, omE)

    OM = 2*np.pi/(2.70*3600.0)
    v2 = v.copy(); r2 = 9
    for om_ in np.linspace(omE, OM, 80):
        v2, r2 = solve(om_, v2)
    print(f"\n[P=2.70h] resid={r2:.1e}")
    report('P=2.70h', v2, OM)

    # uniform reference at same Omega
    from gravgrid import shape, N_of
    N = OM*OM/(np.pi*G*RHO)
    lo, hi = 1e-6, 0.99
    for _ in range(200):
        mid = 0.5*(lo+hi)
        if N_of(mid) < N:
            lo = mid
        else:
            hi = mid
    e_u = 0.5*(lo+hi)
    au, cu = shape(e_u)
    print(f"\n[uniform] e={e_u:.5f} a={au/1e3:.1f} c={cu/1e3:.1f} f={1-cu/au:.4f}")
