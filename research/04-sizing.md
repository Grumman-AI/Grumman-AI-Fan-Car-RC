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
