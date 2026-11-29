# Sun Tracker PCB: Project Plan and Risk Register

## 1 Introduction

### 1.1 Purpose

This document defines how the Sun Tracker PCB project is phased, scheduled, resourced, and controlled so that it meets the mission objectives and constraints established in Document 1 [R3]. It establishes the project phases and their gates, the schedule, the effort and cost budgets, and the register of risks to the mission.

### 1.2 Scope

This plan covers the period from 28 November 2026, during the EECE 340 Homework 6 deliverables, to project completion on 15 April 2027 (constraint C2). It supersedes the informal project plan drafted in November 2026.

The plan addresses the developer's effort and the project's expenditure. Technical requirements, design, and verification are addressed in Documents 2 through 7 and are scheduled here only as deliverables.

### 1.3 Relationship to Other Project Documents

This document implements constraints C1 (cost) and C2 (schedule) and the objective priority order defined in Document 1 [R3]. Table 9-1 schedules the completion of the other project documents against the gates defined in Section 4.

## 2 Reference Documents

The documents in Table 2-1 are referenced in this document.

*Table 2-1. Reference documents*

| Ref. | Document |
|---|---|
| [R1] | J. R. Wertz and W. J. Larson (eds.), *Space Mission Analysis and Design*, 3rd ed., Microcosm Press and Kluwer Academic Publishers, 1999. |
| [R2] | R. G. Marsden, *Basic Steps in Designing a Space Mission: A Short Tutorial*, European Space Agency, Alpbach Summer School, 30 July 2002. |
| [R3] | *Sun Tracker PCB: Mission Objectives and Constraints*, Document 1 (`docs/01-mission-objectives-and-constraints.md`). |
| [R4] | University of Louisiana at Lafayette, *Fall 2026 Calendar*, Office of the University Registrar, subject to change. |
| [R5] | University of Louisiana at Lafayette, *Spring 2027 Calendar*, Office of the University Registrar, subject to change. |

## 3 Mission Timeline

The mission timeline is the overall schedule for planning, building, deployment, operations, replacement, and end-of-life [R2]. Table 3-1 maps the project phases defined in Section 4 to these stages.

*Table 3-1. Project phases mapped to the mission timeline*

| Mission timeline stage [R2] | Project phases |
|---|---|
| Planning | P0 (concept prototype), P1, P2, and P3 (design) |
| Building | P3 (board order), fabrication wait, P4, and P5 |
| Deployment | P6 (mounting on the platform) |
| Operations | Classroom demonstration, 15 April 2027 |
| Replacement and end-of-life | Not applicable. Lessons for a second board revision are recorded in Document 7. |

## 4 Project Phases and Gates

### 4.1 Phase Definitions

The project is divided into seven phases, P0 through P6, a fabrication wait between P3 and P4, and a closing demonstration. Each phase ends at a gate, and the demonstration closes constraint C2. Table 4-1 defines each phase, its planned window, and the exit criteria of its gate.

*Table 4-1. Phases and gates*

| Phase | Window | Gate | Exit criteria |
|---|---|---|---|
| P0 Breadboard and code | 28 Nov–20 Dec 2026 | G0, 20 Dec | Homework 6 Parts B and C submitted. Breadboard parts and ISP programmer ordered by 6 December. Breadboard prototype tracks a flashlight. |
| P1 Requirements | 26 Dec 2026–10 Jan 2027 | G1, 10 Jan | Documents 2, 3, and 4 complete. Every part and connector chosen. PCB assembly service chosen, and every part confirmed in its stock. Schematic reviewer named. |
| P2 Schematic | 16 Jan–7 Feb | G2, 7 Feb | Schematic electrical rule check clean. Schematic reviewed. Documents 5 and 6 complete. |
| P3 Layout and order | 13–28 Feb | G3, 28 Feb | PCB design rule check clean. Assembly files (parts list and placement) checked against the assembly service's preview. Assembled boards ordered. |
| Fabrication wait | 1–19 Mar | M1, 13 Mar | Verification plan (Document 7) written. Mechanical platform built. |
| P4 Receipt and inspection | 20–21 Mar | G4, 21 Mar | Assembled board inspected. Hand-soldered connectors fitted. 5 V rail clean under load. |
| P5 Bring-up | 27 Mar–4 Apr | G5, 4 Apr | Each peripheral verified independently on the board. Breadboard flight program behaves identically on the board. Any faults reworked. |
| P6 Integration and rehearsal | 10–11 Apr | G6, 11 Apr | Full dress rehearsal: the tracker on its platform, in a darkened room, meets the O1 measure of effectiveness [R3]. Test report entered in Document 7. |
| Demonstration | 15 Apr | Closes C2, 15 Apr | Tracker demonstrated to the EECE 340 instructor in a darkened classroom. |

Quantitative thresholds for gate criteria, such as a clean supply rail, are established in the Requirements and Traceability Matrix (Document 3).

### 4.2 Gate Rules

Gate dates are latest permissible dates. A phase whose exit criteria are met before its gate date passes its gate at that time, and the next phase begins immediately. Effort not used by a phase is carried forward to later phases.

The PCB is ordered factory-assembled. A fault found during P4 or P5 is corrected by rework, such as wire modifications and trace cuts, on the first board; a reworked board satisfies O1. Any board respin takes place after 15 April 2027 and is outside the scope of this plan.

### 4.3 Response to a Missed Gate

If a gate's exit criteria are not met by its gate date, the shortfall is recovered in the following order, consistent with the objective priority order in Document 1 [R3]:

1. Remaining effort margin (Section 6) or the weekday reserve (Section 5.2).
2. Withdrawal of documentation refinement (objective O4).
3. Withdrawal of PCB refinement beyond what is required for function (objective O3).

If these measures are insufficient, constraint C2 is at risk, and the condition is recorded in the risk register (Section 8).

## 5 Schedule

### 5.1 Calendar Constraints

The academic calendar events in Table 5-1 bound the schedule.

*Table 5-1. Calendar constraints*

| Event | Dates | Source |
|---|---|---|
| Homework 6 Part B due | 30 Nov 2026 | Document 1, C5 |
| Homework 6 Part C due | 4 Dec 2026 | Document 1, C5 |
| Fall 2026 final examinations | 7–11 Dec 2026 | [R4] |
| Winter break | 12 Dec 2026–12 Jan 2027 | [R4], [R5] |
| Spring 2027 classes begin | 13 Jan 2027 | [R5] |
| Mardi Gras holiday | 8–10 Feb 2027 | [R5] |
| Easter and spring break | 26 Mar–4 Apr 2027 | [R5] |
| Classroom demonstration and project completion (C2) | 15 Apr 2027 | Customer; Document 1, C2 |

### 5.2 Capacity

Project work is performed on weekends. The developer is available for 7 hours per weekend during winter break and 5 hours per weekend otherwise. The weekend of 5–6 December 2026 is unavailable because of final examinations. Table 5-2 gives the resulting capacity.

*Table 5-2. Planned capacity*

| Period | Weekends | Hours per weekend | Hours |
|---|---|---|---|
| 5–6 Dec 2026 | 1 | 0 | 0 |
| 12 Dec 2026–10 Jan 2027 (winter break) | 5 | 7 | 35 |
| 16 Jan–11 Apr 2027 | 13 | 5 | 65 |
| Total | 19 | | 100 |

Weekday availability during spring break (29 March–2 April 2027) and from 12 to 14 April 2027 is held as a reserve and is not included in the planned capacity. The spring-break reserve is used only to recover a schedule slip. The 12–14 April reserve is used to correct faults found at the G6 dress rehearsal, before the demonstration on 15 April.

### 5.3 Project Schedule

Figure 5-1 shows the project schedule. The critical path runs through layout, the board order at G3, fabrication, and the build and test phases that follow; tasks on the critical path are highlighted.

*Figure 5-1. Project schedule*

```mermaid
gantt
    title Sun Tracker PCB Project Schedule
    dateFormat YYYY-MM-DD
    axisFormat %d %b

    section Calendar
    Fall finals                        :cal1, 2026-12-07, 2026-12-11
    Winter break                       :cal2, 2026-12-12, 2027-01-12
    Mardi Gras                         :cal3, 2027-02-08, 2027-02-10
    Spring break                       :cal4, 2027-03-26, 2027-04-04

    section Coursework
    Homework 6 Part B due              :milestone, hb, 2026-11-30, 0d
    Homework 6 Part C due              :milestone, hc, 2026-12-04, 0d

    section P0 Breadboard and code
    Order breadboard parts and programmer :p0a, 2026-11-30, 2026-12-06
    Breadboard and code                :p0, 2026-12-12, 2026-12-20
    G0                                 :milestone, g0, 2026-12-20, 0d

    section P1 Requirements
    Documents 2 to 4, parts, assembly service :p1, 2026-12-26, 2027-01-10
    G1                                 :milestone, g1, 2027-01-10, 0d

    section P2 Schematic
    Schematic, review, documents 5 and 6 :p2, 2027-01-16, 2027-02-07
    G2                                 :milestone, g2, 2027-02-07, 0d

    section P3 Layout and order
    Layout and assembly files          :crit, p3, 2027-02-13, 2027-02-28
    G3 assembled boards ordered        :crit, milestone, g3, 2027-02-28, 0d

    section Fabrication wait
    Fabrication, assembly, shipping    :crit, fab, 2027-03-01, 2027-03-19
    Document 7 plan and platform       :m1w, 2027-03-06, 2027-03-13
    M1                                 :milestone, m1, 2027-03-13, 0d

    section P4 Receipt and inspection
    Inspect, fit connectors, check 5 V :crit, p4, 2027-03-20, 2027-03-21
    G4                                 :milestone, g4, 2027-03-21, 0d

    section P5 Bring-up
    Bring-up and rework                :crit, p5, 2027-03-27, 2027-04-04
    G5                                 :milestone, g5, 2027-04-04, 0d

    section P6 Integration and rehearsal
    Dress rehearsal and test report    :crit, p6, 2027-04-10, 2027-04-11
    G6                                 :milestone, g6, 2027-04-11, 0d
    Rehearsal fix-up reserve           :p6b, 2027-04-12, 2027-04-14
    Classroom demonstration (C2)       :crit, milestone, c2, 2027-04-15, 0d
```

The board order on 28 February 2027 allows three weeks for fabrication, factory assembly, and shipping before receipt on 20 March. A slip at G3 therefore moves every later gate and is tracked as risk RSK-06.

## 6 Effort Budget

Table 6-1 allocates the planned capacity of Table 5-2 to the project phases. Planned effort includes drafting of the project documents with AI assistance, followed by review and approval by the developer. Homework 6 Parts B and C are completed outside this budget.

*Table 6-1. Effort budget*

| Phase | Available (h) | Planned (h) | Margin (h) |
|---|---|---|---|
| P0 Breadboard and code | 14 | 12 | 2 |
| P1 Requirements | 21 | 15 | 6 |
| P2 Schematic | 20 | 18 | 2 |
| P3 Layout and order | 15 | 12 | 3 |
| Fabrication wait | 10 | 8 | 2 |
| P4 Receipt and inspection | 5 | 3 | 2 |
| P5 Bring-up | 10 | 10 | 0 |
| P6 Integration and rehearsal | 5 | 5 | 0 |
| Total | 100 | 83 | 17 |

The demonstration takes place in class time and is outside the planned capacity. Margin is concentrated in the early phases, and P5 and P6 have none of their own. Under the gate rules of Section 4.2, margin not used early is carried forward to these phases. The weekday reserve of Section 5.2 provides further protection.

## 7 Cost Budget

Table 7-1 allocates the cost limit of constraint C1. The amounts are planning estimates and are replaced by quoted prices in the Trade Studies (Document 4) and the parts list. Items already owned by the developer, such as a soldering iron, are not charged to the budget.

*Table 7-1. Cost budget*

| Category | Allocation (US$) |
|---|---|
| Breadboard prototype parts: ATmega32, L293D, photoresistors, switches, LEDs, passive components, breadboard, and wire | 60 |
| DC gear motor with encoder, and mechanical platform | 80 |
| Assembled PCBs: fabrication, factory assembly, on-board parts, and shipping | 150 |
| ISP programmer and small tools | 40 |
| Rework materials and spare parts | 30 |
| Margin | 140 |
| Total | 500 |

No allocation is made for a board respin, which falls outside the scope of this plan (Section 4.2).

## 8 Risk Management

### 8.1 Method

Each risk is assessed for likelihood (L) and consequence (C) on the five-point scales of Table 8-1. The risk score is the product L × C. A score of 12 or more is high, 6 to 11 is medium, and 5 or less is low. Risks are reassessed at every gate. A closed risk remains in the register with its closure date, so that identifiers are not reused.

*Table 8-1. Likelihood and consequence scales*

| Level | Likelihood | Consequence |
|---|---|---|
| 1 | Remote (below 10%) | Negligible: absorbed without schedule or cost impact |
| 2 | Unlikely (10–30%) | Minor: absorbed within one phase's margin |
| 3 | Possible (30–50%) | Moderate: delays a gate by up to one week, or uses up to US$25 of margin |
| 4 | Likely (50–80%) | Major: delays a gate by more than one week, or uses more than US$50 of margin |
| 5 | Near certain (above 80%) | Severe: threatens objective O1 or constraint C2 |

### 8.2 Risk Register

Table 8-2 lists the identified risks in order of identifier.

*Table 8-2. Risk register*

| ID | Risk | L | C | Score | Mitigation |
|---|---|---|---|---|---|
| RSK-01 | Motor noise corrupts the photoresistor ADC readings | 3 | 3 | 9 | Separate motor and sensor areas of the board; filter the ADC supply (AVCC); solid ground plane |
| RSK-02 | The microcontroller cannot be programmed on the board | 1 | 5 | 5 | Include a 6-pin ISP header in the schematic |
| RSK-03 | JTAG left enabled, so pins PC2–PC5 read incorrectly | 2 | 3 | 6 | Disable JTAG in the initialization routine |
| RSK-04 | A footprint does not match its part | 3 | 4 | 12 | Check every footprint against its datasheet before ordering |
| RSK-05 | Regulator too small, causing resets at motor stall | 2 | 4 | 8 | Size the regulator for motor stall current |
| RSK-06 | Fabrication, assembly, or shipping delays receipt past 19 March | 3 | 4 | 12 | Order by 28 February; start P3 early if P2 finishes early; use expedited shipping if G3 slips |
| RSK-07 | Planned weekends lost to employment or coursework | 4 | 3 | 12 | Carry margin forward; use the weekday reserve; apply the recovery order of Section 4.3 |
| RSK-08 | No schematic reviewer available by G2 | 3 | 3 | 9 | Name a reviewer by G1 |
| RSK-09 | L293D current rating below the motor stall current | 3 | 4 | 12 | Compare stall current with the driver rating in Document 4 |
| RSK-10 | Cost overrun from assembly fees, shipping, or tariffs | 3 | 3 | 9 | Obtain an assembled-board quote at G1; hold US$140 margin |
| RSK-11 | A board fault cannot be corrected by rework before 15 April | 2 | 5 | 10 | Schematic review; footprint checks; staged bring-up; respin only after C2 |
| RSK-12 | A part is out of stock at the assembly service | 3 | 3 | 9 | Confirm stock at G1 and again at order; select parts with alternates |
| RSK-13 | Errors in the assembly files, such as part rotation or wrong part numbers | 3 | 4 | 12 | Check the assembly service's placement preview before ordering |
| RSK-14 | Breadboard parts arrive too late for G0 | 2 | 3 | 6 | Order by 6 December |
| RSK-15 | Weather prevents the outdoor test on 10–11 April | 3 | 3 | 9 | Closed 29 Nov 2026: outdoor test removed from the mission |
| RSK-16 | Room too bright for the sensors to distinguish the flashlight from ambient light | 3 | 3 | 9 | Shade wall between the photoresistors; light-present threshold set automatically at power-on from the room-light reading, with the margin fixed in Document 3 and checked at rehearsal; rehearse with room lights off and a projector screen on |
| RSK-17 | Tracker fails during the demonstration, with no later date available | 2 | 5 | 10 | Dress rehearsal at G6; fault-correction reserve 12–14 April; spare wall adapter; breadboard with 4 × AA batteries as a last-resort backup, which shows the concept but does not meet O1 |

The high risks are RSK-04, RSK-06, RSK-07, RSK-09, and RSK-13.

## 9 Document Schedule

Table 9-1 schedules the completion of each project document against the gates of Section 4.

*Table 9-1. Document schedule*

| No. | Document | Due |
|---|---|---|
| 1 | Mission Objectives and Constraints | Complete, 28 Nov 2026 |
| 2 | Concept of Operations | G1, 10 Jan 2027 |
| 3 | Requirements and Traceability Matrix | G1, 10 Jan 2027 |
| 4 | Trade Studies | G1, 10 Jan 2027 |
| 5 | System Design and Interface Control | G2, 7 Feb 2027 |
| 6 | Attitude Determination and Control Design and Budgets | G2, 7 Feb 2027 |
| 7 | Verification Plan and Test Report | Plan at M1, 13 Mar 2027; test report at G6, 11 Apr 2027 |
| 8 | Project Plan and Risk Register (this document) | Complete, 28 Nov 2026; revised 29 Nov 2026 for the demonstration mission; updated at every gate |

## 10 Plan Maintenance

This plan is reviewed at every gate. At each review, the schedule is updated with actual gate dates, effort and cost are compared with Tables 6-1 and 7-1, and each risk in Table 8-2 is reassessed, closed, or added to.

## Appendix A Acronyms and Definitions

*Table A-1. Acronyms*

| Acronym | Meaning |
|---|---|
| ADC | Analog-to-digital converter |
| AI | Artificial intelligence |
| AVCC | Analog supply voltage pin of the ATmega32 |
| DC | Direct current |
| EECE | Electrical and Computer Engineering (course prefix) |
| ESA | European Space Agency |
| ISP | In-system programming |
| JTAG | Joint Test Action Group (debug interface) |
| PCB | Printed circuit board |
| SMAD | Space Mission Analysis and Design [R1] |

*Table A-2. Definitions*

| Term | Definition |
|---|---|
| Critical path | The sequence of dependent tasks that determines the earliest possible completion date. |
| Gate | A review point at the end of a phase whose exit criteria must be met before the next phase begins. |
| Margin | Planned capacity or budget held in reserve against overruns. |
| Rework | Correction of a fault on an existing board by modification, such as wire additions or trace cuts. |
| Respin | Fabrication of a revised board design. |
| Weekday reserve | Weekday availability held outside the planned capacity for schedule recovery and for correcting faults found at the G6 dress rehearsal. |
