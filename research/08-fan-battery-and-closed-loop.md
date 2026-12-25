# Fan battery sag and closed-loop pressure

OQ-21 ([#22](https://github.com/Grumman-AI/Grumman-AI-Fan-Car-RC/issues/22)): how much pressure is lost as the fan pack sags, and can fan speed be closed on pressure?

Research only. Nothing here was measured on our car. Every number carries a claim type (Measured, Claimed, Estimate, Inferred) and, because it is about our own car, the stage **Modeled**. Source keys point to [SOURCES.md](SOURCES.md). Arithmetic was checked with Python.

## 1. The problem

- [R6], the third Engineering After Hours car: "the fan batteries lose enough voltage after about six runs to require a recharge". 02-prior-art.md records that the builder scrapped that car, citing battery charging among the reasons.
- 05-control-and-safety.md already lists "Closed-loop fan speed on tray pressure, since fan batteries sag within a few runs" and "A fan battery separate from drive, with its own voltage cutoff handled as an alarm, never as a sudden stop." Its failure table says of fan battery sag: "Slow loss", handled by "Land on a voltage and pressure limit".
- Pressure targets from 04-sizing.md, tray 8.25 x 11 in (Estimate, Modeled):

| Car mass | 2x weight | 3x weight |
|---|---|---|
| 3.86 kg, mule as it stands | 5.2 inH2O | 7.8 inH2O |
| 4.6 kg, mule plus fan system | 6.2 inH2O | 9.3 inH2O |

- 04-sizing.md: "About 6 inH2O is measured with two 50 mm fans on 4S." So the 4.6 kg car starts at about 6.0 inH2O, just under its own 6.2 inH2O 2x target, before any sag (Inferred, Modeled).
- 04-sizing.md: "Run time at full fan power is about 2.8 minutes from a 4S 5000 mAh pack for two 50 mm fans." That is 2 x 43 A with 80 percent of the pack used (tools/sizing-output.txt, Estimate, Modeled). At 2 x 32.9 A the same rule gives about 3.6 minutes (Estimate, Modeled).

## 2. Fan current: two references, not averaged

| Reference | Per fan | Two fans | Label |
|---|---|---|---|
| 04-sizing.md fan table, "50 mm, 4S", 0.85 kgf | 43 A | 86 A | as listed in 04-sizing.md, citing [F2, F3] |
| FMS 50 mm 11-blade V2, 4S, [B4] | 32.9 A at 14.79 V under load, 486 W, 1,086 g static thrust | 65.8 A | Claimed (vendor listing) |
| RCGroups [F3], 39 A at 16.5 V | 39 A | 78 A | not re-read in this pass: RCGroups answered with a bot-check page, so this figure is not used for any number here |

The two currents that were read differ by about 30 percent. Both are carried through below. Which one our fans draw under a sealed tray is not sourced; a sealed tray starves the fan, and Brusell et al. [F1] show an axial fan behaves differently at small gaps.

## 3. Voltage sag model

Model: loaded pack voltage = resting voltage − I × R_pack. This is the first-order model in [B1]: "A LiPo cell behaves, to a good first approximation, like an ideal voltage source (the resting voltage, about 4.2 V full to roughly 3.7 V at half charge) in series with a small internal resistance R."

Assumptions (Estimate, Modeled):

- Fresh pack: R_pack = 4 × 3 mΩ + 2 mΩ leads = 14 mΩ, from [B1]: "a 4S pack of 3 mΩ cells is 12 mΩ before you count wires and connectors" and "add 2 mΩ for the main leads and connector".
- Aging pack: R_pack = 4 × 6 mΩ + 2 mΩ = 26 mΩ. The 6 mΩ per cell is an assumption for this model, not a measured pack.
- Sensitivity, aged 8 mΩ per cell as plotted in [B1] ("Dotted: an aged 8 mΩ cell"): 4 × 8 + 2 = 34 mΩ.
- Current held constant at the full-power value through the discharge. Real current falls as speed falls, so constant current overstates sag later in the run (Inferred, Modeled).
- Resting points: full 4.20 V/cell, mid-plateau 3.75 V/cell ([B1] uses "half charged (rest 3.75 V per cell = 15.0 V)"), near-empty 3.55 V/cell.
- ESC and connector drop beyond the 2 mΩ lead allowance: not sourced.

Floors from [B2]: "Set your ESC Low-Voltage Cutoff (LVC) or telemetry warning to 3.2V-3.4V/cell under load so the pack never hits the 3.0V danger floor." That is 12.8 to 13.6 V for 4S. [B2] also gives the hard cutoff as "never let it drop below 12.0V-13.2V (3.00V-3.30V/cell) under load".

### Loaded pack voltage

| Pack | State | Rest (V) | I = 65.8 A: sag (V) | loaded (V) | per cell | I = 86 A: sag (V) | loaded (V) | per cell |
|---|---|---|---|---|---|---|---|---|
| Fresh, 14 mΩ | full | 16.80 | 0.92 | 15.88 | 3.97 | 1.20 | 15.60 | 3.90 |
| Fresh, 14 mΩ | mid | 15.00 | 0.92 | 14.08 | 3.52 | 1.20 | 13.80 | 3.45 |
| Fresh, 14 mΩ | near-empty | 14.20 | 0.92 | 13.28 | 3.32 | 1.20 | 13.00 | 3.25 |
| Aging, 26 mΩ | full | 16.80 | 1.71 | 15.09 | 3.77 | 2.24 | 14.56 | 3.64 |
| Aging, 26 mΩ | mid | 15.00 | 1.71 | 13.29 | 3.32 | 2.24 | 12.76 | 3.19 |
| Aging, 26 mΩ | near-empty | 14.20 | 1.71 | 12.49 | 3.12 | 2.24 | 11.96 | 2.99 |
| Aged, 34 mΩ | full | 16.80 | 2.24 | 14.56 | 3.64 | 2.92 | 13.88 | 3.47 |
| Aged, 34 mΩ | mid | 15.00 | 2.24 | 12.76 | 3.19 | 2.92 | 12.08 | 3.02 |
| Aged, 34 mΩ | near-empty | 14.20 | 2.24 | 11.96 | 2.99 | 2.92 | 11.28 | 2.82 |

All Estimate, Modeled. Pack heat I²R at these currents: fresh 61 W at 65.8 A and 104 W at 86 A; aging 113 W and 192 W; aged 34 mΩ 147 W and 251 W (Estimate, Modeled). The draw is 13.2C at 65.8 A and 17.2C at 86 A on a 5000 mAh pack (Estimate, Modeled).

Reading the table (Inferred, Modeled):

- A fresh pack at 86 A starts at 15.60 V loaded, passes 13.80 V at mid-plateau and reaches 13.00 V near empty, inside the 12.8 to 13.6 V under-load warning band.
- An aging pack at 86 A is already at 12.76 V by mid-plateau, below the 12.8 V bottom of that band, and at 11.96 V (2.99 V/cell) near empty, under the 3.0 V/cell danger floor.
- The 86 A fresh case reproduces the 15.6 V → 13.8 V path exactly, which is why those round numbers appear below.

### Motor and ESC

Shaft speed of a brushless motor is set by the voltage that reaches the winding after the resistive drop: RPM ≈ Kv × (V_applied − I × R_m), with V_applied ≈ duty × V_pack for an ESC that chops the pack voltage. R_m for the fan motor is **not sourced**. ESC on-resistance and its effect on applied voltage are **not sourced**. So no RPM number is given here.

What is sourced: [B4] lists the FMS 50 mm V2 4S motor as "2627-4500kv" (Claimed) and "Volts under Load 14.79V" (Claimed). 4500 Kv × 14.79 V = 66,555 rpm is an unloaded, no-drop upper figure only (Estimate, Modeled); the real shaft speed is lower by the winding drop and the load.

Because R_m is not sourced, the pressure estimates below use loaded pack voltage as a stand-in for speed at 100 percent duty. If the winding drop is a large share of the applied voltage, speed falls faster than pack voltage and the pressure loss is worse than shown (Inferred, Modeled).

## 4. Pressure droop

Fan law, same fan and same air: pressure scales with speed squared. AMCA [B5]: "P2 = P1(ρ2/ρ1)1(N2/N1)2(D2/D1)2", where P is pressure. So at 100 percent duty, ΔP / ΔP_ref ≈ (V_load / V_ref)² (Estimate, Modeled).

Limits of that step (Inferred, Modeled): the fan laws assume similar flow conditions. Under a skirted tray the operating point is set by leakage, and [F1] shows an axial fan can behave badly when starved. Treat the square law as a first estimate until the bench sweep in section 7 measures ΔP against V.

Reference: fresh pack, full charge, loaded, at the same current. Baseline 6.0 inH2O (about 1.5 kPa; 6 inH2O = 1,495 Pa).

| Pack | State | I = 65.8 A: V | ΔP ratio | 6.0 → | I = 86 A: V | ΔP ratio | 6.0 → |
|---|---|---|---|---|---|---|---|
| Fresh | full | 15.88 | 1.000 | 6.00 | 15.60 | 1.000 | 6.00 |
| Fresh | mid | 14.08 | 0.786 | 4.72 | 13.80 | 0.782 | 4.69 |
| Fresh | near-empty | 13.28 | 0.699 | 4.20 | 13.00 | 0.694 | 4.17 |
| Aging | full | 15.09 | 0.903 | 5.42 | 14.56 | 0.872 | 5.23 |
| Aging | mid | 13.29 | 0.700 | 4.20 | 12.76 | 0.670 | 4.02 |
| Aging | near-empty | 12.49 | 0.619 | 3.71 | 11.96 | 0.588 | 3.53 |
| Aged, 34 mΩ | full | 14.56 | 0.841 | 5.05 | 13.88 | 0.792 | 4.75 |
| Aged, 34 mΩ | near-empty | 11.96 | 0.568 | 3.41 | 11.28 | 0.523 | 3.14 |

All Estimate, Modeled. Pressures in inH2O.

Round-number path at 86 A, fresh: 15.6 → 13.8 V loses 21.7 percent (6.0 → 4.70 inH2O); 15.6 → 13.2 V loses 28.4 percent (→ 4.30); 15.6 → 12.8 V loses 32.7 percent (→ 4.04) (Estimate, Modeled).

What that does to the targets (Inferred, Modeled):

- From 6.0 inH2O, a drop to the 5.2 inH2O target of the 3.86 kg mule is a 13.3 percent pressure loss, which is a speed or voltage drop of only 6.9 percent. On a fresh pack at 86 A the mid-plateau alone loses about 22 percent.
- 6.0 inH2O is already below the 6.2 inH2O 2x target of the 4.6 kg car, so no sag at all is tolerable there.
- At 4.04 inH2O the 4.6 kg car has about 1.3x its weight in suction, and the 3.86 kg mule about 1.55x. Both are under 2x. 04-sizing.md puts the worst holding case just past vertical at 1.67x to 1.94x for grip 0.6, so a sagged run can fall below even the hold-still limit on a wall.
- An aging pack loses 12.8 percent of pressure at full charge and 86 A before the run starts (6.0 → 5.23 inH2O). Pack age belongs in the pre-run check.

### Headroom: closed loop needs something in reserve

If the fans run at 100 percent duty from the start, the controller has no upward authority when the pack sags. It can only hold pressure by having started below the maximum (Inferred, Modeled).

To still reach P_target at the end voltage V_min, the fans must be able to make P_full = P_target × (V_full / V_min)² at the full-charge loaded voltage, and the starting duty is about V_min / V_full (Estimate, Modeled). V_full is the fresh full-charge loaded voltage at that current.

| Case | V_full | V_min | P_full / P_target | start duty | duty in reserve | 5.2 needs | 6.2 needs | 7.8 needs | 9.3 needs |
|---|---|---|---|---|---|---|---|---|---|
| 65.8 A, fresh to near-empty | 15.88 | 13.28 | 1.430 | 83.6% | 16.4% | 7.44 | 8.87 | 11.15 | 13.30 |
| 65.8 A, fresh to aging near-empty | 15.88 | 12.49 | 1.616 | 78.7% | 21.3% | 8.41 | 10.02 | 12.61 | 15.03 |
| 86 A, fresh to near-empty | 15.60 | 13.00 | 1.440 | 83.3% | 16.7% | 7.49 | 8.93 | 11.23 | 13.39 |
| 86 A, fresh to aging near-empty | 15.60 | 11.96 | 1.699 | 76.7% | 23.3% | 8.84 | 10.54 | 13.25 | 15.80 |
| 65.8 A, fresh to 13.6 V floor | 15.88 | 13.60 | 1.363 | 85.6% | 14.4% | 7.09 | 8.45 | 10.63 | 12.68 |
| 65.8 A, fresh to 12.8 V floor | 15.88 | 12.80 | 1.539 | 80.6% | 19.4% | 8.00 | 9.54 | 12.00 | 14.31 |
| 86 A, fresh to 13.6 V floor | 15.60 | 13.60 | 1.315 | 87.2% | 12.8% | 6.84 | 8.15 | 10.26 | 12.23 |
| 86 A, fresh to 12.8 V floor | 15.60 | 12.80 | 1.485 | 82.1% | 17.9% | 7.72 | 9.20 | 11.58 | 13.81 |

All Estimate, Modeled. "Needs" columns are inH2O at full charge, 100 percent duty.

Two ways to get that reserve (design options, not decisions):

1. **Derate the starting duty.** Hold the target at about 77 to 87 percent duty on a fresh full pack and spend the reserve as voltage falls. This only works if the fans at 100 percent can make the "needs" pressure. For 6.2 inH2O at the end of a fresh run that is about 8.9 inH2O at full charge. The measured baseline is about 6 inH2O, and 04-sizing.md estimates an ideal 50 mm fan pressure rise near 2,800 Pa (11 inH2O) from free-air thrust. Whether two 50 mm fans can hold 8.9 inH2O under the tray is not sourced (OQ-02).
2. **Oversize the fans or the voltage** and throttle back: 64 or 70 mm fans, or a higher cell count. 04-sizing.md lists 70 mm fans on 6S at 1.25 to 1.35 kgf and 2.09 kgf, with vendor claims of 2.2 kgf, and no measured pressure curve (OQ-02). The cost is mass, which raises the pressure target (OQ-03). [B2]: higher cell count "lets your power system deliver the same watts at lower amps, producing less heat and less voltage sag."

The start-duty figures assume duty scales applied voltage linearly and ignore the change in current, and so in sag, as duty changes (Estimate, Modeled).

## 5. Closed-loop pressure control (design only)

No firmware is written or proposed as code here.

**Loop.** Feedforward plus a PI trim on filtered tray pressure, using the sensors and four-port layout in [06-pressure-sensing.md](06-pressure-sensing.md) (OQ-22):

`u_cmd = u_ff(V_batt, P_target) + PI(P_target − P_filt)`

- `u_ff` sets the duty that should give P_target at the present loaded pack voltage, from the measured ΔP(V, duty) curve once it exists. Until then the curve is not sourced.
- The PI trim removes what the feedforward misses: skirt leakage, gap changes, pack aging.
- Filter: 06-pressure-sensing.md proposes polling at 500 to 1,000 Hz, low-pass, then decimating to the 200 Hz loop.
- Anti-windup on the integrator, and a slew-rate limit on `u_cmd` so a pressure error does not become a current spike into the LiPo. Slew limit value: not sourced.
- A minimum duty floor, so the loop never commands the fans off while the car is on a wall or ceiling.
- **Never cut the fans on low voltage.** 05-control-and-safety.md: the cutoff is "handled as an alarm, never as a sudden stop". On a wall or ceiling the response is alarm plus a controlled descent to the floor.

**Leak masking.** If a skirt lifts, tray pressure drops suddenly. A blind integrator winds up and drives the fans to 100 percent, which can hide the leak until the duty saturates (Inferred, Modeled). So track separately:

- `duty_margin = 100% − u_cmd`. A falling margin at steady pressure means the pack is sagging or leakage is growing.
- Asymmetry from the diamond ports: `P_left − P_right` and `P_front − P_rear`. 06-pressure-sensing.md notes side taps see the mid-belly gap on a ramp, and lists "`P_left` vs `P_right` asymmetry" against "Side-skirt fold or mid-belly ramp gap".
- A leak shows as pressure loss with asymmetry, or as duty climbing faster than pack voltage explains. Sag shows as duty climbing in step with falling pack voltage and no asymmetry (Inferred, Modeled).

**Alarm ladder (proposal).** Thresholds in pressure are the targets in section 1; voltage floors are from [B2]. Which rung maps to which action is Inferred, Modeled.

| Rung | Trigger to research | Response to research |
|---|---|---|
| Warning | Pack under load nearing 3.4 V/cell (13.6 V), or duty margin small while pressure still holds | Alarm. Finish the lap, do not start a wall or ceiling |
| Abort, wall or ceiling | Pressure below the 2x target for the present surface, or duty at 100 percent with pressure falling, or asymmetry over a leak threshold | Keep fans at the commanded duty, drive down to the floor, alarm |
| Emergency, floor | Pack under load at 3.2 V/cell (12.8 V), or pressure collapse | Stop on the floor. Fans stay on until the car is stopped and upright |

Other limits:

- ESC thermal limit: not sourced.
- Resting recovery: [B2] says a pack's voltage "dips under heavy throttle ("voltage sag") and rebounds once you let off the power". A resting reading after a run reads higher than the loaded voltage that set the pressure, so judge the pack under load (Inferred, Modeled).
- Margin against mass: the 4.6 kg car at about 6 inH2O is at about 1.9x, under its 2x target, before sag. Holding 3x (9.3 inH2O) through a run would need about 13.2 to 13.4 inH2O of full-charge capability on a fresh pack by the table above, above the ideal 11 inH2O rise estimated in 04-sizing.md. A second fan pack adds mass and raises the target; whether one or two packs wins is a mass question (OQ-03) (Inferred, Modeled).

## 6. What this narrows

- Sag alone, at constant full duty, takes a 6.0 inH2O baseline to about 4.7 inH2O by mid-plateau and about 4.0 to 4.2 inH2O near empty on a fresh pack, and lower on an aging one (Estimate, Modeled).
- Closed-loop pressure regulation is possible only with reserve: a starting duty of about 77 to 87 percent, or fans or voltage with more pressure to spare (Estimate, Modeled).
- Still open: the real pack resistance, the fan motor R_m, the current the fans draw under a sealed tray, and the measured ΔP against voltage and duty curve. Those need the bench sweep below.

## 7. Bench test design (do not run)

1. **Constant-duty discharge sweep.** Fans at fixed duty on the tray, log `V_pack`, `I_pack`, `ΔP` at all four ports, `T_esc`, `T_pack`, from 4.2 V/cell down to 3.3 V/cell under load. Repeat at 100 percent and at a derated duty, and with a fresh and an aged pack.
2. **Step response.** Step `u_cmd` and record `ΔP` to get the spool-up time constant and the pressure lag. This also feeds OQ-27, since prior builds had to spin the fans up before launch (02-prior-art.md, [R2]).
3. **Internal resistance between runs.** Measure per-cell IR after each run, and compare the sag in the log with I × R_pack.
4. **Leak step.** Lift one skirt edge briefly at fixed duty and under closed loop, to see whether the integrator masks the leak and whether the asymmetry signal catches it.

## Not sourced

- Fan motor winding resistance R_m, and ESC resistance.
- Current drawn by our fans under a sealed tray.
- RCGroups 39 A at 16.5 V: not re-read in this pass.
- Maximum tray pressure two 50 mm fans can hold at full charge.
- Pressure sensor and tubing lag, and loop slew limit.
- ESC thermal limit.
- Leak asymmetry threshold.
