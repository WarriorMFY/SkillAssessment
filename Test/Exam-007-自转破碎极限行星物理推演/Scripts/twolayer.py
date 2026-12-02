"""Two-layer (uniform core + uniform envelope) rigid-rotation equilibrium spheroids.
Exact Newtonian potential of a homogeneous spheroid; Gauss-Legendre quadrature with
s = lam + t/(1-t) substitution. Pure numpy Newton solve for the 4 semi-axes.
mass shedding: equatorial effective gravity -> 0.
"""
import numpy as np

G = 6.67430e-11
M = 5.9722e24
R = 6.371e6
RC = 3.480e6
MC_FRAC = 0.3254

VC = 4.0/3.0*np.pi*RC**3
MC = MC_FRAC*M
RHO_C = MC/VC
VT = 4.0/3.0*np.pi*R**3
RHO_M = (M-MC)/(VT-VC)

# piecewise Gauss-Legendre nodes/weights over geometric segments in (s-lam)/S0
_gx, _gw = np.polynomial.legendre.leggauss(20)
_rb = np.array([0.0, 1e-6, 1e-4, 1e-2, 1e-1, 1.0, 10.0, 1e2, 1e4, 1e6])
_T, _W = [], []
for _k in range(len(_rb)-1):
    _lo, _hi = _rb[_k], _rb[_k+1]
    _T.append(0.5*(_gx+1.0)*(_hi-_lo)+_lo)
    _W.append(0.5*_gw*(_hi-_lo))
_T = np.concatenate(_T)
_W = np.concatenate(_W)


def pot_spheroid(rho, a, c, x, y, z):
    a2, c2 = a*a, c*c
    lam = 0.0
    if x*x/a2 + y*y/a2 + z*z/c2 > 1.0:
        lo, hi = 0.0, 10.0*(x*x+y*y+z*z+a2+c2)
        for _ in range(200):
            mid = 0.5*(lo+hi)
            if x*x/(a2+mid)+y*y/(a2+mid)+z*z/(c2+mid) > 1.0:
                lo = mid
            else:
                hi = mid
        lam = 0.5*(lo+hi)
    S0 = a2                       # natural scale of ellipsoidal coordinate s is a^2
    s = lam + S0*_T
    ds = S0*_W
    f = (1.0 - (x*x+y*y)/(a2+s) - z*z/(c2+s))/np.sqrt((a2+s)*(a2+s)*(c2+s))
    val = np.sum(ds*f)
    return -np.pi*G*rho*a*a*c*val


def P(om, ac, cc, as_, cs, x, y, z):
    p = pot_spheroid(RHO_C, ac, cc, x, y, z)
    p += pot_spheroid(RHO_M, as_, cs, x, y, z) - pot_spheroid(RHO_M, ac, cc, x, y, z)
    return p + 0.5*om*om*(x*x+y*y)


def resid(u, om):
    ac, cc, as_, cs = u
    if min(u) <= 1e5:
        return np.full(4, 1e9)
    e1 = (ac*ac*cc - RC**3)/1e20
    e2 = (as_*as_*cs - R**3)/1e20
    e3 = (P(om, ac, cc, as_, cs, ac, 0, 0) - P(om, ac, cc, as_, cs, 0, 0, cc))/1e5
    e4 = (P(om, ac, cc, as_, cs, as_, 0, 0) - P(om, ac, cc, as_, cs, 0, 0, cs))/1e5
    return np.array([e1, e2, e3, e4])


def solve_shape(om, guess=None, tol=1e-11, itmax=60):
    u = np.array(guess if guess is not None else
                 [RC*1.03, RC*0.97, R*1.06, R*0.94], float)
    for it in range(itmax):
        f0 = resid(u, om)
        if np.max(np.abs(f0)) < tol:
            break
        J = np.zeros((4, 4))
        for j in range(4):
            du = np.zeros(4)
            du[j] = max(abs(u[j])*1e-6, 1.0)
            J[:, j] = (resid(u+du, om)-resid(u-du, om))/(2*du[j])
        try:
            step = np.linalg.solve(J, -f0)
        except np.linalg.LinAlgError:
            break
        lam = 1.0
        for _ in range(40):
            if np.max(np.abs(resid(u+lam*step, om))) < np.max(np.abs(f0)):
                break
            lam *= 0.5
        u = u + lam*step
    return u, np.max(np.abs(resid(u, om)))


def g_eq(om, u):
    ac, cc, as_, cs = u
    h = 100.0
    return -(P(om, ac, cc, as_, cs, as_+h, 0, 0)-P(om, ac, cc, as_, cs, as_, 0, 0))/h


def g_pole(om, u):
    ac, cc, as_, cs = u
    h = 100.0
    return -(P(om, ac, cc, as_, cs, 0, 0, cs+h)-P(om, ac, cc, as_, cs, 0, 0, cs))/h


def g_surf(om, u, lat_deg):
    ac, cc, as_, cs = u
    th = np.radians(90.0-lat_deg)
    x, y, z = as_*np.sin(th), 0.0, cs*np.cos(th)
    n = np.array([x/as_**2, 0.0, z/cs**2])
    n /= np.linalg.norm(n)
    h = 100.0
    p1 = P(om, ac, cc, as_, cs, x+h*n[0], y, z+h*n[2])
    p0 = P(om, ac, cc, as_, cs, x, y, z)
    return -(p1-p0)/h


if __name__ == '__main__':
    print(f"rho_core={RHO_C:.1f}  rho_env={RHO_M:.1f}  rho_mean={M/VT:.1f}")
    omE = 2*np.pi/86164.0
    u, r = solve_shape(omE)
    ac, cc, as_, cs = u
    print("\n=== validation: Earth spin ===")
    print(f"ac={ac/1e3:.1f} cc={cc/1e3:.1f} | as={as_/1e3:.1f} cs={cs/1e3:.1f} km")
    print(f"f={1-cs/as_:.6f} (1/{1/(1-cs/as_):.1f})   resid={r:.2e}")
    print(f"g_eq={g_eq(omE,u):.4f} g_pole={g_pole(omE,u):.4f} g_45={g_surf(omE,u,45):.4f}")
    print(f"f_core={1-cc/ac:.6f}")
