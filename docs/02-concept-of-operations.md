# Sun Tracker PCB: Concept of Operations

## 1 Introduction

### 1.1 Purpose

This document defines the concept of operations (ConOps) for the Sun Tracker PCB project. It describes how the system is set up, operated, and recovered during its mission, and it records the second step of the Space Mission Analysis and Design (SMAD) process [R1], as summarized in [R2]. The operating modes and scenarios defined here are the basis for the requirements developed in the Requirements and Traceability Matrix (Document 3).

### 1.2 Scope

The mission of the Sun Tracker PCB is a classroom demonstration. The tracker, built on the custom printed circuit board (PCB), follows a handheld flashlight in a darkened classroom while the EECE 340 instructor observes. The demonstration takes place on 15 April 2027.

This document addresses the mission elements, the operating environment, the operating modes, and the nominal and off-nominal scenarios of that demonstration. Quantitative limits are established in Document 3. Hardware selection is addressed in the Trade Studies (Document 4), and pin assignment and interfaces in the System Design and Interface Control document (Document 5).

### 1.3 Relationship to Other Project Documents

This document implements objective O1 of the Mission Objectives and Constraints (Document 1) [R3]. On 29 November 2026 the mission was changed from outdoor sun tracking to the classroom demonstration described here, and Document 1 and the Project Plan and Risk Register (Document 8) [R4] were revised accordingly. The measure of effectiveness for O1 now reads as follows.

> The tracker, operating on the custom PCB, follows a handheld flashlight in a darkened classroom during a demonstration, with no operator touching the tracker. A breadboard implementation does not satisfy this measure.

Section 10 traces each part of this document to the objectives and constraints of Document 1 and lists the quantities passed to Document 3.

## 2 Reference Documents

The documents in Table 2-1 are referenced in this document.

*Table 2-1. Reference documents*

| Ref. | Document |
|---|---|
| [R1] | J. R. Wertz and W. J. Larson (eds.), *Space Mission Analysis and Design*, 3rd ed., Microcosm Press and Kluwer Academic Publishers, 1999. |
| [R2] | R. G. Marsden, *Basic Steps in Designing a Space Mission: A Short Tutorial*, European Space Agency, Alpbach Summer School, 30 July 2002. |
| [R3] | *Sun Tracker PCB: Mission Objectives and Constraints*, Document 1 (`docs/01-mission-objectives-and-constraints.md`). |
| [R4] | *Sun Tracker PCB: Project Plan and Risk Register*, Document 8 (`docs/08-project-plan.md`). |
| [R5] | *Sun Tracker PCB: Breadboard Bill of Materials* (`docs/breadboard-bom.md`). |

## 3 Mission Concept

The tracker is placed on a classroom desk with its sensor head pointed straight ahead, and the room lights are turned off. The operator then moves a handheld flashlight slowly in front of the tracker. Two photoresistors on the head, separated by a shade wall, receive unequal light whenever the flashlight is off to one side. The flight program drives a DC gear motor to turn the head toward the brighter photoresistor until the two readings are nearly equal.

The demonstration shows, at bench scale, the principle of a two-element sun sensor driving single-axis attitude control. The flashlight stands in for the Sun, the photoresistor pair for the sun sensor, the gear motor for the attitude actuator, and the slotted encoder for the attitude measurement used to enforce travel limits.

## 4 Mission Elements

Table 4-1 lists the mission elements. The subject is the object the system senses; the operator and witness are the parties present at the demonstration.

*Table 4-1. Mission elements*

| Element | Description |
|---|---|
| Subject | Handheld flashlight, moved by the operator |
| Sensor | Two photoresistors in voltage dividers, mounted side by side on the rotating head and separated by a shade wall |
| Actuator | DC gear motor turning the head about one vertical axis, through a motor driver |
| Position sensing | Slotted optical encoder on the output shaft; it counts movement but does not sense direction |
| Controller | ATmega32 microcontroller running the flight program, written in AVR assembly |
| Operator interface | Reset button, emergency stop (e-stop) button, green light-emitting diode (LED), and red LED |
| Power | One wall adapter; its voltage and the on-board regulation are selected in Document 4 |
| Operator | The developer, who sets up the tracker and moves the flashlight |
| Witness | The EECE 340 instructor |

## 5 Operating Environment

Table 5-1 defines the conditions under which the tracker operates. Values marked for Document 3 are concept values to be quantified there.

*Table 5-1. Operating environment*

| Parameter | Concept value | Quantified in |
|---|---|---|
| Location | Classroom desk or bench | Not applicable |
| Ambient light | Room lights off; residual light from a projector screen or exit sign is present | Document 3 |
| Light source | Handheld flashlight, about 1 m from the head | Document 3 |
| Flashlight motion | Slow sweep across the front of the tracker | Document 3 |
| Power | Mains outlet within reach of the desk | Not applicable |
| Setup time | Under 5 minutes | Document 3 |

The classroom is darkened but not fully dark. The tracker is required to distinguish the flashlight from the residual ambient light; the risk that it cannot is recorded as RSK-16 in Document 8 [R4].

## 6 Operating Modes

The tracker operates in five modes. Table 6-1 defines each mode, and Figure 6-1 shows the transitions between them.

*Table 6-1. Operating modes*

| Mode | Entered when | Motor | LEDs | Left when |
|---|---|---|---|---|
| Power-on | Power is applied, or reset is pressed | Off | Off | Initialization is complete: the current position is set as zero, the room-light level is read, and the light-present threshold is set (to Ready); e-stop is pressed (to E-stop) |
| Ready | Initialization is complete, or light is lost | Off | Green | Light is present (to Tracking); e-stop is pressed (to E-stop); reset is pressed (to Power-on) |
| Tracking | Light is present | Drives toward the brighter photoresistor; stops inside the deadband or at the ±90° travel limit | Green | Light is lost (to Ready); no encoder pulse is received for 200 ms while driving (to Fault); e-stop is pressed (to E-stop); reset is pressed (to Power-on) |
| Fault | No encoder pulse is received for 200 ms while driving | Off | Red | Reset is pressed (to Power-on); e-stop is pressed (to E-stop) |
| E-stop | The e-stop button is pressed in any mode | Off | Red | Reset is pressed (to Power-on) |

Light is present when the brighter photoresistor reading exceeds the light-present threshold, which is set above the room-light level read at power-on. Light is lost when both readings fall below that threshold. The deadband is the range of reading difference within which the head is considered pointed at the light and the motor is stopped.

At the travel limit of ±90° from zero, the tracker remains in Tracking. It does not drive further outward, but it continues to drive back toward zero when the light moves that way. Removing power ends every mode.

Figure 6-1 groups Power-on, Ready, Tracking, and Fault as Operating so that the figure remains legible. The e-stop transition drawn from Operating applies to each of these four modes, and pressing reset in any mode returns the tracker to Power-on. A stall is the absence of an encoder pulse for 200 ms while the motor is driven. Removal of power is not drawn.

*Figure 6-1. Operating modes*

```mermaid
flowchart TD
    Start(( )) -- power applied --> PowerOn
    subgraph Operating["Operating"]
        PowerOn([Power-on]) -- initialized --> Ready([Ready])
        Ready <-- "light present / light lost" --> Tracking([Tracking])
        Tracking -- stall --> Fault([Fault])
    end
    Operating -- e-stop pressed --> EStop([E-stop])
    EStop -- reset --> PowerOn
```

## 7 Nominal Scenario: The Demonstration

Table 7-1 defines the nominal demonstration step by step. The room lights are turned off before power is applied, because the tracker reads the room-light level during Power-on.

*Table 7-1. Demonstration sequence*

| Step | Operator action | Tracker response | Mode |
|---|---|---|---|
| 1 | Places the tracker on the desk with the head pointed straight ahead | None | Unpowered |
| 2 | Turns off the room lights | None | Unpowered |
| 3 | Plugs in the wall adapter | Initializes, sets zero, reads the room-light level, sets the light-present threshold, and lights the green LED | Power-on, then Ready |
| 4 | Turns on the flashlight in front of the head | Detects light | Ready, then Tracking |
| 5 | Sweeps the flashlight slowly left and right | Turns the head to follow, stopping when both photoresistors read nearly equal | Tracking |
| 6 | Turns the flashlight off | Holds still | Tracking, then Ready |
| 7 | Turns the flashlight on at a new angle | Turns toward it | Ready, then Tracking |
| 8 | Unplugs the wall adapter | Stops | Unpowered |

The O1 measure of effectiveness is shown in steps 4 through 7, during which the operator touches only the flashlight.

## 8 Off-Nominal Scenarios

Table 8-1 defines the tracker's response and the operator's recovery for each off-nominal event identified.

*Table 8-1. Off-nominal scenarios*

| Event | Tracker response | Operator recovery |
|---|---|---|
| Flashlight held behind the tracker | Both readings fall below the threshold; the head holds still (Ready) | Return the flashlight to the front of the tracker |
| Flashlight moved beyond ±90° | Head stops at the travel limit and remains in Tracking | Return the flashlight within the travel range |
| Motor stall (head jammed or held) | Motor off, red LED (Fault) | Clear the obstruction, return the head to straight ahead by hand, press reset |
| E-stop pressed | Motor off at once, red LED (E-stop) | Return the head to straight ahead, press reset |
| Room too bright | The flashlight cannot be distinguished from ambient light; tracking is poor or absent | Darken the room further, or move the flashlight closer |
| Room lights turned on during the demonstration | The light-present threshold is too low; the tracker may follow the room lights | Turn the lights off, return the head to straight ahead, press reset |
| Power lost | Tracker stops; the zero position is lost | Return the head to straight ahead and restore power with the room lights off |

Each recovery that passes through Power-on sets a new zero at the current head position and reads the room light again. The head is therefore returned to straight ahead, and the room kept dark, before reset is pressed or power is restored; otherwise the travel limit would be offset from its intended position.

## 9 Demonstration Timeline

Table 9-1 gives the timeline for the day of the demonstration, 15 April 2027, relative to the start of the demonstration at time T.

*Table 9-1. Demonstration-day timeline*

| Time | Event |
|---|---|
| Before class | Confirm that the tracker, a spare wall adapter, and the breadboard backup with its four AA batteries are packed |
| T − 5 min | Place the tracker on the desk with the head pointed straight ahead |
| T − 1 min | Turn off the room lights, plug in the wall adapter, and confirm the green LED |
| T | Perform steps 4 through 7 of Table 7-1 |
| T + 5 min | Optionally demonstrate e-stop and reset; turn on the room lights and unplug the tracker |

The breadboard backup shows the concept if the PCB fails, but it does not satisfy the O1 measure of effectiveness. The risk of failure during the demonstration is recorded as RSK-17 in Document 8 [R4].

## 10 Traceability and Items Passed to Document 3

### 10.1 Traceability to Mission Objectives and Constraints

Table 10-1 traces each part of this document to the objective or constraint of Document 1 [R3] that it serves.

*Table 10-1. Traceability to Document 1*

| Section | Content | Objective or constraint |
|---|---|---|
| 4 | Mission elements | O1; C3 and C4 (controller element) |
| 5 | Operating environment | O1 |
| 6 | Operating modes | O1 |
| 7 | Nominal scenario | O1 |
| 8 | Off-nominal scenarios | O1 |
| 9 | Demonstration timeline | C2 |

### 10.2 Quantities Passed to Document 3

The quantities in Table 10-2 are named in this document and are fixed, with pass/fail limits, in Document 3.

*Table 10-2. Quantities passed to Document 3*

| Quantity | Concept value |
|---|---|
| Deadband: the reading difference within which the motor is stopped | To be determined |
| Light-present margin above the room-light level read at power-on | To be determined |
| Pointing accuracy at rest | To be determined |
| Maximum flashlight sweep rate the tracker must follow | To be determined |
| Flashlight distance and type | About 1 m; type to be determined |
| Maximum ambient light level | To be determined |
| Travel limit | ±90° from zero |
| Stall timeout | 200 ms |
| Setup time | Under 5 minutes |
| Demonstration length | About 5 minutes |

## Appendix A Acronyms and Definitions

*Table A-1. Acronyms*

| Acronym | Meaning |
|---|---|
| ConOps | Concept of operations |
| EECE | Electrical and Computer Engineering (course prefix) |
| ESA | European Space Agency |
| LED | Light-emitting diode |
| PCB | Printed circuit board |
| SMAD | Space Mission Analysis and Design [R1] |

*Table A-2. Definitions*

| Term | Definition |
|---|---|
| Deadband | The range of difference between the two photoresistor readings within which the head is considered pointed at the light and the motor is stopped. |
| E-stop | Emergency stop: a button that stops the motor at once and latches the tracker in the E-stop mode until reset. |
| Light-present threshold | The photoresistor reading above which light is considered present; set above the room-light level read at power-on. |
| Mode | A distinct operating state of the tracker, defined by its motor behavior, indicators, and entry and exit conditions. |
| Operator | The person who sets up the tracker and moves the flashlight during the demonstration. |
| Travel limit | The maximum rotation of the head from zero, ±90°, beyond which the tracker does not drive. |
| Witness | The person who observes the demonstration to confirm the O1 measure of effectiveness. |
| Zero | The head position at the moment of power-on or reset, from which encoder counts are measured. |
