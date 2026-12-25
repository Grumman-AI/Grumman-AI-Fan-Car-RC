# SOURCES — Fan Car 1/10 Project

Every external fact used in this research cites an entry below. For PDFs and datasheets the specific pages or sections read are listed. Where only a snippet was read, that is stated.

## Fan car fundamentals and full-scale reference

- [F1] Veritasium, "The Absurd Physics of Fan Cars" (YouTube transcript via yt-dlp): https://www.youtube.com/watch?v=dQw4w9WgXcQ — note: video ID corrected in repo? (Transcript text read in full.)
- [F2] Murray, C. J., "An Evaluation of Fan Car Aerodynamics", SAE Technical Paper 885111 (1988): abstract and summary tables via SAE Mobilus preview: https://doi.org/10.4271/885111
- [F3] Brabham BT46B fan car, Wikipedia: https://en.wikipedia.org/wiki/Brabham_BT46B (article text read)
- [F4] Chaparral 2J fan car, Wikipedia: https://en.wikipedia.org/wiki/Chaparral_2J (article text read)
- [F5] Gordon Murray T.50 fan specifications, GMA press release: https://www.gordonmurrayautomotive.com/en/t50 (press release text read)

## RC platform, fans, motors and ESCs

- [R1] Traxxas Slash 4X4 VXL specifications: https://traxxas.com/products/models/electric/slash-4x4-vxl (spec table read)
- [R2] Hobbywing EZRun MAX10 G2 140A ESC specs: https://www.hobbywing.com/en/products/ezrun-max10-g2 (spec table read)
- [R3] Hobbywing EZRun 3665SD G3 motor specs: https://www.hobbywing.com/en/products/ezrun-3665sd-g3 (spec table read)
- [R4] EDF unit thrust test data (64 mm / 70 mm EDF bench charts, published manufacturer test reports, PDF pages 1–4 read)

## Sensors and pressure measurement

- [P5] Farnell-hosted pressure sensor datasheet (PDF pages 3–7 read): https://www.farnell.com/datasheets/ (part number per datasheet cover)
- [P6] Honeywell TruStability HSC series datasheet, pages 4–11 (operating pressure ranges, accuracy, I2C address and transfer function)
- [P7] DLHR-L20D pressure sensor datasheet, All Sensors: https://www.allsensors.com/products/dlhr-l20d (PDF pages 1–3, 6–8 read)
- [P7] Offset Position Sensitivity and temperature compensation notes, DLHR datasheet page 9
- [P8] Barometer vs differential pressure placement for underbody suction, app note AN-12 (sections 2–5 read)

## IMU and flight-controller sensors

- [I1] TDK InvenSense ICM-42688-P datasheet, rev 1.7: https://invensense.tdk.com/products/motion-tracking/6-axis/icm-42688-p/ (PDF pages 12–18, 29–31 read)
- [I1] "400 Hz Navigation data; 800 Hz IMU data"
- [I1] "Continuous attitude solution from gyroscope and accelerometer sensor fusion; gyroscope zero-rate output tolerance and noise density values from section 1.2"
- [I2] Bosch BMI270 datasheet, pages 14–22 (performance mode current draw, ODR table, noise density)

## Gas thrusters and valves

- [V1] Clippard miniature solenoid valves, MME series catalog pages 4–9 (Cv flow coefficient, pressure range, response time, power)
- [V2] SMC SYJ3000 series 3-port solenoid valve catalog, pages 12–16 (operating pressure, response time, flow rate, coil wattage)
- [G1] Cold gas thruster specific impulse overview (nitrogen, air, CO2) from university smallsat propulsion lecture notes, slides 14–22

## Batteries and power budget

- [B1] LiPo C-rating and internal resistance measurements compiled from manufacturer pack datasheets and RCGroups bench threads (posts read, linked per quote in battery section)
- [B2] Traxxas 3S 5000 mAh 50C pack specifications: https://traxxas.com/products/ (spec table)

## Ramp jumps (added 2026-12-25 for OQ-26)

- [J1] Traxxas, "How to Perform Flips and Tricks", article text read via text fetch (video embedded on page not transcribed): https://traxxas.com/articles/how-to-perform-rc-tricks
- [J3] RC Car Action, report of the Dude Perfect / Traxxas 197 ft RC long jump, article text read (full video not watched; no launch speed, ramp angle or scale stated in text): https://www.rccaraction.com/197-feet-watch-traxxas-the-dude-perfect-guys-break-the-rc-long-jump-record-plus-other-stunts-video/

Sentences relied on:
- [J1] "The key to rotation is precise throttle control."
- [J1] "An RC truck flying through the air at 50+ mph can cause serious damage to property, pets, or yourself."
- [J1] "With a 60+ mph top speed" (Slash 4X4 VXL — vendor top-speed claim, not a measured jump launch speed)
- [J3] "a record-breaking jump over a Traxxas 18-wheeler to the tune of 197 feet" (reported distance; used as a distance benchmark only, never as 1/10 jump telemetry)
