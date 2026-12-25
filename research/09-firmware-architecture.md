# Firmware architecture (OQ-24)

Research only. No firmware written, no purchase, no CAD. Every statement about our own car is **Modeled**. Labels follow [README.md](README.md).

OQ-24 asks: should fan car firmware be its own project or a mode of the existing Slash firmware? Recommend one, do not write it.

**Recommendation: Option B, a standalone fan-car firmware project.** Small hardware drivers (ER8 ELRS PWM reading, VN-100S quaternion message parsing) may be extracted into a shared library later, only after they are bench-tested. This is a proposal pending owner sign-off before any firmware starts.

## Sources and privacy boundary

Everything below about the existing Slash firmware comes only from what is already published on `main` in this repo:

- [03-existing-assets.md](03-existing-assets.md): platform table and the firmware summary.
- [05-control-and-safety.md](05-control-and-safety.md): five firmware findings, eight required behaviors, failure cases. That doc records its source as reading `firmware/src/main.cpp` and `config.h` in GerdsenAI-Slash at commit `e21a8db`, read, not run.
- [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md): OQ-24 and the OQ-25 decision.

No private repository was opened for this note. No filename, function name, commit detail or pinout is added beyond what those docs already state. Under OQ-25 the owner decided this repo is public and the existing Slash details stay, and asked that anyone ask before adding more from any private repo.

## 1. Baseline

### Platform (from 03-existing-assets.md)

| Item | Published detail |
|---|---|
| Base car | Traxxas Slash 4x4 LCG, 3.86 kg (8.5 lb) |
| Drive | Hobbywing Xerun 4268 SD G3 1900 kV, XR8 Plus G2S, 4S and 6S |
| Controller | Teensy 4.1 between receiver and actuators |
| IMU | VectorNav VN-100S at 200 Hz |
| Radio | RadioMaster Boxer Max, ER8 ELRS PWM receiver |

Already written in the Slash firmware, per 03-existing-assets.md: flight state machine, jump attitude control, landing coast, rollover guard, wheelie limit, drift hold, four modes on CH3.

**The existing Slash firmware is unproven.** 03-existing-assets.md says: "The TODO still lists wiring and hardware tests as open, so treat it as unproven." Nothing in the baseline has a bench or track record in this repo.

03-existing-assets.md also says to keep the first cars Teensy only, and that a 200 Hz IMU and a microcontroller are enough for suction and flips.

### Five findings (from 05-control-and-safety.md)

| # | Finding as published | What it means for a fan car | Label |
|---|---|---|---|
| 1 | Throttle goes neutral past 50 degrees of roll in every mode except OFF (`applyRolloverPrevention`). | On a wall or ceiling the car would stop driving. | Sourced, 05-control-and-safety.md |
| 2 | Losing the radio only sets throttle and steering to neutral. There is no fan output yet. | Copying that behavior to the fans would drop the car off the ceiling. Fans need the opposite rule: hold when not upright. | Sourced, 05-control-and-safety.md |
| 3 | Attitude is handled as Euler angles. Roll and yaw become ill-defined near 90 degrees of pitch, where a car sits driving up a wall. | Use the quaternion or the gravity vector. The parser for quaternion messages is already there. | Sourced, 05-control-and-safety.md |
| 4 | The backflip guard checks for pitch beyond 90 degrees, but this angle convention tops out at 90. | It probably never fires. | Sourced, 05-control-and-safety.md |
| 5 | Airborne detection uses acceleration magnitude; a car held to a ceiling still reads about 1 g. | It should survive inverted driving, and suction loss would correctly read as free fall. | Sourced, 05-control-and-safety.md |

### Eight required fan-car behaviors (from 05-control-and-safety.md)

1. Fan spool-up and a pressure check before drive is allowed.
2. Pressure sensors under the tray, front and rear at least. Without them the controller cannot know it is about to fall. OQ-22 is answered in [06-pressure-sensing.md](06-pressure-sensing.md) with a four-port diamond layout.
3. A floor on suction that depends on surface angle, not a fixed throttle.
4. Independent fan channels, so one failed ESC does not take both.
5. A fan battery separate from drive, with its own voltage cutoff handled as an alarm, never as a sudden stop.
6. Closed-loop fan speed on tray pressure, since fan batteries sag within a few runs.
7. Thruster valves characterized one by one, with opening and closing delays stored and corrected for.
8. Logging. None exists in the current firmware, and stage 0 is worthless without data.

Of these eight, only the attitude input (item 3 depends on surface angle, which needs a usable attitude on a wall) overlaps with something the Slash firmware already has, and finding 3 says that part is the one that breaks near 90 degrees of pitch. The other seven are new. **Inferred.**

### Consequence of getting the failsafe wrong (from 05-control-and-safety.md)

"An inverted drop from 2.4 m lands at about 6.9 m/s in 0.7 s, too fast for anyone to react to." The Slash itself is 3.86 kg (03-existing-assets.md); with a fan system 04-sizing.md uses 4.6 kg as an assumption (OQ-03).

## 2. Options compared

- **Option A: mode inside the Slash firmware.** One binary, the fan car selected as a mode, sharing the existing state machine, guards and failsafe.
- **Option B: standalone fan-car firmware.** A separate project. It may reuse ideas, and later copy or import only low-level drivers that have been bench-tested. Its safety logic, failsafe and mode handling are its own.
- **Option C: shared driver library plus two application targets.** Common low-level drivers in one library; the Slash application and the fan-car application built separately on top.

| Criterion | A: mode in Slash firmware | B: standalone fan-car firmware | C: shared drivers, two targets |
|---|---|---|---|
| Safety blast radius | Largest. Fan-car and Slash safety logic share one state machine, so a fault or edit in one path can reach the other. Inferred. | Smallest. Nothing in the fan-car safety path is shared with the Slash. Inferred. | Small if the library holds only drivers. Grows if any safety or mode logic drifts into the library. Inferred. |
| Regression risk to the Slash | High. Every fan-car change touches the Slash binary, including the Euler-to-quaternion change. Inferred. | None from fan-car work, because the Slash firmware is not modified. Inferred. | Low to moderate. A driver change made for the fan car can change Slash behavior unless both targets are retested. Inferred. |
| Euler-to-quaternion refactor scope | Must be done inside the Slash firmware, changing attitude handling that the existing guards, jump control and drift hold rely on. Inferred from findings 1, 3 and 4 and the 03-existing-assets.md feature list. | Done fresh for the fan car, using the quaternion or gravity vector from the start. No Slash change. Inferred. | Same as B for the application; the library could hold the quaternion parser only. Inferred. |
| Failsafe and arming separation | Weak. The Slash radio-loss rule (neutral throttle and steering) and the fan-car rule (hold fans when not upright) are opposite, and would sit behind a mode selection. Inferred from finding 2. | Strong. Only the fan-car failsafe exists in the fan-car binary. Inferred. | Strong at the application level, as long as failsafe stays out of the shared library. Inferred. |
| Accidental CH3 mode switch | Real risk. CH3 already selects four modes (03-existing-assets.md). A bump or a wrong position could select a Slash mode whose 50 degree rollover cut applies. Inferred. | No Slash mode exists in the binary, so CH3 cannot select one. CH3 can still be used for fan-car states if wanted, but none of them carries the Slash guards. Inferred. | Same as B, if mode logic is not shared. Inferred. |
| Logging and sensor driver integration | Logging does not exist in the current firmware (05-control-and-safety.md), so it is new work either way. Adding pressure sensors (OQ-22) and fan ESC channels inside the Slash loop adds load and coupling. Inferred. | New logger, pressure drivers and fan ESC outputs designed around the fan car from the start. Inferred. | Same as B; drivers for new sensors would be written for the fan car anyway. Inferred. |
| Build and test complexity | One build, but every test must cover both cars, and a Slash regression test is needed after each fan-car change. Inferred. | One extra project to keep, but each project is tested on its own. Lowest coupling. Inferred. | Highest setup cost: a library plus two targets, with versioning and tests for both. Pays off only once drivers are proven and stable. Inferred. |
| Public/private boundary (OQ-25) | Poor. The fan-car firmware would live with, or be derived directly inside, the private Slash firmware, which pulls more private history into the work. Inferred. | Good. A standalone project can live in the public ecosystem without carrying private Slash history. Any later driver copy still needs the owner's OK under OQ-25. Inferred. | Mixed. A shared library extracted from the Slash firmware would need owner approval under OQ-25 and a decision on where it lives. Inferred. |
| Benefit from existing code | Shares the most code, but the shared code is unproven (03-existing-assets.md) and four of the five findings are behaviors the fan car must not have. Inferred. | Reuses ideas, not unverified behavior. Inferred. | Reuses drivers once proven. Inferred. |

## 3. Recommendation

**Option B: standalone fan-car firmware project**, with optional later extraction of small hardware drivers (ER8 ELRS PWM reading, VN-100S quaternion message parsing) once those drivers are bench-tested.

Why B, and why not A:

1. **The failsafe polarity is inverted.** On the Slash, radio loss sets throttle and steering to neutral. On the fan car, fans must hold when the car is not upright (finding 2). If both rules live in one state machine behind a mode flag, one wrong flag, one missed branch or one default value sends the Slash rule to the fans. The published consequence of losing suction inverted is a drop that lands at about 6.9 m/s in 0.7 s (05-control-and-safety.md). A separate binary removes that shared switch. **Inferred.**
2. **An accidental mode switch must not be able to hurt the car.** CH3 already selects four modes (03-existing-assets.md). In Option A, moving CH3 to a Slash mode on a wall or ceiling could bring back the 50 degree rollover cut (finding 1) or a Slash failsafe. In Option B there is no Slash mode to switch into. **Inferred.**
3. **The Slash firmware is unproven.** Its TODO still lists wiring and hardware tests as open (03-existing-assets.md). Building ceiling safety on top of it adds coupling without a verified benefit. **Inferred** from that published note.
4. **Most of what exists is what the fan car must not do.** Findings 1, 2, 3 and 4 describe guards and representations that fail on a wall or ceiling. Finding 5 (acceleration-magnitude airborne detection) and the quaternion message parser are the reusable parts, and both are ideas or small pieces, not the state machine. **Inferred.**
5. **OQ-25 boundary.** A standalone fan-car firmware can live in the public ecosystem without entangling private Slash history. **Inferred.**

Why B over C, for now: C has most of B's safety separation, but only if the shared library never holds safety, failsafe or mode logic. It adds a library, versioning and two-target testing before any driver has been bench-tested, and extracting drivers from the Slash firmware needs the owner's OK under OQ-25. C is a reasonable later step, not the starting point. If the drivers prove stable on the bench and the owner approves sharing them, B can move toward C without changing the fan-car safety design. **Inferred.**

This recommendation is a proposal. It needs owner sign-off before any firmware starts.

## 4. Conceptual architecture (design only, no code)

### Block diagram

```
 Inputs                         Safety supervisor                 Actuators
 ------                         -----------------                 ---------
 ER8 ELRS PWM receiver  ----+                              +----> Fan ESC 1 (independent)
 VN-100S (quaternion,       |    +--------------------+    +----> Fan ESC 2 (independent)
   gyro, accel, 200 Hz) ----+--->| checks every output|----+----> Drive ESC
 Pressure sensors,          |    | before it reaches  |    +----> Steering servo
   multi-port (OQ-22)  -----+--->| an actuator        |    +----> Thruster valves (stage 3)
 Fan battery voltage/  -----+    +---------+----------+
   current monitor          |              ^
 Physical arm switch   -----+              | limits, inhibits, fault flags
                                           |
                                 +---------+----------+
                                 | Mode manager       |
                                 | (states below)     |
                                 +---------+----------+
                                           |
                                 +---------v----------+
                                 | Ring-buffer logger |----> SD / serial
                                 +--------------------+
```

### Layers

| Layer | Holds | Notes |
|---|---|---|
| Hardware drivers | VN-100S quaternion, gyro and accel input; ER8 PWM channel reading; multi-port pressure sensors (OQ-22); two independent fan ESC outputs; drive ESC and steering servo; fan battery voltage and current monitor; SD or serial ring-buffer logger | Only this layer is a candidate for later sharing (Option C), and only after bench tests. |
| Safety supervisor | Independent physical arm switch; attitude-gated failsafe that holds fans on radio loss when not upright and stops drive; fan battery low-voltage handled as an alarm, never a fan cut; sensor-fault isolation, so one bad pressure sensor does not decide alone | Sits between the mode manager and every actuator. Its rules do not depend on a Slash mode. |
| Mode manager | Fan-car states listed below | Uses quaternion or gravity vector attitude, never Euler roll and pitch near a wall. |

### Mode manager states

| State | Entry idea | Fans | Drive | Exit idea |
|---|---|---|---|---|
| `DISARMED` | Power-up, or arm switch off | Off or idle, only while the car is known to be upright and supported; exact rule to design | Disabled | Arm switch on, radio valid |
| `SPOOL_CHECK` | Armed | Spool up | Disabled | Pressure at or above the angle-dependent floor on the required sensors |
| `GROUND_SUCTION` | Pressure gate passed, car upright | Closed loop on tray pressure | Enabled | Surface angle rising toward a wall, launch detected, fault |
| `WALL_INVERTED` | Attitude shows wall or inverted | Closed loop, floor raised for surface angle | Enabled, no rollover cut | Return to floor, suction loss, radio loss (hold fans), fault |
| `LAUNCH_AIRBORNE` | Ramp launch or free fall by acceleration magnitude | Per OQ-27, still open | Per design | Landing detected |
| `LANDING_RECOVERY` | Touchdown | Re-spool as needed (OQ-27) | Per design | Pressure gate passed again, or fault |
| `FAULT_HOLD` | Sensor fault, one fan out, low fan battery, radio loss | Hold or raise, never cut while not upright | Stopped or limited | Operator action on the ground |

State names and transitions are a design sketch, **Inferred**, not a specification.

### Interfaces (conceptual)

| From | To | Information |
|---|---|---|
| VN-100S driver | Mode manager, safety supervisor | Quaternion or gravity vector, angular rate, acceleration magnitude |
| Pressure drivers | Mode manager, safety supervisor, logger | Per-port tray pressure, sensor health |
| ER8 PWM driver | Mode manager, safety supervisor | Channel values, link valid or lost |
| Arm switch | Safety supervisor | Armed or disarmed |
| Voltage/current monitor | Safety supervisor, logger | Fan battery voltage and current, drive battery voltage |
| Mode manager | Safety supervisor | Requested fan, drive, steering and valve outputs |
| Safety supervisor | Actuator drivers | Checked outputs, or fault-hold outputs |
| All layers | Logger | Timestamped inputs, state, outputs, faults |

### What can be reused conceptually, and what must not be copied

| Item | Verdict | Why |
|---|---|---|
| Quaternion message parser (finding 3 says it is already there) | Can be reused conceptually, as a format and idea | Avoids Euler gimbal lock near 90 degrees of pitch. Copying code later needs bench testing and the owner's OK under OQ-25. |
| Airborne detection by acceleration magnitude (finding 5) | Can be reused conceptually | Reads about 1 g while held to a ceiling and free fall on suction loss. |
| Teensy 4.1, VN-100S, ER8 ELRS platform | Same hardware platform | Published in 03-existing-assets.md. |
| 50 degree rollover guard (`applyRolloverPrevention`) | Must not be copied | Cuts throttle on a wall or ceiling (finding 1). |
| Radio-loss failsafe that sets throttle and steering to neutral | Must not be copied to the fans | Would drop the car off the ceiling (finding 2). |
| Euler pitch and roll guards, including the backflip guard | Must not be copied | Euler angles break near 90 degrees of pitch, and the backflip guard probably never fires (findings 3 and 4). |
| Unlogged control loop | Must not be copied | No logging exists in the current firmware, and stage 0 is worthless without data. |

## 5. Gates before any firmware pull request (design only)

1. Owner sign-off on this recommendation.
2. Inputs settled: OQ-22 (pressure sensor and port layout, answered in [06-pressure-sensing.md](06-pressure-sensing.md); confirm the owner accepts it), OQ-21 (fan pack sag and closed-loop fan speed on pressure), OQ-20 (landing timing budget and valve delay correction). OQ-27 (fans during launch, flight and landing) should be settled before `LAUNCH_AIRBORNE` is designed in detail.
3. Hardware-in-the-loop replay: recorded or synthetic IMU, pressure and radio streams played into the controller on the bench, checking state transitions and outputs. Design only.
4. Tethered bench failsafe tests, designed here and not run:
   - Radio switched off while the car is held inverted: fans must hold, drive must stop, alarm.
   - One fan cut while held inverted: remaining fan and pressure response logged.
   - One pressure sensor stuck or disconnected: fault isolated, no fan cut.
   - CH3 moved through every position while inverted: no change that cuts fans or drive.
   - Fan battery driven to its low-voltage threshold: alarm, never a sudden fan stop.
   - Arm switch off: safe state reached.
5. Logging verified on the bench before stage 0 data is trusted.
6. Any reuse of Slash driver code approved by the owner under OQ-25, and bench-tested first.

Tether ceiling runs and pad the floor; nobody stands under the car (05-control-and-safety.md).
