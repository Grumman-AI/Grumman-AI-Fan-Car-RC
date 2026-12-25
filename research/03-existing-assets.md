# What can be reused

From reading the owner's repositories and project notes. "On hand" means the notes say so. Nobody has checked the shelf (OQ-05).

## Base car: GerdsenAI-Slash

Traxxas Slash 4x4 LCG, the same platform as the closest prior art.

| Item | Spec |
|---|---|
| Mass | 3.86 kg (8.5 lb) |
| Drive | Hobbywing Xerun 4268 SD G3 1900 kV, XR8 Plus G2S, 4S and 6S |
| Controller | Teensy 4.1 between receiver and actuators |
| IMU | VectorNav VN-100S at 200 Hz |
| Radio | RadioMaster Boxer Max, ER8 ELRS PWM receiver |

Good for: a stage 0 to 3 mule. The big motor, aluminum parts and belted tires are heavy for ceiling work, and all of that mass has to be paid for in suction.

Not good for: the final look. Traxxas lists the Slash 4x4 at 296 mm wide, against 200 mm for a 1/10 Roadster. Wheelbase is 324 mm against 282 mm.

## Firmware

Already written: flight state machine, jump attitude control, landing coast, rollover guard, wheelie limit, drift hold, four modes on CH3. The TODO still lists wiring and hardware tests as open, so treat it as unproven.

What blocks fan car use is in [05-control-and-safety.md](05-control-and-safety.md).

## Compute and sensors

- Keep the first cars Teensy only. A 200 Hz IMU and a microcontroller are enough for suction and flips.
- Leave LiDAR, stereo cameras and Jetson boards off anything that goes on a ceiling. Mass is the budget.
- The Capra buggy and the ROS 2 stack are the right home for perception and logging work, not this chassis.

## Simulation

The Open-ROS2-Agent project has Isaac Sim hooks. Suction and skirt leakage are not something a rigid-body simulator gives for free: they would have to be added as a pressure-dependent force from bench data. Simulate after stage 0, not before (OQ-13).

## 3D printing

- Printer: Bambu P1S. PETG-CF in use; the notes say it clogs a 0.4 mm nozzle, so use 0.6 mm or larger.
- House design numbers: 1.2 mm minimum wall, 2 to 3.2 mm for loaded walls, 0.3 to 0.5 mm clearance, 8 mm boss for an M3 heat-set insert.

| Part | Starting material | Why |
|---|---|---|
| Fan housing and tray ducts | PETG-CF | Stiff, already dialed in |
| Skirt | Nylon with PTFE tape lip | The only skirt recipe shown to work inverted |
| Body shell | Thin single-wall print, or vacuum-formed polycarbonate | Mass; undecided (OQ-09) |
| Fan rotors | **Do not print** | Burst risk at tens of thousands of rpm; buy balanced units |

Pressure parts for gas are also not to be printed.

## Body models

Fan-made 2026 Roadster models exist on MakerWorld (IDs 3467540, 3540151, 3451044, 3731525, 3452761). They look like display models, not RC shells. 3467540 is listed as BY-NC, which rules out commercial use. The others need checking before anything is reused or shipped (OQ-09).
