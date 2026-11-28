# Mission Objectives and Constraints

**Sun tracker PCB, document 1 of 8.** This sets why the project exists, what success looks like, and the limits on the design. Every requirement in later documents traces back to an objective (**O1 to O4**) or a constraint (**C1 to C5**) here.

## TL;DR

- **Primary objective:** a working sun tracker that follows the sun **outdoors with no help**
- **Ranking:** working system > AVR assembly > PCB design > systems engineering
- **Hard limits:** **$500** total, finished by **15 April 2027**, **ATmega32**, **AVR assembly**
- **If time or money runs short,** the lowest-ranked objective is cut first

---

## Mission statement

> Build a complete, working single-axis sun tracker on a custom PCB, from breadboard to finished board, by **15 April 2027**. It works like a small satellite sun sensor and attitude control test bench. The project exists to learn how to build useful things, to improve at **AVR assembly**, to learn **PCB design**, and to practice **systems engineering**.

---

## Objectives

**Ranked:** if two objectives conflict, the higher one wins.

Following SMAD, there is **one primary** objective and several **secondary** ones. Each has a **measure of effectiveness (MOE)**: the test that shows how well it was met.

| # | Type | Objective | MOE |
|---|---|---|---|
| **O1** | Primary | Build a **complete, functional system** and learn to build useful things | The finished tracker follows the sun **outdoors with no help** |
| **O2** | Secondary | Improve at **AVR assembly** | Colby can **explain every routine** in the flight program |
| **O3** | Secondary | Learn **PCB design** | Colby designs and brings up the board, and **writes down every fix** it needed |
| **O4** | Secondary | Learn **systems engineering** | All 8 SMAD documents exist, and **every requirement traces** to an objective or constraint |

**The language is fixed, not ranked.** Constraint **C4** requires AVR assembly, so the ranking does not change the language. O2 measures the skill gained, not the language choice.

**Exact numbers come later.** Pointing error, slew time and light-angle range are requirements, set in document 3.

---

## Constraints

SMAD defines a constraint as a **limit imposed on the designer** by cost, schedule or implementation techniques.

| # | Constraint | SMAD category | Source |
|---|---|---|---|
| **C1** | Total cost **$500 or less** | Cost | Colby |
| **C2** | Finished by **15 April 2027** | Schedule | Colby |
| **C3** | **ATmega32** microcontroller | Political (class rule) | EECE 340 Homework 6, Part A |
| **C4** | Flight program in **AVR assembly** | Development | EECE 340 Homework 6, Part B |
| **C5** | Own assembly due **30 Nov 2026**; AI code comparison due **4 Dec 2026** | Schedule | EECE 340 Homework 6, Parts B and C |

### What is not a constraint

| Item | Where it is decided |
|---|---|
| **KiCad** | Requirements and trade studies |
| **Two-layer board** | Requirements and trade studies |
| **Homework 6 minimum hardware list** | Applies to the homework only; the board keeps just **C3** and **C4** |

---

## Non-goals

The project deliberately leaves these out:

- **No second axis**
- **No solar charging** or battery power management
- **No flight-qualified parts** or space environment testing
- **No wireless link** or ground software

---

## Out of scope

**These SMAD steps don't apply to a bench tracker:** orbit design, launch, ground segment, communications link, thermal control and cost modeling. They are listed so a reviewer knows they were left out on purpose.

---

## Customer and user

SMAD's first step toward requirements is to **name the customer and the user**, which may differ.

| Who | Role |
|---|---|
| **Colby** | Customer and user: owner, builder and operator |
| **EECE 340 instructor** | Sets **C3, C4 and C5** through Homework 6 |
| **Schematic reviewer** | Reviews the schematic before layout; **not chosen yet** |

---

## Diagrams

### Context

**Who and what touches the system.** Solid arrows are things the system interacts with; dashed arrows are limits placed on it.

```mermaid
classDiagram
    direction LR
    class SunTracker {
        <<system>>
        +ATmega32 microcontroller
        +AVR assembly program
        +trackBrightestLight()
    }
    class Colby {
        <<owner>>
        +designs()
        +builds()
        +operates()
    }
    class EECE340Instructor {
        <<constraint source>>
        +HW6 rules
        +gradesPartB_PartC()
    }
    class SchematicReviewer {
        <<reviewer, TBD>>
        +reviewsSchematic()
    }
    class Sun {
        <<subject>>
        +lightSource
    }
    class Budget {
        <<constraint>>
        +500 USD max
        +done by 2027-04-15
    }
    Colby --> SunTracker : designs, builds, operates
    EECE340Instructor ..> SunTracker : imposes ATmega32 and assembly
    SchematicReviewer ..> SunTracker : reviews before layout
    Sun --> SunTracker : light input
    Budget ..> SunTracker : limits cost and schedule
```

### Mission timeline

**From homework to finished tracker.** The `alt` box shows what gets cut if the project runs late or over budget: the lowest-ranked objectives go first.

```mermaid
sequenceDiagram
    participant Colby
    participant EECE340Instructor
    participant Breadboard
    participant Board as PCB
    participant Sun
    Colby->>EECE340Instructor: Part B, own assembly (by 2026-11-30)
    Colby->>EECE340Instructor: Part C, AI code comparison (by 2026-12-04)
    Colby->>Breadboard: wire and run assembly
    Breadboard-->>Colby: tracks a flashlight
    Colby->>Board: design, order, assemble, bring up (spring 2027)
    alt late or over 500 USD
        Colby->>Colby: cut document polish first (O4), then PCB polish (O3)
        Colby->>Board: keep tracking working (O1) and code in assembly (O2)
    end
    Sun->>Board: light input outdoors
    Board-->>Colby: tracks the sun with no help (by 2027-04-15)
```

---

## Sources

- **Constraint definition and SMAD terms:** R. G. Marsden, *Basic Steps in Designing a Space Mission*, ESA, 2002, based on J. R. Wertz and W. J. Larson (eds.), *Space Mission Analysis and Design*, 3rd ed., 1999. **Not yet checked against the book itself.**
- **Class constraints (C3 to C5):** EECE 340 Homework 6. The assignment file is kept out of this repository.
