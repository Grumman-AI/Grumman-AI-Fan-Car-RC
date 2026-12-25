# Prior art at RC scale

Source keys such as [R1] point to [SOURCES.md](SOURCES.md).

## Suction

### Engineering After Hours, Slash 2WD, January 2021: drove upside down [R1]

- Two 50 mm ducted fans in a 3D-printed housing, aluminum undertray of about 120 in2, car 7.25 lb.
- Measured 5 to 6 inH2O, more than 3x car weight.
- Drove inverted, stopped, and drove off again.

What it took:

- Vinyl tape skirt: folded under, sudden total loss of suction.
- Weatherstrip skirt: sealed, but friction locked the car in place.
- **What worked: a 3D-printed nylon skirt with a Teflon tape lower lip.** Flexible above, stiff and slippery at the contact line.
- Side ducts added because the front of the tray had less suction than the rear.
- Fans moved from 3S to 4S, on their own ESCs and battery.
- Stiff shock springs, so suction does not collapse the suspension.
- Tested against a plank with a U-tube manometer before the ceiling.

### Engineering After Hours, Slash 4x4, May 2021: the closest match [R2]

- 6S drive, car about 8 lb, tray 8.25 x 11 in, about 6 inH2O.
- About 19 lbf of downforce, 2.4x car weight.
- 2 to 3 g lateral and longitudinal.
- **Fans must be spun up before launch.** Tied to throttle they lagged and the car wheelied.
- Bearings added to the skirt made it unstable.
- Extra grip broke the slipper, differentials, spur and front driveshaft.

### ProjectAir, Arrma Limitless 1/7 [R4]

- Printed fan: 6 blades 1.8 kg, 8 blades 6.4 kg, 10 blades 10.09 kg of downforce. The 10-blade version burned the motor.
- 0 to 60 mph went from 2.9 to 2.2 s on smooth ground.
- **Slower in a rough corner** with the fan on, 4.97 against 4.75 s.
- The fan failed mid-corner and the car slid off.
- Suspension locked, 3 mm gap. Rigid wood skirts bounced.

## A warning about sealing too well [F1]

Brusell, Andrikopoulos and Nikolakopoulos (2017) put a 92 mm, 3.8 kgf ducted fan against a flat plate with an 80 mm radius shroud and measured force against gap at 80 percent throttle:

| Gap (mm) | Force (N) |
|---|---|
| 3 | 13.5 |
| 9 | 27 |
| 12 | 52 |
| 15 | 55 |
| 21 | 40.5 |

Force rose fourfold as the gap opened from 3 to 15 mm. Their explanation is that at small gaps a central vortex takes over, and flow through the fan only recovers past a threshold.

Read this carefully: it is one fan, a small shroud and no skirted plenum, so it does not contradict the Slash results, which held about 1.5 kPa under a sealed tray. It does mean an axial fan can perform badly when starved. The bench test must sweep the gap in both directions, and a centrifugal blower deserves a comparison (OQ-02).

## Thrust

### Engineering After Hours, cold gas car, July 2021 [R3]

- Disposable CO2 cartridges, home-made servo valve, converging-diverging nozzle.
- **Measured** best: just under 4 lbf (about 18 N).
- The builder also calculated 2.7 lbf at 20 g/s and 5.7 lbf at 40 g/s. Those are theory, and the bench never got there.
- About 0.25 g from the thruster alone on a 10 lb car.
- Cartridges freeze as they empty. High center of gravity made it unstable.
- The builder saw two ways forward, a larger CO2 tank or a high-pressure air system, and chose not to spend on either. Their view was that a fan car is the better use of the chassis.

### Not found

No RC car was found that lifts itself on cold gas. Clips titled as flying RC Roadsters exist, but none reviewed showed how it was done; at least one is probably a drone inside a toy body (inferred). See OQ-10.
