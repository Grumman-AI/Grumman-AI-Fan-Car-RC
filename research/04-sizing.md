# Sizing

All figures here are estimates from [tools/sizing.py](tools/sizing.py) unless marked measured. Full output is in [tools/sizing-output.txt](tools/sizing-output.txt).

## Suction target: 2x car weight, continuously

The ceiling is not the worst case. Just past vertical is, because the tires carry the weight sideways while gravity is already pulling the car off.

| Surface angle | Suction / weight needed at grip 0.9 | at grip 0.6 |
|---|---|---|
| 90 degrees (wall) | 1.11 | 1.67 |
| 120 degrees | 1.46 | 1.94 |
| 135 degrees | 1.49 | 1.89 |
| 180 degrees (ceiling) | 1.00 | 1.00 |

These are the limits for holding still, with no margin for acceleration, bumps or a weak fan. So 2x is the floor for a design target, and 3x is comfortable. The measured builds reached 2.4x and more than 3x.

## Pressure for that target

Tray of 8.25 x 11 in (0.0585 m2), as on the 4x4 build.

| Car mass | 2x weight | 3x weight |
|---|---|---|
| 3.0 kg | 4.0 inH2O | 6.1 inH2O |
| 3.86 kg, mule as it stands | 5.2 inH2O | 7.8 inH2O |
| 4.6 kg, mule plus fan system | 6.2 inH2O | 9.3 inH2O |

About 6 inH2O is measured with two 50 mm fans on 4S. **So the mule with a fan system added sits right at 2x with no margin.** Either it loses mass, gains tray area, or gets more fan. The 0.74 kg allowance for the fan system is an assumption (OQ-03).

## Leakage

At 1,500 Pa the ideal air power is small: about 45 W for a 1 mm gap around the tray, 134 W at 3 mm. Two 50 mm fans draw over 1 kW. Fan power is not the limit; the fan's pressure curve near stall, and the skirt, are.

## Fans [F2, F3]

| Fan | Measured thrust | Current | Mass |
|---|---|---|---|
| 50 mm, 4S | 0.85 kgf | 43 A | about 74 g, forum figure |
| 70 mm, 6S, one unit | 1.25 to 1.35 kgf | not recorded | 178 g (listing) |
| 70 mm, 6S, another | 2.09 kgf | 56 A | not recorded |

Vendors advertise 2.2 kgf for the 70 mm size. Units vary widely, so thrust-test before trusting any listing. No measured pressure curve was found for these fans (OQ-02).

### Axial fan or vacuum motor

From thrust and duct size, an ideal 50 mm fan moves about 0.10 m3/s with a pressure rise near 2,800 Pa (11 inH2O). That fits the measured 6 inH2O and leaves some headroom.

| Source | Flow | Skirt gap it can feed at 1,500 Pa |
|---|---|---|
| Two 50 mm fans, ideal free flow | about 0.20 m3/s | several mm, before losses |
| One Dyson motor, from 220 gf measured at 350 W [F6] | about 0.025 m3/s | about 0.8 mm |
| One handheld vacuum motor, vendor claim of 680 L/min [F7] | 0.011 m3/s | about 0.4 mm |

**Axial fans suit this job better.** Vacuum motors make far more pressure than needed and too little flow for a leaky skirt. They only win if the skirt seals to well under 1 mm.

Run time at full fan power is about 2.8 minutes from a 4S 5000 mAh pack for two 50 mm fans.

## Flips: feasible

For a 3.5 kg car leaving a ramp, thrusters only have to rotate it.

| Apex | Air time | Roll | Impulse | Gas at a poor 30 s Isp |
|---|---|---|---|---|
| 0.6 m | 0.70 s | 180 degrees | 1.7 N s | 6 g |
| 0.6 m | 0.70 s | 360 degrees | 3.5 N s | 12 g |
| 1.0 m | 0.90 s | 360 degrees | 2.7 N s | 9 g |

This uses a uniform-box roll inertia of 0.0285 kg m2, a guess until the car is weighed and swung.

What the valve has to do for a 180 degree roll from 0.6 m, one pulse to start and one to stop:

| Pulse length | Thrust per pulse |
|---|---|
| 0.05 s | 19 N |
| 0.10 s | 10 N |
| 0.20 s | 6 N |

| Orifice | Pressure | Thrust, ideal nozzle less 20 percent |
|---|---|---|
| 2.0 mm, like the cheap rocket valves | 150 psi | 3.4 N |
| 3.5 mm | 150 psi | 10.5 N |
| 1.5 mm | 800 psi | 9.5 N |

So the common 2 mm, 150 psi valve is about three times too small. Festo's MHJ10 switches in 1 ms or less but is rated 160 L/min and at most 0.6 MPa (87 psi), so it is too small as well [V1].

### Launch

| Apex | Ramp | Speed at the lip | Lands |
|---|---|---|---|
| 0.6 m | 15 degrees | 13.3 m/s (30 mph) | 9.0 m out |
| 0.6 m | 20 degrees | 10.0 m/s (22 mph) | 6.6 m out |
| 0.6 m | 30 degrees | 6.9 m/s (15 mph) | 4.2 m out |
| 1.0 m | 20 degrees | 12.9 m/s (29 mph) | 11.0 m out |

No drag, landing at launch height. Vertical impact is 3.4 m/s from 0.6 m and 4.4 m/s from 1.0 m. The speeds are ordinary for this class of truck. The ramp also adds pitch rate, which this leaves out (OQ-26).

### Flip without gas

A flywheel can roll the car by reaction. A 200 g ring of 40 mm radius needs a speed change of about 3,800 rpm for the same flip; a 100 g ring needs about 10,000 rpm. A brushless motor can plausibly do that, it is repeatable, and it removes the pressure hazard. **It can turn the car but cannot lift it, and it does not look like the real thing** (OQ-18).

## Lifting off without a ramp: hard

| Case | Thrust | Gas flow | Gas used |
|---|---|---|---|
| Hover, 3.5 kg | 34 N | about 64 g/s | all of it, quickly |
| Hop to 0.3 m at 2x weight | 69 N | 127 g/s | 22 g |
| Hop to 1.0 m at 2x weight | 69 N | 127 g/s | 41 g |
| Best on an RC car, measured [R3] | 18 N | not measured | reference |
| Best small bench thruster, claimed [R8] | 43 N | not sourced | reference |

The gas itself is not the problem: a hop needs less than 50 g. **Flow rate is.** A hop needs about 1.6 times the thrust of the best small thruster found, split across four valves that open within about 20 ms of each other, all light enough to carry.

Tank reference, ideal gas [C2]: 13 ci at 3,000 psi holds about 52 g and one listing gives 1.21 lb (0.55 kg). A 68 ci at 4,500 psi holds up to about 0.41 kg, and would hover the car for about 5 s at best.

## Electric lift: possible, but a different car

Four good 70 mm fans make about 8.4 kgf, enough to lift a 5.2 kg car with control margin. They also need about 5 kW, 224 A on 6S and 0.71 kg of fans, and empty a 5000 mAh pack in about a minute. Four poor units would only carry 3.4 kg. That is a jet drone with wheels, and it is out of scope now that the goal is a ramp flip (OQ-01).

## Floor to wall

Driving onto a curved ramp lifts the middle of the belly away from the surface.

| Ramp radius | Gap opens at mid-belly | at tray ends |
|---|---|---|
| 0.5 m | 26 mm | 6.6 mm |
| 1.0 m | 13 mm | 3.3 mm |
| 2.0 m | 6.6 mm | 1.7 mm |
| 3.0 m | 4.4 mm | 1.1 mm |

This is geometry for the Slash wheelbase with a rigid tray. The side skirts take the worst of it. Choices are a large ramp radius, a skirt with that much travel, speed to carry the car through on centripetal load, or starting the first runs already on the wall (OQ-17).

## The scale-width car

Standard 1/10 touring chassis are 255 to 260 mm in wheelbase with 190 or 200 mm bodies [C5]. The width is right and the wheelbase is about 22 to 27 mm short. A 300 mm wheelbase class also exists at 190 to 200 mm, which is 18 mm too long. So a stretched touring chassis is the likely route (OQ-14).

A 200 mm wide car leaves room for a tray of roughly 140 x 250 mm (assumption). At 2.5 kg it needs 5.6 inH2O for 2x weight, which the same fans have already shown. **It works on paper only if the car stays near 2.5 kg.**

## Ramp profile and roll timing (OQ-26, 2026-12-25)

All numbers here are **Modeled** from `research/tools/sizing.py` section 15, with assumption inputs marked **A** as in that script. Nothing here is bench-tested or track-verified.

### Short answer

A 20 to 30 degree ramp whose curved lip (circular-arc radius `R` of at least 3 m, ideally 5 m or more, reaching the lip at the exit angle) launches cleanly, and a landing surface **1.0 to 2.0 m below the launch lip**, gives enough air to roll a 180 or 360 degree flip without needing long-jump speeds. (`R` here is the radius of the curve that reaches the lip; an entry-only transition curve followed by a straight ramp gives zero pitch rate from curvature at the lip — see below.)

- **180 degree roll (Modeled):** a 30 degree ramp at **6.86 m/s (15 mph)** at the lip, reaching a 0.6 m apex above the lip, onto a landing surface **1.0 m below the lip**. Air time 0.92 s, lands **5.5 m** out horizontally from the lip. With 0.15 s spin-up and 0.15 s spin-down (so roll rate is back to zero at touchdown), each roll thrust pulse needs **5.2 N**, and the pair of start and stop pulses uses about **5.3 g** of gas total at an assumed 30 s Isp. The 5.2 N pulse force is below the modeled orifice estimate of about 10.5 N for a 3.5 mm orifice at 150 psi (ideal nozzle less 20 percent in section 13, **not** a demonstrated valve capacity; OQ-07 still needs a named valve with verified flow and response).
- **360 degree roll (Modeled):** the same 30 degree ramp at **6.86 m/s (15 mph)** and 0.6 m apex, but with the landing surface **2.0 m below the lip**. Air time 1.08 s, lands **6.4 m** out horizontally. Each pulse needs **8.7 N** (about **8.9 g** gas total for the start and stop pair), which is below the modeled orifice estimate of 10.5 N for 3.5 mm at 150 psi (ideal nozzle less 20 percent, not verified valve capacity; OQ-07 named-valve flow and response still unverified). On a level landing table at lip height (`drop = 0`), a 360 degree roll needs **14.7 N** per pulse, which is above that modeled orifice estimate.

### Model assumptions and table

Inputs (all **A**): roll inertia 0.0285 kg m2 and lever arm 0.148 m (same values as section 13); trapezoidal roll rate with 0.15 s spin-up and 0.15 s spin-down each so peak roll rate is `angle / (airtime - 0.15)` and angular velocity reaches zero at touchdown; cold gas effective Isp 30 s (same assumption as section 7). Symmetric start and stop pulses give total angular impulse `2 * I * omega` (N m s), total **linear** impulse `J = 2 * I * omega / arm` (N s) at lever arm `arm`, and gas mass `J / (Isp * g)` — this gas mass covers **both** pulses combined, not one pulse. Speed in the table is lip launch speed and `apex_h` is ballistic apex height above the lip (`v_y^2 / (2 g)`), not physical ramp height; no aerodynamic drag is included (landing on a lower surface adds hang time because the car also falls the extra drop below the lip). **Inferred (ideal coasting climb, no drive work and no drag or rolling losses):** for vertical ramp rise `h_ramp`, energy conservation gives approach speed `v_approach = sqrt(v_lip^2 + 2 * g * h_ramp)` (squared speeds combine: for `v_lip = 6.86 m/s` and a 1 m rise, `v_approach = 8.17 m/s`, not `6.86 + sqrt(2 g)`). A powered climb where the wheels drive up the ramp adds drive work and loses some energy to rolling resistance, so required approach speed differs.

| Apex above lip (m) | Ramp (deg) | Landing drop below lip (m) | Lip speed (m/s, mph) | Air time (s) | Lands out (m) | Impact speed (m/s) | 180 deg: avg / peak (deg/s), N per pulse, total gas (g) | 360 deg: avg / peak (deg/s), N per pulse, total gas (g) |
|---|---|---|---|---|---|---|---|---|
| 0.3 | 20 | 0.0 | 7.09 (16) | 0.49 | 3.3 | 7.1 | 364 / 522, 11.7 N, 11.9 g | 728 / 1044, 23.4 N, 23.9 g |
| 0.3 | 20 | 1.0 | 7.09 (16) | 0.76 | 5.1 | 8.4 | 236 / 294, 6.6 N, 6.7 g | 472 / 588, 13.2 N, 13.4 g |
| 0.6 | 20 | 0.0 | 10.03 (22) | 0.70 | 6.6 | 10.0 | 257 / 328, 7.3 N, 7.5 g | 515 / 655, 14.7 N, 15.0 g |
| 0.6 | 20 | 0.5 | 10.03 (22) | 0.82 | 7.8 | 10.5 | 219 / 267, 6.0 N, 6.1 g | 437 / 535, 12.0 N, 12.2 g |
| 0.6 | 20 | 1.0 | 10.03 (22) | 0.92 | 8.7 | 11.0 | 195 / 233, 5.2 N, 5.3 g | 391 / 467, 10.5 N, 10.7 g |
| 0.6 | 30 | 1.0 | 6.86 (15) | 0.92 | 5.5 | 8.2 | 195 / 233, 5.2 N, 5.3 g | 391 / 467, 10.5 N, 10.7 g |
| 0.6 | 20 | 2.0 | 10.03 (22) | 1.08 | 10.2 | 11.8 | 167 / 194, 4.3 N, 4.4 g | 334 / 388, 8.7 N, 8.9 g |
| 0.6 | 30 | 2.0 | 6.86 (15) | 1.08 | 6.4 | 9.3 | 167 / 194, 4.3 N, 4.4 g | 334 / 388, 8.7 N, 8.9 g |
| 1.0 | 20 | 1.0 | 12.95 (29) | 1.09 | 13.3 | 13.7 | 165 / 191, 4.3 N, 4.4 g | 330 / 383, 8.6 N, 8.7 g |

**Caveat on drops and impact (Inferred):** landing lower buys air time, but total drop from apex to floor is `landing drop + apex above lip`, so vertical impact energy rises too. The 30 degree ramp with a 2.0 m drop lands at 9.3 m/s total speed. Whether tires and suspension absorb that without bottoming out is not modeled here; it belongs to the landing survival work in OQ-28 (#31). Landing onto foam or a landing slope rather than hard concrete is a separate bench/track question and is not tested here.

### Why the ramp's pitch rate matters and throttle alone cannot roll the car

- **Unbanked ramps pitch, they do not roll; geometry of `R` matters.** For a **circular-arc lip curve of radius `R` that reaches the lip** at exit angle `alpha` (exit tangent angle = lip angle), the car rotates nose-up at lip pitch rate `v / R` (rad/s) at launch and at pitch rate `v / R` throughout the curve (arc vertical rise alone is `R * (1 - cos(alpha))`, e.g. 0.40 m for `R = 3 m` and `alpha = 30 deg`). If `R` is instead only an **entry transition curve** that blends onto a straight ramp slope, `v / R` applies only on that entry curve: the straight section has constant pitch angle and the car leaves the lip with **zero pitch rate from ramp curvature** (having rotated nose-up by roughly `alpha` during entry). A straight or unbanked ramp adds **zero** roll rate about the car's lengthwise axis at the lip. **Inferred:** a banked or twisted lip could start some roll, but it also mixes yaw and roll into the launch direction, so this table uses zero initial roll from the ramp and active thrust/flywheel to create and stop roll.
- **Model outputs (`v / R`):**

| Lip speed | Lip curve R = 1.5 m | Lip curve R = 2.0 m | Lip curve R = 3.0 m | Lip curve R = 5.0 m |
|---|---|---|---|---|
| 6.9 m/s (15 mph) | 264 deg/s (264 deg in 1 s air) | 198 deg/s | 132 deg/s | 79 deg/s |
| 10.0 m/s (22 mph) | 382 deg/s (382 deg in 1 s air) | 286 deg/s | 191 deg/s | 115 deg/s |
| 12.9 m/s (29 mph) | 493 deg/s (493 deg in 1 s air) | 370 deg/s | 246 deg/s | 148 deg/s |

- **What settles the lip curve radius (for a curve reaching the lip):** a tight 1.5 m curved lip radius at 10 m/s leaves the car pitching near 382 deg/s as it leaves the lip — more than a full end-over-end rotation in one second if uncorrected. Choosing a lip-reaching curve radius `R` of 3 to 5 m keeps initial pitch rate to 115–191 deg/s at that speed. (For an entry-only curve onto a straight slope, launch pitch rate from curvature is zero instead, and the pitch-control burden at the lip is low; `R` there mainly shapes the ramp rise and entry smoothness.) The four driven wheels can counter pitch in air by throttle blips and braking (wheel inertia acts about the left-right axle axis, which Traxxas describes as throttle-controlled rotation for backflips [J1]). **Wheel inertia about that axis cannot produce roll.** Roll must come from lateral cold-gas pulses (or a roll-axis flywheel, section 7/13), and must be stopped before touchdown.

### Checked against published jump numbers

- **Speed headroom (Claimed vendor figure vs. Modeled need):** Traxxas lists the Slash 4X4 VXL with a "60+ mph top speed" and describes throttle-controlled air rotation [J1]. The modeled roll profiles need 6.86 to 10.03 m/s (15 to 22 mph) at the lip for 0.6 m apex — a quarter to a third of that top-speed claim. Vendor top speed is on level ground with no ramp climb, so real lip speed at 15–22 mph is plausible only with enough smooth run-up (Inferred; untested here).
- **Long-jump benchmark (reported record distance, not 1/10 jump telemetry):** RC Car Action reported a 197 ft (60.0 m) RC long jump with a custom jump truck [J3]. The report gives no launch speed, ramp angle, or scale. Our calculation shows a 20 degree lip onto a level surface at lip height would need about **30.3 m/s (67.7 mph)** before drag to span 60.0 m — far faster than the 15–22 mph needed for a roll flip onto a landing 1–2 m lower. That confirms roll flips are governed by **hang time and controlled roll rate**, not long-jump distance speed.
