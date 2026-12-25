# The reference car

The car in the owner's reference video (NBC, YouTube 3T3F-LNnfMI) is the production Tesla Roadster shown on 2026-10-15 at SpaceX McGregor, Texas. Nothing below has been independently tested; it is Tesla's account through interviews and press.

Source keys such as [T1] point to [SOURCES.md](SOURCES.md).

## Fan system [T2, T3, T4]

| Item | Value | Label |
|---|---|---|
| Fans | 4, in the rear diffuser | Claimed |
| Fan power | about 20 kW each, motors derived from a 12 kW heat pump compressor | Claimed |
| Fan speed | a little over 15,000 rpm | Claimed |
| Skirts | 4, independently deployed: front, rear, two sides | Claimed |
| Skirt material | rubber with nylon bristles, treated as a wear part | Claimed |
| Suction | up to 2 g; 4,700 kg shown while inverted | Claimed |

Two modes matter for a model:

- **Sealed, about 0 to 50 mph.** All four skirts down, high pressure difference, low flow.
- **Flowing, higher speed.** Front and rear skirts lift, and the fans help pull air through the diffuser.

A 1/10 car lives in the sealed mode. That is also the mode that gives inverted driving.

## Thrusters [T2, T3, T4]

| Item | Value | Label |
|---|---|---|
| Type | Cold gas, nitrogen or compressed air | Claimed |
| Thrust trim | One 200 L tank, 4 rear nozzles, left and right valves for yaw | Claimed |
| Rocket trim | 600 L total, 10 nozzles: 4 rear, 4 corner down-firing, 2 nose yaw | Claimed |
| Peak thrust | over 80 kN | Claimed |
| Hover time | about 4 to 5 s | Claimed |
| Control | One central vehicle dynamics controller; demo driven autonomously with a mannequin | Claimed |

## Size [T4, T7]

| | Full size | 1/10 |
|---|---|---|
| Wheelbase | 2,825 mm | 282 mm |
| Width | about 2,000 mm | 200 mm |
| Mass | target under 1,700 kg | 1.7 kg by pure geometric scaling |

## Where sources disagree

- **Mass.** Tesla's engineering lead says just under 1,700 kg. The CellCog physics write-up infers 2,350 kg from the demo. Not resolved.
- **Tank pressure.** 10,000 psi in an interview, 5,500 psi on the event screen.
- **Wheelbase.** Wikipedia (citing TopGear) gives 2,825 mm. One listing site gives 104 in (2,642 mm). See OQ-04.

## What does not scale

- **Suction pressure gets easier.** The real car needs roughly 8 kPa for 2 g. A 3.86 kg mule on a 0.0585 m2 tray needs about 1.3 kPa (estimate).
- **Seal gaps get harder.** A 1 mm gap is a tenfold larger share of the car's size at 1/10.
- **Everything happens faster.** Times scale with the square root of length, so a 4 s flight reads as about 1.3 s at 1/10. Control loops and valves have to be about three times quicker.
