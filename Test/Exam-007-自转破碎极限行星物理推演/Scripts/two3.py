"""Two-layer rigid-rotation equilibrium, closed form + multipoles.  Fast version.
Superposition: rho_m over the whole outer spheroid + (rho_c-rho_m) over the core.
Interior potential linear in x^2,z^2 ; exterior of the core via multipole series."""
import numpy as np
from twolayer import G, M, R, RC, MC_FRAC
from gravgrid import integrals

VC = 4/3*np.pi*RC**3
MC = MC_FRAC*M
RHO_C = MC/VC
RHO_M = (M-MC)/(4/3*np.pi*R**3-VC)
LMAX = 14
_XG, _WG = np.polynomial.legendre.leggauss(200)
_MU = _XG


def Acoef(a, c):
    I1, I2 = integrals(a, c)
    return a*a*c*I1, a*c*c*I2


def moments(rho, a, c):
    st = np.sqrt(1-_MU*_MU)
    rm = 1.0/np.sqrt(st**2/a**2 + _MU**2/c**2)
    out = np.zeros(LMAX+1)
    Plm1 = np.ones_like(_MU)          # P_0
    Pl = _MU.copy()                   # P_1
    out[0] = 2*np.pi*rho/3.0*np.sum(_WG*Plm1*rm**3)
    out[1] = 2*np.pi*rho/4.0*np.sum(_WG*Pl*rm**4)
    for l in range(2, LMAX+1):
        Pn = ((2*l-1)*_MU*Pl-(l-1)*Plm1)/l
        out[l] = 2*np.pi*rho/(l+3.0)*np.sum(_WG*Pn*rm**(l+3))
        Plm1, Pl = Pl, Pn
    return out


def pl_eval(mu):
    out = np.zeros(LMAX+1)
    out[0] = 1.0
    out[1] = mu
    for l in range(2, LMAX+1):
        out[l] = ((2*l-1)*mu*out[l-1]-(l-1)*out[l-2])/l
    return out


def pot_int(rho, a, c, x, z):
    A1, A3 = Acoef(a, c)
    return -np.pi*G*rho*(2*a*a*A1 + c*c*A3 - A1*x*x - A3*z*z)


def axes(ec, es):
    return (RC*(1-ec*ec)**(-1/6.), RC*(1-ec*ec)**(1/3.),
            R*(1-es*es)**(-1/6.), R*(1-es*es)**(1/3.))


class Model:
    def __init__(self, om, ec, es):
        self.om = om
        self.ec, self.es = ec, es
        self.ac, self.cc, self.as_, self.cs = axes(ec, es)
        self.Mc = moments(RHO_C-RHO_M, self.ac, self.cc)

    def pot(self, x, z):
        p = pot_int(RHO_M, self.as_, self.cs, x, z)
        if (x/self.ac)**2 + (z/self.cc)**2 <= 1.0:
            p += pot_int(RHO_C-RHO_M, self.ac, self.cc, x, z)
        else:
            r = np.hypot(x, z)
            mu = z/r
            P = pl_eval(mu)
            s = 0.0
            for l in range(LMAX+1):
                s += self.Mc[l]/r**(l+1)*P[l]
            p += -G*s
        return p + 0.5*self.om**2*x*x

    def grad(self, x, z, h=2.0):
        n = np.array([x/self.as_**2, z/self.cs**2])
        n /= np.hypot(*n)
        p1 = self.pot(x+h*n[0], z+h*n[1])
        p0 = self.pot(x-h*n[0], z-h*n[1])
        return -(p1-p0)/(2*h)


def resid(v, om):
    ec, es = v
    m = Model(om, ec, es)
    r1 = (m.pot(m.ac, 0)-m.pot(0, m.cc))/1e5
    r2 = (m.pot(m.as_, 0)-m.pot(0, m.cs))/1e5
    return np.array([r1, r2])


def solve(om, guess, tol=1e-10):
    v = np.array(guess, float)
    for _ in range(40):
        f0 = resid(v, om)
        if np.max(np.abs(f0)) < tol:
            break
        J = np.zeros((2, 2))
        for j in range(2):
            dv = np.zeros(2); dv[j] = 2e-6
            J[:, j] = (resid(v+dv, om)-resid(v-dv, om))/(4e-6)
        try:
            st = np.linalg.solve(J, -f0)
        except np.linalg.LinAlgError:
            break
        lam = 1.0
        for _ in range(30):
            if np.max(np.abs(resid(v+lam*st, om))) < np.max(np.abs(f0)):
                break
            lam *= 0.5
        v = np.clip(v+lam*st, 1e-7, 0.99)
    return v, float(np.max(np.abs(resid(v, om))))


if __name__ == '__main__':
    print(f"rho_c={RHO_C:.1f} rho_m={RHO_M:.1f}")
    omE = 2*np.pi/86164.0
    v = np.array([1e-3, 1e-3])
    for om in np.linspace(omE/100, omE, 25):
        v, r = solve(om, v)
    m = Model(omE, *v)
    print(f"[Earth] f={1-m.cs/m.as_:.6f} (1/{1/(1-m.cs/m.as_):.1f}) resid={r:.1e}")
    print(f"  g_eq={abs(m.grad(m.as_,0)):.3f} g_pole={abs(m.grad(0,m.cs)):.3f}")
    print(f"  f_core={1-m.cc/m.ac:.6f}")
    np.save('v_earth.npy', v)
