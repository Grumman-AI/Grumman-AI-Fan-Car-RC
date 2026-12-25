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

Vendors advertise 2.2 kgf for the 70 mm size. Units vary widely, so thrust-test before trusting any listing. Free-air thrust also does not predict plenum pressure; no pressure curve was found for these fans (OQ-02).

Run time at full fan power is about 2.8 minutes from a 4S 5000 mAh pack for two 50 mm fans.

## Flips: feasible

For a 3.5 kg car leaving a ramp, thrusters only have to rotate it.

| Apex | Air time | Roll | Impulse | Gas at a poor 30 s Isp |
|---|---|---|---|---|
| 0.6 m | 0.70 s | 180 degrees | 1.7 N s | 6 g |
| 0.6 m | 0.70 s | 360 degrees | 3.5 N s | 12 g |
| 1.0 m | 0.90 s | 360 degrees | 2.7 N s | 9 g |

This uses a uniform-box roll inertia of 0.0285 kg m2. A few newton seconds is within reach of a small CO2 or air system. The unknown is whether a valve can deliver and stop it in about 0.1 s (OQ-07).

## Lifting off without a ramp: hard

| Case | Thrust | Gas flow | Gas used |
|---|---|---|---|
| Hover, 3.5 kg | 34 N | about 64 g/s | all of it, quickly |
| Hop to 0.3 m at 2x weight | 69 N | 127 g/s | 22 g |
| Hop to 1.0 m at 2x weight | 69 N | 127 g/s | 41 g |
| Best RC rig found, measured [R3] | 18 N | not measured | reference |

The gas itself is not the problem: a hop needs less than 50 g. **Flow rate is.** The mule needs roughly twice the thrust of the best RC rig just to hover and four times to hop, through valves light enough to carry.

Tank reference, ideal gas [C2]: 13 ci at 3,000 psi holds about 52 g and one listing gives 1.21 lb (0.55 kg). A 68 ci at 4,500 psi holds up to about 0.41 kg, and would hover the car for about 5 s at best.

## Electric lift: possible, but a different car

Four good 70 mm fans make about 8.4 kgf, enough to lift a 5.2 kg car with control margin. They also need about 5 kW, 224 A on 6S and 0.71 kg of fans, and empty a 5000 mAh pack in about a minute. Four poor units would only carry 3.4 kg. That is a jet drone with wheels, which may be fine, but it is a choice for the owner (OQ-01).

## The scale-width car

A 200 mm wide car leaves room for a tray of roughly 140 x 250 mm (assumption). At 2.5 kg it needs 5.6 inH2O for 2x weight, which the same fans have already shown. **It works on paper only if the car stays near 2.5 kg.**
