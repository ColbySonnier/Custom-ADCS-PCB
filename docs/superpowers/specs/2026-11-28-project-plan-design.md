# Design: Project Plan and Risk Register (document 8)

> **Diagram decision (Colby):** the finished document 8 carries **one figure, the Gantt chart**. The four UML diagrams below are design aids only and do not appear in the document. All other content below carries over.

**This plans document 8 of the SMAD set**, written second. It will be one formal Markdown file, `docs/08-project-plan.md`, that **replaces** the Word plan `Sun_Tracker_PCB_Project_Plan.docx`.

## Summary

- **Phase windows with gates**, not a weekend-by-weekend schedule
- **~100 hours available** against **83 planned**, so **17 hours of margin**, plus weekday reserve
- **Key milestone:** factory-assembled boards ordered by **28 February 2027**
- **$500 split** across six cost categories, with **$140 of margin**
- **15 risks** scored on a **5×5 likelihood and consequence grid**
- **Formal style**, the same as document 1: numbered sections, formal prose, captioned tables and figures, no TL;DR, no document control

---

## Why this document exists

- **C2 (15 April 2027) can't be checked without dates.** The Word plan deliberately had none.
- **C1 ($500) can't be tracked without a budget split.**
- **O4 needs it.** A plan with gates, budgets and a risk register is core systems engineering practice.

---

## Approaches considered

| Option | Trade-off | Result |
|---|---|---|
| **A. Phase windows with gates** | Absorbs a lost weekend without rewriting the plan; less precise week to week | **Picked by Colby** |
| B. Weekend-by-weekend schedule | Precise, but the first slip breaks every later row | Not picked |
| C. Separate plan and risk register | Conflicts with Table 1-1 in document 1, which lists one combined document | Not picked |

---

## Decisions already made

| Decision | Source |
|---|---|
| Replaces the Word plan; the Word file is deleted in the same commit, and git keeps the old version | Colby |
| Kept as **document 8**, matching Table 1-1 in document 1 | My call |
| Formal SMAD style, no document control | Colby, carried over from document 1 |
| **5 hours a week** on weekends; **7 hours a week** during winter break | Colby |
| Weekend of **5–6 December lost** to fall finals | Colby |
| **A reworked first board counts for O1.** Bodge wires and trace cuts are acceptable; any respin happens after 15 April | Colby |
| **Weekday hours are a reserve**, not planned capacity: spring break weekdays back up P5, and 12–15 April is the bad-weather fallback for the outdoor test | Colby |
| **Boards are ordered factory-assembled** (PCB assembly service), not hand-soldered | Colby |
| **Already-owned items don't count toward the $500.** Colby owns a soldering iron and no other project parts | Colby |

---

## Capacity

Dates come from UL Lafayette's official Fall 2026 and Spring 2027 calendars, both marked "subject to change".

| Period | Weekends | Hours each | Hours |
|---|---|---|---|
| 5–6 Dec (before finals) | 1 | 0 | 0 |
| Winter break, 12 Dec–10 Jan | 5 | 7 | 35 |
| Spring semester to finish, 16 Jan–11 Apr | 13 | 5 | 65 |
| **Total** | **19** | | **100** |

**Assumption:** the 26–27 Dec and 2–3 Jan holiday weekends count at the full 7 hours.

**Weekday reserve, not counted above:** spring break weekdays (29 Mar–2 Apr) and 12–15 April. The plan uses them only to recover a slip or a cloudy test weekend.

**Calendar events the plan must show:** fall finals 7–11 Dec, classes start 13 Jan, Mardi Gras 8–10 Feb, spring break 26 Mar–4 Apr.

---

## Phases, gates and effort

The phases and gate criteria come from the Word plan, now with dates and hour budgets.

| Phase | Window | Available | Planned | Gate and exit criteria |
|---|---|---|---|---|
| **P0** Breadboard and code | 28 Nov–20 Dec | 14 | 12 | **G0, 20 Dec:** Part B and Part C submitted; breadboard tracks a flashlight. **Breadboard parts and ISP programmer ordered by 6 Dec** so they arrive before 12 Dec |
| **P1** Requirements | 26 Dec–10 Jan | 21 | 15 | **G1, 10 Jan:** documents 2–4 complete; every part and connector chosen; **assembly service chosen and every part confirmed in its stock** |
| **P2** Schematic | 16 Jan–7 Feb | 20 | 18 | **G2, 7 Feb:** rule check clean; schematic reviewed; documents 5–6 complete |
| **P3** Layout and order | 13–28 Feb | 15 | 12 | **G3, 28 Feb:** design check clean; assembly files (parts list and placement) checked; assembled boards ordered |
| **Fabrication wait** | 6–13 Mar | 10 | 8 | **Checkpoint M1, 13 Mar:** verification plan (document 7) written; mechanical platform built |
| **P4** Receipt and inspection | 20–21 Mar | 5 | 3 | **G4, 21 Mar:** assembled board inspected; hand-soldered connectors fitted; 5 V rail clean under load |
| **P5** Bring-up | 27 Mar–4 Apr | 10 | 10 | **G5, 4 Apr:** each peripheral works alone; breadboard program behaves the same on the board; any faults reworked |
| **P6** Integration and test | 10–11 Apr | 5 | 5 | **G6, 11 Apr:** tracks the Sun with no help (O1 MOE); test report in document 7. **Fallback:** 12–15 Apr weekdays if the weekend is cloudy |
| **Total** | | **100** | **83** | **17 hours of margin** |

**Factory assembly shortens P4** from 5 hours to 3, because only connectors and any through-hole parts are hand-soldered.

**Margin carries forward.** Gate dates are "no later than", so spare hours from an early phase pass to the next one. P4 to P6 still have little margin of their own, so the plan must say this plainly and list it as a risk.

**The 28 February order date** leaves 3 weeks for fabrication, assembly and shipping before 20 March. Assembly adds a few days over bare boards, so this is tighter than before and RSK-06 covers it. Gate thresholds such as "clean" become numbers in document 3.

---

## Mapping to the SMAD mission timeline

[R2] describes the mission timeline as the overall schedule for planning, building, deployment, operations, replacement and end-of-life.

| SMAD stage | Project phases |
|---|---|
| **Planning** | P0 (concept prototype), P1, P2, P3 (design) |
| **Building** | P3 (order), fabrication and factory assembly, P4, P5 |
| **Deployment** | P6, mounting on the platform |
| **Operations** | P6, outdoor tracking test |
| **Replacement and end-of-life** | Not applicable; lessons for a second board revision go in document 7 |

---

## Cost budget

**All amounts are my estimates.** Document 4 and the parts list replace them with real prices. The soldering iron is already owned and is not counted.

| Category | Allocation |
|---|---|
| Breadboard prototype parts: ATmega32, L293D, photoresistors, switches, LEDs, passives, breadboard and wire | $60 |
| Motor with encoder, and mechanical platform | $80 |
| Assembled PCBs: fabrication, factory assembly, on-board parts and shipping | $150 |
| ISP programmer and small tools | $40 |
| Rework and spare parts | $30 |
| **Margin** | **$140** |
| **Total** | **$500** |

**No respin reserve.** Rework counts for O1, and any respin happens after 15 April, outside this budget.

---

## Risk register

**Method:** likelihood (L) and consequence (C), each scored 1 to 5. Score = L × C. **12 or more is high, 6 to 11 is medium, 5 or less is low.** Scores are my initial proposals.

| ID | Risk | L | C | Score | Mitigation |
|---|---|---|---|---|---|
| RSK-01 | Motor noise corrupts ADC readings | 3 | 3 | 9 | Separate motor and sensor areas; AVCC filter; solid ground plane |
| RSK-02 | No way to program the chip on the board | 1 | 5 | 5 | 6-pin ISP header on the schematic |
| RSK-03 | JTAG left enabled, so PC2–PC5 read garbage | 2 | 3 | 6 | Disable JTAG in INIT |
| RSK-04 | Wrong footprint | 3 | 4 | 12 | Check every footprint against its datasheet before ordering |
| RSK-05 | Regulator too small; resets at motor stall | 2 | 4 | 8 | Size the regulator for stall current |
| RSK-06 | Fabrication, assembly or shipping delay past 19 March | 3 | 4 | 12 | Order by 28 Feb; start P3 early if P2 finishes early; expedited shipping if the date slips |
| RSK-07 | Weekends lost to the job or classes | 4 | 3 | 12 | Margin carries forward; weekday reserve; cut order O4 then O3 |
| RSK-08 | No schematic reviewer by G2 | 3 | 3 | 9 | Name a reviewer by G1 |
| RSK-09 | L293D current rating below motor stall current | 3 | 4 | 12 | Check stall current against the driver rating in document 4 |
| RSK-10 | Cost overrun from assembly fees, shipping or tariffs | 3 | 3 | 9 | Quote the assembled board at G1; $140 margin |
| RSK-11 | Board fault that rework cannot fix before 15 April | 2 | 5 | 10 | Schematic review; footprint checks; staged bring-up; respin only after C2 |
| RSK-12 | A part is out of stock at the assembly service | 3 | 3 | 9 | Confirm stock at G1 and again at order; pick parts with alternates |
| RSK-13 | Errors in assembly files, such as part rotation or wrong part numbers | 3 | 4 | 12 | Check the assembly service's placement preview before ordering |
| RSK-14 | Breadboard parts arrive too late for G0 | 2 | 3 | 6 | Order by 6 Dec |
| RSK-15 | Cloudy weather on the test weekend | 3 | 3 | 9 | Weekday fallback 12–15 April |

RSK-01 to RSK-05 come from the Word plan. RSK-06 to RSK-15 are new; RSK-11 changed from "board needs a respin" once rework was allowed.

---

## Document schedule

| Document | Due |
|---|---|
| 1 Mission Objectives and Constraints | Complete, 28 Nov 2026 |
| 8 Project Plan and Risk Register | Now; updated at every gate |
| 2 Concept of Operations | G1, 10 Jan |
| 3 Requirements and Traceability Matrix | G1, 10 Jan |
| 4 Trade Studies | G1, 10 Jan |
| 5 System Design and Interface Control | G2, 7 Feb |
| 6 ADCS Design and Budgets | G2, 7 Feb |
| 7 Verification Plan and Test Report | Plan by 13 Mar; test report at G6, 11 Apr |

---

## Sections of the finished document

| # | Section |
|---|---|
| 1 | Introduction: purpose, scope, relationship to other documents |
| 2 | Reference documents: [R1] SMAD, [R2] Marsden, document 1, UL Lafayette calendars |
| 3 | Mission timeline: mapping to the SMAD stages |
| 4 | Phases and gates: entry and exit criteria, deliverables |
| 5 | Schedule: calendar, capacity, phase windows, Gantt figure, milestones |
| 6 | Effort budget |
| 7 | Cost budget |
| 8 | Risk management: method, register, risk matrix |
| 9 | Document schedule |
| 10 | Plan maintenance: the plan is reviewed and updated at every gate |
| A | Acronyms and definitions |

---

## Calls made after the builder check

| Question | My call |
|---|---|
| **Can a phase start before its gate date?** | **Yes.** Gate dates are "no later than" targets. A phase that meets its exit criteria early hands its spare hours to the next phase, so P1's margin carries into spring. The gate decision flowchart also runs when exit criteria are met early |
| **Do the 100 hours include Homework 6?** | **No.** Parts B and C are done this weekend and on weekdays before 4 Dec, outside the budget. G0 only records that they were submitted |
| **How are document hours estimated?** | At the pace of documents 1 and 8: drafted with AI assistance, then reviewed and approved by Colby |
| **Fabrication wait has no gate** | Given **checkpoint M1 (13 Mar)** so its deliverables are checked |
| **Phases map to more than one SMAD stage** | Class diagram attribute is `smadStages`, plural |

---

## Change to document 1

**Document 1 cites the Word plan as [R3].** Since the Word file is deleted, [R3] changes to point at document 8.

---

## Low-level design

### Plan structure

**Check:** every part of the plan is here, and gates link phases to documents.

```mermaid
classDiagram
    direction LR
    class ProjectPlan {
        <<document 8>>
        +docs/08-project-plan.md
    }
    class Phase {
        +id P0 to P6
        +window
        +hourBudget
        +smadStages
    }
    class Gate {
        +id G0 to G6
        +exitCriteria
        +plannedDate
    }
    class EffortBudget {
        +availableHours 100
        +plannedHours 83
        +marginHours 17
        +weekdayReserve
    }
    class CostBudget {
        +limit US$500
        +categoryAllocations
        +margin
    }
    class RiskRegister {
        +method 5x5
        +items RSK-01 to RSK-15
    }
    class DocumentSchedule {
        +documents 1 to 8
        +dueGate
    }
    ProjectPlan *-- Phase
    ProjectPlan *-- EffortBudget
    ProjectPlan *-- CostBudget
    ProjectPlan *-- RiskRegister
    ProjectPlan *-- DocumentSchedule
    Phase --> Gate : ends at
    DocumentSchedule --> Gate : due at
```

### Phase gate sequence

**Check:** the gate dates, and the review-rework branch.

```mermaid
sequenceDiagram
    participant Developer
    participant Reviewer as SchematicReviewer
    participant FabHouse as PCB fab and assembly house
    participant Board as PCB
    Developer->>Developer: P0 breadboard tracks flashlight (G0, 20 Dec)
    Developer->>Developer: P1 ConOps, requirements, trades (G1, 10 Jan)
    Developer->>Reviewer: P2 schematic sent for review
    alt review finds problems
        Reviewer-->>Developer: corrections
        Developer->>Developer: fix within P2 margin
    end
    Reviewer-->>Developer: schematic accepted (G2, 7 Feb)
    Developer->>FabHouse: P3 order assembled boards (G3, 28 Feb)
    FabHouse-->>Developer: assembled boards arrive (by 19 Mar)
    Developer->>Board: P4 inspect, fit connectors, check 5 V (G4, 21 Mar)
    Developer->>Board: P5 bring up each subsystem (G5, 4 Apr)
    alt fault found
        Developer->>Board: rework with bodge wires or trace cuts
    end
    Developer->>Board: P6 outdoor tracking test (G6, 11 Apr)
    alt test weekend cloudy
        Developer->>Board: retest on weekday reserve (12 to 15 Apr)
    end
```

### Phase states

**Check:** the loops: schematic rework, board rework in P4 and P5, and the weather retest in P6. There is no respin loop before 15 April.

```mermaid
stateDiagram-v2
    [*] --> P0
    P0 --> P1 : G0 passed
    P1 --> P2 : G1 passed
    P2 --> P2 : review rework
    P2 --> P3 : G2 passed
    P3 --> FabWait : G3 assembled boards ordered
    FabWait --> P4 : boards arrive, M1 passed
    P4 --> P4 : rework 5 V fault
    P4 --> P5 : G4 passed
    P5 --> P5 : rework board fault
    P5 --> P6 : G5 passed
    P6 --> P6 : cloudy, retest on weekday reserve
    P6 --> [*] : G6 passed
```

### Gate decision

**Check:** what happens when a gate is missed follows document 1's priority order.

```mermaid
flowchart TD
    A[Gate date reached] --> B{Exit criteria met?}
    B -- Yes --> C[Start next phase]
    A2[Exit criteria met early] --> C
    B -- No --> D{Fits in remaining margin or weekday reserve?}
    D -- Yes --> E[Extend phase, use margin, update plan]
    D -- No --> F[Withdraw O4 documentation refinement]
    F --> G{Enough?}
    G -- Yes --> E
    G -- No --> H[Withdraw O3 PCB refinement beyond function]
    H --> I{Enough?}
    I -- Yes --> E
    I -- No --> J[C2 date at risk: record in risk register]
```

### Skipped diagram

| Diagram | Why it's skipped |
|---|---|
| Data model | Nothing is stored |

The finished document also carries a **Mermaid Gantt chart** of the phase windows. It is a schedule, not a UML diagram.

---

## Left to the builder

- Exact prose and table captions in the formal style
- Gantt chart layout
- Risk matrix figure layout
- Acronym list contents
