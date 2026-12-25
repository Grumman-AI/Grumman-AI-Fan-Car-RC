# Fan car research

Goal: a 1/10 scale car that does what Tesla's October 2026 flying Roadster demo does: suck itself down, drive on walls and ceilings, then hop and flip.

Status: research only. No parts bought, nothing built, no design frozen. Pass 1, 2026-12-25.

## Where it stands

1. **Suction and inverted driving are proven at this scale.** A Traxxas Slash with two 50 mm ducted fans has driven upside down. A 4x4 Slash version made about 19 lbf of downforce on an 8 lb car.
2. **The skirt is the hard part, not the fans.** Every build failed or struggled there first.
3. **A Slash is the right test mule but the wrong shape.** It is about 48 percent wider than a 1/10 Roadster. A scale-looking car needs a narrower chassis.
4. **Cold gas can flip the car but should not be asked to lift it.** The best RC rig found measured just under 18 N. The mule weighs about 38 N.
5. **The existing Slash firmware would cut the throttle on a wall or ceiling.** Its rollover guard goes to neutral past 50 degrees of roll in every mode except OFF.

## Proposed order (a proposal, not a decision)

| Stage | Proves | Main gate |
|---|---|---|
| 0. Bench plenum | Fan, tray and skirt hold target pressure on a flat board | Suction at least 2x car weight across the expected gap |
| 1. Floor car | Downforce while driving, stable over seams | Pressure never drops below target in a full run |
| 2. Wall, then ceiling | Vertical and inverted driving, tethered | Survives one fan failing |
| 3. Ramp and flip | Mid-air roll with small gas thrusters off a ramp | Lands on its wheels repeatedly over foam |
| 4. Scale car | Same systems in a 200 mm wide Roadster-shaped body | Mass budget closes |
| 5. Hover or powered hop | True lift | Go or no-go after stage 3 data |

## Files

- [01-reference-car.md](01-reference-car.md): how the real car works, and where sources disagree
- [02-prior-art.md](02-prior-art.md): RC fan cars and thruster cars, with measured numbers
- [03-existing-assets.md](03-existing-assets.md): what can be reused from the RC, ROS 2 and 3D printing work
- [04-sizing.md](04-sizing.md): suction, fan, mass and gas numbers
- [05-control-and-safety.md](05-control-and-safety.md): firmware gaps, failure handling, hazards, rules
- [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md): **start here if you are the next agent**
- [SOURCES.md](SOURCES.md): every source with how far it was read
- [tools/sizing.py](tools/sizing.py): the arithmetic, standard library only

## Rules for claims

These follow the Grumman research skill: no source, no finding. When two sources disagree, quote both and never average them.

- **Measured**: someone instrumented it and published the number.
- **Claimed**: stated by a maker or vendor, not independently checked.
- **Estimate**: calculated here from stated assumptions.
- **Inferred**: a conclusion drawn here from reading, not tested.
