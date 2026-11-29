# Concept of Operations and Demonstration Mission Change Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Change documents 1 and 8 to the classroom demonstration mission, then write `docs/02-concept-of-operations.md`.

**Architecture:** Two commits. Task 1 edits documents 1 and 8 in place, following the change tables in spec Parts 1 and 2. Task 2 writes document 2 from the spec's Part 3 outline and table contents. Checks are `grep` and a Mermaid syntax check, since there is no code.

**Tech Stack:** Markdown, Mermaid (renders on GitHub), `grep`.

**Spec:** `docs/superpowers/specs/2026-11-29-conops-doc-design.md`

## Global Constraints

- **Formal SMAD style** (memory rule, overrides `i-have-adhd` for documents 1–8): numbered sections, formal prose, captioned tables (`*Table N-M. Caption*` above the table) and figures, **no TL;DR, no document control, no skim bullets**
- **No "analog" or space-cosplay phrasing**; describe the tracker plainly ("bench-level", "demonstration")
- **Document 2 has one figure only:** Figure 6-1, the mode diagram. The block and sequence diagrams in the spec stay out of document 2
- **Exact values:** demonstration **15 April 2027**; witness **EECE 340 instructor**; setup **under 5 minutes**; flashlight **about 1 m**; travel limit **±90°**; stall timeout **200 ms**; G6 rehearsal **11 Apr 2027**; fix-up reserve **12–14 Apr 2027**
- **No microcontroller pin names** in any public document (Homework 6 Part A pins stay private; pin assignment is document 5)
- **Process notes stay out:** "my call", "approved by Colby", "builder check" are design history, not document text
- **BOM unchanged.** `HW6*` files and the textbook PDF are never added to git
- **Commits** end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. **No push** without asking Colby

## Review Focus

1. **Leftover outdoor wording:** any "outdoors", "Sun outdoors", "weather" or "outdoor test" left in documents 1 or 8 contradicts the new mission. Task 1 Step 3 greps for it.
2. **Mode diagram and Table 6-1 disagree:** every arrow in Figure 6-1 must appear in Table 6-1's "Left when" column and the reverse. Task 2 Step 3 checks this.
3. **Step order in Table 7-1:** lights off **before** plugging in, because power-on reads room light. Task 2 Step 3 greps for it.
4. **Risk IDs shift:** RSK-15 must stay in the register marked closed; RSK-16 and RSK-17 are new. Task 1 Step 3 checks this.
5. **Cross-references break:** document 2 refers to document 1 objectives O1–O4 and constraints C1–C5 by their existing IDs, and document 8's new table rows keep its table numbering. Task 2 Step 3 checks the IDs.

---

## Design diagrams

Copied from the spec's Low-level design. Only Figure 6-1 goes into a document.

### Figure 6-1: operating modes (into document 2)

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

### Task 1: Change documents 1 and 8 to the demonstration mission

**Files:**
- Modify: `docs/01-mission-objectives-and-constraints.md` (sections 1.2, 3, Table 4-1, 5.2, Table 6-1, 7.1, Figures 8-1 and 8-2, Appendix A)
- Modify: `docs/08-project-plan.md` (Tables 3-1, 4-1, 5-1, 5.2, Figure 5-1, Table 8-2, 8.1)

**Interfaces:**
- Consumes: spec Part 1 and Part 2 change tables, row by row
- Produces for Task 2: the O1 measure wording, which document 2 Section 3 quotes: "The tracker, operating on the custom PCB, follows a handheld flashlight in a darkened classroom during a demonstration, with no operator touching the tracker. A breadboard implementation does not satisfy this measure."; risk IDs RSK-16 (room too bright) and RSK-17 (demonstration failure)

- [ ] **Step 1: Edit document 1** per spec Part 1, every row. Figure 8-1: rename class `Sun` to `LightSource`, keep `<<subject>>`, attribute `+handheld flashlight`; give `EECE340Instructor` a `+witnessesDemonstration()` member and edge label including "witnesses demonstration". Figure 8-2: last two messages become `Developer->>Board: classroom demonstration with flashlight (2027-04-15)` and `Board-->>EECE340Instructor: tracks the flashlight without intervention` (`EECE340Instructor` is already a participant); `Sun` is removed as a participant.

- [ ] **Step 2: Edit document 8** per spec Part 2, every row. Gantt changes: `p6` label "Dress rehearsal and test report"; `p6b` becomes `Rehearsal fix-up reserve :p6b, 2027-04-12, 2027-04-14`; `c2` becomes `Classroom demonstration (C2) :crit, milestone, c2, 2027-04-15, 0d`. RSK-15 row: Mitigation cell reads "Closed 29 Nov 2026: outdoor test removed from the mission"; score cells unchanged. Add to Section 8.1 one sentence: closed risks remain in the register with their closure date so identifiers are not reused.

- [ ] **Step 3: Verify**

Run:
```bash
grep -niE "outdoor|weather|Sun outdoors" docs/01-mission-objectives-and-constraints.md docs/08-project-plan.md
grep -c "RSK-1[5-7]" docs/08-project-plan.md
grep -n "15 April 2027\|2027-04-15\|15 Apr" docs/01-mission-objectives-and-constraints.md docs/08-project-plan.md
grep -niE "my call|approved by|builder check|PA[0-7]|PD[0-7]|ADC[0-7]|INT0" docs/01-mission-objectives-and-constraints.md docs/08-project-plan.md
```
Expected: first grep prints only the new exclusion "No outdoor sun tracking" and the RSK-15 closure note; second prints at least 3; third shows the demonstration date in both files; fourth prints nothing except the pre-existing "PC2–PC5" JTAG reference in document 8 (not a Part A pin assignment). Then validate Figures 8-1, 8-2 and 5-1 with the Mermaid validator: all `valid: true`.

- [ ] **Step 4: Commit**

```bash
git add docs/01-mission-objectives-and-constraints.md docs/08-project-plan.md
git commit -m "Change mission to a classroom flashlight demonstration in documents 1 and 8

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 2: Write document 2, Concept of Operations

**Files:**
- Create: `docs/02-concept-of-operations.md`

**Interfaces:**
- Consumes: Task 1's O1 wording and RSK-16/RSK-17 IDs; spec Part 3 outline and table contents; Figure 6-1 above
- Produces: Table 10-2 quantities list, which document 3 will consume at G1

- [ ] **Step 1: Write the document** in the spec's Part 3 section order, 1 through 10 plus Appendix A. Title: `# Sun Tracker PCB: Concept of Operations`. References: [R1] SMAD and [R2] Marsden worded exactly as in document 1, Table 2-1; [R3] document 1; [R4] document 8; [R5] `docs/breadboard-bom.md`. Tables 4-1, 5-1, 6-1, 7-1, 8-1, 9-1 carry the spec's content with captions in the documents' format. Table 6-1 includes the "removing power ends every mode" and travel-limit notes as prose beneath it. Table 10-1 maps each of sections 4–9 to the objective or constraint it serves (O1 for 4, 5, 6, 7, 8; C2 for 9; C3 and C4 for the controller row of Table 4-1). Table 10-2 lists the spec's ten quantities with the concept values where given. The reset-then-re-point rationale becomes one sentence after Table 8-1. Section 1.3 states the mission change and points to the revised O1 measure in document 1.

- [ ] **Step 2: Mode diagram** as Figure 6-1, verbatim from Design diagrams above, under `*Figure 6-1. Operating modes*`.

- [ ] **Step 3: Verify**

Run:
```bash
f=docs/02-concept-of-operations.md
grep -c '```mermaid' $f
grep -nE "TL;DR|my call|approved by|builder check|analog|PA[0-7]|PB[0-7]|PD[0-7]|ADC[0-7]|INT0" $f
grep -n "200 ms\|±90°\|15 April 2027\|EECE 340 instructor" $f
grep -noE "\b(O[1-9]|C[1-9])\b" $f | sort -u -t: -k3
grep -n "lights off\|room lights" $f
```
Expected: first prints `1`; second prints nothing; third shows each value at least once; fourth shows only O1–O4 and C1–C5; fifth shows lights going off in step 2 and plugging in at step 3 of Table 7-1. By eye: each of the 13 arrows in Figure 6-1 appears in Table 6-1 and vice versa. Validate Figure 6-1 with the Mermaid validator: `valid: true`.

- [ ] **Step 4: Commit**

```bash
git add docs/02-concept-of-operations.md
git commit -m "Add document 2, concept of operations

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 3: Whole-set review

**Files:**
- Modify only if the review finds issues: the three documents above

- [ ] **Step 1: Dispatch one fresh reviewer** with the spec and documents 1, 2 and 8. Ask for contradictions between the three documents, any outdoor wording left, Table 6-1 against Figure 6-1, and any departure from the Global Constraints.

- [ ] **Step 2: Fix confirmed findings** and rerun the Task 1 and Task 2 verify commands; same expected output.

- [ ] **Step 3: Commit fixes, if any**

```bash
git add docs/01-mission-objectives-and-constraints.md docs/02-concept-of-operations.md docs/08-project-plan.md
git commit -m "Apply review findings to documents 1, 2 and 8

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```
