# Flip timing and landing control (OQ-20)

Research only. No purchase, no firmware, no CAD. Every figure about this car is **Modeled**. Labels follow [README.md](README.md): claim type (**Measured**, **Claimed**, **Estimate**, **Inferred**) and stage (**Modeled**). Source keys such as [R7] and [I1] point to [SOURCES.md](SOURCES.md).

OQ-20 asks what it takes to land on the wheels, given that the closest comparable build never did: a timing budget at 1/10, valve delay correction, and whether to close the loop on roll angle or rate, aiming for under about 20 ms spread.

**Short answer.** The sensor is not the limit. At the 200 Hz the VN-100S runs at today, one sample is 5.0 ms, and the gyro noise and bias over a flight of under 1 s are far below 0.01 degrees (Estimate, Modeled). The limit is the valve: its mean delay can be measured and led, but its shot-to-shot jitter and its closing tail cannot be removed by timing alone, and neither is sourced for a valve big enough for this car (OQ-07). The control recommendation is a cascaded loop on the quaternion error with a body roll-rate inner loop, plus a predictive stop that starts the closing command early by the calibrated stop delay, with the accelerometer's gravity reference gated off while the car is in free fall. That stays a recommendation until the valve jitter and the real roll inertia are measured.

## 1. The problem

### What the half-scale build showed [R7]

| Item | Value | Label | Stage |
|---|---|---|---|
| Valve spread, early | 180 ms between valves | Measured [R7] | Modeled |
| Valve spread, after fixes | under 50 ms | Measured [R7] | Modeled |
| Drop test | rear left valve fired 60 to 70 ms late, truck flew off sideways | Measured [R7] | Modeled |
| Landing | never landed on its wheels | Measured [R7] | Modeled |

The valves were the project there: sticking spools, pilot pressure too low, uneven closing [R7].

### Scaling to 1/10

Time scales with the square root of length (Froude scaling), so a time at half scale maps to 1/10 by sqrt(0.1 / 0.5) = sqrt(0.2).

| Half-scale time | Scale factor | 1/10 equivalent | Label | Stage |
|---|---|---|---|---|
| 50 ms spread | 0.4472 | 22.4 ms | Estimate, from [02-prior-art.md](02-prior-art.md) | Modeled |
| 60 ms late | 0.4472 | 26.8 ms | Estimate | Modeled |
| 70 ms late | 0.4472 | 31.3 ms | Estimate | Modeled |
| 180 ms spread | 0.4472 | 80.5 ms | Estimate | Modeled |

So the "under 50 ms" the half-scale build reached is about 22 ms at 1/10, which matches the "under about 20 ms spread" target in OQ-20. This scaling compares two geometrically similar cars. It says nothing about how fast a given valve is.

### Air time and roll impulse from 04-sizing.md

| Apex | Air time | Roll | Constant roll rate | Total impulse, start and stop | Label | Stage |
|---|---|---|---|---|---|---|
| 0.6 m | 0.70 s | 180 degrees | 257 deg/s | 1.7 N s | Estimate [04-sizing.md](04-sizing.md) | Modeled |
| 0.6 m | 0.70 s | 360 degrees | 515 deg/s | 3.5 N s | Estimate [04-sizing.md](04-sizing.md) | Modeled |
| 1.0 m | 0.90 s | 360 degrees | 399 deg/s | 2.7 N s | Estimate [04-sizing.md](04-sizing.md) | Modeled |

These use a uniform-box roll inertia of 0.0285 kg m2 (3.5 kg, 0.296 m wide, 0.10 m tall), a guess until the car is weighed and swung [04-sizing.md](04-sizing.md), and a lever arm of half the width, 0.148 m, from [tools/sizing.py](tools/sizing.py). The constant-rate model assumes the spin starts and stops instantly. Section 4 repeats the sums with finite 0.10 s pulses.

Checked: air time 2 sqrt(2 h / g) is 0.6996 s from 0.6 m and 0.9032 s from 1.0 m, which rounds to the 0.70 s and 0.90 s above.

## 2. Sensor-to-actuator timing budget

### VN-100S rates and specs

The car carries a VectorNav VN-100S at 200 Hz on a Teensy 4.1 [03-existing-assets.md](03-existing-assets.md). Which VN-100 package "VN-100S" is, and which firmware it runs, is not sourced here.

| Item | Value | Label | Stage |
|---|---|---|---|
| IMU subsystem rate | default 800 Hz, 1.25 ms per sample | Claimed [I6] | Modeled |
| NavState rate (attitude, quaternion) | default 400 Hz, 2.5 ms | Claimed [I6] | Modeled |
| AHRS Kalman filter (NavFilter) rate | default 200 Hz, 5.0 ms | Claimed [I6] | Modeled |
| Rate in use on this car | 200 Hz, 5.0 ms | Claimed in the owner's notes, as recorded in [03-existing-assets.md](03-existing-assets.md) | Modeled |
| Older manual, firmware v1.1 | internal filter loop fixed at 200 Hz; async output rates up to 200 Hz | Claimed [I4] | Modeled |
| Gyro range | ±2,000 °/s | Claimed [I1], [I2] | Modeled |
| Gyro bandwidth | 265 Hz on the product page [I1] and product brief 12-0024-R3 [I2]; 256 Hz on an older product brief [I3] | Claimed, two revisions disagree, both quoted | Modeled |
| Accelerometer bandwidth | 230 Hz [I1], [I2]; 260 Hz [I3] | Claimed, two revisions disagree, both quoted | Modeled |
| Gyro noise density | 0.0035 °/s /√Hz | Claimed [I1], [I2] | Modeled |
| Gyro in-run bias stability | < 10 °/hr (5 °/hr typ.) | Claimed [I1], [I2] | Modeled |
| Pitch/roll static | 0.5° RMS | Claimed [I1] | Modeled |
| Pitch/roll dynamic | 1.0° RMS, "Typical; Velocity Aiding required for applications with sustained linear accelerations." | Claimed [I1], [I2] | Modeled |
| Attitude range | continuous over 360° | Claimed [I1], [I6] | Modeled |
| Interfaces | SMD: Serial TTL, SPI. Rugged: RS-232, Serial TTL. Baud up to 921600 | Claimed [I1], [I2] | Modeled |
| Default serial baud | 115200 | Claimed [I5] | Modeled |

The gyro range is far above the peak roll rates in section 4 (300 to 600 deg/s), so saturation is not expected in a planned roll (Inferred, Modeled).

Gyro noise and bias over one flight are negligible next to valve timing. Integrating white gyro noise gives an angle standard deviation of about 0.0012° over 0.70 s and 0.0017° over 0.90 s, and a 5 °/hr bias turns 0.0013° in 0.90 s (Estimate from the Claimed noise density and typical bias, Modeled). Attitude error in flight comes from the reference vectors, not from gyro noise.

### Registers: the numbers changed between manual revisions

| Manual | Uncompensated (calibrated only) gyro | Compensated gyro | Delta theta / delta velocity |
|---|---|---|---|
| UM001 Rev 1.2.8, firmware v1.1 [I4] | Register 252 | Register 20 | not checked |
| UM001 Document Revision 2.22, firmware v2.1.0.0 [I5] | Register 54 (IMU Measurements) | Register 19 (Angular Rate Measurements); Register 20 is Magnetic, Acceleration and Angular Rates | Register 80 |
| UM001 Document Revision 2.02 [I6] | binary field UncompGyro | binary field AngularRate | Register 80 |

[I4]: "The un-compensated rate measurements (available in Register 252) come straight from the calibrated gyro and are not altered by the onboard running Kalman filter. The compensated rate measurements (available in Register 20) are corrected for the gyro bias drift by the onboard Kalman filter."

[I5], Register 54: "Uncompensated Angular rate X-axis." Register 19: "Compensated angular rates."

So "Register 252 versus Register 20" is right only for the old firmware. On current firmware the pair is Register 54 and Register 19. Which firmware the car's VN-100S runs is not sourced, so any register choice has to be checked against the unit.

### SyncOut

Current manual [I5], SyncOutMode: 1 "Trigger at start of IMU sampling", 2 "Trigger when IMU measurements are available", 3 "Trigger when attitude measurements are available". The old manual [I4] says the SyncOut line "defaults to trigger when the attitude information is available", and recommends switching it to the IMU measurements "to reduce the measurement latency" when used as an IMU. SyncOut gives a hardware edge at the sample instant, which is what a loopback latency test needs (section 7). The latency from sample to SyncOut edge is not sourced.

### Free fall breaks the gravity reference

The VN-100 attitude filter treats the accelerometer as a gravity reference: "The VN-100 Kalman Filter is based on the assumption that the accelerometer measurements should only be measuring gravity down. If the sensor is subject to dynamic motion that induces accelerations, the pitch and roll estimates will be subject to increased errors." [I6]. The 1.0° RMS dynamic figure needs velocity aiding [I1].

In free fall the accelerometer reads specific force, and specific force is about 0 g. There is no gravity direction to compare against, and no velocity aiding source is listed for this car [03-existing-assets.md](03-existing-assets.md). So during the flight the onboard attitude solution should not be trusted as-is (Inferred, Modeled). The practical route is to take attitude at launch, when the accelerometer still sees about 1 g, then propagate the quaternion with gyro rates only (uncompensated rates, or delta-theta from Register 80) until landing, and re-enable gravity aiding after touchdown (Inferred, Modeled). Whether the VN-100 can be told to ignore the accelerometer for a short time is not sourced here.

### Transport and loop

| Step | Time | Label | Stage |
|---|---|---|---|
| Sample period, 200 Hz in use | 5.0 ms | Estimate, 1/200 | Modeled |
| Sample period, 400 Hz NavState | 2.5 ms | Estimate, 1/400 | Modeled |
| Sample period, 800 Hz IMU | 1.25 ms | Estimate, 1/800 | Modeled |
| Serial wire time, about 36 to 54 bytes at 115200 baud, 8N1 | 3.1 to 4.7 ms | Estimate; packet length assumed, not sourced | Modeled |
| Same packet at 921600 baud | 0.39 to 0.59 ms | Estimate; packet length assumed | Modeled |
| Teensy loop and computation | not sourced | | |
| Sensor internal filter delay | not sourced | | |

At the default 115200 baud, sending one packet takes about as long as one 200 Hz sample period (Estimate, Modeled). Raising the baud rate is the cheap fix, if the loop turns out to be limited by transport.

### Valves and plumbing

| Item | Value | Label | Stage |
|---|---|---|---|
| Festo MHJ10 switching time | 1 ms or less, but 160 L/min and at most 0.6 MPa (87 psi), too small | Claimed [V1], as summarized in [04-sizing.md](04-sizing.md) | Modeled |
| BPS.space roll control valve | about 2 mm orifice, opening in about 6 ms, too small in flow | Claimed [R9] | Modeled |
| Half-scale spool valves | spread under 50 ms after fixes; uneven closing | Measured [R7] | Modeled |
| Opening and closing delay of a high-flow valve (about 3.5 mm, 150 to 800 psi) | not sourced, pending OQ-07 | | |
| Shot-to-shot repeatability of that valve | not sourced, pending OQ-07 | | |
| Manifold and nozzle fill time | not sourced | | |
| Thrust tail-off after the close command | not sourced | | |
| Valve driver electrical delay | not sourced | | |

The fast figures that are sourced belong to valves that are too small for the job. They cannot be used as the delay of the valve this car needs (Inferred, Modeled).

## 3. Mean delay versus jitter

Two different errors hide inside "valve delay":

- **Mean delay** (command to thrust rise, and command to thrust end). If it repeats, it can be measured per valve and cancelled by commanding that valve earlier by its own mean delay, on opening and on closing. This is the per-valve characterization already asked for in [05-control-and-safety.md](05-control-and-safety.md): "Thruster valves characterized one by one, with opening and closing delays stored and corrected for."
- **Shot-to-shot jitter and closing tail.** The part of the delay that changes from shot to shot, and the thrust that keeps flowing while the valve closes, cannot be removed by a fixed lead. They set the error floor for any open-loop or feedforward timing (Inferred, Modeled). A closed loop can only correct them if it sees their effect in the roll rate before the stop has to begin, and if the stop itself is not delayed by the same jitter.

Mean delay also drifts with supply pressure and temperature, so a single calibration is not enough unless the drift is measured (Inferred, Modeled). How large the jitter and drift are for a suitable valve is not sourced.

## 4. Angular error sensitivity

Profile assumed: trapezoidal bang-coast-bang, spin-up over 0.10 s, coast, stop over 0.10 s. For that profile the peak rate is ω_peak = Θ / (T − 0.10 s). Torque uses the 0.0285 kg m2 box inertia, and linear impulse uses the 0.148 m lever arm, both from [tools/sizing.py](tools/sizing.py). Landing roll error for a timing error Δt while coasting at ω_peak is Δθ = ω_peak × Δt. All rows are Estimate, Modeled. Arithmetic checked with Python.

| Case | ω_peak | Angular accel | Torque | Total impulse, start and stop | Same in 04-sizing.md |
|---|---|---|---|---|---|
| 180° in 0.70 s | 300 deg/s | 3,000 deg/s² | 1.49 N m | 2.01 N s | 1.7 N s |
| 360° in 0.70 s | 600 deg/s | 6,000 deg/s² | 2.98 N m | 4.03 N s | 3.5 N s |
| 360° in 0.90 s | 450 deg/s | 4,500 deg/s² | 2.24 N m | 3.02 N s | 2.7 N s |

The trapezoid needs a higher peak rate than the constant-rate model, by 1/6 for the 0.70 s cases and 1/8 for the 0.90 s case, so the impulse is higher by the same factor. Thrust per 0.10 s pulse: 10.1 N, 20.1 N and 15.1 N. The 180° figure matches the 10 N for a 0.10 s pulse in [04-sizing.md](04-sizing.md). The 360° in 0.70 s pulse needs about 20 N, twice the 10.5 N that 04-sizing.md estimates for a 3.5 mm orifice at 150 psi (Estimate, Modeled). That is a valve sizing point for OQ-07.

| Timing error Δt | 180° / 0.70 s, 300 deg/s | 360° / 0.70 s, 600 deg/s | 360° / 0.90 s, 450 deg/s |
|---|---|---|---|
| 1 ms | 0.3° | 0.6° | 0.45° |
| 5 ms (one 200 Hz sample) | 1.5° | 3.0° | 2.25° |
| 10 ms | 3.0° | 6.0° | 4.5° |
| 20 ms (OQ-20 target) | 6.0° | 12.0° | 9.0° |
| 22.4 ms (50 ms at half scale, scaled) | 6.7° | 13.4° | 10.1° |
| 50 ms | 15.0° | 30.0° | 22.5° |

Impulse mismatch, two readings:

| Mismatch | 180° / 0.70 s | 360° / 0.70 s | 360° / 0.90 s |
|---|---|---|---|
| Start pulse 10% high: extra angle over the coast (0.50 s, 0.50 s, 0.70 s), if the stop is timed and not corrected | 15.0° | 30.0° | 31.5° |
| Stop pulse 10% short, stop ending at touchdown: angle error at touchdown | 1.5° | 3.0° | 2.25° |
| Stop pulse 10% short: roll rate left at touchdown | 30 deg/s | 60 deg/s | 45 deg/s |

A 10% error in the start pulse matters more than the same error in the stop pulse, because the coast is long (Estimate, Modeled). A closed loop that watches the coast rate can trim it; a timed pulse cannot. How many degrees of landing roll error still puts the car on its wheels depends on track, tire and suspension, and is not sourced.

Reading the budget against the sensor: one 200 Hz sample costs 1.5° to 3.0°, and the 20 ms target costs 6° to 12° at these peak rates (Estimate, Modeled). Sampling faster helps the loop see the rate sooner, but it does not shrink valve jitter.

## 5. Roll-angle versus roll-rate control

| Option | How it works | Strength | Weakness | Label |
|---|---|---|---|---|
| (a) Open-loop timed pulses | Fire start and stop pulses at preset times, with per-valve mean-delay lead | Simple, no sensing in flight | Any start-impulse error carries through the whole coast (15° to 31.5° for 10%, table above); jitter and drift uncorrected | Inferred, Modeled |
| (b) Gyro rate loop with dead-reckoned angle | Regulate roll rate to the planned profile; integrate gyro to get angle | Corrects rate errors during coast; gyro is reliable in free fall | Angle comes from integration, so launch attitude and gyro bias must be right; stop timing still exposed to closing delay | Inferred, Modeled |
| (c) Cascaded quaternion-error outer loop to body roll-rate inner loop | Outer loop turns attitude error into a commanded body roll rate; inner loop drives the measured roll rate to it | Works at any attitude, including inverted and on walls; uses the quaternion the VN-100 already outputs | Needs valves or a flywheel that can modulate torque both ways; on/off valves need pulse modulation, whose behavior is not sourced | Inferred, Modeled |
| (d) Predictive stop / switching line | Command the stop when θ ≥ θ_stop, with θ_stop = θ_target − ω² / (2 α_stop) − ω · t_delay_stop | Accounts for the angle covered while braking and for the known stop delay | Only as good as the calibrated α_stop and t_delay_stop; jitter in the stop remains | Inferred, Modeled |

Quaternion error: q_err = q_des⁻¹ ⊗ q_meas, using the vector part as the rotation error. Do not difference Euler angles. The existing firmware handles attitude as Euler angles, which become ill-defined near 90° of pitch, where the car sits on a wall [05-control-and-safety.md](05-control-and-safety.md). The VN-100 itself estimates attitude with a quaternion EKF: "The quaternion based attitude estimation eliminates any potential gimbal lock issues incurred at high pitch angles, which can be problematic for Euler-angle based AHRS algorithms." [I6]

**Recommendation: (c) plus (d)**, with free-fall accelerometer gating as in section 2. The outer loop sets the roll rate from the quaternion error, the inner loop holds that rate through the coast, and the predictive stop starts the closing command early by the calibrated mean stop delay. Per-valve mean delays are corrected by lead (section 3). This is a research recommendation, not a firmware design (Inferred, Modeled).

**Flywheel contrast (OQ-18).** A flywheel rolls the car by reaction, is repeatable, and removes the pressure hazard, but it can turn the car and cannot lift it [04-sizing.md](04-sizing.md). For control, a motor can vary torque continuously in both directions, so a rate loop like (c) fits it naturally, and there is no valve opening delay or closing tail. Its limits are motor torque and speed, and the time to reverse the wheel. Those figures are not sourced here and belong to OQ-18 (Inferred, Modeled). On/off gas valves can only push one way per nozzle, so rate control with gas depends on paired nozzles and on pulse timing.

## 6. Launch, free-fall and landing cues

| Phase | Cue | Note | Label |
|---|---|---|---|
| On the ramp | Accelerometer about 1 g plus ramp acceleration; pitch follows the ramp | Ramp pitch rate is left out of the launch table (OQ-26) [04-sizing.md](04-sizing.md) | Inferred, Modeled |
| Launch | Loss of ramp contact | Threshold not sourced | |
| Free fall | Acceleration magnitude near 0 g | 05-control-and-safety.md notes airborne detection uses acceleration magnitude, and suction loss reads as free fall | Inferred, Modeled |
| Free fall attitude | Gyro-propagated quaternion from the launch attitude | Gravity aiding gated off (section 2) | Inferred, Modeled |
| Landing | Acceleration spike, then about 1 g | Threshold not sourced | |

Euler to quaternion: the flip passes through inverted and the wall climb passes through 90° pitch, so the flight controller should carry attitude as a quaternion end to end, as finding 3 in [05-control-and-safety.md](05-control-and-safety.md) already asks.

## 7. Bench tests to design (do not run)

- **Per-valve load-cell trace, many shots.** Clamp the valve behind a shield, as already listed in [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md). Record command edge, thrust rise and thrust end for each shot. Report mean opening delay, mean closing delay, the closing tail, and the standard deviation of each, at several supply pressures and temperatures. This gives the mean delay to lead and the jitter floor.
- **VN-100S SyncOut loopback latency.** Set SyncOut to trigger when IMU measurements are available, timestamp the SyncOut edge and the arrival of the matching packet on the Teensy, and repeat at 200, 400 and 800 Hz and at 115200 and 921600 baud. This measures transport and loop delay, which are not sourced today.
- **Swing-rig roll inertia.** Swing the real car to replace the 0.0285 kg m2 box estimate, as already listed in [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md). Torque and impulse in section 4 scale directly with I_xx.
- **Free-fall attitude check.** Drop the IMU (padded, no gas) and compare the onboard quaternion with a gyro-only propagation from the release attitude, to see how far the gravity reference pulls the solution in free fall.

## Not sourced

- Opening delay, closing delay, closing tail and shot-to-shot jitter of a high-flow valve suitable for this car (OQ-07).
- Manifold and nozzle fill time.
- Teensy loop latency and VN-100 internal filter delay.
- Real roll inertia I_xx and real thruster lever arm.
- Landing roll-angle tolerance for landing on the wheels.
- Launch and landing detection thresholds.
- VN-100S package, firmware revision, and whether its accelerometer aiding can be disabled for free fall.
- Flywheel torque and reversal time (OQ-18).

## Status

OQ-20 is **narrowed**. The 1/10 timing budget, the split between mean delay and jitter, and the control choice are set out above. It stays open until the valve's measured jitter (OQ-07 and the load-cell test) and the real I_xx (swing test) are known.
