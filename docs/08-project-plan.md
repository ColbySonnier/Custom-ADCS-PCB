# Sun Tracker PCB: Project Plan

Figure 1 shows the project schedule from the Homework 6 deliverables to completion on 15 April 2027 (constraint C2 in Document 1). Each phase ends at a gate (G0 to G6) that must be met before the next phase begins. Work is planned on weekends, and the critical path runs through the board order on 28 February 2027.

*Figure 1. Project schedule*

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

    section Breadboard
    Order breadboard parts and programmer :p0a, 2026-11-30, 2026-12-06
    Breadboard and code                :p0, 2026-12-12, 2026-12-20
    G0 breadboard tracks flashlight    :milestone, g0, 2026-12-20, 0d

    section Requirements
    Documents 2 to 4, parts, assembly service :p1, 2026-12-26, 2027-01-10
    G1 requirements complete           :milestone, g1, 2027-01-10, 0d

    section Schematic
    Schematic, review, documents 5 and 6 :p2, 2027-01-16, 2027-02-07
    G2 schematic reviewed              :milestone, g2, 2027-02-07, 0d

    section Layout
    Layout and assembly files          :p3, 2027-02-13, 2027-02-28
    G3 assembled boards ordered        :crit, milestone, g3, 2027-02-28, 0d

    section Build
    Fabrication, assembly, shipping    :crit, fab, 2027-03-01, 2027-03-19
    Document 7 plan and platform       :m1, 2027-03-06, 2027-03-13
    Inspect, fit connectors, check 5 V :p4, 2027-03-20, 2027-03-21
    G4 board powered                   :milestone, g4, 2027-03-21, 0d
    Bring-up and rework                :p5, 2027-03-27, 2027-04-04
    G5 subsystems working              :milestone, g5, 2027-04-04, 0d

    section Test
    Outdoor tracking test and report   :p6, 2027-04-10, 2027-04-11
    Weather fallback                   :p6b, 2027-04-12, 2027-04-15
    Project complete                   :crit, milestone, done1, 2027-04-15, 0d
```

Calendar dates are from the University of Louisiana at Lafayette Fall 2026 and Spring 2027 academic calendars, which are subject to change.
