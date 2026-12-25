# Pressure sensing

Research only. No purchase, no firmware, no CAD. Every figure about this car is **Modeled**. Source keys such as [P1] point to [SOURCES.md](SOURCES.md).

OQ-22 asked for a part near 0 to 5 kPa, faster than 200 Hz, that a Teensy 4.1 can talk to, and a port layout that sees a front or side leak. This note names that part family and that layout.

## Requirements from 04-sizing.md and 05-control-and-safety.md

Tray 8.25 × 11 in (0.0585 m²), as on the 4x4 build [04-sizing.md]. Suction target is 2× car weight as a floor, 3× as comfortable.

| Case | Suction | inH2O | Pa | kPa | Label | Stage |
|---|---|---|---|---|---|---|
| 3.86 kg mule, 2× | 5.2 inH2O | 5.2 | 1,293 | 1.29 | Estimate from [tools/sizing-output.txt](tools/sizing-output.txt) | Modeled |
| 3.86 kg mule, 3× | 7.8 inH2O | 7.8 | 1,940 | 1.94 | Estimate | Modeled |
| 4.6 kg mule plus fan system, 2× | 6.2 inH2O | 6.2 | 1,541 | 1.54 | Estimate | Modeled |
| 4.6 kg mule plus fan system, 3× | 9.3 inH2O | 9.3 | 2,311 | 2.31 | Estimate | Modeled |
| Two 50 mm fans on 4S, sealed tray | 6 inH2O | 6 | 1,495 | 1.49 | Measured on the cited 4x4 build, converted with `INH2O = 249.089` in [tools/sizing.py](tools/sizing.py) | Modeled for this car |

04-sizing.md states the operating band as about 6 to 9 inH2O for the mule, and 9.3 inH2O at 3× on 4.6 kg. Converted with this repo's constant: **about 1.5 to 2.3 kPa vacuum under the tray**.

Sensor range: 0 to 5 kPa (0 to 20 inH2O) or bidirectional ±5 kPa (±20 inH2O) / ±1 psi (±6.89 kPa) gives about 2× headroom over 2.31 kPa without saturating at the 3× target. Bidirectional avoids clipping on positive transients (ground slap on landing, reverse flow through a dead fan). Unidirectional 0 to +5 kPa gauge is usable if Port 1 / high is ambient and Port 2 / low is the tray, because suction is `P_tray < P_amb`.

Sample rate: **above 200 Hz required**. 05-control-and-safety.md and 03-existing-assets.md keep the first cars on a Teensy 4.1 with a VectorNav VN-100S at 200 Hz. Prefer an internal update of **≥500 to 1,000 Hz** so the firmware can low-pass and decimate to the 200 Hz control loop without aliasing. That 500 to 1,000 Hz preference is an Estimate for this car, not a vendor spec.

Electrical: the Teensy 4.1 is 3.3 V. Pins accept 0 to 3.3 V, are **not 5 V tolerant**, analog range is fixed at 0 to 3.3 V, and analogRead is 10 bits by default; the hardware can be set to 12 bits but PJRC says only about 10 bits are normally usable because of noise [P13]. Digital 3.3 V SPI or I2C is the interface that matches the board. Analog 5 V parts need a divider, RC anti-aliasing, and ratiometric tracking of a 5 V rail the Teensy does not have.

On a 1 m radius ramp, mid-belly opens about 13 mm while the tray ends open about 3.3 mm [04-sizing.md]. The side skirts take that gap first. Front and rear taps alone miss a mid-belly side peel.

## Candidate comparison

Vendor numbers below are **Claimed**. Mass, price, and any cell that was not on a page actually read are **not sourced**. Do not average two revisions.

Conversions in the kPa column use `INH2O = 249.089` Pa and `PSI = 6894.76` Pa from sizing.py. They are Estimates. Honeywell's own 40 mbar = 4 kPa = 20 inH2O grouping is slightly coarser than that constant (20 inH2O = 4.98 kPa here).

### Honeywell TruStability HSC Series [P1, P2]

Read: Digikey PDF of Honeywell `50099148-A-EN`, August 2014 [P1], plus the Honeywell US and CA product pages [P2]. Honeywell lists a 6.31 MB HSC datasheet dated 8/21/2025 on those pages; that CDN file was not downloaded here. The Mouser path in the issue note returned an HTML interstitial, not a PDF. Manualshelf returned HTTP 403.

| Item | `020ND` | `060MD` | `001PD` |
|---|---|---|---|
| Range (catalog) | ±20 inH2O differential | ±60 mbar differential | ±1 psi differential |
| Range (this repo's constants) | ±4.98 kPa | ±6.00 kPa | ±6.89 kPa |
| Working / over / burst (table unit = row unit) | 175 / 350 / 550 inH2O | — / 850 / 1,000 mbar | — / 10 / 15 psi |
| Common-mode | 4,200 inH2O | 10,000 mbar | 150 psi |
| Total error band | ±1% FSS | ±1% FSS | ±1% FSS |
| Accuracy | ±0.25% FSS BFSL (digital and analog tables) | same | same |
| Orientation (±1 g) | ±0.1% FSS typical for ranges in the ≤40 mbar / 4 kPa / 20 inH2O class. **Not** ±0.15%. Insignificant above 40 mbar / 4 kPa / 20 inH2O | insignificant per note 9 of Table 5/6 | insignificant per note 9 |
| Supply, 3.3 V option | **Tight:** analog Table 5 for ≤40 mbar / 4 kPa / 20 inH2O is 3.27 to 3.33 V. Digital Table 6 prints the same 3.27 / 3.3 / 3.33 V row for the <40 mbar / 4 kPa / 20 inH2O class | analog Table 5 for ≥60 mbar / 6 kPa / 1 psi is 3.0 to 3.6 V | same wide 3.0 to 3.6 V window |
| Current, 3.3 V digital | 3.1 mA typ, 3.9 mA max | same table | same table |
| Update | analog about 1 kHz, digital about 2 kHz | same | same |
| Digital response | 0.46 ms typical | same | same |
| Digital resolution | 12-bit min; 14-bit output word (`2^14` counts, 0 to 16383) | same | same |
| Bus | SPI 50 to 800 kHz, or I2C 100 to 400 kHz | same | same |
| I2C factory addresses | catalog codes 2–7: `0x28`, `0x38`, `0x48`, `0x58`, `0x68`, `0x78`. Six discrete addresses, not every value from `0x28` to `0x78` | same | same |
| SPI on SIP | not available | not available | not available |
| Port barb (DIP AN axial, for reference) | Ø4.93 mm [0.194 in], length 7.95 mm [0.313 in] | same package drawing | same |
| SMT radial barb | Ø1.93 mm [0.076 in] | same | same |
| Mass | **not sourced** (not in [P1]) | **not sourced** | **not sourced** |
| Price | **not sourced** | **not sourced** | **not sourced** |

Differential output is Port 1 minus Port 2 [P1 Table 4]. Diagnostics are a catalog option (`D` on, `N` off). Status bits in the first two MSBs of the 16-bit word: `00` valid, `01` command mode, `10` stale, `11` diagnostic fault (option must be selected) [P17].

`020ND` matches the 0 to 5 kPa band most closely. `060MD` and `001PD` give more headroom and the wide 3.0 to 3.6 V window, which is easier on a Teensy 3.3 V rail that is not specified to 3.27 to 3.33 V [P13].

### TE Connectivity MS4525DO [P4, P5, P6]

Read: TE English datasheet via DocumentDelivery [P4]; TE product page `4525DO-DS3BK001GSF` [P6]; Farnell PDF 3668668 with the older 3 g mass [P5]. The issue's Mouser URL `.../3/2640/1/ENG_DS_MS4525DO_B11.pdf` was not readable (403 / HTML). TE's product page names the current file `ENG_DS_MS4525DO_B11.pdf`. A "07/2023" calendar stamp was **not sourced** on the pages read. A separate "04/2019" revision date was **not sourced**; the 3 g figure appears on the Farnell PDF and on a CDI copy dated 09/2017 in a search snippet, which is not the same as 04/2019.

| Item | `001D` differential / `001G` gauge, 1 psi |
|---|---|
| Range | 1 psi = 6.89 kPa = 27.7 inH2O (Estimate from sizing.py) |
| Supply | 3.3 V or 5.0 V specified; absolute max 2.7 to 5.5 V |
| Bus | I2C `I`=`0x28`, `J`=`0x36`, `K`=`0x46`, plus `0`–`9` = `0x48`–`0x51`; or SPI (not on pin style `L`) |
| ADC | 14-bit pressure, 11-bit temperature [P4, P6] |
| Update | 0.5 ms (note 6: time to subsequent valid data after POR start of 8.4 ms) |
| Accuracy | ±0.25% span (BFSL at 25 °C) |
| TEB | ±1.0% span |
| Overpressure | not to exceed 300 psi, both ports. TE product page labels this "Prüfdruckbereich / Proof Pressure Range: 300 psi" [P6] |
| Burst, Table 1, range `001` | 20 psi, DS and SS/TP/MM |
| Mass | **1.43 g min, 2.02 g max** on [P4]. **3 g** (single typical, no min/max) on [P5]. Quote both. Do not average. |
| Ports | 1/8 in barb, mates with 3/32 in ID tubing [P4] |
| Price | **not sourced** |

`001D` is bidirectional ±1 psi. `001G` is 0 to 1 psi gauge. For tray suction, `001D` (or a gauge part with Port 1 = tray vacuum referenced to ambient) is the match. Output is not ratiometric to supply [P4 note 1]. Needs a 100 nF capacitor within 2 cm of the sensor.

### Amphenol All Sensors DLHR Series [P7]

Read: All Sensors `DS-0350` Rev C, full converted text [P7]. The issue's Mouser `pdfDocs/DLHRseries.pdf` URL returned HTML, not a PDF; the same series document was read from allsensors.com.

| Item | `DLHR-L20D` | `DLHR-L20G` | `DLHR-L30D` |
|---|---|---|---|
| Range | ±20 inH2O (5,000 Pa in their table, approximate) | 0 to 20 inH2O | ±30 inH2O |
| Proof / burst | 200 inH2O / 500 inH2O | 200 / 500 | 200 / 500 |
| Supply | feature line 1.68 to 3.6 V; recommended 1.75 to 3.60 V; abs max 3.63 V | same | same |
| Bus | auto I2C or SPI. Default I2C `0x29` (decimal 41). Option `2` is `0x28`. SPI SCLK 0.05 to 5 MHz. **SIP is I2C only** | same | same |
| Resolution | 16 / 17 / 18 bit order options | same | same |
| Offset position sensitivity (±1 g), L05x–L60x | ±0.05% FSS typical (CoBeam²) | same | same |
| **tDU Start-Single** | 16-bit typ 2.80 / max **3.1 ms**; 17-bit 3.20 / **3.6 ms**; 18-bit 3.70 / **4.1 ms** | same table | same table |
| tDU Start-Average2 | 16-bit max 6.0 ms (below 200 Hz if used as the period) | same | same |
| Mass | **not sourced** | **not sourced** | **not sourced** |

tDU is exclusive of communications, command received to end of busy [P7 note 7]. Start-Single max 4.1 ms is 244 Hz, which clears the 200 Hz floor. It does **not** clear the 500 to 1,000 Hz oversample preference. Average2 and heavier averages fall through 200 Hz. The part is command-and-wait, not a free-running 2 kHz stream. Four sensors can still overlap conversions if each gets Start-Single before the wait, then all are read; that is a firmware sketch, not a test.

DLHR stays a **conditional** spare: tDU is sourced and Start-Single is fast enough for 200 Hz, but it is the wrong shape for 500 to 1,000 Hz decimation next to the VN-100S.

### Honeywell ABP2 Series [P8, P9]

Two English PDFs share document number `32350268` and disagree on the analog column. Quote both. Do not average.

**Issue 1** (Honeywell EDAM, English) [P8]: "Calibrated output values for pressure and temperature are updated at approximately 200 Hz." Table 2 update/data rate: analog typical **1,000 samples/s**; digital min **161**, typical **204** samples/s. Digital supply 1.8 to 3.6 V. Startup analog max 5 ms, digital max 2.5 ms to first command.

**Issue A** (Digikey `ABP2_DS.pdf`) [P9]: digital-style table with startup typical **7.5 ms** and data rate (command `AAHEX`) **161 / 204 samples/s**. The 7.5 ms line is startup, not the sample period. 1/204 s = 4.9 ms and 1/161 s = 6.2 ms (Estimates). A "~7.5 to 10 ms sample period" was **not sourced** on either PDF.

Ranges exist: `020ND` ±20 inH2O, `025KD` ±25 kPa, `001PD` ±1 psi [P8].

**Why ABP2 is marginal / not preferred:** the digital path sits at or below the 200 Hz floor (161 min is below, 204 typ is barely above). Analog typical 1,000 samples/s would meet rate, and then hits the Teensy 4.1 analog problems below. Either way it is the wrong pick next to HSC or MS4525DO.

### NXP / ST analog baseline, bench only

These are 5 V analog parts. They are a U-tube / data-logger reference, not a Teensy-native car sensor.

**MPXV5004DP** [P10], ST `DS15287` Rev 1, July 2026: 0 to 3.92 kPa (400 mm H2O), VS 4.75 to 5.25 V, VOFF 1.0 V typical, full-scale span 3.92 V typical at 400 mm H2O so about 1.0 to 4.92 V. Accuracy ±1.5% VFSS (0 to 100 mm H2O, autozero), ±2.5% (100 to 400 mm H2O, autozero), ±6.25% without autozero. PMAX 16 kPa. **Response time: not sourced** on this ST datasheet. Utmel lists 1 V to 4.9 V and 0 to 3.92 kPa for this part [P16]; that is a distributor table, not the ST PDF.

**MPXV5010DP** [P11], ST `DS15238` Rev 1, May 2026: 0 to 10 kPa (1,019.78 mm H2O), VS 5.0 V, Voff 0.2 V typical, VFSO 4.7 V typical, response 1.0 ms typical, ±5.0% VFSS. Freescale's older PDF on Octopart [P15] states the same 0.2 to 4.7 V and 1.0 ms, and Pmax **75 kPa**. ST [P11] lists Pmax **40 kPa**. Quote both. Do not average. Freescale Table 3: 4.0 g (case 867), 1.5 g (case 482). That mass table is **not** in the ST rebrand.

**MPXV7002DP** [P12], ST `DS15258` Rev 1, June 2026: ±2.0 kPa, VS 5.0 V, Voff 0.5 V typical, VFSO 4.5 V typical, ±2.5% with autozero / ±6.25% without, response 1.0 ms. ±2.0 kPa = ±8.03 inH2O (Estimate). **It clips below the 9.3 inH2O (3×) target** on the 4.6 kg mule.

Why 5 V analog is a poor car interface: the Teensy 4.1 ADC is 0 to 3.3 V fixed, not 5 V tolerant, about 10 usable bits [P13]. A 5 V ratiometric output needs a divider (gain and tempco error), an anti-alias RC, and a 5 V rail that tracks the sensor. Digital 3.3 V SPI does none of that.

## Recommended pick and bus (research only)

**Primary: Honeywell TruStability HSC, 3.3 V, SPI, DIP or SMT dual port, diagnostics on.** Range pick, in order:

1. `060MD` (±60 mbar / ±6 kPa) or `001PD` (±1 psi / ±6.89 kPa) if the Teensy 3.3 V rail is a normal regulator. Wide 3.0 to 3.6 V window, still about 2.6× to 3.0× headroom over 2.31 kPa.
2. `020ND` (±20 inH2O / ±4.98 kPa) if the 3.27 to 3.33 V supply window can be held. Closest to the 0 to 5 kPa requirement statement.

**Peer: TE MS4525DO, 3.3 V, SPI (or I2C `0x28` / `0x36` / `0x46`), `001D` 1 psi.** 0.5 ms update, 14-bit, dual side port, 1.43 to 2.02 g on the current TE sheet. Same job. Mass is known; HSC mass is not.

**SPI with one chip-select per sensor, not a shared single-address I2C bus.** Four sensors on one SPI port need four CS pins and share MOSI/MISO/SCK. A CS fault isolates one channel. A stuck I2C slave on a shared address (or a mux) takes the whole set. SPI clocking is deterministic; I2C clock-stretch and NACK recovery on a vibrating chassis is not. HSC *can* be ordered with six distinct I2C addresses, so a mux is not required if those codes are used. SPI is still the cleaner car bus.

Teensy 4.1 has **3 hardware SPI ports** and **3 I2C ports** [P13]. One SPI port plus four CS pins is enough. Keep I2C for the VN-100S if that is how it is already wired (03-existing-assets.md does not state the VN-100S bus; **not sourced** here).

DLHR is a spare if HSC/MS4525DO are unavailable: 3.3 V, Start-Single only, do not use Average commands in the control loop. ABP2 digital is too slow. MPXV* analog is bench-only. MPXV7002DP is the wrong range.

No catalog listing is frozen. No order is placed.

## Port count and placement

Tray 8.25 × 11 in, top-down. Wheelbase of the mule is longer than 11 in; the 11 in side is the long axis of the tray as used in 04-sizing.md.

```
                    FRONT (direction of travel)
         +---------------- 8.25 in ----------------+
         |                                         |
         |                 P_front                 |
         |                                         |
         |  P_left                         P_right |   11 in
         |            (fans / plenum)              |
         |                                         |
         |                 P_rear                  |
         |                                         |
         +-----------------------------------------+
                    REAR

  P_amb (optional): static tap outside rotor wash
                    and outside the sealed electronics bay
```

**4-port perimeter diamond, recommended for Stage 0 and Stages 1–3:** `P_front`, `P_rear`, `P_left`, `P_right`, plus optional `P_amb`.

On a 1 m radius ramp the mid-belly opens about 13 mm while the ends open about 3.3 mm [04-sizing.md]. That geometry hits the **side skirts first**. Front and rear taps alone see the ends, which are still near 3 mm. Side taps at mid-length (`P_left`, `P_right`) are the ones that see the 13 mm peel.

**2-port front/rear only is a degraded fallback.** It matches the "front and rear at least" line in 05-control-and-safety.md, and it misses mid-belly side peel. Do not treat it as equivalent to the diamond.

### Failure-mode signatures (Modeled / Inferred)

| Pattern | Read it as | Do not read it as |
|---|---|---|
| Uniform drop on all four tray ports | Fan sag / pack droop (OQ-21), or one-fan-out bleed (OQ-06) | A single skirt fold |
| `P_front` drops, others hold | Nose lift or front-skirt fold | Fan sag |
| `P_left` vs `P_right` asymmetry | Side-skirt fold or mid-belly ramp gap | Symmetric fan loss |
| `P_rear` drops, others hold | Trailing peel or that-end stall / duct leak | Pack sag |
| Zero variance, or NACK, or status `11` / out-of-range status | Sensor or bus fault | Suction loss |
| Status `10` stale | Poll faster than the part updates, or a stuck buffer | A leak |

Never conflate a dead sensor with a dead seal. The diagnostic bits and a `P_amb` reference exist so those two failures stay distinct.

## Installation, pneumatic, and fusion notes (design only)

Polarity: suction is negative gauge, `P_tray < P_amb`. For a unidirectional 0 to +5 kPa part, wire Port 1 / high = ambient and Port 2 / low = tray. Prefer bidirectional `020ND` / `060MD` / `001PD` / `001D` so a landing slap or reverse flow is a number, not a rail.

`P_amb` sits in static air, out of the fan exhaust plume and off the ram-pressure nose. Putting the reference in the electronics bay only works if that bay is not sealed against the tray and not in rotor wash.

Equal-length, short, stiff tubing on the four tray ports. Length mismatch is phase skew, which looks like a leak in a differential check. Acoustic / RC lag of a given ID, length, and volume is **not sourced** (not computed here). Treat lag as Modeled / Estimate until a tubing step test is run.

Flush static taps, normal to the tray face. A tap that points into fan inlet flow reads dynamic pressure. Recessed standpipe or a sintered / foam baffle so grit does not sit on the silicon. Honeywell already warns that TruStability parts are dead-ended and that particulates accumulate [P1].

Sampling next to the VN-100S at 200 Hz (03-existing-assets.md, 05-control-and-safety.md): poll HSC or MS4525DO at 500 to 1,000 Hz, anti-alias / low-pass, then decimate to the 200 Hz loop. Log raw, filtered, status bytes, and a timestamp aligned to the IMU quaternion. 05-control-and-safety.md already says to use the quaternion, not Euler, on a wall.

### Stage 0 bench checklist (do not run)

- Zero-offset autozero on boot, part still, both ports open to ambient, then again after a 90° and 180° flip (orientation check against the ±0.1% / ±0.05% FSS figures).
- Dead-head and gap sweep of the tray against a U-tube manometer, 0 to about 15 mm, as already listed in OPEN_QUESTIONS.md.
- Tubing length step: same port, two hose lengths, look at delay and amplitude.
- Dust-screen delta-P: with and without the baffle.
- Vibration tap on the sensor body; digital status must not go `11` on a tap that is not a burst.
- One-fan-out decay capture (OQ-06): all four ports, plus `P_amb`.

## What this does not settle

HSC mass, ABP2 vs HSC price, the 8/21/2025 Honeywell CDN PDF vs the 2014 Digikey file, a frozen catalog listing, and any bench number. Those wait on a stock check (OQ-05) and Stage 0. The OQ-22 criteria (a 0 to 5 kPa-class part, >200 Hz, Teensy-native bus, front-and-side layout) are answered from the datasheets above.
