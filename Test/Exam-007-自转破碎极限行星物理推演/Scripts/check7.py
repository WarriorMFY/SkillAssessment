"""Two-layer self-consistent solve: core ellipsoid gets its OWN flattening e_c.

Unknowns for a given surface e_s:  e_c  and  Omega (a_s is fixed by mass).
Equations:
  (1) surface equipotential : dPhi_s = 0.5 Omega^2 a_s^2
  (2) core  equipotential  : dPhi_c = 0.5 Omega^2 a_c^2 = CHI^2 * dPhi_s
Both dPhi scale as rho*L^2, so with rho ~ 1/L^3 the ratio is scale-free:
  F(e_c) = dPhi_c(e_c) - CHI^2 * dPhi_s(e_s) = 0   (a_s = 1 normalisation)
"""
import numpy as np
import time

t0 = time.time()
G = 6.67430e-11
M = 5.9722e24
R = 6.371e6
RHOBAR = M/(4/3*np.pi*R**3)
CHI = 0.55
RATIO = 2.2
NGL = 160


def gl(n, lo, hi):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5*(hi-lo)*x + 0.5*(hi+lo), 0.5*(hi-lo)*w


def lam_of(x, z, a, c):
    A, C = a*a, c*c
    if x*x/A + z*z/C <= 1.0 + 1e-15:
        return 0.0
    b = A + C - x*x - z*z
    cc = A*C - x*x*C - z*z*A
    d = b*b - 4*cc
    return 0.5*(-b + np.sqrt(max(d, 0.0)))


def phi_unit(x, z, a, c):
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
    I += 2.0/np.sqrt(S2) + (2.0/3.0)*(A + 0.5*C + x*x + z*z)*S2**-1.5
    return -np.pi*G*a*a*c*I


def delta_phis(e_s, e_c, a_s=1.0):
    qs = np.sqrt(max(1.0 - e_s*e_s, 0.0))
    qc = np.sqrt(max(1.0 - e_c*e_c, 0.0))
    c_s = qs*a_s
    a_c = CHI*a_s
    c_c = CHI*qc*a_s
    V_s = (4/3)*np.pi*qs*a_s**3
    V_c = (4/3)*np.pi*a_c*a_c*c_c
    rm = M/((RATIO-1)*V_c + V_s)
    rc = RATIO*rm

    def T(x, z):
        p = phi_unit(x, z, a_c, c_c)
        return rc*p + rm*(phi_unit(x, z, a_s, c_s) - p)

    return (T(a_s, 0.0) - T(0.0, c_s),
            T(a_c, 0.0) - T(0.0, c_c), rm, rc)


print('[1] F(e_c) sign scan at e_s = 0.798')
for ec in (0.10, 0.30, 0.50, 0.65, 0.75, 0.80, 0.90):
    dPs, dPc, _, _ = delta_phis(0.79805, ec)
    print(f"  e_c={ec:.2f}  F = {dPc-CHI**2*dPs:+.4e}   (dPs={dPs:.4e} CHI2*dPs={CHI**2*dPs:.4e})")

print('[2] solve e_c per e_s, get Omega(e_s)')


def solve_ec(e_s, lo=1e-4, hi=0.985):
    def F(ec):
        dPs, dPc, _, _ = delta_phis(e_s, ec)
        return dPc - CHI**2*dPs
    Flo, Fhi = F(lo), F(hi)
    if Flo*Fhi > 0:
        return None
    for _ in range(70):
        mid = 0.5*(lo+hi)
        if F(lo)*F(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5*(lo+hi)


es_list = np.linspace(0.45, 0.965, 53)
rows = []
print('   e_s     e_c      Omega(rad/s)   P(h)     f_s     f_c')
for es in es_list:
    ec = solve_ec(es)
    if ec is None:
        print(f"  {es:.4f}   no root")
        continue
    dPs, dPc, rm, rc = delta_phis(es, ec)
    a_s = R*(1.0 - es*es)**(-1.0/6.0)   # volume conservation, NOT mass
    Om = np.sqrt(2*dPs/a_s**3)
    rows.append((es, ec, Om, 2*np.pi/Om/3600, 1-np.sqrt(1-es*es), 1-np.sqrt(1-ec*ec)))
    print(f"  {es:.4f}  {ec:.4f}   {Om:.5e}   {2*np.pi/Om/3600:.4f}  {1-np.sqrt(1-es*es):.4f}  {1-np.sqrt(1-ec*ec):.4f}")

rows = np.array([r[:4] for r in rows])
i = int(np.argmax(rows[:, 2]))
print(f"[3] Omega_max at e_s={rows[i,0]:.4f}, e_c={rows[i,1]:.4f}: "
      f"Om={rows[i,2]:.4e} P_break={rows[i,3]:.3f} h")
# parabola refinement on the three best points
if 0 < i < len(rows)-1:
    xs, ys = rows[i-1:i+2, 0], rows[i-1:i+2, 2]
    co = np.polyfit(xs, ys, 2)
    xv = -co[1]/(2*co[0])
    print(f"    refined e_s*={xv:.4f} Om*={np.polyval(co, xv):.4e} P*={2*np.pi/np.polyval(co, xv)/3600:.4f} h")
print(f"[4] elapsed {time.time()-t0:.1f}s")
