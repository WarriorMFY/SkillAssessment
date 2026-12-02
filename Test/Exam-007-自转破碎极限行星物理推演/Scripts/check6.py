"""Layered (homoeoid) model of a rotating self-gravitating body.

Key physics: a homoeoid (the region between two *similar* co-axial
ellipsoids) exerts a CONSTANT potential on every interior point.
Therefore a body made of nested similar ellipsoids (same e for every
layer) has similar-ellipsoid equipotentials: surface AND core boundary
are both equipotential surfaces -- exactly self-consistent, no
Legendre series, no slow convergence in the equatorial direction.

Potential of a uniform ellipsoid (MacMillan, exact, one 1-D integral):
  phi(x,z) = -pi G rho a^2 c * Int_lam^inf [1 - x^2/(a^2+s) - z^2/(c^2+s)]
             ds / ((a^2+s) sqrt(c^2+s))
  lam = 0 inside, else positive root of x^2/(a^2+lam)+z^2/(c^2+lam)=1.
Tail for s > S is integrated analytically (two leading terms).
"""
import numpy as np
import time

t0 = time.time()
G = 6.67430e-11
M = 5.9722e24
R = 6.371e6
RHOBAR = M/(4/3*np.pi*R**3)
print(f"rho_bar = {RHOBAR:.1f}")


def gl(n, lo, hi):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5*(hi-lo)*x + 0.5*(hi+lo), 0.5*(hi-lo)*w


NGL = 160


def lam_of(x, z, a, c):
    A, C = a*a, c*c
    if x*x/A + z*z/C <= 1.0 + 1e-15:
        return 0.0
    b = A + C - x*x - z*z
    cc = A*C - x*x*C - z*z*A
    d = b*b - 4*cc
    return 0.5*(-b + np.sqrt(max(d, 0.0)))


def phi_unit(x, z, a, c):
    """potential per unit density, semi-axes a (equatorial), c (polar)."""
    A, C = a*a, c*c
    lam = lam_of(x, z, a, c)
    am2 = max(A, C)
    S1 = lam + 3.0*am2
    S2 = lam + 1.0e4*am2
    s1, w1 = gl(NGL, lam, S1)
    s2, w2 = gl(NGL, S1, S2)
    g1 = (1 - x*x/(A+s1) - z*z/(C+s1))/((A+s1)*np.sqrt(C+s1))
    g2 = (1 - x*x/(A+s2) - z*z/(C+s2))/((A+s2)*np.sqrt(C+s2))
    I = float(np.sum(w1*g1)) + float(np.sum(w2*g2))
    r2 = x*x + z*z
    I += 2.0/np.sqrt(S2) + (2.0/3.0)*(A + 0.5*C + r2)*S2**-1.5
    return -np.pi*G*a*a*c*I


def make_layers(fr, dr):
    """fr: ascending outer fractions (max 1.0); dr: relative densities."""
    fr = list(fr)
    V = np.array([fr[i]**3 - (fr[i-1] if i else 0.0)**3 for i in range(len(fr))])
    k = RHOBAR/float(V.dot(np.array(dr)))
    return fr, [k*d for d in dr]


def phi_tot(x, z, e, fr, rho):
    q = np.sqrt(1.0 - e*e)
    a_s = R*(1.0 - e*e)**(-1.0/6.0)
    tot = 0.0
    prev = 0.0
    for i, f in enumerate(fr):
        a_i, c_i = f*a_s, q*f*a_s
        tot += rho[i]*phi_unit(x, z, a_i, c_i)
        if prev > 0.0:
            tot -= rho[i]*phi_unit(x, z, prev*a_s, q*prev*a_s)
        prev = f
    return tot


def omega_of_e(e, fr, rho):
    q = np.sqrt(1.0 - e*e)
    a_s = R*(1.0 - e*e)**(-1.0/6.0)
    c_s = q*a_s
    dP = phi_tot(a_s, 0.0, e, fr, rho) - phi_tot(0.0, c_s, e, fr, rho)
    return np.sqrt(2.0*dP/a_s**2) if dP > 0 else 0.0


def maclaurin_N(e):
    return 2*np.sqrt(1-e*e)*(3-2*e*e)*np.arcsin(e)/e**3 - 6*(1-e*e)/e**2


print('='*66)
print('[A] uniform check: 3 identical layers must reproduce Maclaurin')
fr_u = [0.4, 0.7, 1.0]
fr_u, rho_u = make_layers(fr_u, [1.0, 1.0, 1.0])
for e in (0.5, 0.7000, 0.79805, 0.8800):
    Om = omega_of_e(e, fr_u, rho_u)
    Om_mac = np.sqrt(np.pi*G*RHOBAR*maclaurin_N(e))
    print(f"  e={e:.5f}  num={Om:.6e}  mac={Om_mac:.6e}  rel={Om/Om_mac-1:+.2e}")
    if e > 0.79:
        break

print('[B] homoeoid self-consistency: core boundary must be equipotential')
fr2, rho2 = make_layers([0.55, 1.0], [2.2, 1.0])
e = 0.79805
q = np.sqrt(1-e*e)
a_s = R*(1-e*e)**(-1/6.)
Om2 = omega_of_e(e, fr2, rho2)
dP_core = phi_tot(0.55*a_s, 0.0, e, fr2, rho2) - phi_tot(0.0, 0.55*q*a_s, e, fr2, rho2)
print(f"  Om(e=0.798)={Om2:.4e}  dPhi_core={dP_core:.6e}  vs .5Om^2a_c^2={0.5*Om2**2*(0.55*a_s)**2:.6e}")
print(f"  ratio={dP_core/(0.5*Om2**2*(0.55*a_s)**2):.6f}")

print('[C] layered Omega_max -> P_break')
for tag, frx, drx in [("2-layer  chi=.55 rho2.2", [0.55, 1.0], [2.2, 1.0]),
                      ("3-layer earth-like", [0.19, 0.55, 1.0], [2.6, 2.0, 1.0]),
                      ("5-layer steep", [0.10, 0.25, 0.40, 0.62, 1.0], [3.2, 2.6, 2.0, 1.5, 1.0])]:
    frx, rhox = make_layers(frx, drx)
    es = np.linspace(0.55, 0.97, 85)
    Oms = np.array([omega_of_e(e, frx, rhox) for e in es])
    i = int(np.argmax(Oms))
    lo, hi = es[max(i-1, 0)], es[min(i+1, len(es)-1)]
    for _ in range(60):
        m1, m2 = lo+(hi-lo)*0.382, lo+(hi-lo)*0.618
        if omega_of_e(m1, frx, rhox) < omega_of_e(m2, frx, rhox):
            lo = m1
        else:
            hi = m2
    eu = 0.5*(lo+hi)
    Om_max = omega_of_e(eu, frx, rhox)
    Pu = 2*np.pi/Om_max
    au = R*(1-eu**2)**(-1/6.)
    cu = au*np.sqrt(1-eu*eu)
    print(f"  {tag}: e*={eu:.4f} Om={Om_max:.4e} P={Pu:.1f}s={Pu/3600:.3f}h "
          f"a={au/1e3:.0f} c={cu/1e3:.0f} f={1-cu/au:.4f}  k(2.70h)={9720/Pu:.3f}")

print('[D] shape at P = 2.70 h for the 3-layer model')
OM = 2*np.pi/9720.0
fr3, rho3 = make_layers([0.19, 0.55, 1.0], [2.6, 2.0, 1.0])
lo, hi = 0.3, 0.95
for _ in range(80):
    mid = 0.5*(lo+hi)
    if omega_of_e(mid, fr3, rho3) < OM:
        lo = mid
    else:
        hi = mid
e3 = 0.5*(lo+hi)
a3 = R*(1-e3**2)**(-1/6.)
c3 = a3*np.sqrt(1-e3**2)
print(f"  e={e3:.5f} a={a3/1e3:.0f} km c={c3/1e3:.0f} km f={1-c3/a3:.4f} (uniform: e=0.7981 f=0.397)")
print(f"  elapsed {time.time()-t0:.1f}s")
