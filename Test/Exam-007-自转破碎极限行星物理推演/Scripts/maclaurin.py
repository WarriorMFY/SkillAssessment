"""Maclaurin-spheroid backbone (closed form, exact for a homogeneous fluid).
Everything in SI.  Outputs the numbers used in the report."""
import numpy as np
from twolayer import G, M, R

RHO = M/(4/3*np.pi*R**3)
print(f"rho_mean = {RHO:.1f} kg/m3   GM = {G*M:.6e}")

def e_from_N(N, lo=1e-6, hi=0.9999):
    def f(e):
        return (2*np.sqrt(1-e*e)*(3-2*e*e)*np.arcsin(np.clip(e,0,1))/e**3
                - 6*(1-e*e)/e**2) - N
    for _ in range(200):
        mid = 0.5*(lo+hi)
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    return 0.5*(lo+hi)

def N_of(e):
    return 2*np.sqrt(1-e*e)*(3-2*e*e)*np.arcsin(e)/e**3-6*(1-e*e)/e**2

def A1(e):
    return (1-e*e)/e**3*(np.arcsin(e)-e*np.sqrt(1-e*e))

def shape(e):
    a = R*(1-e*e)**(-1/6.0)
    c = R*(1-e*e)**(1/3.0)
    return a, c

def g_eq(e):
    a, c = shape(e)
    return 2*np.pi*G*RHO*A1(e)*a - (N_of(e)*np.pi*G*RHO)*a

def g_eq_grav(e):
    a, c = shape(e)
    return 2*np.pi*G*RHO*A1(e)*a

def g_pole(e):
    a, c = shape(e)
    return 2*np.pi*G*RHO*(2-2*A1(e))*c

# ---- 1) maximum of Omega (turning point) ----
es = np.linspace(0.5, 0.999, 4000)
Ns = np.array([N_of(x) for x in es])
k = np.argmax(Ns)
emax, Nmax = es[k], Ns[k]
print(f"\n[turning point] e={emax:.4f}  N=Omega^2/(pi G rho)={Nmax:.5f}")
Om_max = np.sqrt(Nmax*np.pi*G*RHO)
P_max = 2*np.pi/Om_max
a_e, c_e = shape(emax)
print(f"  Omega_max={Om_max:.6e} rad/s  P={P_max:.1f} s = {P_max/3600:.3f} h")
print(f"  a={a_e/1e3:.1f} km c={c_e/1e3:.1f} km  f={1-c_e/a_e:.4f}")

# ---- 2) mass shedding: g_eff,equator = 0 ----
def shed(e):
    a, _ = shape(e)
    return 2*np.pi*G*RHO*A1(e) - N_of(e)*np.pi*G*RHO   # g_grav/a  - Om^2
lo, hi = 1e-4, 0.99
for _ in range(200):
    mid = 0.5*(lo+hi)
    if shed(mid) > 0:
        lo = mid
    else:
        hi = mid
e_sh = 0.5*(lo+hi)
a_sh, c_sh = shape(e_sh)
Om_sh = np.sqrt(N_of(e_sh)*np.pi*G*RHO)
P_sh = 2*np.pi/Om_sh
m_sh = Om_sh**2*a_sh**3/(G*M)
print(f"\n[mass shedding] e={e_sh:.4f} N={N_of(e_sh):.5f} P={P_sh:.1f}s={P_sh/3600:.3f}h")
print(f"  a={a_sh/1e3:.1f} km c={c_sh/1e3:.1f} km f={1-c_sh/a_sh:.4f} m=Om2a3/GM={m_sh:.3f}")
print(f"  v_eq(rot)={Om_sh*a_sh/1e3:.2f} km/s  v_esc(eq)={np.sqrt(2*G*M/a_sh)/1e3:.2f} km/s")
print(f"  g_eq={g_eq(e_sh):.3e} (should be 0)")

# ---- 3) Keplerian spherical reference ----
print(f"\n[spherical Kepler] P=2pi sqrt(R^3/GM)={2*np.pi*np.sqrt(R**3/(G*M)):.1f}s "
      f"= {2*np.pi*np.sqrt(R**3/(G*M))/3600:.3f}h")

np.save('backbone.npy', np.array([e_sh, N_of(e_sh), P_sh]))
