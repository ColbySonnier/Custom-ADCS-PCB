# Design: Concept of Operations (document 2), and the demonstration change to documents 1 and 8

**This plans document 2 of the SMAD set** and the edits it forces on documents 1 and 8. The mission is now a **classroom demonstration**: the tracker follows a **handheld flashlight in a darkened classroom**, shown to Colby's instructor on **15 April 2027**. Outdoor sun tracking is dropped.

> **Diagram decision:** the finished document 2 carries **one figure, the mode diagram** (Figure 6-1 below). The block and sequence diagrams in this spec are design aids only and do not appear in the document. This follows the "only the diagram the document needs" rule set for document 8.

## TL;DR

- **Two commits, in order:** (1) documents 1 and 8 updated to the demonstration mission; (2) document 2 written on top
- **Document 2 is a SMAD-style ConOps:** mission elements, operating environment, **five modes**, the demonstration scenario, off-nominal scenarios, demo-day timeline, and a list of quantities handed to document 3
- **15 April 2027 is both demo day and C2,** so there is no later fallback. G6 (11 Apr) becomes a **full dress rehearsal**; 12–14 Apr is the fix-up reserve
- **BOM unchanged**
- **Formal style**, same as documents 1 and 8: numbered sections, captioned tables and figures, no TL;DR, no document control

---

## Why this work exists

- **The mission changed.** Colby: "it is just going to be a demonstration device ... setting it up in a dark room and having it track a flash light". The audience is his **instructor in class**, on **15 April 2027**.
- **Document 2 can't contradict document 1.** Document 1's O1 measure says "follows the Sun outdoors", so it has to change first.
- **Document 3 needs document 2.** Each mode and scenario becomes one or more requirements at G1 (10 Jan 2027).

---

## Approaches considered

| Option | Trade-off | Result |
|---|---|---|
| **A. SMAD-style ConOps** | Matches documents 1 and 8, which cite SMAD [R1]/[R2]; each mode and scenario feeds document 3 directly | **Picked by Colby** |
| B. IEEE 1362 ConOps layout | Familiar outside space work, but its "current system" and "impacts" sections are near-empty for a new bench device, and it breaks the SMAD thread | Not picked |
| C. Fold into document 1 | Fewer files, but breaks the eight-document set in document 1, Table 1-1 | Not picked |

### Handling the conflict with documents 1 and 8

| Option | Trade-off | Result |
|---|---|---|
| **Update documents 1 and 8 first, separate commit** | Document set stays consistent; one extra commit | **Picked by Colby** |
| Note the change only in document 2 | Faster, but document 2 contradicts document 1 | Not picked |

---

## Decisions already made

Every row below was proposed in chat and **approved by Colby on 29 Nov 2026** ("Approve everything").

| Decision | Source |
|---|---|
| Mission is a **classroom demonstration** tracking a **handheld flashlight**, not the Sun outdoors | Colby |
| Audience is Colby's **EECE 340 instructor**, in class | Colby |
| Demonstration date is **15 April 2027** | Colby |
| **Setup under 5 minutes** on a desk, **one wall adapter**, head pointed straight ahead, room lights off | Approved proposal |
| **Light-present threshold set automatically at power-on** from the room-light reading; so lights go off **before** plugging in | My call, after builder check |
| **Zero is wherever the head points at power-on** (no home sensor; single-channel encoder) | Approved proposal |
| Tracking turns toward the brighter photoresistor until both read nearly equal; a **deadband** prevents twitching | Approved proposal |
| **Light lost** (both sensors near room-dark): **hold still and wait**, no search; resume when light returns | Approved proposal |
| **Travel limit ±90° from zero**, counted on the encoder, to stop wire wind-up (no slip ring) | Approved proposal |
| **Stall:** no encoder pulse for 200 ms while driving → motor off, **red LED**, recover with **reset** | Approved proposal |
| **E-stop** (external interrupt button): motor off at once, latched with red LED until **reset** | Approved proposal |
| **Shutdown:** unplug | Approved proposal |
| Sensor head: two photoresistors side by side with a **shade wall** between them | Approved proposal |
| Operator controls: **reset** and **e-stop** buttons. **No DIP switches on the PCB**; the breadboard keeps them for Homework 6 | Approved proposal |
| Indicators: **green** = ready or tracking; **red** = fault or e-stop | Approved proposal |
| Room: classroom with lights off, **not fully dark**; residual light from screen or exit signs is acceptable if the flashlight is much brighter | Approved proposal |
| BOM left unchanged (1 kΩ full-sun resistors are cheap and probably ordered) | Approved proposal |
| G6 becomes a **dress rehearsal**; 12–14 Apr fix-up reserve; new risk for **demo failure with no second date** | Proposed with the date; not objected to |

---

## Part 1: Changes to document 1

| Location | Change |
|---|---|
| **1.2 Scope** | The platform "senses the brightest light source" stays. Add that it is demonstrated in a darkened classroom with a **handheld flashlight standing in for the Sun**. |
| **3 Mission statement** | Replace "bench-level test platform for sun sensing and single-axis attitude control" with a **classroom demonstration** of sun sensing and single-axis attitude control, using a handheld flashlight as the light source, given on 15 April 2027. Rest unchanged. |
| **Table 4-1, O1 MOE** | "The tracker, operating on the custom PCB, follows a handheld flashlight in a darkened classroom during a demonstration, with no operator touching the tracker. A breadboard implementation does not satisfy this measure." |
| **5.2, C2** | Add: the demonstration on 15 April 2027 is the event at which the O1 measure is shown. C2's date is unchanged. |
| **Table 6-1** | Edit the existing **EECE 340 instructor** row: add "witnesses the demonstration on 15 April 2027". No new row. |
| **7.1 Exclusions** | Add **"No outdoor sun tracking"**. |
| **Figure 8-1** | Rename `Sun` to `LightSource` with `<<subject>>` and `+handheld flashlight`. Add the demonstration instructor. |
| **Figure 8-2** | Replace the two outdoor lines with: tracker demonstrated in a darkened classroom on 2027-04-15. |
| **Appendix A** | Add "Demonstration" and "Darkened classroom" definitions if used. |

Name stays **"Sun Tracker PCB"**; the flashlight stands in for the Sun.

---

## Part 2: Changes to document 8

| Location | Change |
|---|---|
| **Table 3-1** | Operations stage becomes "Classroom demonstration, 15 April 2027". |
| **Table 4-1, P6** | Renamed **"P6 Integration and rehearsal"**, 10–11 Apr. **G6 exit criteria:** full dress rehearsal on the platform in a darkened room meets the O1 measure; test report in document 7. |
| **Table 4-1, new row** | **Demonstration**, 15 Apr 2027, closes **C2**. Exit: tracker demonstrated to the instructor. |
| **Table 5-1** | Add **"Classroom demonstration, 15 Apr 2027"** (source: customer). |
| **5.2 weekday reserve** | 12–14 Apr becomes the reserve for **correcting faults found at rehearsal**. Weather wording removed. Spring-break reserve unchanged. |
| **Figure 5-1 (Gantt)** | P6 task renamed "Dress rehearsal and test report"; "Weather fallback reserve" becomes **"Rehearsal fix-up reserve" 12–14 Apr**; final milestone becomes **"Classroom demonstration (C2)" 15 Apr**, on the critical path. |
| **Table 6-1 effort** | No change. The demonstration happens in class time, outside planned capacity. |
| **RSK-15** | **Closed 29 Nov 2026**: outdoor test removed from the mission. Row kept with status, so IDs never shift. *(My call.)* |
| **New RSK-16** | Room too bright for the sensors to pick out the flashlight. L 3, C 3, score 9. Mitigation: shade wall; light-present threshold set automatically at power-on from the room-light reading, with the margin fixed in document 3 and checked at rehearsal; rehearse with room lights off and the screen on. |
| **New RSK-17** | Tracker fails during the demonstration, with no later date. L 2, C 5, score 10. Mitigation: dress rehearsal at G6; 12–14 Apr fix-up reserve; spare wall adapter; breadboard (with 4 × AA batteries) as last-resort backup. **Using the breadboard shows the concept but does not meet O1**, so the consequence stays 5. *(My call.)* |
| **8.1 / risk table intro** | Add a status note convention for closed risks. |

The high-risk list (score ≥ 12) is unchanged.

---

## Part 3: Document 2 outline

File: `docs/02-concept-of-operations.md`. Section numbers are the finished document's.

| # | Section | Content |
|---|---|---|
| 1 | **Introduction** | Purpose, scope, relationship to documents 1, 3 and 8 |
| 2 | **Reference documents** | [R1] SMAD, [R2] Marsden, document 1, document 8, breadboard BOM |
| 3 | **Mission concept** | One-paragraph statement of the demonstration and the principle it shows: a two-sensor sun sensor driving single-axis attitude control. Plain wording, no "analog" phrasing. |
| 4 | **Mission elements** | Table 4-1 (below) |
| 5 | **Operating environment** | Table 5-1 (below) |
| 6 | **Operating modes** | Table 6-1 and **Figure 6-1**, the only figure |
| 7 | **Nominal scenario: the demonstration** | Table 7-1, numbered steps |
| 8 | **Off-nominal scenarios** | Table 8-1 |
| 9 | **Demonstration timeline** | Table 9-1, demo day |
| 10 | **Traceability and items passed to document 3** | Tables 10-1 and 10-2 |
| A | **Acronyms and definitions** | Same format as documents 1 and 8 |

**No microcontroller pin names** appear in document 2. Pin assignment belongs to document 5, and Homework 6 Part A pins stay out of the public repo.

### Table 4-1 content: mission elements

| Element | Description |
|---|---|
| **Subject** | Handheld flashlight, moved by the operator |
| **Sensor** | Two photoresistors in voltage dividers, side by side, separated by a shade wall, on the rotating head |
| **Actuator** | DC gear motor turning the head about one vertical axis, through a motor driver |
| **Position sensing** | Slotted optical encoder on the output shaft; counts movement only, not direction |
| **Controller** | ATmega32 running the flight program in AVR assembly (C3, C4) |
| **Operator interface** | Reset button, e-stop button, green LED, red LED |
| **Power** | One wall adapter. Voltage and regulation are decided in document 4 |
| **Operator** | The developer, who sets up the tracker and moves the flashlight |
| **Witness** | The EECE 340 instructor |

### Table 5-1 content: operating environment

| Parameter | Concept value | Quantified in |
|---|---|---|
| Location | Classroom desk or bench | — |
| Ambient light | Room lights off; residual light from a projector screen or exit sign | Document 3 |
| Light source | Handheld flashlight, about 1 m from the head | Document 3 |
| Flashlight motion | Slow sweep across the front of the tracker | Document 3 |
| Power | Mains outlet within reach of the desk | — |
| Setup time | Under 5 minutes | Document 3 |

### Table 6-1 content: operating modes

| Mode | Entered when | Motor | LEDs | Left when |
|---|---|---|---|---|
| **Power-on** | Power applied, or reset pressed | Off | Off | Initialization done: current position set as zero, room-light reading taken and light-present threshold set → **Ready**; e-stop → **E-stop** |
| **Ready** | Initialization done, or light lost | Off | Green | Light present → **Tracking**; e-stop → **E-stop**; reset → **Power-on** |
| **Tracking** | Light present | Drives toward the brighter sensor; stops inside the deadband or at the ±90° limit | Green | Light lost → **Ready**; stall → **Fault**; e-stop → **E-stop**; reset → **Power-on** |
| **Fault** | No encoder pulse for 200 ms while driving | Off | Red | Reset → **Power-on**; e-stop → **E-stop** |
| **E-stop** | E-stop button pressed, from any mode | Off | Red | Reset → **Power-on** |

**Removing power ends every mode**; this is not drawn in Figure 6-1.

**At the travel limit,** the tracker stays in Tracking. It won't drive further outward, but it will still drive back toward zero.

### Table 7-1 content: the demonstration, step by step

| Step | Operator action | Tracker response | Mode |
|---|---|---|---|
| 1 | Places the tracker on the desk, head straight ahead | — | Unpowered |
| 2 | Turns off room lights | — | Unpowered |
| 3 | Plugs in the wall adapter | Initializes, sets zero, reads room light and sets the light-present threshold, green LED on | Power-on → Ready |
| 4 | Turns on the flashlight in front of the head | Detects light | Ready → Tracking |
| 5 | Sweeps the flashlight slowly left and right | Head follows, stopping when both sensors read nearly equal | Tracking |
| 6 | Turns the flashlight off | Holds still | Tracking → Ready |
| 7 | Turns it back on at a new angle | Turns toward it | Ready → Tracking |
| 8 | Unplugs the adapter | Stops | Unpowered |

### Table 8-1 content: off-nominal scenarios

| Event | Tracker response | Operator recovery |
|---|---|---|
| Flashlight held behind the tracker | Both sensors near room-dark → holds still (Ready) | Bring the light back in front |
| Flashlight past ±90° | Stops at the limit, stays in Tracking | Bring the light back inside the range |
| Motor stall (jammed head or held by hand) | Motor off, red LED (Fault) | Clear the jam, return the head to straight ahead by hand, press reset |
| Operator presses e-stop | Motor off at once, red LED (E-stop) | Return the head to straight ahead, press reset |
| Room too bright | Sensors can't separate the flashlight from room light; tracks poorly or not at all | Darken the room further; move the flashlight closer |
| Power lost | Stops; position zero is lost | Return the head to straight ahead, restore power with room lights still off |
| Room lights turned on mid-demo | Threshold is now too low; may track the room lights | Lights off, return the head to straight ahead, press reset to re-read room light |

**Why "return to straight ahead" before reset:** reset sets a new zero and re-reads room light. So the room must be dark and the head straight ahead. Without re-pointing, the ±90° limit shifts, and the wires could wind up to 180° from the original position. *(My call.)*

### Table 9-1 content: demo-day timeline

| Time | Event |
|---|---|
| Before class | Check the spare wall adapter, the breadboard backup and its 4 AA batteries are packed |
| T − 5 min | Set up on the desk, head straight ahead |
| T − 1 min | Room lights off, plug in, green LED on |
| T + 0 | Demonstration: Table 7-1, steps 4–7 |
| T + about 5 min | Demonstrate e-stop and reset (optional), lights on, unplug |

Demonstration length of about 5 minutes is *my call*; document 3 fixes it.

### Table 10-2 content: quantities passed to document 3

- Deadband (how close the two sensor readings must be to stop)
- Light-present margin above the room-light reading taken at power-on
- Pointing accuracy at rest
- Maximum flashlight sweep rate the tracker must follow
- Flashlight distance and type
- Maximum ambient light level
- Travel limit: ±90° (concept value)
- Stall timeout: 200 ms (concept value)
- Setup time: under 5 minutes (concept value)
- Demonstration length

Table 10-1 maps each section to the document 1 objective or constraint it serves (O1 for modes and scenarios; C2 for the timeline; C3/C4 for the controller element).

---

## Low-level design

The names below match Tables 4-1 and 6-1.

### Mode diagram (goes into document 2 as Figure 6-1)

*Q: What modes can the tracker be in, and what makes it switch?* Check that every transition matches Table 6-1.

```mermaid
stateDiagram-v2
    [*] --> PowerOn : power applied
    PowerOn --> Ready : init done, zero and threshold set
    Ready --> Tracking : light present
    Tracking --> Ready : light lost
    Tracking --> Fault : no encoder pulse for 200 ms while driving
    Ready --> EStop : e-stop pressed
    Tracking --> EStop : e-stop pressed
    Fault --> EStop : e-stop pressed
    PowerOn --> EStop : e-stop pressed
    Fault --> PowerOn : reset
    EStop --> PowerOn : reset
    Ready --> PowerOn : reset
    Tracking --> PowerOn : reset
```

### Demonstration setup (design aid only)

*Q: What are the parts of the demonstration, and what crosses between them?* Check that every element in Table 4-1 appears.

```mermaid
flowchart LR
    Flashlight["Handheld flashlight<br/>(subject)"]
    Operator["Operator<br/>(developer)"]
    Witness["Instructor<br/>(witness)"]
    subgraph Tracker["Sun Tracker PCB"]
        Sensors["Two photoresistors<br/>+ shade wall"]
        MCU["ATmega32<br/>flight program"]
        Driver["Motor driver"]
        Motor["DC gear motor<br/>+ head"]
        Encoder["Slotted encoder"]
        UI["Reset, e-stop,<br/>green and red LEDs"]
    end
    Adapter["Wall adapter"]
    Flashlight -- "light" --> Sensors
    Sensors -- "2 analog voltages" --> MCU
    MCU -- "direction signals" --> Driver
    Driver -- "motor power" --> Motor
    Motor -- "shaft rotation" --> Encoder
    Encoder -- "pulses" --> MCU
    Operator -- "moves" --> Flashlight
    Operator -- "presses" --> UI
    UI -- "reset, e-stop interrupt" --> MCU
    MCU -- "LED drive" --> UI
    Adapter -- "power" --> Tracker
    Witness -. "observes" .-> Tracker
```

### Demonstration scenario (design aid only)

*Q: In what order do the operator and tracker act during the demo, including the most important failure?* Check that it matches Tables 7-1 and 8-1.

```mermaid
sequenceDiagram
    participant Operator
    participant Flashlight
    participant Sensors as Photoresistors
    participant MCU as ATmega32
    participant Motor as Motor and encoder
    Operator->>MCU: lights off, plug in adapter
    MCU->>MCU: Power-on, set zero, read room light
    MCU-->>Operator: green LED (Ready)
    Operator->>Flashlight: switch on, sweep
    Flashlight->>Sensors: light, brighter on one side
    Sensors->>MCU: unequal readings
    MCU->>Motor: drive toward brighter side (Tracking)
    Motor-->>MCU: encoder pulses
    MCU->>Motor: stop inside deadband
    alt no encoder pulse for 200 ms while driving
        MCU->>Motor: motor off
        MCU-->>Operator: red LED (Fault)
        Operator->>MCU: re-point head, press reset
        MCU->>MCU: Power-on, set zero, read room light
        MCU-->>Operator: green LED (Ready)
    end
    Operator->>Flashlight: switch off
    MCU->>Motor: hold still (Ready)
    Operator->>MCU: unplug
```

---

## Left to the builder

- Exact prose of every section, in the formal style of documents 1 and 8
- Appendix A entries
- Table 10-1 row-by-row mapping
- Wording of Figure 8-1 and 8-2 edits in document 1, within the changes listed above

## Out of scope

- **BOM changes.** None.
- **Numbers.** Every quantity in Table 10-2 is fixed in document 3, not here.
- **Pin assignments.** Document 5.
- **Power supply choice.** Document 4.

## Questions

### Answered by Colby

1. **The witness is the EECE 340 instructor** (Colby, 29 Nov 2026). Document 1, Table 6-1 edits the existing row.

### Calls I made after the builder check

- **The demonstration date is customer-set, not a course requirement**, so it is a note on C2, not a new constraint. EECE 340 ends in December, so it can't impose an April deliverable.

- **Light-present threshold is set automatically at power-on** from the room-light reading. No DIP switches and no reflashing on demo day. Lights go off before plugging in (Table 7-1 reordered).
- **Breadboard fallback shows the concept but does not meet O1.** RSK-17 consequence stays 5; batteries added to the packing list.
- **Diagram fixes:** e-stop from Power-on added; Table 6-1 now lists every transition in Figure 6-1; "Off" renamed "Unpowered" and noted as not drawn; LED arrow reversed; Fault branch now shows Power-on and Ready after reset.
