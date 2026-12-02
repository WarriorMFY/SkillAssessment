"""Two-layer rigid-rotation equilibrium: unknowns = eccentricities of core & surface.
c = a*sqrt(1-e^2), a set by volume conservation. 2 equations: each boundary is an
equipotential.  Continuation in Omega up to mass shedding (g_eff,equator -> 0).
"""
import numpy as np
from twolayer import (G, M, R, RC, MC, RHO_C, RHO_M, pot_spheroid, _T, _W,
                      VC, VT)

VCM = 4.0/3.0*np.pi*R**3


def P(om, ec, es, x, y, z):
    ac = RC*(1-ec*ec)**(-1/6.0)
    cc = RC*(1-ec*ec)**(1/3.0)
    as_ = R*(1-es*es)**(-1/6.0)
    cs = R*(1-es*es)**(1/3.0)
    p = pot_spheroid(RHO_C, ac, cc, x, y, z)
    p += pot_spheroid(RHO_M, as_, cs, x, y, z) - pot_spheroid(RHO_M, ac, cc, x, y, z)
    return p + 0.5*om*om*(x*x+y*y)


def axes(ec, es):
    ac = RC*(1-ec*ec)**(-1/6.0)
    cc = RC*(1-ec*ec)**(1/3.0)
    as_ = R*(1-es*es)**(-1/6.0)
    cs = R*(1-es*es)**(1/3.0)
    return ac, cc, as_, cs


def resid2(v, om):
    ec, es = v
    ac, cc, as_, cs = axes(ec, es)
    r1 = (P(om, ec, es, ac, 0, 0)-P(om, ec, es, 0, 0, cc))/1e5
    r2 = (P(om, ec, es, as_, 0, 0)-P(om, ec, es, 0, 0, cs))/1e5
    return np.array([r1, r2])


def solve(om, guess, tol=1e-10):
    v = np.array(guess, float)
    for _ in range(80):
        f0 = resid2(v, om)
        if np.max(np.abs(f0)) < tol:
            break
        J = np.zeros((2, 2))
        for j in range(2):
            dv = np.zeros(2)
            dv[j] = 1e-6
            J[:, j] = (resid2(v+dv, om)-resid2(v-dv, om))/(2e-6)
        try:
            st = np.linalg.solve(J, -f0)
        except np.linalg.LinAlgError:
            break
        lam = 1.0
        for _ in range(50):
            if np.max(np.abs(resid2(v+lam*st, om))) < np.max(np.abs(f0)):
                break
            lam *= 0.5
        v = v + lam*st
        v = np.clip(v, 1e-8, 0.995)
    return v, np.max(np.abs(resid2(v, om)))


def geq(om, v):
    ec, es = v
    ac, cc, as_, cs = axes(ec, es)
    h = 50.0
    return -(P(om, ec, es, as_+h, 0, 0)-P(om, ec, es, as_, 0, 0))/h


def gp(om, v):
    ec, es = v
    ac, cc, as_, cs = axes(ec, es)
    h = 50.0
    return -(P(om, ec, es, 0, 0, cs+h)-P(om, ec, es, 0, 0, cs))/h


def gsurf(om, v, lat):
    ec, es = v
    ac, cc, as_, cs = axes(ec, es)
    th = np.radians(90.0-lat)
    x, z = as_*np.sin(th), cs*np.cos(th)
    n = np.array([x/as_**2, z/cs**2])
    n /= np.linalg.norm(n)
    h = 50.0
    return -(P(om, ec, es, x+h*n[0], 0, z+h*n[1])-P(om, ec, es, x, 0, z))/h


def branch(oms):
    v = np.array([1e-4, 1e-4])
    out = []
    for om in oms:
        v, r = solve(om, v)
        out.append((om, v.copy(), r, geq(om, v), gp(om, v)))
    return out


if __name__ == '__main__':
    print(f"rho_c={RHO_C:.1f} rho_m={RHO_M:.1f} rho_mean={M/VCM:.1f}")
    omE = 2*np.pi/86164.0
    # continuation from near-zero spin to Earth spin
    oms = np.linspace(omE/50, omE, 12)
    res = branch(oms)
    om, v, r, ge, gpp = res[-1]
    ac, cc, as_, cs = axes(*v)
    print(f"Earth spin: f={1-cs/as_:.6f} (1/{1/(1-cs/as_):.1f}) f_core={1-cc/ac:.6f}")
    print(f"  g_eq={ge:.4f} g_pole={gpp:.4f} resid={r:.1e}")
    print(f"  ac={ac/1e3:.0f} cc={cc/1e3:.0f} as={as_/1e3:.0f} cs={cs/1e3:.0f} km")
