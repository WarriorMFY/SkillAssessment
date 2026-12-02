"""One-shot reproduction of every number quoted in the delivered report.
Run:  python verify_report.py
Each line prints the recomputed value next to the report value.
"""
import numpy as np
from gravgrid import integrals, RHO, G, M, R

P = 2.70*3600.0
OM = 2*np.pi/P
a = 7.543e6
c = 4.545e6


def N_of(e):
    return 2*np.sqrt(1-e*e)*(3-2*e*e)*np.arcsin(e)/e**3-6*(1-e*e)/e**2


print('='*66)
print('[1] break-up limit  (Maclaurin Omega-max)')
es = np.linspace(0.5, 0.99, 4901)
i = int(np.argmax([N_of(e) for e in es]))
lo, hi = es[i-1], es[i+1]
for _ in range(160):
    m1, m2 = lo+(hi-lo)*0.382, lo+(hi-lo)*0.618
    if N_of(m1) < N_of(m2):
        lo = m1
    else:
        hi = m2
eu = 0.5*(lo+hi)
Om_max = np.sqrt(N_of(eu)*np.pi*G*RHO)
Pu = 2*np.pi/Om_max
au = R*(1-eu**2)**(-1/6.)
cu = R*(1-eu**2)**(1/3.)
print(f"  e*={eu:.4f}      report 0.930")
print(f"  Omega_max={Om_max:.4e}  report 7.2073e-4")
print(f"  P_break={Pu:.1f} s = {Pu/3600:.3f} h   report 8718 s / 2.422 h")
print(f"  a_break={au/1e3:.0f} km c={cu/1e3:.0f} km f={1-cu/au:.3f}  report 8894/3269/0.632")
print(f"  k = P/P_break = {P/Pu:.3f}        report 1.115")
TKW = OM*OM*a**3/(3*G*M*np.arcsin(0.79805)/0.79805)
print(f"  T/|W| = {TKW:.3f}                report 0.129")

print('[2] shape')
e = 0.79805
aa = R*(1-e*e)**(-1/6.)
cc = R*(1-e*e)**(1/3.)
print(f"  a={aa/1e3:.0f} c={cc/1e3:.0f} km f={1-cc/aa:.3f} J2={e*e/5:.4f}  report 7543/4545/0.397/0.1274")

print('[3] gravity table')
I1, I2 = integrals(aa, cc)
k = 2*np.pi*G*RHO*aa*aa*cc
for lat in [0, 15, 30, 45, 60, 75, 90]:
    th = np.radians(90-lat)
    x, z = aa*np.sin(th), cc*np.cos(th)
    gx = -k*I1*x+OM*OM*x
    gz = -k*I2*z
    print(f"  lat {lat:2d}: g={np.hypot(gx,gz):.3f} m/s2 ({np.hypot(gx,gz)/9.80665:.3f} gE)")
print("  report: 6.01/6.35/7.21/8.24/9.15/9.76/9.98 ; 0.613..1.017")

print('[4] equipotential audit')
A1, A3 = aa*aa*cc*I1, aa*aa*cc*I2
phi = lambda x, z: -np.pi*G*RHO*(2*aa*aa*A1+cc*cc*A3-A1*x*x-A3*z*z)
dP = phi(aa, 0)-phi(0, cc)
print(f"  dPhi={dP:.4e}  vs 0.5*Om^2*a^2={0.5*OM*OM*aa*aa:.4e}  ratio={dP/(0.5*OM*OM*aa*aa):.6f}")

print('[5] orbital / escape')
print(f"  v_rot={OM*aa/1e3:.2f} km/s  report 4.88")
print(f"  v_esc={np.sqrt(2*G*M/aa)/1e3:.2f} km/s  report 10.28")
print(f"  v_esc(rot)={np.sqrt(2*G*M/aa-(OM*aa)**2)/1e3:.2f}  report 9.05")
print(f"  v_circ={np.sqrt(G*M/aa)/1e3:.2f} km/s  report 7.27")
print(f"  gap={np.sqrt(G*M/aa)/1e3-OM*aa/1e3:.2f} km/s  report 2.39")
print(f"  r_sync={(G*M/OM**2)**(1/3)/1e3:.0f} km (alt {(G*M/OM**2)**(1/3)/1e3-aa/1e3:.0f})  report 9844/2301")

print('[6] tides')
Mm, d = 7.342e22, 3.844e8
at = 2*G*Mm*aa/d**3
zeta = 0.75*(Mm/M)*(aa/d)**3*aa
print(f"  a_tide={at:.2e} m/s2  zeta_std={zeta:.2f} m  report 1.30e-6 / 0.53 m")
n = 2*np.pi/(27.32*86400)
print(f"  diurnal crit lat = {np.degrees(np.arcsin((OM-n)/(2*OM))):.1f} deg  report 30")
print(f"  semidiurnal sigma/(2Om) = {2*(OM-n)/(2*OM):.4f}  -> no critical latitude")

print('[7] atmosphere')
print(f"  f(45)={2*OM*np.sin(np.pi/4):.2e} 1/s  f^-1={1/(2*OM*np.sin(np.pi/4)):.0f} s  report 9.14e-4 / 1094")
print(f"  H_eq={287*320/6.011/1e3:.1f} km  H_pole={287*230/9.975/1e3:.1f} km  report 15.3/6.6")
print(f"  L_R={0.01*10e3/(2*OM*np.sin(np.pi/4))/1e3:.0f} km  report 109")
print(f"  delta_T={np.sqrt(2*1.4e-7/OM)*100:.1f} cm  report 2.1")

print('[8] stress / relaxation')
print(f"  sigma={RHO*6.011*aa*0.397:.2e} Pa  report ~1.0e11")
print(f"  tau={1e21/(RHO*8.5*aa)/3.156e7:.0f} yr  report 83")
print('[9] atmosphere mass')
print(f"  p_surf = {5.148e18*6.011/(4*np.pi*aa*aa)/101325:.2f} atm  report 0.43")
print('='*66)
