# Sources

All accessed 2026-12-25.

## Reference car

- [T1] NBC report, the owner's reference: https://www.youtube.com/watch?v=3T3F-LNnfMI
- [T2] MotorTrend technical article: https://www.motortrend.com/news/tesla-roadster-thrust-system-spacex-technology-explained
- [T3] Car and Driver: https://www.caranddriver.com/news/a74165059/tesla-roadster-thrusters-fan-system-explained/
- [T4] Interviews with Tesla's vehicle engineering lead, transcripts read: YouTube 22rvpUecLts, 6D5MlPZQFOw, SYDQr6NKyv4
- [T5] CellCog physics analysis, a blog, its mass figure is inferred: https://cellcog.ai/blog/tesla-roadster-physics/
- [T6] Tesla product page: https://www.tesla.com/roadster
- [T7] Wikipedia: https://en.wikipedia.org/wiki/Tesla_Roadster_(second_generation)

## RC builds, transcripts read

- [R1] Can a Fan Car Drive Upside Down?: https://www.youtube.com/watch?v=6BUtn0xp6AE
- [R2] 241% More Grip with a Fan Car: https://www.youtube.com/watch?v=32zCMaGEY8I
- [R3] I Put a Cold Gas Thruster on my RC Rocket Car: https://www.youtube.com/watch?v=pKmrZ8ir6c0
- [R4] ProjectAir fan car: https://www.youtube.com/watch?v=yAXjDo-2Xls and https://projectair.co.uk/blogs/articles/rc-car-extreme-downforce
- [R6] Engineering After Hours, third fan car: https://www.youtube.com/watch?v=HS_hMVkI6lg
- [R7] Hacksmith, half-scale flipping Cybertruck: https://www.youtube.com/watch?v=pZc1O9sgAgA
- [R8] C2C Rocketry CO2 thruster, description only, no speech: https://www.youtube.com/watch?v=KGu_F2BFOgI
- [R9] BPS.space roll control thrusters: https://www.youtube.com/watch?v=10Pdl0Omet8
- [R5] Hackaday summary: https://hackaday.com/2021/02/03/driving-upside-down-with-an-rc-fan-car/

Sentences relied on:

- [R3] "The max thrust that I was able to achieve was just shy of 4 lb."
- [R6] "the fan batteries lose enough voltage after about six runs to require a recharge"
- [R7] "The rear left thruster fired maybe 60 or 70 milliseconds after the rest of the thrusters."
- [R7] "we've got a deviation of 180 milliseconds", later "less than a 50 millisecond deviation"
- [R8] "Produced around 9.6 pounds of thrust with a chamber pressure of around 835 psi."
- [R9] "even when you get into valves that are like several hundred dollars I'm unable to find ones that give me a good enough mass flow rate"
- [F6] "it's consuming 350 watts to make 220 grams of thrust"
- [R3] "if I double that to 40 g of CO2 in a second, I'm going to get about 5.7 lbs of thrust" (a calculation, before any test)

Transcripts are speech to text. Check a number against the video before building to it.

## Fans and suction

- [F1] Brusell et al. 2017, ducted fan adhesion, accepted manuscript, results tables read: https://www.diva-portal.org/smash/get/diva2:1672184/FULLTEXT01.pdf
- [F2] Flite Test forum thrust measurements: https://forum.flitetest.com/index.php?threads/edf-thrust-references-and-measurement.77109/
- [F3] RCGroups thrust measurements: https://www.rcgroups.com/forums/showthread.php?t=3138889
- [F6] rctestflight, Dyson motor as a thruster: https://www.youtube.com/watch?v=evNS6bbfin4
- [F7] Handheld vacuum listing, 680 L/min and 20 kPa, vendor claim, excerpt only: https://www.lowes.com/pd/JOWEI-Cordless-Handheld-Car-Vacuum-and-Air-Blower-with-80000-RPM-Brushless-Motor/106546715
- [F4] Wall-climbing robot impeller study, about 3.5 to 3.7 kPa measured, excerpt only: https://pmc.ncbi.nlm.nih.gov/articles/PMC9187699/
- [F5] Edge leakage study, excerpt only: https://www.mdpi.com/2076-3417/15/1/80

## Chassis, tanks and rules

- [C1] Traxxas Slash 4x4 dimensions, search excerpts from Traxxas and Modelsport listings: https://traxxas.com/slash-4x4-brushless-68454-4
- [C2] 13 ci tank mass, one marketplace listing: https://www.amazon.com/dp/B0CSYN2NJH
- [C3] Tank size guide, a vendor blog: https://powair-hpa.com/paintball-air-tank-sizes-guide/
- [C5] EuroRC body size guide, chassis table read: https://www.eurorc.com/page/138/rc-car-body-size-guide
- [V1] Festo MHJ10 datasheet, excerpt only: https://www.motionworld.com/assets/MHJ_datasheet.pdf
- [C4] Cold gas thruster overview: https://en.wikipedia.org/wiki/Cold_gas_thruster
- [L1] 14 CFR 48.15, read: https://www.ecfr.gov/current/title-14/chapter-I/subchapter-C/part-48/subpart-A/section-48.15
- [L2] Aircraft definition as quoted by the FAA, excerpt only: https://www.federalregister.gov/documents/2015/10/22/2015-26874/
- [L3] 49 CFR 180 subpart C, excerpt only: https://www.ecfr.gov/current/title-49/subtitle-B/chapter-I/subchapter-C/part-180/subpart-C

## Found, not yet read

- Lars-asaurus cold gas test, 150 psi, skimmed, no thrust figure taken: https://www.youtube.com/watch?v=Zfncnn1HWvE
- Crazy Think, "100% Flying RC Tesla Car": https://www.youtube.com/watch?v=pBvB32bDdok
- rctestflight ducted fan jet car, start only: four 50 mm fans on a 1/14 buggy: https://www.youtube.com/watch?v=mp5WJwT7HW0
- rctestflight, printed impeller against a Dyson motor: https://www.youtube.com/watch?v=8RSoA-aB7ZU
- Evan Lang, cold gas landing rocket, skimmed: https://www.youtube.com/watch?v=--sUAICq0Ek
- ProjectAir, "Vacuum Effect RC Car": https://www.youtube.com/watch?v=KUjRkqiQwXc
- "Rocket Science 103: Cold-Gas Thruster Analysis", Utah State course notes (MAE 5900), includes paintball tank math

## Pressure sensors and Teensy

All accessed 2026-12-25. How far each was read is stated. Sentences below are the ones used.

- [P1] Honeywell TruStability HSC Series datasheet, `50099148-A-EN`, August 2014, Digikey host, converted text of the full PDF: https://media.digikey.com/pdf/Data%20Sheets/Honeywell%20PDFs/HSC_DS.pdf
- [P2] Honeywell HSC product page (US and CA, same series page): https://automation.honeywell.com/us/en/products/sensing-solutions/sensors/pressure-sensors/board-mount-pressure-amplified/trustability-hsc-series-board-mount-pressure-sensor and https://automation.honeywell.com/ca/en/products/sensing-solutions/sensors/pressure-sensors/board-mount-pressure-amplified/trustability-hsc-series-board-mount-pressure-sensor — product copy and document list read; the 6.31 MB datasheet dated 8/21/2025 linked there was not downloaded
- [P4] TE Connectivity MS4525DO English datasheet via DocumentDelivery (product page names this file `ENG_DS_MS4525DO_B11.pdf`): https://www.te.com/commerce/DocumentDelivery/DDEController?Action=srchrtrv&DocLang=English&DocNm=MS4525DO&DocType=DS — full converted text
- [P5] Farnell-hosted MS4525DO PDF, weight listed as 3 g: https://www.farnell.com/datasheets/3668668.pdf — full converted text. A "04/2019" revision date was not on the pages read
- [P6] TE product page `4525DO-DS3BK001GSF`: https://www.te.com/de/product-4525DO-DS3BK001GSF.html — product attributes read
- [P7] All Sensors DLHR Series, `DS-0350` Rev C: https://www.allsensors.com/hubfs/Product-Data-Sheets/DS-0350.pdf — full converted text (18 pages)
- [P8] Honeywell ABP2 Series datasheet `32350268` Issue 1, English: https://prod-edam.honeywell.com/content/dam/honeywell-edam/sps/siot/en-us/products/sensors/pressure-sensors/board-mount-pressure-sensors/basic-abp2-series/documents/sps-siot-abp2-series-datasheet-32350268-en.pdf — description, Table 2, nomenclature, and range tables read
- [P9] Honeywell ABP2 Series datasheet `32350268` Issue A, Digikey host: https://media.digikey.com/pdf/Data%20Sheets/Honeywell%20Sensing%20&%20Control%20PDFs/ABP2_DS.pdf — operating table and `AAHEX` power tables read
- [P10] ST MPXV5004DP datasheet `DS15287` Rev 1, July 2026: https://www.st.com/resource/en/datasheet/mpxv5004dp.pdf — full converted text
- [P11] ST MPXV5010DP datasheet `DS15238` Rev 1, May 2026: https://www.st.com/resource/en/datasheet/mpxv5010dp.pdf — full converted text
- [P12] ST MPXV7002DP datasheet `DS15258` Rev 1, June 2026: https://www.st.com/resource/en/datasheet/mpxv7002dp.pdf — full converted text
- [P13] PJRC Teensy 4.1 store page: https://www.pjrc.com/store/teensy41.html — specifications, digital pins, analog pins, I2C, SPI sections read
- [P14] PJRC Teensy technical specifications table: https://www.pjrc.com/teensy/techspecs.html — Teensy 4.1 column read
- [P15] Freescale MPX5010/MPXV5010 PDF on Octopart (older, not the ST rebrand): https://datasheet.octopart.com/MPX5010DP-Freescale-Semiconductor-datasheet-9745856.pdf — operating table and mechanical mass table read
- [P16] Utmel distributor comparison, MPXV5004DP vs MPXV7002DP: https://www.utmel.com/compare/MPXV5004DP--4688887-vs-MPXV7002DP--4688920 — attribute table read; not a datasheet
- [P17] Honeywell technical note `008282-1-EN`, December 2014, Diagnostics for TruStability HSC and SSC Series, third-party hosted copy: https://hallaweb.jlab.org/tech/Detectors/public_html/manuals/data_sheets-manuals/G-I/H/honeywell/TS%20HSC%20and%20SSC%20Diagnostics%20TN_008282-1-EN_Final_05Jan15.pdf — status-bit table and Figure 1 read. Honeywell's product page lists an I2C communications TN (8/13/2025, 212.26 KB); that PDF was not retrieved (guessed CDN paths 404)

Tried, not used for numbers:

- https://www.mouser.com/datasheet/3/705/1/iot_trustability_hsc_series_high_accuracy_board_mount_pressure_sensors_50099148_a_ciid_151133_cn.pdf — HTTP 200 with `text/html`, not the PDF
- https://www.mouser.com/datasheet/3/2640/1/ENG_DS_MS4525DO_B11.pdf — 403 from this VM
- https://www.mouser.com/pdfDocs/DLHRseries.pdf — HTTP 200 with `text/html`, not the PDF
- https://www.manualshelf.com/manual/honeywell/hscdrrd005ndaa5/datasheet-english/page-14.html — HTTP 403
- https://www.cdiweb.com/datasheets/te/ms4525do.pdf — 404
- Honeywell I2C communications TN PDF — listed on [P2], file not retrieved

Sentences relied on:

- [P1] "Calibrated output values for pressure are updated at approximately 1 kHz for analog and 2 kHz for digital."
- [P1] "The sensor is characterized for operation from a single power supply of either 3.3 Vdc or 5.0 Vdc."
- [P1] "14-bit digital output (min. 12-bit sensor resolution)"
- [P1] Table 1: "Digital interface clock frequency: I2 C SPI" min 100 / 50, max 400 / 800 kHz
- [P1] Table 5 analog, ranges ≤40 mbar | 4 kPa | 20 inH2O, 3.3 Vdc: min 3.27, typ 3.3, max 3.33 Vdc
- [P1] Table 5 analog, ranges ≥60 mbar | 6 kPa | 1 psi, 3.3 Vdc: min 3.0, typ 3.3, max 3.6 Vdc
- [P1] Table 6 digital: "Response time" typical 0.46 ms; "Accuracy" max ±0.25 %FSS BFSL; "Output resolution" 12 bits
- [P1] Table 6: "Orientation sensitivity (±1 g)" typical ±0.1 %FSS for pressure ranges <40 mbar | 4 kPa | 20 inH2O
- [P1] "SPI output function is not available in SIP package."
- [P1] Table 8: `060MD` Pmin −60, Pmax 60 mbar; Over Pressure 850; Burst Pressure 1000; Common Mode 10000; TEB ±1%
- [P1] Table 10: `020ND` Pmin −20, Pmax 20 inH2O; Working 175; Over 350; Burst 550; Common Mode 4200; TEB ±1%
- [P1] Table 10: `001PD` Pmin −1, Pmax 1 psi; Over 10; Burst 15; Common Mode 150; TEB ±1%
- [P1] Output type codes: "2: I²C, Address 0x28" through "7: I²C, Address 0x78"; "S: SPI"
- [P1] Transfer function A: "2¹⁴ counts (digital)"
- [P1] Table 4: "Differential | Output is proportional to the difference between the pressures applied to each port (Port 1 – Port 2)."
- [P1] DIP AN drawing: "axial port diameter Ø4,93 [0.194]; axial port length 7,95 [0.313]"
- [P1] footer: "50099148-A-EN IL50" "August 2014"
- [P1] "Ensure liquid media contains no particulates. All TruStability® sensors are dead-ended devices. Particulates can accumulate inside the sensor, causing damage or affecting sensor output."
- [P2] "TruStability® Board Mount Pressure Sensors: HSC Series application/pdf 6.31 MB 8/21/2025"
- [P4] "digital output pressure (14bit) and temperature (11bit) transducer"
- [P4] "The sensor operates from single supply of either 3.3 or 5.0VDC"
- [P4] "The 1/8” barbed pressure ports mate securely with 3/32” ID tubing."
- [P4] "Overpressure TA = 25 °C, both Ports Not to Exceed 300 psi"
- [P4] Table 1 range 001: burst 20 psi (DS and SS, TP, MM)
- [P4] "Accuracy -0.25 0.25 % SPAN"; "Total Error Band -1 1 % SPAN"; "Weight 1.43 2.02 grams"; "Update time 0.5 ms"
- [P4] "Start time to data ready is the time to get valid data after POR (power on reset). The time to get subsequent valid data is then specified by the update time specification."
- [P4] Interface: "I I 2C (Addr. 0x28H)", "J I 2C (Addr. 0x36H)", "K I 2C (Addr. 0x46H)", "S SPI (Not available for ‘L’ pin Style)"
- [P4] "Output is not ratiometric to supply voltage."
- [P5] "Weight 3 grams" (same update time 0.5 ms and accuracy ±0.25% span as [P4])
- [P6] "Gauge, .068 bar [1 psi], 14 bit ADC, ±0.25% Span Pressure Accuracy"; "Prüfdruckbereich : 300 psi"; "Data sheet ENG_DS_MS4525DO_B11.pdf Englisch"
- [P7] "1.68V to 3.6V Supply Voltage Range"; "I2C or SPI Interface (Automatically Selected)"; "High Resolution 16/17/18 bit Output"
- [P7] "NOTE: The four-pin (SIP) packages only support the I2C interface."
- [P7] DLHR-L20D: operating ±20 inH2O, proof 200 inH2O, burst 500 inH2O
- [P7] Offset Position Sensitivity (±1g), L05x, L10x, L20x, L30x, L60x: typical ±0.05 %FSS
- [P7] Data Update Time Start-Single: 16 bit typ 2.80 max 3.1 ms; 17 bit typ 3.20 max 3.6 ms; 18 bit typ 3.70 max 4.1 ms
- [P7] "DATA UPDATE TIME IS EXCLUSIVE OF COMMUNICATIONS, FROM COMMAND RECEIVED TO END OF BUSY STATUS."
- [P7] SCLK frequency min 0.05 max 5 MHz
- [P7] "I2C Address" typical 41 decimal; order guide "Auto I2C, address 0x29/SPI"
- [P8] "Calibrated output values for pressure and temperature are updated at approximately 200 Hz."
- [P8] Table 2 Update/data rate: analog typical 1000; digital min 161 typical 204 Samples/s
- [P9] "Data rate (assumes command AAHEX) | 161 | 204 | — | samples/s"; "Startup time (power up to data ready)4 | — | 7.5 | — | ms"
- [P10] "Pressure range ... Max 3.92 400 ... Units kPa mm H2O"; "Supply voltage ... 4.75 5.0 5.25 VDC"; "Offset ... 0.75 1.0 1.25 V"; "Full-scale span @ 400 mm H2O (3.92 kPa) ... 3.92 V"
- [P10] Accuracy with autozero ±1.5 %VFSS (0 to 100 mm H2O) and ±2.5 %VFSS (100 to 400 mm H2O); without autozero ±6.25 %VFSS
- [P10] "DS15287 - Rev 1 - July 2026"; "22-Jul-2026 1 Initial release from ST, rebranded NXP document"
- [P11] Pressure Range max 10 kPa / 1019.78 mm H2O; Voff typ 0.2 Vdc; VFSO typ 4.7 Vdc; Accuracy ±5.0 %VFSS; Response Time typ 1.0 ms; VS 4.75 to 5.25 Vdc
- [P11] "DS15238 - Rev 1 - May 2026"; Pmax 40 kPa
- [P12] "Pressure rRange ... Min –2.0 ... Max 2.0 ... Unit kPa"; Accuracy typical ±2.5 with autozero, max ±6.25 %VFSS; Response time typ 1.0 ms
- [P12] "DS15258 - Rev 1 - June 2026"
- [P13] "8 serial, 3 SPI, 3 I2C ports"
- [P13] "Teensy 4.1 pins accept 0 to 3.3V signals. The pins are not 5V tolerant. Do not drive any digital pin higher than 3.3V."
- [P13] "The default resolution is 10 bits (input range 0 to 1023), but can be adjusted with analogReadResolution. The hardware allows up to 12 bits of resolution, but in practice only up to 10 bits are normally usable due to noise."
- [P13] "The analog input range is fixed at 0 to 3.3V. On Teensy 4.1, the analogReference() function has no effect. The analog pins are not 5V tolerant. Do not drive any analog pin higher than 3.3 volts."
- [P13] "All I2C ports support 100, 400, and 1000 kbit/sec speeds."
- [P13] "3 ports for SPI (signals MOSI, MISO, SCK)"; "Each SPI chip requires a chip select (CS) signal."
- [P15] "0.2 to 4.7 V OUTPUT"; Response Time typ 1.0 ms; Maximum Pressure Pmax 75 kPa; "Weight, Basic Element (Case 867) 4.0 grams"; "Weight, Basic Element (Case 482) 1.5 grams"
- [P16] MPXV5004DP "Output: 1 V ~ 4.9 V", "Operating Pressure: 0.57PSI (3.92kPa)"; MPXV7002DP "Operating Pressure: ±0.29PSI (±2kPa)", "Response Time: 1000 µs"
- [P17] Status bits: "0 0 Normal Operation, Valid Data"; "1 0 Stale Data"; "1 1 Diagnostic Condition"; Figure 1 labels "Status Bridge Data [13:8]" and "Bridge Data [7:0]"
- [P17] "The TruStability ® Board Mount Pressure Sensors, HSC Series and SSC Series, offer an optional diagnostic function on both the digital and analog output devices which the customer must select as a part of the catalog listing, if it is desired."

## Firmware architecture (internal)

No external sources. OQ-24 in [09-firmware-architecture.md](09-firmware-architecture.md) uses only facts already published in this repo:

- [03-existing-assets.md](03-existing-assets.md): Slash platform (Teensy 4.1, VectorNav VN-100S at 200 Hz, RadioMaster Boxer Max with ER8 ELRS PWM receiver), mass 3.86 kg, firmware features including four modes on CH3, and "The TODO still lists wiring and hardware tests as open, so treat it as unproven."
- [05-control-and-safety.md](05-control-and-safety.md): the five firmware findings, from reading firmware/src/main.cpp and config.h in GerdsenAI-Slash at commit e21a8db, read, not run; the eight required fan-car behaviors; and "An inverted drop from 2.4 m lands at about 6.9 m/s in 0.7 s".
- [04-sizing.md](04-sizing.md): 4.6 kg for the mule plus fan system, an assumption (OQ-03).
- [06-pressure-sensing.md](06-pressure-sensing.md): OQ-22 answer, cited only as an input to the gates.
- [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md): OQ-25 owner decision, public repo, ask before adding more from any private repo.

No private repository was opened for OQ-24.

## IMU and flip timing

All accessed 2026-12-25. How far each was read is stated. Sentences below are the ones used in [07-flip-control-timing.md](07-flip-control-timing.md).

- [I1] VectorNav VN-100 product page: https://www.vectornav.com/products/detail/vn-100 — specifications tables and sensor summary read
- [I2] VectorNav VN-100 product brief, Version 12-0024-R3, © 2024: https://www.vectornav.com/docs/default-source/product-brief/vn-100-product-brief.pdf?sfvrsn=a2a5ae5f_2 — both pages read
- [I3] VectorNav VN-100 product brief hosted by NavtechGPS, older revision: https://www.navtechgps.com/wp-content/uploads/VN100_ProductBrief_DS.pdf — performance specifications read. The 2017 industrial brochure https://cdn.geo-matching.com/6pyLGXnj.pdf gives the same 260 Hz / 256 Hz bandwidths
- [I4] VN-100 User Manual UM001 Rev 1.2.8, firmware v1.1, hosted by NavtechGPS, PDF dated 2012–2013: https://www.navtechgps.com/wp-content/uploads/assets/1/7/VN100-T_UserManual-UM001.pdf — sections 2.7, 3.1, 3.2, SyncOut tables, Register 7 data rates and filter loop rate read
- [I5] VN-100 User Manual UM001, Document Revision 2.22, firmware v2.1.0.0, ManualsLib page view: https://www.manualslib.com/manual/1280322/Vectornav-Vn-100.html — pages 66–67 (Synchronization Control), 76 (factory defaults), 79 (Register 54), 80 (Register 80), 98–99 (Registers 19 and 20) read
- [I6] VN-100 User Manual UM001, Document Revision 2.02, Manualzz page view: https://manualzz.com/doc/7058254/vectornav-vn-100-smd--rugged-inertial-measurement-unit-us — IMU, NavState and NavFilter subsystem sections, AHRS filter and reference-vector text read; the page view cuts off before the register chapter

Tried, not used:

- https://metromatics.com.au/wp-content/uploads/2025/12/vn100-user-manual-um1000-r2.pdf — redirects (HTTP 301) to a Metromatics category page, returned HTML, not the manual
- https://metromatics.com.au/wp-content/uploads/2025/12/VN100SMD-Datasheet-v7.0-DS100-SMD-70-R1.pdf — returned HTML, not the PDF
- https://www.vectornav.com/resources/detail/vn-100-user-manual and https://www.vectornav.com/resources/detail/vn-100-imu-ahrs — request form, no file read

Sentences relied on:

- [I1] "400 Hz Navigation data; 800 Hz IMU data"
- [I1] "Continuous attitude solution over the complete 360° range of operation"
- [I1] gyro "Range ±2,000°/s", "Noise Density 0.0035°/s /√Hz", "Bandwidth 265 Hz", "In-Run Bias Stability < 10°/hr (5°/hr typ.)"
- [I1] "Pitch/Roll (Dynamic) 1.0° RMS", footnote "Typical; Velocity Aiding required for applications with sustained linear accelerations."
- [I2] "Output Data Rate (IMU) up to 800 Hz"; "Output Data Rate (Attitude) up to 400 Hz"; gyroscope bandwidth 265 Hz; accelerometer bandwidth 230 Hz
- [I3] bandwidth row: accelerometer 260 Hz, gyroscope 256 Hz
- [I4] "Normally the VN-100 uses its internal clock to run the internal filtering loop which is fixed at 200Hz."
- [I4] "The un-compensated rate measurements (available in Register 252) come straight from the calibrated gyro and are not altered by the onboard running Kalman filter. The compensated rate measurements (available in Register 20) are corrected for the gyro bias drift by the onboard Kalman filter."
- [I4] "The device defaults to trigger when the attitude information is available. To reduce the measurement latency when the device is solely used as an IMU, it is recommended that the SyncOut line is switched to trigger when new IMU measurements are available."
- [I5] SyncOutMode: "1 Trigger at start of IMU sampling", "2 Trigger when IMU measurements are available", "3 Trigger when attitude measurements are available"
- [I5] Register 54 IMU Measurements, gyro rows: "Uncompensated Angular rate X-axis." Register 19: "Compensated angular rates." Register 20: "Magnetic, acceleration, and compensated angular rates." Register 80: "This register contains the output values of the onboard coning and sculling algorithm."
- [I5] factory default "Serial Baud Rate 115200"
- [I6] "Rate” (default 800Hz)"; "NavState Rate (default 400Hz)"; "The AHRS Kalman filter consists of an EKF which nominally runs at the NavFilter Rate (default 200 Hz)."
- [I6] "The VN-100 Kalman Filter is based on the assumption that the accelerometer measurements should only be measuring gravity down. If the sensor is subject to dynamic motion that induces accelerations, the pitch and roll estimates will be subject to increased errors."
- [I6] "The quaternion based attitude estimation eliminates any potential gimbal lock issues incurred at high pitch angles, which can be problematic for Euler-angle based AHRS algorithms."

Internal inputs, already in this repo: [02-prior-art.md](02-prior-art.md) [R7] and [R9], [03-existing-assets.md](03-existing-assets.md) VN-100S at 200 Hz, [04-sizing.md](04-sizing.md) and [tools/sizing.py](tools/sizing.py) air time, inertia, lever arm and impulse, [05-control-and-safety.md](05-control-and-safety.md) Euler-angle finding and per-valve delay correction. No private repository was opened for OQ-20.

## Fan battery sag and affinity laws

All accessed 2026-12-25. How far each was read is stated. Sentences below are the ones used.

- [B1] The Science 360, "LiPo C Rating Explained: Current, Sag and Real Limits", Nov 7, 2026, a blog, full page read: https://thescience360.com/lipo-battery-c-rating-explained/
- [B2] HobbyKing blog, "3S, 4S & 6S LiPo Battery Voltage Chart: Safe Limits & RC Usage Guide", 12/22/2026, vendor blog, chart, sag and FAQ sections read: https://hobbyking.com/blog/3S-4S-6SBatteryUsage
- [B3] UAVMODEL Insights, "LiPo Battery Discharge Curves: Understanding Voltage Sag Under Load", 2026-07-15, vendor blog, full page read. Background only; no number taken from it: https://blog.uavmodel.com/5995-2/
- [B4] 4-Max Models, FMS 50 mm 11 Blade EDF V2, 4S, vendor listing, performance table read: https://www.4-max.co.uk/edf-fms-50mm-4S.html
- [B5] AMCA International white paper, "Derivation of the Fan Laws", January 2020, PDF text, fan laws statement read: https://www.amca.org/assets/resources/public/pdf/White%20Papers/2020%20-%20Derivation%20of%20the%20Fan%20Laws.pdf
- [B6] PE-Calc, "Fan & Pump Affinity Laws", updated Sep 16, 2026, reference page read. Cross-check of the square law only: https://pe-calc.com/cheat-sheets/fan-pump-affinity-laws.html

Tried, not read:

- [F3] RCGroups thrust measurements, https://www.rcgroups.com/forums/showthread.php?t=3138889 — answered with a bot-check page (HTTP 202) to both the fetch tool and curl; no Wayback copy found. The 39 A at 16.5 V figure was not re-read and is not used.
- [F2] Flite Test forum thrust measurements, re-read: the 50 mm entry lists 950 g thrust with no current; the "43 A" entries on that page are for a 64 mm fan. The 43 A per 50 mm fan figure is taken as already listed in 04-sizing.md.

Sentences relied on:

- [B1] "A LiPo cell behaves, to a good first approximation, like an ideal voltage source (the resting voltage, about 4.2 V full to roughly 3.7 V at half charge) in series with a small internal resistance R."
- [B1] "a 4S pack of 3 mΩ cells is 12 mΩ before you count wires and connectors."
- [B1] "Take that 4S 5000 mAh pack with 3 mΩ cells and add 2 mΩ for the main leads and connector, a reasonable allowance for 10 AWG wire and a good bullet connector."
- [B1] "At 100 A (20C), half charged (rest 3.75 V per cell = 15.0 V)"
- [B1] "Dotted: an aged 8 mΩ cell at the same currents."
- [B1] "RC Helicopter Fun reports 1 to 4 mΩ per cell for brand new high-capacity cells (around 5000 mAh) at room temperature, rising with age and roughly doubling in the cold."
- [B2] "Set your ESC Low-Voltage Cutoff (LVC) or telemetry warning to 3.2V-3.4V/cell under load so the pack never hits the 3.0V danger floor."
- [B2] "You should stop running so it rests at 14.0V-14.8V (3.50V-3.70V/cell), and never let it drop below 12.0V-13.2V (3.00V-3.30V/cell) under load."
- [B2] "A pack's voltage always dips under heavy throttle ("voltage sag") and rebounds once you let off the power."
- [B2] "Higher cell count increases voltage, which lets your power system deliver the same watts at lower amps, producing less heat and less voltage sag."
- [B3] "a sharp initial voltage drop from the fully-charged 4.20V to roughly 3.85-3.90V within the first 10-15% of capacity, followed by a long, relatively flat plateau from 3.85V down to 3.60V"
- [B4] "Motor | 2627-4500kv", "Volts under Load | 14.79V", "Current | 32.9A", "Watts | 486W", "Static Thrust | 1,086g / 2.39lbs"
- [B5] "P2 = P1(ρ2/ρ1)1(N2/N1)2(D2/D1)2" (P is pressure; the paper uses h for head and H for power)
- [B6] "Head or pressure — H, Δp | H ∝ N² | H₂/H₁ = (N₂/N₁)²"

## Ramp jumps (added 2026-12-25 for OQ-26)

- [J1] Traxxas, "How to Perform Flips and Tricks", article text read via text fetch (video embedded on page not transcribed): https://traxxas.com/articles/how-to-perform-rc-tricks
- [J3] RC Car Action, report of the Dude Perfect / Traxxas 197 ft RC long jump, article text read (full video not watched; no launch speed, ramp angle or scale stated in text): https://www.rccaraction.com/197-feet-watch-traxxas-the-dude-perfect-guys-break-the-rc-long-jump-record-plus-other-stunts-video/

Sentences relied on:
- [J1] "The key to rotation is precise throttle control."
- [J1] "An RC truck flying through the air at 50+ mph can cause serious damage to property, pets, or yourself."
- [J1] "With a 60+ mph top speed" (Slash 4X4 VXL — vendor top-speed claim, not a measured jump launch speed)
- [J3] "a record-breaking jump over a Traxxas 18-wheeler to the tune of 197 feet" (reported distance; used as a distance benchmark only, never as 1/10 jump telemetry)
