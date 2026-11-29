# Sun Tracker PCB: Mission Objectives and Constraints

## 1 Introduction

### 1.1 Purpose

This document defines the mission statement, objectives, and constraints for the Sun Tracker PCB project. It records the first step of the Space Mission Analysis and Design (SMAD) process [R1], as summarized in [R2], applied to this project. All requirements developed in subsequent project documents are derived from, and evaluated against, the objectives and constraints established here.

### 1.2 Scope

The Sun Tracker PCB project develops a single-axis sun-tracking platform controlled by an ATmega32 microcontroller. The platform senses the brightest light source with two photoresistors and drives a DC gear motor to point toward it. It applies the sun-sensing and attitude control principles used on small satellites at bench scale. The finished tracker is demonstrated in a darkened classroom, where a handheld flashlight stands in for the Sun.

Development proceeds from a breadboard prototype, produced in connection with EECE 340 Homework 6 [R4], to a custom printed circuit board (PCB). This document addresses the mission level only. Quantitative performance requirements, design trades, and verification are addressed in the later documents listed in Section 1.3.

### 1.3 Relationship to Other Project Documents

This document is the first of eight project documents, listed in Table 1-1. Each requirement in the Requirements and Traceability Matrix (Document 3) must trace to an objective or constraint defined in Sections 4 and 5 of this document.

*Table 1-1. Project document set*

| No. | Document | Corresponding activity |
|---|---|---|
| 1 | Mission Objectives and Constraints (this document) | Define objectives and constraints |
| 2 | Concept of Operations | Define the mission concept |
| 3 | Requirements and Traceability Matrix | Quantify, define, and allocate requirements |
| 4 | Trade Studies | Identify alternatives, trades, and system drivers |
| 5 | System Design and Interface Control | Define the baseline architecture |
| 6 | Attitude Determination and Control Design and Budgets | Assess performance |
| 7 | Verification Plan and Test Report | Verify requirements |
| 8 | Project Plan and Risk Register | Plan the schedule and manage risk |

## 2 Reference Documents

The documents in Table 2-1 are referenced in this document.

*Table 2-1. Reference documents*

| Ref. | Document |
|---|---|
| [R1] | J. R. Wertz and W. J. Larson (eds.), *Space Mission Analysis and Design*, 3rd ed., Microcosm Press and Kluwer Academic Publishers, 1999. |
| [R2] | R. G. Marsden, *Basic Steps in Designing a Space Mission: A Short Tutorial*, European Space Agency, Alpbach Summer School, 30 July 2002. |
| [R3] | *Sun Tracker PCB: Project Plan and Risk Register*, Document 8 (`docs/08-project-plan.md`). |
| [R4] | *EECE 340 Homework 6*, assignment, Fall 2026. Course material; not distributed with this repository. |

The terminology for mission requirement categories in this document follows [R1] as summarized in [R2]. It has not yet been verified directly against [R1].

## 3 Mission Statement

The mission statement is a broad statement of the goals and rationale for carrying out the mission [R2]. The mission statement for this project is as follows.

> The mission is to develop a complete, working single-axis sun tracker on a custom PCB, progressing from breadboard prototype to finished board, by 15 April 2027. The tracker is a classroom demonstration of sun sensing and single-axis attitude control, using a handheld flashlight as the light source, given on 15 April 2027. The mission exists to develop the ability to build useful engineered systems and to build proficiency in AVR assembly, PCB design, and systems engineering.

## 4 Mission Objectives

Following [R1], as summarized in [R2], the mission objectives are divided into a primary objective and secondary objectives. The primary objective is the reason the mission exists. Secondary objectives are additional goals pursued without compromising the primary objective.

### 4.1 Primary Objective

**O1.** Develop a complete, functional sun-tracking system implemented on a custom PCB, and in doing so develop the ability to build useful engineered systems.

### 4.2 Secondary Objectives

**O2.** Develop proficiency in AVR assembly language programming.

**O3.** Develop proficiency in printed circuit board design, from schematic capture through fabrication and bring-up.

**O4.** Develop proficiency in systems engineering by applying the SMAD process to the complete project lifecycle.

### 4.3 Objective Priority

The objectives are numbered in priority order. Where objectives compete for schedule, cost, or effort, the higher-priority objective prevails.

Accordingly, if the project falls behind schedule or approaches the cost limit, effort is withdrawn first from refinement of the documentation (O4) and then from refinement of the PCB beyond what is required for function (O3). Because O1 requires a functioning custom PCB, the board itself cannot be deferred; only refinements beyond function can.

The use of AVR assembly is fixed by constraint C4 (Section 5.3) and is not subject to this priority order. Objective O2 concerns the proficiency gained, not the choice of language.

### 4.4 Measures of Effectiveness

A measure of effectiveness (MOE) is a quantity or test that indicates how well the mission meets an objective [R2]. Objectives O2 to O4 concern the developer's capability, so their MOEs are assessed on the developer and the project record rather than on the system. Table 4-1 defines one MOE for each objective.

*Table 4-1. Measures of effectiveness*

| Objective | Measure of effectiveness |
|---|---|
| O1 | The tracker, operating on the custom PCB, follows a handheld flashlight in a darkened classroom during a demonstration, with no operator touching the tracker. A breadboard implementation does not satisfy this measure. |
| O2 | The developer can explain the function of every routine in the flight program. |
| O3 | The developer designs the PCB, has it fabricated, assembles and brings it up, and records every correction the board required. |
| O4 | All eight project documents listed in Table 1-1 are completed, and every requirement traces to an objective or constraint in this document. |

Quantitative pass/fail limits for O1, including demonstration duration, ambient light level, and pointing accuracy, are established in the Requirements and Traceability Matrix (Document 3).

## 5 Mission Constraints

Constraints are limitations imposed on the system designer by cost, schedule, and implementation techniques [R2]. Unlike requirements, constraints are not subject to trade during design. Table 5-1 summarizes the mission constraints, which are described by category in Sections 5.1 through 5.3.

*Table 5-1. Mission constraints*

| ID | Constraint | Category | Source |
|---|---|---|---|
| C1 | Total project cost of US$500 or less | Cost | Customer |
| C2 | Project complete by 15 April 2027 | Schedule | Customer |
| C3 | ATmega32 microcontroller | Development | EECE 340 Homework 6 [R4], Part A; retained by customer for PCB |
| C4 | Flight program written in AVR assembly | Development | EECE 340 Homework 6 [R4], Part B; retained by customer for PCB |
| C5 | Homework deliverables: Part B due 30 November 2026; Part C due 4 December 2026 | Schedule | EECE 340 Homework 6 [R4], Parts B and C |

### 5.1 Cost Constraint

**C1.** Total project expenditure must not exceed US$500.

### 5.2 Schedule Constraints

**C2.** The project must be complete, with the tracker meeting the O1 measure of effectiveness, by 15 April 2027. The O1 measure is shown at a classroom demonstration to the EECE 340 instructor on that date.

**C5.** The homework deliverables that form the start of the project must be submitted on the course schedule. Part B, consisting of AVR assembly written by the developer without external tools, is due 30 November 2026. Part C, consisting of AI-generated code and a comparative analysis, is due 4 December 2026.

### 5.3 Development Constraints

**C3.** The system must use the ATmega32 microcontroller.

**C4.** The flight program must be written in AVR assembly.

Constraints C3 and C4 originate in EECE 340 Homework 6 [R4]; the customer retains them for the PCB. No political or interface constraints have been identified.

### 5.4 Items Not Designated as Constraints

The items in Table 5-2 were considered and are not designated as constraints. They remain open to trade; the disposition of each is shown.

*Table 5-2. Items not designated as constraints*

| Item | Disposition |
|---|---|
| KiCad as the PCB design tool | Requirements and Traceability Matrix; Trade Studies |
| Two-layer board construction | Requirements and Traceability Matrix; Trade Studies |
| Homework 6 minimum hardware set | Applies to the homework only; only C3 and C4 carry over to the PCB |

## 6 Customer, User, and Stakeholders

SMAD's first step toward a requirements baseline is to identify the customer and the user of the system, who may be different parties [R2]. For this project the customer and the user are the same. Table 6-1 lists the customer, the user, and the other stakeholders.

*Table 6-1. Customer, user, and stakeholders*

| Party | Role |
|---|---|
| C. Sonnier | Customer, user, and developer |
| EECE 340 instructor | Stakeholder; source of constraints C3, C4, and C5; witnesses the demonstration on 15 April 2027 |
| Schematic reviewer | Stakeholder; reviews the schematic before PCB layout. To be selected. |

## 7 Mission Scope

### 7.1 Exclusions

The following capabilities are deliberately excluded from the mission:

- **No second axis**
- **No outdoor sun tracking**; the tracker is demonstrated indoors with a handheld flashlight
- **No solar charging** or battery power management
- **No flight-qualified parts** or space environment testing
- **No wireless link** or ground software

### 7.2 SMAD Elements Not Applicable

Because the system is a terrestrial bench platform, the following SMAD elements do not apply and are not addressed in the project documents: orbit design, launch, ground segment, communications link, thermal control, and cost modeling.

## 8 Mission Context

Figure 8-1 shows the parties and limits that interact with the system. Solid arrows denote interactions with the system; dashed arrows denote limits imposed on it.

*Figure 8-1. Mission context*

```mermaid
classDiagram
    direction LR
    class SunTracker {
        <<system>>
        +ATmega32 microcontroller
        +AVR assembly program
        +trackBrightestLight()
    }
    class Developer {
        <<customer and user>>
        +designs()
        +builds()
        +operates()
    }
    class EECE340Instructor {
        <<stakeholder>>
        +HW6 rules
        +gradesPartB_PartC()
        +witnessesDemonstration()
    }
    class SchematicReviewer {
        <<stakeholder, to be selected>>
        +reviewsSchematic()
    }
    class LightSource {
        <<subject>>
        +handheld flashlight
    }
    class MissionLimits {
        <<constraint>>
        +US$500 max
        +complete by 2027-04-15
    }
    Developer --> SunTracker : designs, builds, operates
    EECE340Instructor ..> SunTracker : imposes ATmega32, assembly, Part B/C deadlines, witnesses demonstration
    SchematicReviewer --> SunTracker : reviews schematic before layout
    LightSource --> SunTracker : light input
    MissionLimits ..> SunTracker : limits cost and schedule
```

Figure 8-2 shows the mission timeline from the homework deliverables to the completed tracker. The alternative branch shows the effort withdrawn, in priority order, if the project falls behind schedule or approaches the cost limit.

*Figure 8-2. Mission timeline*

```mermaid
sequenceDiagram
    participant Developer
    participant EECE340Instructor
    participant Breadboard
    participant Board as PCB
    Developer->>EECE340Instructor: Part B, own assembly (by 2026-11-30)
    Developer->>EECE340Instructor: Part C, AI code comparison (by 2026-12-04)
    Developer->>Breadboard: wire and run assembly
    Breadboard-->>Developer: tracks a flashlight
    Developer->>Board: design, order, assemble, bring up (spring 2027)
    alt behind schedule or near US$500
        Developer->>Developer: withdraw documentation refinement (O4), then PCB refinement (O3)
        Developer->>Board: keep PCB tracking functional (O1), assembly program (C4)
    end
    Developer->>Board: classroom demonstration with flashlight (2027-04-15)
    Board-->>EECE340Instructor: tracks the flashlight without intervention
```

## Appendix A Acronyms and Definitions

*Table A-1. Acronyms*

| Acronym | Meaning |
|---|---|
| AI | Artificial intelligence |
| AVR | Microcontroller family and instruction set of the ATmega32 |
| DC | Direct current |
| EECE | Electrical and Computer Engineering (course prefix) |
| ESA | European Space Agency |
| MOE | Measure of effectiveness |
| PCB | Printed circuit board |
| SMAD | Space Mission Analysis and Design [R1] |

*Table A-2. Definitions*

| Term | Definition |
|---|---|
| Constraint | A limitation imposed on the system designer by cost, schedule, or implementation techniques [R2]. |
| Customer | The party for whom the system is developed. |
| Demonstration | The presentation of the tracker to the EECE 340 instructor in a darkened classroom on 15 April 2027, at which the O1 measure of effectiveness is shown. |
| Flight program | The AVR assembly program executed by the tracker's ATmega32. |
| Measure of effectiveness | A quantity or test that indicates how well the mission meets an objective [R2]. |
| Primary objective | The objective that is the reason the mission exists. |
| Secondary objective | An additional goal pursued without compromising the primary objective. |
| Stakeholder | A party with an interest in, or influence over, the project. In this document the term refers to stakeholders other than the customer and user. |
| User | The party that operates or uses the system. |
