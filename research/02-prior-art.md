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

### Engineering After Hours, third car, 2021 [R6]

- 8.3 lb car. Aimed for 2.73 g average and peaked at 2.3 g, slower than the second car.
- **Fan batteries sagged enough after about six runs** to make further runs pointless.
- Fans run in reverse did not make it hover, and the fans ground on the concrete.
- The builder scrapped it, citing battery charging, inconsistent traction and a new skirt.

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

### Hacksmith, half-scale foam Cybertruck, December 2026: it flew [R7]

The closest thing to a home-built flying Roadster. Two weeks of work, four scuba tanks at 3,000 psi, four spool valves, an ESP32 with an IMU, and a simulator.

| Item | Value | Label |
|---|---|---|
| Thrust | 113 lbf peak from one valve in a first test | Measured |
| Vehicle | about 200 lb with a target of about 400 lbf | Claimed |
| Air | 25 lb, about 10 percent of vehicle weight | Claimed |
| Valve spread, early | 180 ms between valves | Measured |
| Valve spread, fixed | under 50 ms | Measured |

- It hopped, did single and double barrel rolls, and jumped over another vehicle.
- **It never landed on its wheels.** In the drop test the rear left valve fired 60 to 70 ms late and the truck flew off sideways.
- The valves were the project: sticking spools, pilot pressure too low, uneven closing.
- The simulator was corrected after every test and was still off.
- Tested on a tether first, with a remote power-on because nobody wanted to approach it charged.

Time scales with the square root of length, so a 50 ms spread at half scale is like about 22 ms at 1/10 (estimate). That is the timing target to beat.

### Small thrusters and valves

- C2C Rocketry, CO2 bench thruster: about 9.6 lbf (43 N) at about 835 psi. **Claimed** in the video description, no test data shown [R8]. That would exceed the 34 N needed to hover a 3.5 kg car, though its mass and burn time are not sourced.
- BPS.space, model rocket roll control: 13 ci tank at 3,000 psi, regulated to 800 and then 150 psi, valves costing about $10 with roughly a 2 mm orifice, opening in about 6 ms [R9]. The builder could not find a valve, even at several hundred dollars, that combined high flow with more than 150 psi.

### Not found

No car of about 1/10 scale was found that lifts itself on cold gas. Clips titled as flying RC Roadsters exist, but none reviewed showed how it was done; at least one is probably a drone inside a toy body (inferred).
