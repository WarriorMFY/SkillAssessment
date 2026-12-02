"""Downstream numbers for the chosen spin period."""
import numpy as np
from twolayer import G, M, R
from maclaurin import N_of, A1, shape, RHO

P = 2.70*3600.0
Om = 2*np.pi/P
N = Om**2/(np.pi*G*RHO)

def e_solve(N, lo=1e-6, hi=0.9995):
    for _ in range(300):
        mid = 0.5*(lo+hi)
        if N_of(mid) < N:
            lo = mid
        else:
            hi = mid
    return 0.5*(lo+hi)

e = e_solve(N)
a, c = shape(e)
f = 1-c/a
print(f"P={P:.0f}s={P/3600:.2f}h  Omega={Om:.5e} rad/s  N={N:.5f}  e={e:.5f}")
print(f"a={a/1e3:.1f} km  c={c/1e3:.1f} km  f={f:.4f} (1/{1/f:.2f})  a-c={(a-c)/1e3:.1f} km")
print(f"e^2/5 = J2 = {e*e/5:.5f}")
print(f"Omega*Omega_E = {Om/7.2921159e-5:.2f}")

A1v = A1(e)
A3 = 2-2*A1v
print(f"A1={A1v:.5f} A3={A3:.5f}")
ge_g = 2*np.pi*G*RHO*A1v   # per unit length -> *a
print(f"g_grav(eq)={2*np.pi*G*RHO*A1v*a:.3f}  Omega^2 a = {Om*Om*a:.3f}")

rows = []
for lat in [0, 15, 30, 45, 60, 75, 90]:
    th = np.radians(90-lat)
    x, z = a*np.sin(th), c*np.cos(th)
    gx = -2*np.pi*G*RHO*A1v*x + Om*Om*x
    gz = -2*np.pi*G*RHO*A3*z
    g = np.hypot(gx, gz)
    # normal direction
    nx, nz = x/a**2, z/c**2
    nn = np.hypot(nx, nz)
    cosang = abs(gx*nx+gz*nz)/(g*nn)
    rows.append((lat, x/1e3, z/1e3, g, g/9.80665, np.degrees(np.arccos(min(1,cosang)))))
    print(f"lat={lat:3d} x={x/1e3:7.1f} z={z/1e3:7.1f} km  g_eff={g:6.3f} m/s2 ({g/9.80665:5.3f} gE)  "
          f"angle(g,n)={np.degrees(np.arccos(min(1,cosang))):.3f} deg")

g_e = rows[0][3]; g_p = rows[-1][3]
print(f"g_p/g_e={g_p/g_e:.3f}   beta={g_p/g_e-1:.4f}")
print(f"centrifugal/gravity at eq = {Om*Om*a/(2*np.pi*G*RHO*A1v*a):.3f}")

# kinematic
print(f"\nrotation speed at eq = {Om*a/1e3:.3f} km/s")
print(f"escape at eq = {np.sqrt(2*G*M/a)/1e3:.3f} km/s ; at pole {np.sqrt(2*G*M/c)/1e3:.3f}")
print(f"orbital vel at eq surface = {np.sqrt(G*M/a)/1e3:.3f} km/s ; deficit {np.sqrt(G*M/a)-Om*a:.0f} m/s")
a_sync = (G*M*P**2/(4*np.pi**2))**(1/3)
print(f"synchronous radius = {a_sync/1e3:.0f} km = {a_sync/a:.2f} a")
print(f"geostationary altitude above eq surface = {(a_sync-a)/1e3:.0f} km")
print(f"Roche (fluid, rho_moon=3344) = {2.456*a*(RHO/3344)**(1/3)/1e3:.0f} km; Moon at 384400 km")
print(f"Moon distance in a = {384400e3/a:.1f}")
# tides
Mm = 7.342e22; d = 384400e3
at = 2*G*Mm*R/d**3
print(f"tidal accel (Earth R) = {at:.3e} m/s2")
print(f"equilibrium tide amplitude @eq = {at*a/g_e:.4f} m ; @pole {at*c/g_p:.4f} m")
print(f"crit lat semidiurnal: asin(2*Om? ) ...")
for name, w in [('semidiurnal', 2*7.2921159e-5*1.0), ('diurnal', 7.2921159e-5)]:
    s = w/(2*Om)
    print(f"  {name}: ratio w/2Om={s:.4f}  crit lat={np.degrees(np.arcsin(s)):.2f} deg" if s<1 else f"  {name}: no critical lat")
# atmosphere
print("\n--- atmosphere ---")
H0 = 8500.0
print(f"scale height eq {H0*9.80665/g_e/1e3:.2f} km, pole {H0*9.80665/g_p/1e3:.2f} km")
for lat in [0, 30, 45, 60, 90]:
    print(f"  f_cor={2*Om*np.sin(np.radians(lat)):.3e} 1/s  ({2*Om*np.sin(np.radians(lat))/1.4584e-4:.1f}x Earth)")
LR = 0.01*10e3/(2*Om*np.sin(np.radians(45)))
print(f"Rossby radius 45deg (N=0.01,H=10km) = {LR/1e3:.0f} km (Earth ~1000 km)")
beta = 2*Om*np.cos(np.radians(45))/a
for U in [10, 30, 60]:
    print(f"  Rhines scale U={U}: {np.sqrt(U/beta)/1e3:.0f} km -> jets/hemisphere ~{np.pi*a/2/np.sqrt(U/beta):.0f}")
print(f"f^-1 = {1/Om:.0f} s ; day = {P:.0f}s")
print(f"1/Omega_Earth ratio {Om/7.2921159e-5:.2f}")
