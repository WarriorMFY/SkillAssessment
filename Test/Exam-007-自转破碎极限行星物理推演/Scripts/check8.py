"""Surface gravity of the self-consistent two-layer solution at P = 2.70 h.
Compares with the uniform-ellipsoid table in section 4 (g_eq = 6.01 m/s2).
"""
import numpy as np

G = 6.67430e-11
M = 5.9722e24
R = 6.371e6
CHI = 0.55
RATIO = 2.2
NGL = 160
P = 2.70*3600.0
OM = 2*np.pi/P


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


def fields(e_s, e_c):
    qs = np.sqrt(1-e_s*e_s)
    qc = np.sqrt(1-e_c*e_c)
    a_s = R*(1-e_s*e_s)**(-1/6.)
    c_s = qs*a_s
    a_c, c_c = CHI*a_s, CHI*qc*a_s
    V_s = (4/3)*np.pi*a_s*a_s*c_s
    V_c = (4/3)*np.pi*a_c*a_c*c_c
    rm = M/((RATIO-1)*V_c + V_s)
    rc = RATIO*rm

    def T(x, z):
        p = phi_unit(x, z, a_c, c_c)
        return rc*p + rm*(phi_unit(x, z, a_s, c_s) - p)
    return T, a_s, c_s, rm, rc


def gvec(T, x, z, h):
    dx = (T(x+h, z) - T(x-h, z))/(2*h)
    dz = (T(x, z+h) - T(x, z-h))/(2*h)
    return -dx, -dz


def solve_ec(e_s):
    def F(ec):
        T, a_s, c_s, rm, rc = fields(e_s, ec)
        qc = np.sqrt(1-ec*ec)
        a_c, c_c = CHI*a_s, CHI*qc*a_s
        dPs = T(a_s, 0.0) - T(0.0, c_s)
        dPc = T(a_c, 0.0) - T(0.0, c_c)
        return dPc - CHI**2*dPs
    lo, hi = 1e-4, 0.985
    for _ in range(60):
        mid = 0.5*(lo+hi)
        if F(lo)*F(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5*(lo+hi)


def omega(e_s, e_c):
    T, a_s, c_s, rm, rc = fields(e_s, e_c)
    dPs = T(a_s, 0.0) - T(0.0, c_s)
    return np.sqrt(2*dPs/a_s**2)


for es_ in (0.50, 0.60, 0.70, 0.7225, 0.80, 0.85):
    ec_ = solve_ec(es_)
    print(f"DIAG e_s={es_:.4f} e_c={ec_:.4f} Omega={omega(es_, ec_):.5e} (check7: 4.37,5.29,6.23,6.46,7.27,7.63)e-4")

lo, hi = 0.5, 0.85
for _ in range(40):
    mid = 0.5*(lo+hi)
    if omega(mid, solve_ec(mid)) < OM:
        lo = mid
    else:
        hi = mid
e_s = 0.5*(lo+hi)
e_c = solve_ec(e_s)
T, a_s, c_s, rm, rc = fields(e_s, e_c)
h = 1e-3*a_s
gx, _ = gvec(T, a_s, 0.0, h)
gx += OM*OM*a_s
gz_eq = 0.0
_, gzp = gvec(T, 0.0, c_s, h)
print(f"e_s={e_s:.4f} e_c={e_c:.4f} a_s={a_s/1e3:.0f} km c_s={c_s/1e3:.0f} km f={1-c_s/a_s:.4f}")
print(f"g_eq  = {abs(gx):.2f} m/s2   (uniform table: 6.01)")
print(f"g_pole= {abs(gzp):.2f} m/s2   (uniform table: 9.98)")
# mid-latitude 45 deg on surface
th = np.radians(45.0)
x, z = a_s*np.sin(th), c_s*np.cos(th)
gx, gz = gvec(T, x, z, h)
gx += OM*OM*x
gz += OM*OM*z
print(f"g(45) = {np.hypot(gx,gz):.2f} m/s2   (uniform table: 8.24)")
