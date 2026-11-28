# Mission Objectives and Constraints Document Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Write `docs/01-mission-objectives-and-constraints.md`, the first of 8 SMAD documents for the sun tracker.

**Architecture:** One Markdown file, about two pages, in the section order the spec fixes. The spec's tables and diagrams carry over as they are. Checks are `grep` commands and a Mermaid syntax check, since there is no code.

**Tech Stack:** Markdown, Mermaid (renders on GitHub), `grep`.

**Spec:** `docs/superpowers/specs/2026-11-28-mission-objectives-doc-design.md`

## Global Constraints

- **Format:** Colby's documentation format (`i-have-adhd` skill): answer first, scannable headers, blocks of three sentences or fewer, selective bold, tables over prose
- **SMAD only:** no document numbers, revision tables, "shall" wording or NASA review names
- **SMAD terms:** "measure of effectiveness (MOE)", "primary" and "secondary" objectives, "customer and user", constraint categories Cost / Schedule / Political / Development
- **Exact values:** $500; 15 April 2027; ATmega32; AVR assembly; Part B due 30 Nov 2026; Part C due 4 Dec 2026
- **Ranking:** O1 working system > O2 AVR assembly > O3 PCB design > O4 systems engineering
- **Homework file:** never quote it at length and never add it to git
- **Source note:** the constraint definition comes from the Marsden ESA tutorial based on SMAD 3rd edition, **not checked against the book**

## Review Focus

1. **The reader skims only headers and bold:** the objectives, the ranking and the $500 / 15 April 2027 limits must all show without reading paragraphs.
2. **Objective numbers match everywhere:** the objectives table, the timeline diagram and the text all use O1 to O4 in the same meaning.
3. **Approved words stay approved:** the mission statement and non-goals match the spec word for word.
4. **Diagrams render on GitHub:** a Mermaid syntax error shows as a code block instead of a picture.
5. **Process notes stay out:** "my proposal" and "approved by Colby" notes from the spec are design history and don't belong in the finished document.

---

## Design diagrams

### Context diagram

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

### Task 1: Write the document

**Files:**
- Create: `docs/01-mission-objectives-and-constraints.md`
- Read: `docs/superpowers/specs/2026-11-28-mission-objectives-doc-design.md`

**Interfaces:**
- Consumes: the spec's sections, tables and both diagrams
- Produces: IDs **O1 to O4** and **C1 to C5**, which documents 2 to 8 trace back to; keep them exactly as written

- [ ] **Step 1: Run the content check before the file exists**

Run:
```bash
f=docs/01-mission-objectives-and-constraints.md; for s in "Mission statement" "Objectives" "Constraints" "Non-goals" "Out of scope" "Customer and user" "Diagrams" "Sources" "O1" "O2" "O3" "O4" "C1" "C2" "C3" "C4" "C5" '\$500' "15 April 2027" "ATmega32" "AVR assembly" "MOE" "Primary" "Secondary" '```mermaid'; do grep -q -- "$s" "$f" 2>/dev/null || echo "MISSING: $s"; done
```
Expected: every item prints `MISSING`, since the file doesn't exist yet.

- [ ] **Step 2: Write the document**

Sections in this order: title and one-line summary, **TL;DR**, **Mission statement**, **Objectives**, **Constraints**, **Non-goals**, **Out of scope**, **Customer and user**, **Diagrams**, **Sources**. Copy the spec's tables, mission statement, non-goals and both diagrams. Leave out the spec's **Approaches**, **Skipped diagrams** and **Left for later** sections and every "my proposal" / "approved by Colby" note.

- [ ] **Step 3: Run the content check again**

Run: the Step 1 command.
Expected: no output.

- [ ] **Step 4: Check that process notes are gone**

Run:
```bash
grep -niE "my proposal|my wording|approved by colby|picked by colby|not picked" docs/01-mission-objectives-and-constraints.md
```
Expected: no output.

- [ ] **Step 5: Check both diagrams**

Run each `mermaid` block through the session's Mermaid validator.
Expected: both report `valid=true`.

- [ ] **Step 6: Commit**

```bash
git add docs/01-mission-objectives-and-constraints.md
git commit -m "Add mission objectives and constraints document"
```
Do **not** push; Colby approves the push separately.
