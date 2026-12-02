"""Two-layer (uniform core + uniform envelope) rigid-rotation equilibrium, closed form.
Interior potential of a homogeneous spheroid: Phi = -pi G rho [2 a^2 A1 + c^2 A3
- A1 x^2 - A3 z^2],  with A1 = a^2 c I1, A3 = a c^2 I2 taken from the *validated*
gravity integrals.  Solve (e_core, e_surface) so that both boundaries are equipotentials.
"""
import numpy as np
from twolayer import G, M, R, RC, MC_FRAC
from gravgrid import integrals

VC = 4/3*np.pi*RC**3
MC = MC_FRAC*M
RHO_C = MC/VC
RHO_M = (M-MC)/(4/3*np.pi*R**3 - VC)


def Acoef(a, c):
    I1, I2 = integrals(a, c)
    return a*a*c*I1, a*c*c*I2


def pot(rho, a, c, x, z):
    A1, A3 = Acoef(a, c)
    return -np.pi*G*rho*(2*a*a*A1 + c*c*A3 - A1*x*x - A3*z*z)


def moments(rho, a, c, lmax=12):
    """M_l = int rho r^l P_l(cos th) dV  (axisymmetric)"""
    xg, wg = np.polynomial.legendre.leggauss(160)
    mu = xg
    st = np.sqrt(1-mu*mu)
    rmax = 1.0/np.sqrt(st**2/a**2 + mu**2/c**2)
    out = []
    for l in range(lmax+1):
        Pl = np.polynomial.legendre.Legendre.basis(l)(mu)
        out.append(2*np.pi*rho/(l+3.0)*np.sum(wg*Pl*rmax**(l+3)))
    return np.array(out)


def pot_ext(rho, a, c, x, z, lmax=12):
    M = moments(rho, a, c, lmax)
    r = np.hypot(x, z)
    mu = z/r if r > 0 else 0.0
    s = 0.0
    for l in range(lmax+1):
        s += M[l]/r**(l+1)*np.polynomial.legendre.Legendre.basis(l)(mu)
    return -G*s


def axes(ec, es):
    ac = RC*(1-ec*ec)**(-1/6.); cc = RC*(1-ec*ec)**(1/3.)
    as_ = R*(1-es*es)**(-1/6.); cs = R*(1-es*es)**(1/3.)
    return ac, cc, as_, cs


def Ptot(om, ec, es, x, z):
    ac, cc, as_, cs = axes(ec, es)
    # outer spheroid: interior formula valid (point is on/inside it)
    p = pot(RHO_M, as_, cs, x, z)
    # core: interior if inside, exterior multipoles otherwise
    if (x/ac)**2 + (z/cc)**2 <= 1.0:
        p += pot(RHO_C-RHO_M, ac, cc, x, z)
    else:
        p += pot_ext(RHO_C-RHO_M, ac, cc, x, z)
    return p + 0.5*om*om*x*x


def resid(v, om):
    ec, es = v
    ac, cc, as_, cs = axes(ec, es)
    return np.array([(Ptot(om, ec, es, ac, 0)-Ptot(om, ec, es, 0, cc))/1e5,
                     (Ptot(om, ec, es, as_, 0)-Ptot(om, ec, es, 0, cs))/1e5])


def solve(om, guess, tol=1e-11):
    v = np.array(guess, float)
    for _ in range(60):
        f0 = resid(v, om)
        if np.max(np.abs(f0)) < tol:
            break
        J = np.zeros((2, 2))
        for j in range(2):
            dv = np.zeros(2); dv[j] = 1e-6
            J[:, j] = (resid(v+dv, om)-resid(v-dv, om))/2e-6
        st = np.linalg.solve(J, -f0)
        lam = 1.0
        for _ in range(40):
            if np.max(np.abs(resid(v+lam*st, om))) < np.max(np.abs(f0)):
                break
            lam *= 0.5
        v = np.clip(v+lam*st, 1e-7, 0.995)
    return v, np.max(np.abs(resid(v, om)))


def grad(om, v, x, z):
    """gravity (inward, per unit mass) at (x,z) on/inside the outer surface"""
    ec, es = v
    ac, cc, as_, cs = axes(ec, es)
    A1c, A3c = Acoef(ac, cc)
    A1s, A3s = Acoef(as_, cs)
    dk = 2*np.pi*G*(RHO_C-RHO_M)
    km = 2*np.pi*G*RHO_M
    gx = -(km*A1s*x + dk*A1c*x) + om*om*x
    gz = -(km*A3s*z + dk*A3c*z)
    return gx, gz


if __name__ == '__main__':
    print(f"rho_c={RHO_C:.1f} rho_m={RHO_M:.1f} mean={M/(4/3*np.pi*R**3):.1f}")
    omE = 2*np.pi/86164.0
    print("\n[validate on Earth spin]")
    v, r = np.array([1e-3, 1e-3]), 1
    for om in np.linspace(omE/200, omE, 20):
        v, r = solve(om, v)
    ac, cc, as_, cs = axes(*v)
    gxe, gze = grad(omE, v, as_, 0)
    gxp, gzp = grad(omE, v, 0, cs)
    print(f"  f={1-cs/as_:.6f} (1/{1/(1-cs/as_):.1f}; real 1/298)  resid={r:.1e}")
    print(f"  g_eq={abs(gxe):.3f} (9.78)  g_pole={abs(gzp):.3f} (9.83)")
    print(f"  core flattening f_c={1-cc/ac:.6f}; core a={ac/1e3:.0f} c={cc/1e3:.0f} km")

    print("\n[target: P = 2.70 h]")
    P = 2.70*3600.0
    om = 2*np.pi/P
    for o in np.linspace(om/50, om, 40):
        v, r = solve(o, v)
        if np.max(np.abs(resid(v, om))) > 1e-8:
            v, r = solve(om, v)
    ac, cc, as_, cs = axes(*v)
    print(f"  a={as_/1e3:.1f} c={cs/1e3:.1f} km  f={1-cs/as_:.4f} (1/{1/(1-cs/as_):.1f})  resid={r:.1e}")
    print(f"  core: a={ac/1e3:.1f} c={cc/1e3:.1f} km  f_c={1-cc/ac:.4f}")
    for lat in [0, 30, 45, 60, 90]:
        th = np.radians(90-lat)
        x, z = as_*np.sin(th), cs*np.cos(th)
        gx, gz = grad(om, v, x, z)
        g = np.hypot(gx, gz)
        nx, nz = x/as_**2, z/cs**2
        nn = np.hypot(nx, nz)
        ang = np.degrees(np.arccos(min(1, abs(gx*nx+gz*nz)/(g*nn))))
        print(f"  lat {lat:2d}: g={g:6.3f} ({g/9.80665:.3f} gE) dev={ang:.3f} deg")
    gxe, _ = grad(om, v, as_, 0)
    _, gzp = grad(om, v, 0, cs)
    print(f"  g_p/g_e = {abs(gzp)/abs(gxe):.3f}")
    js = 2*as_*as_*cs
    J2 = (2/3)*(1-cs/as_) - (om*om*as_**3/(G*M))/3
    print(f"  J2 = (2/3)f - m/3 = {J2:.4f}")
