# Fan car research

Goal: a 1/10 scale car that does what Tesla's October 2026 flying Roadster demo does: suck itself down, drive on walls and ceilings, then flip in the air off a ramp.

Status: research only. No parts bought, nothing built, no design frozen. Pass 2, 2026-12-25.

## Where it stands

1. **Suction and inverted driving are proven at this scale.** A Traxxas Slash with two 50 mm ducted fans has driven upside down. A 4x4 Slash version made about 19 lbf of downforce on an 8 lb car.
2. **The skirt is the hard part, not the fans.** Every build failed or struggled there first.
3. **A Slash is the right test mule but the wrong shape.** It is about 48 percent wider than a 1/10 Roadster. A scale-looking car needs a narrower chassis.
4. **Flying on cold gas works, and landing is the unsolved part.** A half-scale foam Cybertruck flipped repeatedly in late 2026 and never landed on its wheels, because its valves fired tens of milliseconds apart. At 1/10 the timing has to be tighter still.
5. **Getting from floor to wall may be harder than the ceiling.** On a 1 m radius ramp the gap under the middle of a Slash opens about 13 mm, which breaks the seal unless the skirt can follow it.
6. **The existing Slash firmware would cut the throttle on a wall or ceiling.** Its rollover guard goes to neutral past 50 degrees of roll in every mode except OFF.

## Owner decisions

| Date | Decision |
|---|---|
| 2026-12-25 | Research only for now |
| 2026-12-25 | The goal is a ramp flip, which includes driving inverted (OQ-01) |
| 2026-12-25 | This repo is public and the existing Slash details stay. Ask before adding more from any private repo (OQ-25) |

## Proposed order (a proposal, not a decision)

Stage 3 is the goal. Stage 4 makes it look right, if the owner wants that (OQ-04). Stage 5 is out of scope unless the owner reopens it.

| Stage | Proves | Main gate |
|---|---|---|
| 0. Bench plenum | Fan, tray and skirt hold target pressure on a flat board | Suction at least 2x car weight across the expected gap |
| 1. Floor car | Downforce while driving, stable over seams | Pressure never drops below target in a full run |
| 2. Wall, then ceiling | Vertical and inverted driving, tethered | Survives one fan failing |
| 3. Ramp and flip | Mid-air roll off a ramp, by gas thruster or flywheel | Lands on its wheels repeatedly over foam |
| 4. Scale car | Same systems in a 200 mm wide Roadster-shaped body | Mass budget closes |
| 5. Hover or powered hop | True lift | Go or no-go after stage 3 data |

## Files

- [01-reference-car.md](01-reference-car.md): how the real car works, and where sources disagree
- [02-prior-art.md](02-prior-art.md): RC fan cars and thruster cars, with measured numbers
- [03-existing-assets.md](03-existing-assets.md): what can be reused from the RC, ROS 2 and 3D printing work
- [04-sizing.md](04-sizing.md): suction, fan, mass and gas numbers
- [05-control-and-safety.md](05-control-and-safety.md): firmware gaps, failure handling, hazards, rules
- [06-pressure-sensing.md](06-pressure-sensing.md): sensor range, bus, and a four-port tray layout (OQ-22)
- [07-flip-control-timing.md](07-flip-control-timing.md): landing on the wheels, 1/10 timing budget, valve delay and roll control (OQ-20)
- [08-fan-battery-and-closed-loop.md](08-fan-battery-and-closed-loop.md): fan battery sag, pressure droop, and closed-loop fan speed on tray pressure (OQ-21)
- [09-firmware-architecture.md](09-firmware-architecture.md): standalone fan-car firmware or a Slash firmware mode (OQ-24)
- [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md): **start here if you are the next agent**. Each open question also has a GitHub issue
- [SOURCES.md](SOURCES.md): every source with how far it was read
- [tools/sizing.py](tools/sizing.py): the arithmetic, standard library only

## Rules for claims

These follow the Grumman research skill: no source, no finding. When two sources disagree, quote both and never average them.

- **Measured**: someone instrumented it and published the number.
- **Claimed**: stated by a maker or vendor, not independently checked.
- **Estimate**: calculated here from stated assumptions.
- **Inferred**: a conclusion drawn here from reading, not tested.

Once hardware exists, a result about our own car also carries its stage, so one stage is never read as proof of the next:

- **Modeled**: calculated or simulated.
- **Bench-tested**: measured on the bench, with the record linked.
- **Track-verified**: observed on the running car, with the run linked.

Everything in this folder about our own car is modeled today.
