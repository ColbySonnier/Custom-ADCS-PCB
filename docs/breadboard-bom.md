# Sun Tracker PCB: Breadboard Bill of Materials

This bill of materials covers the breadboard prototype built in phase P0 of the Project Plan (Document 8). Parts must be ordered by **6 December 2026** to arrive before the 12–13 December work weekend. All parts come from DigiKey, Adafruit, or Pololu, and every line has a datasheet. The PCB bill of materials is produced separately by the Trade Studies (Document 4) at gate G1. An Excel version with the same content is in `docs/breadboard-bom.xlsx`.

Prices are from distributor listings on 28 November 2026 and must be confirmed when ordering. Prices marked "est." could not be confirmed from a listing.

## 1 Power Architecture

The breadboard uses two supplies with a common ground.

| Supply | Source | Powers |
|---|---|---|
| 5 V logic | Regulated 5 V wall adapter through a DC-jack-to-terminal adapter | ATmega32A, photoresistor dividers, switches, LEDs, encoder sensor, L293D logic supply (VCC1) |
| 6 V motor | 4 × AA battery pack | L293D motor supply (VCC2) only |

Keeping the motor on its own supply keeps motor noise off the logic supply and the ADC while debugging (risk RSK-01). The single-input power design for the PCB is decided in Document 4.

## 2 Parts List

*Table 2-1. Breadboard parts*

| # | Item | Part number | Vendor | Qty | Unit (US$) | Total (US$) | Buy | Datasheet | Justification |
|---|---|---|---|---|---|---|---|---|---|
| 1 | ATmega32A-PU microcontroller | Microchip Technology ATMEGA32A-PU | DigiKey | 2 | 4.89 est. | 9.78 | [Buy](https://www.digikey.com/en/products/detail/microchip-technology/ATMEGA32A-PU/1914592) | [Datasheet](https://ww1.microchip.com/downloads/en/DeviceDoc/Atmega32A-DataSheet-Complete-DS40002072A.pdf) | Datasheet DS40002072 gives a calibrated internal RC oscillator selectable at 1, 2, 4 or 8 MHz, a 0–16 MHz speed grade at up to 5.5 V, and a 40-PDIP package that fits a breadboard. |
| 2 | L293DNE quad half-H driver | Texas Instruments L293DNE | DigiKey | 2 | 5.51 | 11.02 | [Buy](https://www.digikey.com/en/products/detail/texas-instruments/L293DNE/379724) | [Datasheet](https://www.ti.com/lit/ds/symlink/l293d.pdf) | TI datasheet: VCC1 4.5–7 V, VCC2 from VCC1 to 36 V, 600 mA continuous and 1.2 A peak per channel, built-in clamp diodes, PDIP-16 (NE); the motor's 1.5 A stall exceeds this, so stalls must be avoided. |
| 3 | TB6612FNG dual motor driver carrier (fallback driver) | Pololu 713 | Pololu | 1 | 4.95 | 4.95 | [Buy](https://www.pololu.com/product/713) | [Datasheet](https://www.pololu.com/product/713/resources) | 4.5–13.5 V motor supply, 2.7–5.5 V logic, 1 A continuous and 3 A peak per channel, same two-pin direction control (tie PWMA and STBY high); header strip included but must be soldered. |
| 4 | CdS photoresistor | HaiWang (sold by Adafruit) MJ5516 (Adafruit #161) | Adafruit | 3 | 0.95 | 2.85 | [Buy](https://www.adafruit.com/product/161) | [Datasheet](https://cdn-shop.adafruit.com/product-files/161/C2255-001_MFG_PN__HaiWang_MJ5516.pdf) | MJ5516 spec: 5–10 kΩ at 10 lux, at least 0.5 MΩ dark, 100 mW and 150 V max, so its mid-range sits near a 10 kΩ divider resistor. |
| 5 | 10 kΩ 1/4 W carbon film resistor | Stackpole Electronics CF14JT10K0 | DigiKey | 25 | 0.02 | 0.50 | [Buy](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/CF14JT10K0/1830374) | [Datasheet](https://www.seielect.com/catalog/sei-cf_cfm.pdf) | CF14 series: 10 kΩ ±5%, 0.25 W axial; each part carries about 0.5 mA or less at 5 V, far below 0.25 W (price is the 10-piece break; $0.10 at qty 1). |
| 6 | 330 Ω 1/4 W carbon film resistor | Stackpole Electronics CF14JT330R | DigiKey | 20 | 0.02 est. | 0.46 | [Buy](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/CF14JT330R/1830338) | [Datasheet](https://www.seielect.com/catalog/sei-cf_cfm.pdf) | 0.25 W rating covers the worst case of (5 − 1.2 V)² / 330 Ω ≈ 44 mW in the paralleled sensor-LED pair; the indicator LEDs run about 9 mA. |
| 7 | 1 kΩ 1/4 W carbon film resistor | Stackpole Electronics CF14JT1K00 | DigiKey | 10 | 0.02 est. | 0.20 | [Buy](https://www.digikey.com/en/products/result?keywords=CF14JT1K00) | [Datasheet](https://www.seielect.com/catalog/sei-cf_cfm.pdf) | In full sun the photoresistor drops to tens of ohms, so a 10 kΩ divider pins near 5 V on both channels; 1 kΩ keeps the outputs apart while the cell dissipates 6.25 mW or less against its 100 mW rating. |
| 8 | 4-position DIP switch, through-hole | CTS Electrocomponents 206-4ST | DigiKey | 2 | 1.02 est. | 2.04 | [Buy](https://www.digikey.com/en/products/detail/cts-electrocomponents/206-4ST/20774) | [Datasheet](https://www.mouser.com/datasheet/2/96/206-1770993.pdf) | CTS Series 206: SPST, rated 50 mA at 24 VDC, gold contacts, 2.54 mm pitch on a 0.3-inch DIP-8 footprint that straddles the breadboard center channel. |
| 9 | 6 mm tactile pushbutton (20-pack) | Adafruit (Omron B3F-style) Adafruit #367 | Adafruit | 1 | 2.50 | 2.50 | [Buy](https://www.adafruit.com/product/367) | [Datasheet](https://cdn-shop.adafruit.com/datasheets/B3F-1000-Omron.pdf) | 6 × 6 × 5 mm through-hole; the B3F reference datasheet rates switching at 1–50 mA, 5–24 VDC, which covers a 0.5 mA logic input; breadboard-friendly. |
| 10 | 5 mm red LED, diffused | Kingbright WP7113ID | DigiKey | 3 | 0.21 | 0.63 | [Buy](https://www.digikey.com/en/products/detail/kingbright/WP7113ID/1747663) | [Datasheet](https://www.kingbrightusa.com/images/catalog/SPEC/WP7113ID.pdf) | VF 1.9 V typ at 10 mA and 30 mA DC max, so 330 Ω at 5 V gives about 9 mA. |
| 11 | 5 mm green LED, diffused | Kingbright WP7113GD | DigiKey | 3 | 0.21 | 0.63 | [Buy](https://www.digikey.com/en/products/detail/kingbright/WP7113GD/1747662) | [Datasheet](https://www.kingbrightusa.com/images/catalog/SPEC/WP7113GD.pdf) | VF 2.0 V typ at 10 mA (30 mA DC max), so 330 Ω at 5 V gives about 9 mA. |
| 12 | 100 nF ceramic capacitor, radial | KEMET C320C104K5R5TA | DigiKey | 10 | 0.32 est. | 3.20 | [Buy](https://www.digikey.com/en/products/detail/kemet/C320C104K5R5TA/818040) | [Datasheet](https://search.kemet.com/download/specsheet/C320C104K5R5TA) | 0.1 µF, 50 VDC (well above the 6 V rail), radial leads at 2.54 mm spacing for breadboard use. |
| 13 | 10 µF 25 V aluminum electrolytic, radial | Panasonic EEA-FC1E100 | DigiKey | 4 | 0.30 est. | 1.20 | [Buy](https://www.digikey.com/en/products/result?keywords=EEA-FC1E100) | [Datasheet](https://na.industrial.panasonic.com/products/capacitors/aluminum-electrolytic-capacitors/aluminum-electrolytic-capacitors-radial-lead-type/series/83482) | 10 µF ±20%, rated 25 V (margin over 6 V), 105 °C, radial through-hole. Datasheet link is the Panasonic series page. Buy link is a DigiKey search because the product page ID could not be confirmed. |
| 14 | 100 µF 25 V aluminum electrolytic, radial | Panasonic ECA-1EM101 | DigiKey | 2 | 0.30 est. | 0.60 | [Buy](https://www.digikey.com/en/products/result?keywords=ECA-1EM101) | [Datasheet](https://www.digikey.com/en/products/result?keywords=ECA-1EM101) | 25 V rating gives margin over the 6 V motor rail; 10 µF alone is light for a brushed motor's start-up surge. Datasheet is linked from the DigiKey page. |
| 15 | Full-size solderless breadboard | Adafruit Adafruit #239 | Adafruit | 1 | 5.95 | 5.95 | [Buy](https://www.adafruit.com/product/239) | [Datasheet](https://www.adafruit.com/product/239) | 830 tie points with power rails on both sides, fitting the 40-pin and 16-pin DIPs and separate 5 V and 6 V rails. No datasheet; specifications on the product page. |
| 16 | Jumper wires, male-male bundle | Adafruit Adafruit #153 | Adafruit | 1 | 4.95 | 4.95 | [Buy](https://www.adafruit.com/product/153) | [Datasheet](https://www.adafruit.com/product/153) | About 75 stiff-ended 26 AWG male-male wires. No datasheet; specifications on the product page. |
| 17 | Jumper wires, female-male 40 × 150 mm | Adafruit Adafruit #826 | Adafruit | 1 | 3.95 | 3.95 | [Buy](https://www.adafruit.com/product/826) | [Datasheet](https://www.adafruit.com/product/826) | Female ends fit the programmer's 0.1-inch male ISP header; male ends plug into the breadboard. No datasheet; specifications on the product page. |
| 18 | Regulated 5 V 2 A wall adapter, 2.1 mm plug | Adafruit Adafruit #276 | Adafruit | 1 | 7.95 | 7.95 | [Buy](https://www.adafruit.com/product/276) | [Datasheet](https://www.adafruit.com/product/276) | UL-listed switching supply, regulated 5 V up to 2 A, 2.1 mm center-positive plug. No datasheet; specifications on the product page. |
| 19 | Breadboard-friendly 2.1 mm DC barrel jack | Adafruit Adafruit #373 | Adafruit | 1 | 0.95 | 0.95 | [Buy](https://www.adafruit.com/product/373) | [Datasheet](https://www.adafruit.com/product/373) | 2.1 mm jack with 0.1-inch pins that plug into the breadboard; mates with the #276 plug. Replaces Adafruit #368, which was out of stock. No datasheet; specifications on the product page. |
| 20 | 4 × AA battery holder with on/off switch | Adafruit Adafruit #830 | Adafruit | 1 | 2.95 | 2.95 | [Buy](https://www.adafruit.com/product/830) | [Datasheet](https://www.adafruit.com/product/830) | Four AA cells give about 6 V nominal through male 0.1-inch leads, with an on/off switch. No datasheet; specifications on the product page. |
| 21 | TT DC gearbox motor, 200 RPM, 3–6 V | Adafruit Adafruit #3777 | Adafruit | 2 | 2.95 | 5.90 | [Buy](https://www.adafruit.com/product/3777) | [Datasheet](https://cdn-shop.adafruit.com/product-files/3777/3777_diagram.jpg) | 3–6 VDC, 1:48 gearing; Adafruit lists about 150 mA no-load and a measured stall of 1.1 A at 3 V to 1.5 A at 6 V. Datasheet link is a dimension drawing; ratings are on the product page. |
| 22 | TT motor encoder disc (pack of 2) | Adafruit Adafruit #3782 | Adafruit | 1 | 0.95 | 0.95 | [Buy](https://www.adafruit.com/product/3782) | [Datasheet](https://www.adafruit.com/product/3782) | 25.75 mm diameter, 2.55 mm thick, snaps onto the TT shaft. No datasheet; specifications on the product page. |
| 23 | Slotted optical switch, phototransistor output, 5 mm gap | Omron EE-SX1041 | DigiKey | 2 | 2.25 est. | 4.50 | [Buy](https://www.digikey.com/en/products/detail/omron-electronics-inc-emc-div/EE-SX1041/355299) | [Datasheet](https://omronfs.omron.com/en_US/ecb/products/pdf/en-ee_sx1041.pdf) | 5 mm slot (about 1.2 mm clearance per side for the 2.55 mm disc), IF 50 mA max, VF 1.2 V typ, IL ≥0.5 mA at IF = 20 mA; use 2 × 330 Ω in parallel (≈23 mA) on the LED and a 10 kΩ collector pull-up to 5 V. |
| 24 | Perma-Proto quarter-size board | Adafruit Adafruit #1608 | Adafruit | 1 | 3.95 | 3.95 | [Buy](https://www.adafruit.com/product/1608) | [Datasheet](https://www.adafruit.com/product/1608) | The EE-SX1041's short flat leads sit loose in a breadboard and the sensor must sit at the disc rim, so it is soldered to a small board fixed beside the motor. No datasheet; specifications on the product page. |
| 25 | Pololu USB AVR Programmer v2.1 | Pololu 3172 | Pololu | 1 | 17.95 | 17.95 | [Buy](https://www.pololu.com/product/3172) | [Datasheet](https://www.pololu.com/docs/0J67/all) | Standard 6-pin AVR ISP connector with 3.3 V / 5 V auto-detect; Pololu expects it to work with most megaAVR parts but does not name the ATmega32A. |
| 26 | USB cable, A to Micro-B, 3 ft | Adafruit Adafruit #592 | Adafruit | 1 | 2.95 | 2.95 | [Buy](https://www.adafruit.com/product/592) | [Datasheet](https://www.adafruit.com/product/592) | The Pololu USB AVR Programmer v2.1 has a Micro-B connector and ships without a cable. No datasheet; specifications on the product page. |

AA batteries are bought locally. A multimeter is not listed because one is already owned.

## 3 Cost Summary

*Table 3-1. Cost against the Document 8 budget*

| Budget category (Document 8, Table 7-1) | Estimate (US$) | Allocation (US$) | Remaining (US$) |
|---|---|---|---|
| Breadboard prototype parts | 62.31 | 60 | -2.31 |
| DC gear motor with encoder, and mechanical platform | 20.25 | 80 | 59.75 |
| ISP programmer and small tools | 20.90 | 40 | 19.10 |
| Total before shipping | 103.46 | 180 | 76.54 |

## 4 Hardware Review

Every line was checked by an independent reviewer against its datasheet before this list was issued. Table 4-1 records the findings and their resolutions.

*Table 4-1. Review log*

| ID | Item | Finding | Severity | Resolution |
|---|---|---|---|---|
| R-01 | L293DNE / TT motor | Start and stall current of about 0.75–0.9 A at the motor exceeds the 600 mA continuous rating; the 1.2 A peak is for 100 µs or less, and the datasheet lists no thermal shutdown. A held stall would overheat the chip. The driver drops 2.6 V typ, leaving the motor about 3.5–4.2 V, which is enough for a slow tracker. | Important | Kept the L293D (named in Homework 6). Added Pololu #713 TB6612FNG carrier as a fallback. Build notes: parallel the L293D channels for about 1.2 A, and stop the motor if no encoder pulses arrive for about 200 ms. Close RSK-09 after a stall test. |
| R-02 | ATmega32A-PU | Factory fuses select 1 MHz internal RC and enable JTAG, which takes over PC2–PC5. | Important | Build notes: set lfuse 0xE4 for 8 MHz internal RC; disable JTAG with hfuse 0xD9 or the JTD bit at start-up. Never select an external-clock setting. |
| R-03 | Photoresistor divider | With 10 kΩ, both dividers sit near 5 V in full sunlight, leaving only a few ADC counts of difference. | Important | Added Stackpole CF14JT1K00 (1 kΩ) ×10 for outdoor use; keep 10 kΩ for indoor lamp tests. |
| R-04 | EE-SX1041 slotted switch | Electrically correct (about 23 mA LED current; output levels meet the ATmega32A input thresholds), but its short flat leads sit loose in a breadboard, and it must be mounted at the disc rim. Disc slot count is not published. | Important | Added Adafruit #1608 Perma-Proto board to mount it beside the motor (soldering iron already owned). Build note: count the disc slots on arrival. |
| R-05 | Pololu programmer | USB cable not included. | Important | Added Adafruit #592 USB A to Micro-B cable. |
| R-06 | Pololu programmer | ATmega32A not named on Pololu's supported list; expected to work as a standard megaAVR over STK500v2 with AVRDUDE. | Minor | Build notes: use avrdude -c stk500v2 -p m32; keep the default slow ISP clock until fuses are set; leave the programmer's VCC output off. |
| R-07 | Motor rail capacitance | 10 µF is light on the 6 V motor rail. | Minor | Added Panasonic ECA-1EM101 (100 µF 25 V) ×2 at L293D VCC2; build note: a spare 100 nF across the motor terminals. |
| R-08 | AVCC filter | Datasheet recommends a low-pass filter (10 µH + 100 nF) on AVCC when the ADC is used. | Minor | Not added for the breadboard; AVCC tied to VCC with 100 nF is adequate for comparing two photoresistors. Filter goes on the PCB (RSK-01). |
| R-09 | 10 kΩ resistors | RESET pull-up not counted. | Minor | Purpose updated to 13 used; the 25 ordered cover it. |
| R-10 | EEA-FC1E100 | DigiKey product page ID could not be confirmed; datasheet link is a series page. | Minor | Buy link changed to a DigiKey search for the part number. |
| R-11 | Batteries | AA batteries not on the BOM. | Minor | Noted: 4 AA batteries bought locally. |
| R-12 | EE-SX1041 price | Estimate checked against about $2.36 listed, with stock available. | Minor | No change. |

## 5 Build Notes

1. **Microcontroller.** The ATmega32A is the current version of the ATmega32 and is pin-compatible with it, so it satisfies constraint C3. Buy ICs from an authorized distributor to avoid counterfeits.
2. **Fuses.** The ATmega32A ships at 1 MHz internal RC with JTAG enabled. Set the low fuse to 0xE4 for 8 MHz internal RC (no crystal needed). JTAG occupies PC2–PC5; disable it with the high fuse set to 0xD9 or with the JTD bit at start-up. Never select an external-clock setting, which would stop the chip until a clock is supplied.
3. **Programming.** Use AVRDUDE with `-c stk500v2 -p m32`. Keep the programmer's default slow ISP clock until the fuses are set, and leave its VCC output off because the breadboard is self-powered. Fit a 10 kΩ pull-up from RESET to 5 V.
4. **Motor driver.** The TT motor's start and stall current exceeds the L293D's 600 mA continuous rating. Parallel the L293D's two channels on each side of the motor for about 1.2 A, and stop the motor if no encoder pulses arrive for about 200 ms. If the L293D still overheats in a stall test, switch to the TB6612FNG carrier. This closes risk RSK-09 in Document 8.
5. **Motor noise.** Fit the 100 µF capacitor at L293D VCC2 and a spare 100 nF capacitor across the motor terminals.
6. **Encoder.** Drive the slotted switch LED through two 330 Ω resistors in parallel (about 23 mA) and pull its output up to 5 V with 10 kΩ. Solder the switch to the Perma-Proto board and mount it beside the motor so the disc rim passes through the slot. Count the disc slots on arrival before setting counts per revolution.
7. **Photoresistors.** Use the 10 kΩ divider resistors indoors and the 1 kΩ resistors in full sunlight.
8. **ADC supply.** AVCC is tied to VCC with a 100 nF capacitor on the breadboard. The datasheet's recommended LC filter is added on the PCB.
