"""Exact spheroid gravity via interior-potential gradient integrals (well conditioned).
gx = -2*pi*G*rho*a^2*c*x*I1 + Om^2*x ,  gz = -2*pi*G*rho*a^2*c*z*I2
I1 = int_0^inf ds/((a2+s)^(5/2)(c2+s)^(1/2))
I2 = int_0^inf ds/((a2+s)^2 (c2+s)^(3/2))
Consistency check: the resulting g must be normal to the equilibrium surface."""
import numpy as np
from twolayer import G, M, R

RHO = M/(4/3*np.pi*R**3)
_x, _w = np.polynomial.legendre.leggauss(24)
_rb = np.array([0.0, 1e-4, 1e-2, 1e-1, 1.0, 10.0, 1e2, 1e4, 1e6])
T, W = [], []
for k in range(len(_rb)-1):
    lo, hi = _rb[k], _rb[k+1]
    T.append(0.5*(_x+1)*(hi-lo)+lo)
    W.append(0.5*_w*(hi-lo))
T = np.concatenate(T); W = np.concatenate(W)


def integrals(a, c):
    a2, c2 = a*a, c*c
    s = a2*T
    I1 = np.sum(W*a2/((a2+s)**2*np.sqrt(c2+s)))
    I2 = np.sum(W*a2/((a2+s)*(c2+s)**1.5))
    return I1, I2


def N_of(e):
    return 2*np.sqrt(1-e*e)*(3-2*e*e)*np.arcsin(e)/e**3-6*(1-e*e)/e**2


def shape(e):
    return R*(1-e*e)**(-1/6.0), R*(1-e*e)**(1/3.0)


def grav(e, Om, lat):
    a, c = shape(e)
    I1, I2 = integrals(a, c)
    k = 2*np.pi*G*RHO*a*a*c
    th = np.radians(90-lat)
    x, z = a*np.sin(th), c*np.cos(th)
    gx = -k*I1*x + Om*Om*x
    gz = -k*I2*z
    g = np.hypot(gx, gz)
    nx, nz = x/a**2, z/c**2
    nn = np.hypot(nx, nz)
    ang = np.degrees(np.arccos(min(1.0, abs(gx*nx+gz*nz)/(g*nn))))
    return g, ang, (a, c)


def e_solve(N, lo=1e-6, hi=0.9995):
    for _ in range(300):
        mid = 0.5*(lo+hi)
        if N_of(mid) < N:
            lo = mid
        else:
            hi = mid
    return 0.5*(lo+hi)


if __name__ == '__main__':
    # validation on Earth spin
    eE = e_solve((2*np.pi/86164.0)**2/(np.pi*G*RHO))
    print(f"[check] Earth spin -> e={eE:.5f} f=1/{1/(1-np.sqrt(1-eE*eE)):.0f} (expect ~1/232)")
    g, ang, (a, c) = grav(eE, 2*np.pi/86164.0, 0)
    print(f"  g_eq={g:.3f} (real 9.78) ang={ang:.4f} deg  a={a/1e3:.1f} c={c/1e3:.1f}")
    g, ang, _ = grav(eE, 2*np.pi/86164.0, 90)
    print(f"  g_pole={g:.3f} (real 9.83) ang={ang:.4f}")

    for P_h in [2.70]:
        P = P_h*3600.0
        Om = 2*np.pi/P
        N = Om*Om/(np.pi*G*RHO)
        e = e_solve(N)
        a, c = shape(e)
        print(f"\n=== P={P_h} h  e={e:.5f} f={1-c/a:.4f} a={a/1e3:.0f} c={c/1e3:.0f} km "
              f"J2={e*e/5:.4f} N={N:.4f} ===")
        for lat in [0, 15, 30, 45, 60, 75, 90]:
            g, ang, _ = grav(e, Om, lat)
            print(f"  lat {lat:2d}: g={g:6.2f} m/s2 ({g/9.80665:5.3f} gE)  normal-dev={ang:.4f} deg")
        g_eq, _, _ = grav(e, Om, 0)
        g_p, _, _ = grav(e, Om, 90)
        print(f"  ratio g_p/g_eq = {g_p/g_eq:.3f};  Omega*Omega_E={Om/7.2921159e-5:.2f}")
        print(f"  v_rot={Om*a/1e3:.2f} km/s v_esc={np.sqrt(2*G*M/a)/1e3:.2f} km/s "
              f"v_orb={np.sqrt(G*M/a)/1e3:.2f} km/s")
        print(f"  centrifugal/grav at eq = {Om*Om*a/(k:=2*np.pi*G*RHO*a*a*c*integrals(a,c)[0]*a):.3f}")
