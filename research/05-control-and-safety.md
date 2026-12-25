# Control and safety

## Firmware findings

From reading `firmware/src/main.cpp` and `config.h` in GerdsenAI-Slash at commit e21a8db. Read, not run.

1. **Throttle goes neutral past 50 degrees of roll** in every mode except OFF (`applyRolloverPrevention`). On a wall or ceiling the car would stop driving.
2. **Losing the radio only sets throttle and steering to neutral.** There is no fan output yet. When one is added, copying that behavior to the fans would drop the car off the ceiling. Fans need the opposite rule: hold when not upright.
3. **Attitude is handled as Euler angles.** Roll and yaw become ill-defined near 90 degrees of pitch, which is where a car sits when it drives up a wall. Use the quaternion or the gravity vector. The parser for quaternion messages is already there.
4. **The backflip guard probably never fires.** It checks for pitch beyond 90 degrees, but this angle convention tops out at 90.
5. **Airborne detection should survive inverted driving**, because it uses acceleration magnitude, and a car held to a ceiling still reads about 1 g. Suction loss would correctly read as free fall.

## Behavior a fan car controller needs

- Fan spool-up and a pressure check before drive is allowed.
- Pressure sensors under the tray, front and rear at least. Without them the controller cannot know it is about to fall. Part, bus, and a four-port layout that also watches the sides: [06-pressure-sensing.md](06-pressure-sensing.md).
- A floor on suction that depends on surface angle, not a fixed throttle.
- Independent fan channels, so one failed ESC does not take both.
- A fan battery separate from drive, with its own voltage cutoff handled as an alarm, never as a sudden stop.
- Closed-loop fan speed on tray pressure, since fan batteries sag within a few runs. How much pressure is lost as the pack sags, and the duty headroom a closed loop needs: [08-fan-battery-and-closed-loop.md](08-fan-battery-and-closed-loop.md).
- Thruster valves characterized one by one, with opening and closing delays stored and corrected for. Late valves are what crashed the closest comparable build.
- Timing budget, mean-delay versus jitter, and quaternion roll control for the flip: [07-flip-control-timing.md](07-flip-control-timing.md).
- Logging. None exists in the current firmware, and stage 0 is worthless without data.

Whether this belongs in its own firmware project or as a mode of the Slash firmware (OQ-24): [09-firmware-architecture.md](09-firmware-architecture.md).

## Failure cases

| Failure | Result | Handling to research |
|---|---|---|
| One fan stops | Backflow through the dead fan bleeds the plenum | Check flap or separate chambers (OQ-06) |
| Skirt folds or crosses a seam | Sudden total loss | Pressure margin, segmented skirt |
| Radio loss while inverted | Depends on rule 2 above | Hold fans, stop drive, alarm |
| Fan battery sag | Slow loss | Land on a voltage and pressure limit |

An inverted drop from 2.4 m lands at about 6.9 m/s in 0.7 s, too fast for anyone to react to. Tether ceiling runs and pad the floor. Nobody stands under the car.

## Hazards

- **Ducted fans** throw debris and suck in fingers, hair and grit. Guard the inlet and wear eye protection.
- **LiPo packs** at these currents, in a car that will crash, need hard cases and somewhere safe to burn.
- **High-pressure gas is the most dangerous item in this project.** Only certified cylinders, regulators and fittings, with a relief valve downstream. No printed or home-machined pressure parts. Never point a charged system at anyone. CO2 also freezes skin and displaces air indoors.
- **Children.** This looks like a toy. Bystander distance and a physical arm switch come before the first powered run.

## Rules to check

Not legal advice.

- **FAA.** Federal law defines an aircraft as any contrivance "invented, used, or designed to navigate, or fly in, the air" (49 USC 40102(a)(6)). Small unmanned aircraft over 0.55 lb must be registered (14 CFR 48.15). A car that hovers under power could plausibly fall under this. A car off a ramp probably does not, but no FAA statement on this was found (OQ-11).
- **Cylinders.** DOT cylinders need periodic requalification (49 CFR 180.205 and 180.209). Those no more than 2 in diameter and under 2 ft long are excepted from the volumetric expansion test.
