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
    print("best on an RC car, measured: just under 4 lbf = %.0f N; best small bench thruster, claimed: 9.6 lbf = %.0f N" % (4 * 4.448, 9.6 * 4.448))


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


def fan_capability():
    head("11. What a ducted fan can do, from its free-air thrust")
    print("v = sqrt(F / (rho A)), pressure rise near 0.5 rho v^2. Ideal, unchoked duct, hub about half the bore (A)")
    for name, kgf, bore, hub in (("50 mm 4S", 0.85, .050, .025), ("70 mm 6S", 2.09, .070, .033)):
        area = math.pi / 4 * (bore**2 - hub**2)
        v = math.sqrt(kgf * G / (RHO * area))
        dp = 0.5 * RHO * v * v
        print("%s: %.0f m/s, %.3f m3/s (%.0f CFM), about %.0f Pa (%.1f inH2O)"
              % (name, v, v * area, v * area * 2118.88, dp, dp / INH2O))
    a = math.pi / 4 * 0.021**2
    v = math.sqrt(0.220 * G / (RHO * a))
    print("Dyson motor at 220 gf through a 21 mm outlet: %.0f m/s, %.4f m3/s (%.0f CFM), 350 W" % (v, v * a, v * a * 2118.88))
    q = 680 / 60000
    per = 2 * (8.25 + 11) * IN
    leak = 0.61 * per * math.sqrt(2 * 1500 / RHO)
    print("that Dyson flow feeds a %.2f mm gap at 1500 Pa" % (v * a / leak * 1000))
    gap = q / leak * 1000
    print("handheld vacuum motor, vendor claim 680 L/min: %.4f m3/s, feeds a %.2f mm gap at 1500 Pa" % (q, gap))


def transition():
    head("12. Gap that opens under the tray while driving from floor to wall")
    print("Slash wheelbase 324 mm; mid-belly gap = L^2 / 8R, tray corner gap = (L^2/4 - x^2) / 2R, x = 140 mm")
    for r in (0.5, 1.0, 2.0, 3.0):
        print("ramp radius %.1f m: middle opens %4.1f mm, tray ends %3.1f mm"
              % (r, .324**2 / 8 / r * 1000, (.162**2 - .140**2) / 2 / r * 1000))


def valve():
    head("13. Valve and flywheel for a 180 degree roll from a 0.6 m apex")
    inertia, arm = 0.0285, 0.148
    t = 2 * math.sqrt(2 * 0.6 / G)
    h = inertia * math.pi / t
    for pulse in (0.05, 0.10, 0.20):
        rate = math.pi / (t - pulse)
        print("two %.2f s pulses (start, stop): %.1f N each" % (pulse, inertia * rate / arm / pulse))
    for psi, d in ((150, 2.0), (150, 3.5), (800, 1.5)):
        p = (psi + 14.7) * PSI
        print("%.1f mm hole at %d psi: about %.1f N" % (d, psi, 1.2 * 0.8 * p * math.pi / 4 * (d / 1000)**2))
    for m, r in ((0.10, .035), (0.20, .040)):
        w = h / (m * r * r)
        print("flywheel ring %3.0f g, %2.0f mm radius: %5.0f rpm holds the same roll momentum" % (m * 1000, r * 1000, w * 60 / 2 / math.pi))


def launch():
    head("14. Ramp launch for a given apex, no drag, landing at launch height")
    for h in (0.6, 1.0):
        vy = math.sqrt(2 * G * h)
        for deg in (15, 20, 30):
            v = vy / math.sin(math.radians(deg))
            print("apex %.1f m, ramp %d deg: %.1f m/s (%.0f mph), lands %.1f m out, vertical impact %.1f m/s"
                  % (h, deg, v, v * 2.237, 2 * vy * v * math.cos(math.radians(deg)) / G, vy))


def scaling():
    head("8. What scales and what does not")
    m = 1700
    print("1/10 geometric mass of a 1,700 kg car: %.1f kg" % (m / 1000))
    print("full size suction dP for 2 g on 1,700 kg over 4 m2: %.0f Pa" % (2 * m * G / 4))
    print("4,700 kg over 4 m2: %.0f Pa (%.2f atm)" % (4700 * G / 4, 4700 * G / 4 / 101325))
    print("Froude time scale 1/10: %.2f, so a 4 s full-size flight looks like %.1f s" % (math.sqrt(.1), 4 * math.sqrt(.1)))


def ramp_roll():
    head("15. Ramp profile and 180/360 deg roll with de-spin before landing (OQ-26)")
    inertia, arm, isp = 0.0285, 0.148, 30.0   # A same roll inertia/arm as section 13; cold gas Isp 30 s assumption as in section 7
    ta = 0.15                               # A spin-up and spin-down duration each (trapezoidal roll profile)
    print("roll inertia %.4f kg m2, lever arm %.3f m (A, section 13); %.2f s spin-up and %.2f s spin-down each, angular rate zero at touchdown; Isp %.0f s (A)"
          % (inertia, arm, ta, ta, isp))
    print("drop is landing surface height below the launch lip (0 = level table as section 14). apex_h is ballistic apex height above lip. Force is N per effective thrust pulse; gas_g is total gas for BOTH start and stop pulses.")
    print("apex_h ramp_deg drop_m speed_m_s mph airtime_s lands_m v_impact | 180: avg peak deg/s force_N gas_g_total | 360: avg peak deg/s force_N gas_g_total")
    for h, deg, drop in ((0.3, 20, 0.0), (0.3, 20, 1.0), (0.6, 20, 0.0), (0.6, 20, 0.5), (0.6, 20, 1.0), (0.6, 30, 1.0), (0.6, 20, 2.0), (0.6, 30, 2.0), (1.0, 20, 1.0)):
        vy = math.sqrt(2 * G * h)
        v = vy / math.sin(math.radians(deg))
        vx = v * math.cos(math.radians(deg))
        td = (-vy + math.sqrt(vy * vy + 2 * G * drop)) / G
        t_air = 2 * vy / G + td
        dist = vx * t_air
        vimp = math.sqrt(vx * vx + (vy + G * td) ** 2)
        out = []
        for ang in (180, 360):
            avg = ang / t_air
            omega = math.radians(ang) / (t_air - ta)
            j_tot = 2 * inertia * omega / arm   # angular impulse (N m s) / lever arm (m) = linear impulse (N s) for start + stop
            force = inertia * omega / (arm * ta)
            gas_g = j_tot / (isp * G) * 1000
            out.append("%4.0f %5.0f %5.1f %5.1f" % (avg, math.degrees(omega), force, gas_g))
        print("%.1f %8d %6.1f %9.2f %3.0f %9.2f %7.1f %8.1f | %s | %s"
              % (h, deg, drop, v, v * 2.237, t_air, dist, vimp, out[0], out[1]))

    head("15b. Curved lip pitch rate (end-over-end, not roll), lip pitch rate = v / R for a curve that reaches the lip")
    print("lip pitch rate for a circular-arc lip curve of radius R reaching the lip at speed v; an entry-only curve followed by a straight ramp gives zero pitch rate from curvature at the lip; unbanked ramps add zero roll rate")
    for v in (6.9, 10.0, 12.9):
        row = []
        for r in (1.5, 2.0, 3.0, 5.0):
            w = v / r
            row.append("R=%.1f m: %4.0f deg/s (%3.0f deg in 1 s air)" % (r, math.degrees(w), math.degrees(w)))
        print("v=%.1f m/s: " % v + "; ".join(row))

    d_rec = 197 * 0.3048
    deg = math.radians(20)
    v_rec = math.sqrt(d_rec * G / math.sin(2 * deg))
    print("197 ft (%.1f m) reported RC long jump [J3]: on a 20 deg lip onto a level table at lip height it needs %.1f m/s (%.1f mph), before drag"
          % (d_rec, v_rec, v_rec * 2.237))


for f in (suction, wall, leakage, fans, flight, edf_lift, flip, hop, scaling, variant, battery, fan_capability, transition, valve, launch, ramp_roll):
    f()
