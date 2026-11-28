# Design: Reviewed breadboard BOM with Excel version

**Turns the breadboard BOM into an orderable, reviewed parts list**, delivered as `docs/breadboard-bom.xlsx` plus the updated `docs/breadboard-bom.md`.

## Decisions (Colby, 2026-11-28)

| Decision | Choice |
|---|---|
| **Vendors** | **Distributors only:** DigiKey, Adafruit, Pololu. No Amazon kits |
| **Multimeter** | **Dropped.** Colby owns one |
| **Review** | Every hardware recommendation checked by an independent reviewer against its datasheet before delivery |
| **Push** | Only after Colby approves |

## Approaches considered

| Option | Trade-off | Result |
|---|---|---|
| **A. Distributors only** | Every part has a datasheet and a stable link; about $10–20 more | **Picked** |
| B. Allow Amazon kits | Cheaper; kit parts can't be verified against a datasheet | Not picked |

## What each BOM line carries

| Field | Example |
|---|---|
| Item and purpose | Motor driver for the gear motor |
| **Manufacturer part number** | L293DNE |
| Quantity, unit price, total | 2 × $X |
| **Buy link** | Distributor product page |
| **Datasheet link** | Manufacturer datasheet |
| **Justification** | The datasheet figure that makes it fit |

## My calls

- **Logic supply:** a **regulated 5 V wall adapter** into a DC-jack-to-terminal adapter replaces the generic breadboard power module, because distributor power modules lack datasheets. The 6 V AA pack still powers the motor through the L293D.
- **Encoder sensor:** a **datasheet-backed slotted optical switch** with its resistors replaces the generic LM393 module. The ATmega32A's input pins have Schmitt triggers, so no comparator is needed.
- **Pin assignments stay out of the public files,** as in the current BOM.

## Process

1. **Research:** a subagent finds the exact part, buy link, datasheet and price for each line.
2. **Independent review:** a separate subagent checks each part against its datasheet: electrical fit, compatibility, and that links open the right part. It also checks quantities against the Part A proposal.
3. **Fix:** I fix every finding and record it in the Review log sheet.
4. **Build:** generate the Excel file with sheets **Parts**, **Cost summary** and **Review log**, and update the Markdown BOM to match.

## Low-level design

### Components

**Check:** the sources feed both outputs, and the review log ends up in the Excel file.

```mermaid
classDiagram
    direction LR
    class PartsResearch {
        +partNumber
        +buyLink
        +datasheetLink
        +unitPrice
    }
    class HardwareReview {
        +findings
        +verdictPerPart
    }
    class BreadboardBomXlsx {
        +Parts sheet
        +Cost summary sheet
        +Review log sheet
    }
    class BreadboardBomMd {
        +parts table
        +cost summary
    }
    PartsResearch --> HardwareReview : checked by
    HardwareReview --> BreadboardBomXlsx : review log
    PartsResearch --> BreadboardBomXlsx : parts
    PartsResearch --> BreadboardBomMd : parts
```

### Sequence

**Check:** the review happens before the files are built, and a rejected part loops back to research.

```mermaid
sequenceDiagram
    participant Claude
    participant Researcher
    participant Reviewer
    Claude->>Researcher: find exact parts, links, datasheets
    Researcher-->>Claude: parts table
    Claude->>Reviewer: check every part against its datasheet
    Reviewer-->>Claude: findings
    alt part rejected
        Claude->>Researcher: find replacement
        Researcher-->>Claude: replacement part
    end
    Claude->>Claude: build xlsx and update md
```

Skipped: state, activity and data-model diagrams, since nothing here has modes, branching logic beyond the loop above, or stored data.
