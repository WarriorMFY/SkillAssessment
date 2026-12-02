"""Nested solve: for fixed e_surf, bisect e_core on the exact core equipotential;
then scan e_surf for the surface equipotential.  Gravity by finite difference of
the fully consistent potential (core exterior = multipoles)."""
import numpy as np
from check2 import (axes0, Acoef, pot_int, moments, pot_ext, RC0, RCORE, RMANT, G, R)
from gravgrid import RHO

OM = 2*np.pi/(2.70*3600.0)
NORM = np.pi*G*RHO*R*R


def core_resid(ec, es, om):
    ac, cc, A1c, A3c = Acoef(ec, RC0)
    as_, cs, A1s, A3s = Acoef(es, R)
    k1 = np.pi*G*(RMANT*A1s + (RCORE-RMANT)*A1c)
    k3 = np.pi*G*(RMANT*A3s + (RCORE-RMANT)*A3c)
    return ((k1-0.5*om*om)*ac*ac - k3*cc*cc)/(k3*cc*cc)


def solve_core(es, om):
    lo, hi = 1e-9, 0.99
    flo = core_resid(lo, es, om)
    fhi = core_resid(hi, es, om)
    if flo*fhi > 0:
        return None, flo, fhi
    for _ in range(80):
        mid = 0.5*(lo+hi)
        if core_resid(mid, es, om)*flo <= 0:
            hi = mid
        else:
            lo, flo = mid, core_resid(mid, es, om)
    return 0.5*(lo+hi), flo, fhi


def pot_total(ec, es, om, x, z):
    ac, cc, A1c, A3c = Acoef(ec, RC0)
    as_, cs, A1s, A3s = Acoef(es, R)
    Ml = moments(RCORE-RMANT, ac, cc)
    return (pot_int(RMANT, as_, cs, A1s, A3s, x, z) + pot_ext(Ml, x, z, ac)
            + 0.5*om*om*x*x)


def surf_resid(es, om):
    ec, _, _ = solve_core(es, om)
    if ec is None:
        return np.nan, None
    as_, cs, _, _ = Acoef(es, R)
    return (pot_total(ec, es, om, as_, 0)-pot_total(ec, es, om, 0, cs))/NORM, ec


def solve_all(om, eso=0.3):
    lo, hi = 1e-7, 0.96
    # scan for sign change of surf_resid
    grid = np.linspace(lo, hi, 60)
    vals = [surf_resid(e, om)[0] for e in grid]
    for i in range(len(grid)-1):
        if np.isfinite(vals[i]) and np.isfinite(vals[i+1]) and vals[i]*vals[i+1] < 0:
            a, b = grid[i], grid[i+1]
            for _ in range(70):
                m = 0.5*(a+b)
                if surf_resid(m, om)[0]*vals[i] <= 0:
                    b = m
                else:
                    a = m
            es = 0.5*(a+b)
            ec, _, _ = solve_core(es, om)
            return ec, es, surf_resid(es, om)[0]
    return None, None, vals


def grad(ec, es, om, x, z, h=20.0):
    px = pot_total(ec, es, om, x+h, z)-pot_total(ec, es, om, x-h, z)
    pz = pot_total(ec, es, om, x, z+h)-pot_total(ec, es, om, x, z-h)
    return -px/(2*h), -pz/(2*h)


if __name__ == '__main__':
    omE = 2*np.pi/86164.0
    import sys
    if len(sys.argv) > 1:
        om = omE if sys.argv[1] == 'E' else OM
        print('scan om=', om)
        for e in np.linspace(0.01, 0.95, 25):
            ec, f1, f2 = solve_core(e, om)
            sr = surf_resid(e, om)[0]
            print(f"  es={e:.3f}  ec={ec if ec is None else round(ec,5)}  core=({f1:+.2e},{f2:+.2e})  surf={sr:+.3e}")
        raise SystemExit
    v = solve_all(omE)
    print('[Earth]', v[0], v[1], (f"{float(v[2]):.2e}" if v[0] is not None else type(v[2])))
    if v[0] is not None:
        ec, es, _ = v
        as_, cs, _, _ = Acoef(es, R)
        gx, gz = grad(ec, es, omE, as_, 0)
        gx2, gz2 = grad(ec, es, omE, 0, cs)
        print(f"  f={1-cs/as_:.6f} (1/{1/(1-cs/as_):.0f})  g_eq={np.hypot(gx,gz):.3f} (9.78)  g_pole={np.hypot(gx2,gz2):.3f} (9.83)")
        ac, cc, _, _ = Acoef(ec, RC0)
        print(f"  core f_c={1-cc/ac:.4f} a={ac/1e3:.0f} c={cc/1e3:.0f} km")

    v2 = solve_all(OM)
    print('\n[P=2.70h]', v2[0], v2[1], (f"{float(v2[2]):.2e}" if v2[0] is not None else 'no-root'))
    if v2[0] is not None:
        ec, es, _ = v2
        as_, cs, A1s, A3s = Acoef(es, R)
        ac, cc, A1c, A3c = Acoef(ec, RC0)
        print(f"  e_core={ec:.5f} e_surf={es:.5f}")
        print(f"  surf a={as_/1e3:.1f} c={cs/1e3:.1f} km f={1-cs/as_:.4f}")
        print(f"  core a={ac/1e3:.1f} c={cc/1e3:.1f} km f_c={1-cc/ac:.4f}")
        ge = gp = 0
        for lat in [0, 15, 30, 45, 60, 75, 90]:
            th = np.radians(90-lat)
            x, z = as_*np.sin(th), cs*np.cos(th)
            gx, gz = grad(ec, es, OM, x, z)
            g = np.hypot(gx, gz)
            if lat == 0: ge = g
            if lat == 90: gp = g
            print(f"  lat {lat:2d}: g={g:7.4f} m/s2  {g/9.80665:.4f} gE")
        print(f"  g_p/g_e={gp/ge:.4f}")
        # equipotential spread
        devs = []
        for lat in [10, 20, 35, 50, 65, 80]:
            th = np.radians(90-lat)
            devs.append(pot_total(ec, es, OM, as_*np.sin(th), cs*np.cos(th)))
        print(f"  surface spread={max(devs)-min(devs):.3e} m2/s2")
