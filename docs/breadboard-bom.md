# Sun Tracker PCB: Breadboard Bill of Materials

This bill of materials covers the breadboard prototype built in phase P0 of the Project Plan (Document 8). Parts must be ordered by **6 December 2026** to arrive before the 12–13 December work weekend. The PCB bill of materials is produced separately by the Trade Studies (Document 4) at gate G1.

Prices are approximate, taken from distributor listings on 28 November 2026, and must be confirmed when ordering. Prices marked "est." are estimates without a confirmed listing.

## 1 Power Architecture

The breadboard uses two supplies with a common ground:

| Supply | Source | Powers | Reason |
|---|---|---|---|
| **5 V logic** | Breadboard power module fed by a 9 V wall adapter | ATmega32A, photoresistor dividers, switches, LEDs, encoder sensor, L293D logic supply (VCC1) | Regulated 5 V without a bench supply |
| **6 V motor** | 4 × AA battery pack | L293D motor supply (VCC2) | The TT motor is rated 3–6 V; after the L293D's voltage drop the motor sees roughly 3.5–4.5 V. Keeps motor noise off the logic supply while debugging |

The single-input power design for the PCB is decided in Document 4.

## 2 Parts List

*Table 2-1. Breadboard parts*

| # | Item | Part or specification | Qty | Unit (US$) | Total (US$) | Suggested source |
|---|---|---|---|---|---|---|
| 1 | Microcontroller | ATmega32A-PU, 40-pin DIP | 2 (1 spare) | 4.89 | 9.78 | DigiKey |
| 2 | Motor driver | L293DNE, 16-pin DIP, built-in flyback diodes | 2 (1 spare) | 5.00 est. | 10.00 | DigiKey |
| 3 | Sun sensors | CdS photoresistor, GL5528 or similar (about 10 kΩ in room light) | pack | 6.00 est. | 6.00 | Amazon |
| 4 | Resistors | Assortment kit including 10 kΩ (dividers, 8 DIP pull-downs, emergency stop) and 330 Ω (LEDs) | 1 kit | 10.00 est. | 10.00 | Amazon |
| 5 | DIP switches | 4-position, through-hole | 2 | 1.00 est. | 2.00 | DigiKey |
| 6 | Emergency stop button | 6 × 6 mm momentary tactile switch | pack | 1.00 est. | 1.00 | DigiKey |
| 7 | LEDs | 5 mm red and 5 mm green | 1 each | 0.50 est. | 1.00 | DigiKey |
| 8 | Capacitors | 100 nF ceramic (×6) for decoupling at VCC, AVCC, AREF and the L293D; 10 µF electrolytic (×2) | 8 | — | 5.00 est. | DigiKey |
| 9 | Breadboard and wire | 830-point breadboard, jumper wire kit including male-to-female wires for the programmer | 1 set | 12.00 est. | 12.00 | Amazon |
| 10 | Logic supply | Breadboard power module (5 V / 3.3 V) with 9 V 1 A wall adapter | 1 set | 9.00 est. | 9.00 | Amazon |
| 11 | Motor supply | 4 × AA battery holder with leads, and batteries | 1 set | 6.00 est. | 6.00 | Amazon |
| 12 | Gear motor | TT DC gear motor, 3–6 V | 2 (1 spare) | 3.00 est. | 6.00 | Adafruit |
| 13 | Encoder disc | Snap-on TT motor encoder disc (Adafruit 3782, pack of 2) | 1 pack | 1.95 est. | 1.95 | Adafruit |
| 14 | Encoder sensor | Slotted optical speed sensor module, LM393 | 2 (1 spare) | 3.50 est. | 7.00 | Amazon |
| 15 | ISP programmer | Pololu USB AVR Programmer v2.1 (#3172) | 1 | 14.95 | 14.95 | Pololu |
| 16 | Multimeter | Basic digital multimeter, **only if not already owned** | 1 | 20.00 est. | 20.00 | Amazon |

## 3 Cost Summary

*Table 3-1. Cost against the Document 8 budget*

| Budget category (Document 8, Table 7-1) | Items | Estimate (US$) | Allocation (US$) |
|---|---|---|---|
| Breadboard prototype parts | 1–11 | 71.78 | 60 |
| DC gear motor with encoder, and mechanical platform | 12–14 | 14.95 | 80 |
| ISP programmer and small tools | 15–16 | 34.95 | 40 |
| Total before shipping | | 121.68 | 180 |

The breadboard parts estimate exceeds its allocation by about US$12, mainly because of the spare ICs. The motor category is under its allocation by about US$65, which still has to cover the mechanical platform at checkpoint M1. Shipping from three or four vendors adds an estimated US$15–25.

## 4 Notes

1. **ATmega32A is the current version of the ATmega32** and is pin-compatible with it, so it satisfies constraint C3.
2. **The ATmega32A ships set to run at 1 MHz from its internal oscillator.** Running at 8 MHz from the internal oscillator requires changing its clock fuses with the ISP programmer, so no crystal is needed.
3. **Confirm on Pololu's supported-device list that the programmer supports the ATmega32A** before ordering. It uses the standard AVR in-system programming interface that the ATmega32A supports.
4. **Buy the ATmega32A and L293DNE from an authorized distributor** such as DigiKey, not a marketplace seller, to avoid counterfeit parts.
5. **Motor stall current versus the L293D rating** is tracked as risk RSK-09 in Document 8. The TT motor at about 4 V is expected to be acceptable on the breadboard; the L293D also has thermal shutdown.

## 5 Sources

- [DigiKey: ATMEGA32A-PU](https://www.digikey.com/en/products/detail/atmel/ATMEGA32A-PU/13434886)
- [DigiKey: L293DNE](https://www.digikey.ca/en/products/detail/texas-instruments/L293DNE/379724)
- [Pololu USB AVR Programmer v2.1](https://www.pololu.com/product/3172)
- [Pololu programmer supported devices](https://www.pololu.com/docs/0J67/1.1)
- [Adafruit TT Motor Encoder, pack of 2](https://www.adafruit.com/product/3782)
