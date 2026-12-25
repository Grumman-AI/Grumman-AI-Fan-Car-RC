#!/usr/bin/env python3
"""First-order sizing for the 1/10 fan car. Standard library only: python3 sizing.py
All outputs are estimates. Inputs marked M are measured by a cited source, A are assumptions."""
import math

G = 9.80665
RHO = 1.20
PSI = 6894.76
INH2O = 249.089
IN = 0.0254

SLASH_KG = 3.86            # M  owner's GerdsenAI-Slash repo, 8.5 lb
A_EAH = 90.75 * IN**2      # M  undertray, 4WD Slash fan car (8.25 x 11 in)
P_EAH = 6 * INH2O          # M  same build, two 50 mm EDFs on 4S
MU = 0.90                  # A  value used in the owner's Slash TODO


def head(t):
    print("\n## " + t)


def suction():
    head("1. Plenum pressure needed (Pa / inH2O), by car mass and suction-to-weight ratio")
    print("area = %.4f m2 (%.1f in2)" % (A_EAH, A_EAH / IN**2))
    print("mass_kg  ratio  Pa    inH2O")
    for m in (3.0, 3.86, 4.6, 5.5):
        for r in (1.5, 2.0, 3.0):
            p = r * m * G / A_EAH
            print("%5.2f    %.1f   %5.0f  %4.1f" % (m, r, p, p / INH2O))
    f = P_EAH * A_EAH
    print("check: 6 inH2O on this area = %.1f N = %.1f lbf (source says 19 lbf)" % (f, f / 4.448))


def wall():
    head("2. Suction ratio needed by surface angle, tyres only (steady, no acceleration)")
    print("grip must carry the along-surface weight: mu*(S + W cos a) >= W sin a")
    for a in (90, 120, 135, 150, 180):
        r = math.radians(a)
        for mu in (0.6, 0.9):
            s = max(math.sin(r) / mu - math.cos(r), -math.cos(r))
            print("angle %3d deg  mu %.1f  S/W >= %.2f" % (a, mu, s))
    worst = max(((math.sin(math.radians(a)) / 0.6 - math.cos(math.radians(a))), a) for a in range(0, 181))
    print("worst case at mu 0.6: S/W %.2f at %d deg" % worst)


def leakage():
    head("3. Leak flow and ideal air power against skirt gap")
    per = 2 * (8.25 + 11) * IN
    cd = 0.61
    for p in (1000, 1500, 2000):
        v = math.sqrt(2 * p / RHO)
        for gap in (0.5, 1.0, 2.0, 3.0):
            q = cd * per * gap / 1000 * v
            print("%4d Pa  gap %.1f mm  Q %.4f m3/s (%3.0f CFM)  ideal air power %4.0f W"
                  % (p, gap, q, q * 2118.88, q * p))


def fans():
    head("4. Fan-loss reaction time")
    for v in (5, 10):
        print("at %d m/s the car travels %.1f m in 0.2 s" % (v, v * 0.2))
    for h in (0.3, 1.0, 2.4):
        print("inverted fall from %.1f m: %.2f s, impact %.1f m/s" % (h, math.sqrt(2 * h / G), math.sqrt(2 * G * h)))


def flight():
    head("5. Gas needed: hover, or a ballistic hop")
    for gas, isp in (("air/N2 ideal-ish", 55), ("RC CO2, builder's calculation", 5.7 * 4.448 / (0.040 * G))):
        for m in (3.0, 4.0):
            mdot = m * G / (isp * G)
            print("%-30s Isp %3.0f s  %.1f kg car: hover burns %3.0f g/s" % (gas, isp, m, mdot * 1000))
    print("tank contents (ideal gas, 293 K; real air at 4500 psi holds less)")
    for ci, psi in ((13, 3000), (48, 3000), (68, 4500)):
        vol = ci * IN**3
        mass = (psi * PSI) * vol / (287.05 * 293)
        use = mass * (1 - 850 / psi)
        t = use * 55 * G / (3.5 * G)
        print("%2d ci / %d psi: %.2f L, %3.0f g total, %3.0f g above 850 psi, hovers 3.5 kg for %.1f s"
              % (ci, psi, vol * 1000, mass * 1000, use * 1000, t))


def edf_lift():
    head("6. EDF lift alternative")
    print("60 pct margin rule used: thrust / weight >= 1.6 for control")
    for n, thrust, amp, kg, v, label in (
            (4, 1.35, 60, 0.178, 22.2, "70 mm 6S, low measured"),
            (4, 2.09, 56, 0.178, 22.2, "70 mm 6S, good measured"),
            (4, 0.85, 43, 0.074, 14.8, "50 mm 4S measured"),
            (6, 0.85, 43, 0.074, 14.8, "50 mm 4S measured")):
        tot = n * thrust
        print("%dx %-24s total %.1f kgf, fans %.2f kg, %3d A, %4.1f kW, max car mass at 1.6: %.1f kg"
              % (n, label, tot, n * kg, n * amp, n * amp * v / 1000, tot / 1.6))


def flip():
    head("7. Roll impulse for a mid-air flip")
    m, w, h = 3.5, 0.296, 0.10
    inertia = m * (w**2 + h**2) / 12
    print("roll inertia, uniform box: %.4f kg m2" % inertia)
    for hop in (0.3, 0.6, 1.0):
        t = 2 * math.sqrt(2 * hop / G)
        for ang in (180, 360):
            rate = math.radians(ang) / t
            j = 2 * inertia * rate / (w / 2)     # spin up, then stop
            print("hop %.1f m, air %.2f s, %d deg: %4.0f deg/s, impulse %.1f N s, gas at Isp 30 s %3.0f g"
                  % (hop, t, ang, math.degrees(rate), j, j / (30 * G) * 1000))


def hop():
    head("7b. Straight-up hop on gas, no ramp (gravity loss included)")
    m, isp = 3.5, 55
    for tw in (1.5, 2.0, 3.0):
        for h in (0.3, 1.0):
            # burn at constant thrust, then coast to apex h; total rise = h
            a = (tw - 1) * G
            tb = math.sqrt(2 * h / (a * (1 + a / G)))
            thrust = tw * m * G
            gas = thrust * tb / (isp * G)
            print("T/W %.1f (%3.0f N), apex %.1f m: burn %.2f s, impulse %4.1f N s, gas %3.0f g, flow %3.0f g/s"
                  % (tw, thrust, h, tb, thrust * tb, gas * 1000, gas / tb * 1000))
    print("best RC cold-gas rig found, measured: just under 4 lbf = %.0f N" % (4 * 4.448))


def variant():
    head("9. Slash mule against a scale-width car")
    print("Roadster wheelbase 2825 / width 2000 mm: at 1/10 = 282 x 200 mm")
    print("Slash 4x4 wheelbase 324, width 296 mm: equals 1/%.1f by wheelbase, 1/%.1f by width" % (2825 / 324, 2000 / 296))
    a = 0.140 * 0.250          # A  tray that fits between narrow wheels on a 200 mm car
    for m in (2.0, 2.5, 3.0):
        p = 2 * m * G / a
        print("scale car %.1f kg, tray 140 x 250 mm, S/W 2.0: %4.0f Pa = %.1f inH2O" % (m, p, p / INH2O))


def battery():
    head("10. Fan run time")
    for label, amps, ah in (("2x 50 mm at 43 A, 4S 5000 mAh", 86, 5.0), ("4x 70 mm at 56 A, 6S 5000 mAh", 224, 5.0)):
        print("%s: %.1f min at full power using 80 pct of the pack" % (label, ah * .8 / amps * 60))


def scaling():
    head("8. What scales and what does not")
    m = 1700
    print("1/10 geometric mass of a 1,700 kg car: %.1f kg" % (m / 1000))
    print("full size suction dP for 2 g on 1,700 kg over 4 m2: %.0f Pa" % (2 * m * G / 4))
    print("4,700 kg over 4 m2: %.0f Pa (%.2f atm)" % (4700 * G / 4, 4700 * G / 4 / 101325))
    print("Froude time scale 1/10: %.2f, so a 4 s full-size flight looks like %.1f s" % (math.sqrt(.1), 4 * math.sqrt(.1)))


for f in (suction, wall, leakage, fans, flight, edf_lift, flip, hop, scaling, variant, battery):
    f()
