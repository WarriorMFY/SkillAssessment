"""Audit #1: is the e=0.798 spheroid really an equipotential?
Delta Phi_grav(equator - pole) must equal -0.5*Om^2*a^2.
Audit #2: equipotential condition in *coefficient* form (numerically stable).
"""
import numpy as np
from gravgrid import integrals, N_of, shape, R, RHO, G, M

OM = 2*np.pi/(2.70*3600.0)
e = 0.79805


def axes0(e_, R0):
    return R0*(1-e_*e_)**(-1/6.), R0*(1-e_*e_)**(1/3.)


def Acoef(e_, R0=R):
    a, c = axes0(e_, R0)
    I1, I2 = integrals(a, c)
    return a, c, a*a*c*I1, a*a*c*I2   # A1=a^2 c I1, A3=a^2 c I2 ; 2A1+A3=2


def phi_int(a, c, A1, A3, x, z):
    return -np.pi*G*RHO*(2*a*a*A1 + c*c*A3 - A1*x*x - A3*z*z)


a, c, A1, A3 = Acoef(e)
print(f"a={a/1e3:.2f} km c={c/1e3:.2f} km  A1={A1:.6f} A3={A3:.6f} 2A1+A3={2*A1+A3:.6f}")
dP = phi_int(a, c, A1, A3, a, 0) - phi_int(a, c, A1, A3, 0, c)
print(f"Delta Phi_grav = {dP:.6e} m2/s2")
print(f"-0.5 Om^2 a^2  = {-0.5*OM*OM*a*a:.6e} m2/s2")
print(f"ratio = {dP/(-0.5*OM*OM*a*a):.9f}")
print(f"eq check: A1*a^2 vs A3*c^2 -> {A1*a*a:.4e} {A3*c*c:.4e}")

# --- two-layer, coefficient form -------------------------------------------
RHO_MEAN = M/(4/3*np.pi*R**3)
RC0 = 3.480e6          # core radius (Earth-like outer/inner-core bundle)
MCF0 = 0.325           # core mass fraction
print(f"rho_mean={RHO_MEAN:.1f}")


def resid2(v, om, rc, rm, ac0=RC0):
    ec, es = v
    ac, cc, A1c, A3c = Acoef(ec, RC0)
    as_, cs, A1s, A3s = Acoef(es, R)
    k1 = np.pi*G*(rm*A1s + (rc-rm)*A1c)
    k3 = np.pi*G*(rm*A3s + (rc-rm)*A3c)
    r1 = ((k1-0.5*om*om)*ac*ac - k3*cc*cc)/(k3*cc*cc)
    r2 = ((k1-0.5*om*om)*as_*as_ - k3*cs*cs)/(k3*cs*cs)
    return np.array([r1, r2])


def solve2(om, guess, rc, rm, ac0=RC0, tol=1e-12):
    v = np.array(guess, float)
    for _ in range(80):
        f0 = resid2(v, om, rc, rm, ac0)
        if np.max(np.abs(f0)) < tol:
            break
        J = np.zeros((2, 2))
        for j in range(2):
            dv = np.zeros(2); dv[j] = 4e-6
            J[:, j] = (resid2(v+dv, om, rc, rm, ac0)-resid2(v-dv, om, rc, rm, ac0))/8e-6
        try:
            st = np.linalg.solve(J, -f0)
        except np.linalg.LinAlgError:
            return v, 9.9
        lam = 1.0
        for _ in range(40):
            if np.max(np.abs(resid2(v+lam*st, om, rc, rm, ac0))) < np.max(np.abs(f0)):
                break
            lam *= 0.5
        v = np.clip(v+lam*st, 1e-8, 0.97)
    return v, float(np.max(np.abs(resid2(v, om, rc, rm, ac0))))


# validation: degenerate case rc = rm must reproduce the Maclaurin e(P)
print("\n[degenerate single-layer check]")
v = np.array([0.6, 0.6])
v, r = solve2(OM, v, RHO_MEAN, RHO_MEAN)
print(f"  solved e={v[1]:.6f} vs Maclaurin {e:.6f}  resid={r:.2e}")

# Earth spin, two-layer PREM-ish: core radius 3480 km, core mass frac 0.325
RC, MCF = RC0, MCF0
VC = 4/3*np.pi*RC**3
RCORE = MCF*M/VC
RMANT = (M-MCF*M)/(4/3*np.pi*R**3-VC)
print(f"\n[Earth] rho_c={RCORE:.0f} rho_m={RMANT:.0f}")
omE = 2*np.pi/86164.0
v = np.array([0.3, 0.3])
for om_ in np.linspace(omE/300, omE, 30):
    v, r = solve2(om_, v, RCORE, RMANT)
a1_, c1_ = axes0(v[1], R); a0_, c0_ = axes0(v[0], RC0)
print(f"  f_surf={1-c1_/a1_:.6f} (1/{1/(1-c1_/a1_):.0f})  resid={r:.1e}")
print(f"  f_core={1-c0_/a0_:.6f} (real PREM ~0.002)")

print("\n[target P=2.70 h]")
v2 = v.copy()
for om_ in np.linspace(omE, OM, 60):
    v2, r = solve2(om_, v2, RCORE, RMANT)
print(f"  e_core={v2[0]:.5f} e_surf={v2[1]:.5f} resid={r:.1e}")
ac, cc = axes0(v2[0], RC0); as_, cs = axes0(v2[1], R)
print(f"  surface a={as_/1e3:.1f} c={cs/1e3:.1f} km f={1-cs/as_:.4f} (1/{1/(1-cs/as_):.1f})")
print(f"  core    a={ac/1e3:.1f} c={cc/1e3:.1f} km f_c={1-cc/ac:.4f}")
_ = Acoef  # keep linters quiet

# surface gravity of the layered model, exact-form gradient
ec, es = v2
acx, ccx, A1c, A3c = Acoef(ec, RC0)
asx, csx, A1s, A3s = Acoef(es, R)
dk = 2*np.pi*G*(RCORE-RMANT)
km = 2*np.pi*G*RMANT
print("\n  lat   g(m/s2)   g/gE     dev(deg)   g_p/g_e")
ge = gp = 0
for lat in [0, 15, 30, 45, 60, 75, 90]:
    th = np.radians(90-lat)
    x, z = asx*np.sin(th), csx*np.cos(th)
    gx = -(km*A1s*x + dk*A1c*x) + OM*OM*x
    gz = -(km*A3s*z + dk*A3c*z)
    g = np.hypot(gx, gz)
    nx, nz = x/asx**2, z/csx**2
    nn = np.hypot(nx, nz)
    dev = np.degrees(np.arccos(min(1.0, abs(gx*nx+gz*nz)/(g*nn))))
    if lat == 0:
        ge = g
    if lat == 90:
        gp = g
    print(f"  {lat:3d}  {g:8.4f}  {g/9.80665:7.4f}   {dev:9.2e}")
print(f"  g_p/g_e = {gp/ge:.4f}   (uniform: 1.660)")
