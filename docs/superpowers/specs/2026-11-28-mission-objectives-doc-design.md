# Design: Mission Objectives and Constraints document

**This plans the first of 8 SMAD documents** for the sun tracker. It will be **one Markdown file**, `docs/01-mission-objectives-and-constraints.md`, about two pages long.

## TL;DR

- **4 ranked objectives:** working system, then AVR assembly, then PCB design, then systems engineering
- **Follows SMAD only:** SMAD's terms and structure, with no extra document-control conventions
- **5 constraints:** $500, done by 4/15/2027, ATmega32, AVR assembly, homework deadlines
- **Non-goals** stop the project growing, and an **out-of-scope list** names the SMAD steps that don't apply
- **2 diagrams:** who and what touches the system, and the timeline to the finished tracker

---

## Why this document exists

- **It's the root of the document set.** Every requirement in document 3 must trace back to an objective or constraint here.
- **It decides what gets cut.** The ranking says what gives first when time or money runs short.

---

## Approaches considered

| Option                       | Trade-off                                                                         | Result                                          |
| ---------------------------- | --------------------------------------------------------------------------------- | ----------------------------------------------- |
| **A. Markdown in** `docs/`   | GitHub shows changes between versions and renders diagrams; looks plainer printed | **Picked.** 8 documents will change until April |
| B. Word file                 | Matches the project plan; GitHub can't show what changed                          | Not picked                                      |
| C. Markdown plus Word export | Two copies can drift apart                                                        | Not picked                                      |

### How formal the documents are

| Option | Trade-off | Result |
|---|---|---|
| **SMAD only** | Lighter documents; uses SMAD's own terms and structure | **Picked by Colby** |
| SMAD plus NASA SE Handbook | Adds document numbers, revision history, "shall" requirements, TBD lists and NASA review names; more work per document | Not picked |

---

## Sections of the finished document

| # | Section | Content |
|---|---|---|
| 1 | **Mission statement** | Two or three sentences on what it is and why |
| 2 | **Objectives** | One primary and three secondary objectives, ranked, each with a measure of effectiveness |
| 3 | **Constraints** | C1 to C5, each with its SMAD category and source |
| 4 | **Non-goals** | What the project deliberately won't do |
| 5 | **Out of scope** | SMAD steps that don't apply to a bench tracker |
| 6 | **Customer and user** | Who the project serves, who sets limits on it, and who reviews it |
| 7 | **Diagrams** | Context diagram and mission timeline |
| 8 | **Sources** | Where the constraint definition comes from |

---

## Mission statement (draft)

> Build a complete, working single-axis sun tracker on a custom PCB, from breadboard to finished board, by **15 April 2027**. It works like a small satellite sun sensor and attitude control test bench. The project exists to learn how to build useful things, to improve at **AVR assembly**, to learn **PCB design**, and to practice **systems engineering**.

*My wording, built from your four goals; approved by Colby.*

---

## Objectives

**Ranking decided by Colby:** if two objectives conflict, the higher one wins.

SMAD splits objectives into **one primary** and **several secondary** objectives. Each gets a **measure of effectiveness (MOE)**: a number or test that shows how well the system meets it.

| # | Type | Objective | MOE |
|---|---|---|---|
| **O1** | Primary | Build a **complete, functional system** and learn to build useful things | The finished tracker follows the sun **outdoors with no help** |
| **O2** | Secondary | Improve at **AVR assembly** | The flight program is **AVR assembly**, and Colby can explain every routine |
| **O3** | Secondary | Learn **PCB design** | Colby designs and brings up the board, and **writes down every fix** it needed |
| **O4** | Secondary | Learn **systems engineering** | All 8 SMAD documents exist, and **every requirement traces** to an objective or constraint |

- **Objectives and ranking are Colby's.** The MOEs and the primary/secondary split are my proposals.
- **Numbering follows the ranking.** Systems engineering is O4, the lowest priority.
- **"Legit" means following SMAD:** its terms (MOE, constraint categories, customer and user) and its order of steps.
- **Exact numbers wait for document 3.** Pointing error and slew time are requirements, not objectives.

---

## Constraints

SMAD treats a constraint as a **limit imposed on the designer** by cost, schedule or implementation techniques.

| # | Constraint | SMAD category | Source |
|---|---|---|---|
| **C1** | Total cost **$500 or less** | Cost | Colby |
| **C2** | Finished by **15 April 2027** | Schedule | Colby |
| **C3** | **ATmega32** microcontroller | Political (class rule) | Homework 6 Part A |
| **C4** | Flight program in **AVR assembly** | Development | Homework 6, objective O2 |
| **C5** | Own assembly due **30 Nov 2026**; AI comparison due **4 Dec 2026** | Schedule | Homework 6 Parts B and C |

**Decided by Colby:**

- **KiCad and the two-layer board are not constraints.** They go to requirements and trade studies.
- **The homework's minimum hardware list doesn't carry over** to the board. Only C3 and C4 do.

---

## Non-goals

*My proposals, approved by Colby.*

- **No second axis**
- **No solar charging** or battery power management
- **No flight-qualified parts** or space environment testing
- **No wireless link** or ground software

---

## Out of scope

**These SMAD steps don't apply to a bench tracker:** orbit design, launch, ground segment, communications link, thermal control and cost modeling. The document lists them so a reviewer knows they were left out on purpose.

---

## Customer and user

SMAD's first step to a requirements baseline is to **name the customer and the user**, which may differ.

| Who | Role |
|---|---|
| **Colby** | Customer and user: owner, builder and operator |
| **EECE 340 instructor** | Sets C3, C4 and C5 through Homework 6 |
| **Schematic reviewer** | Reviews the schematic before layout; **not chosen yet** |

---

## Low-level design

### Context diagram

**Check:** every outside party and limit is here, and no arrow is missing.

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

**Check:** the dates are right, and the failure branch cuts what you'd actually cut.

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

*The failure branch follows Colby's ranking: the lowest objectives are cut first.*

### Skipped diagrams

| Diagram | Why it's skipped |
|---|---|
| State | This document has no operating modes; the ConOps (document 2) covers them |
| Activity | No branching logic beyond the one failure path above |
| Data model | Nothing is stored |

---

## Sources

- **Constraint definition:** R. G. Marsden, *Basic Steps in Designing a Space Mission*, ESA, 2002, which is based on Wertz and Larson, *SMAD*, 3rd ed. **Not checked against the book itself.**
- **Homework rules:** EECE 340 Homework 6. **The file stays local and is not in the repo.**

---

## Changes after approval

Decided by Colby on 2026-11-28, after the first version was written and reviewed:

| Change | Decision |
|---|---|
| **Document style** | Formal program document: numbered sections, formal prose, captioned tables and figures. **No TL;DR or skim format.** |
| **Document control** | No title block, document number, revision history or open-items list |
| **O1 and the breadboard** | **Only the PCB counts.** A breadboard tracker does not meet O1 |
| **O2 MOE** | Measures the skill only; C4 fixes the language, so the ranking doesn't apply to it |
| **C3 and C4** | Both in the **Development** category |
| **Stakeholders** | Section renamed "Customer, User and Stakeholders" |
| **Context diagram** | `Colby` renamed `Developer`; `Budget` renamed `MissionLimits` |
| **Mission statement** | Formal wording; no "terrestrial analog" or similar space-analog phrasing |
| **Second review fixes** | MOE definition covers developer-assessed MOEs; [R1] always cited "as summarized in [R2]"; reviewer arrow made solid and instructor arrow lists the Part B/C deadlines; O3 says the board is fabricated by others; C1 and C2 sourced to the customer; currency written US$500 throughout |

---

## Left for later

| Item | Where it goes |
|---|---|
| Name the **schematic reviewer** | Project plan |
| Fix the plan's **phase 0** line, which names Part C (the AI code) instead of Part B (your own code) | Project plan |
| Pointing error, slew time and light-angle range | Document 3, requirements |
