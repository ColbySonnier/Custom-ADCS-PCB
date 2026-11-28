# Reviewed Breadboard BOM Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a distributor-only, datasheet-reviewed breadboard BOM as `docs/breadboard-bom.xlsx` and an updated `docs/breadboard-bom.md`.

**Architecture:** A research subagent fills a parts table; a separate reviewer subagent checks it against datasheets; findings are fixed; a Python script with openpyxl builds the workbook from one data file so the Excel and Markdown stay in step.

**Tech Stack:** Python 3, openpyxl, Markdown.

**Spec:** `docs/superpowers/specs/2026-11-28-reviewed-bom-design.md`

## Global Constraints

- Vendors: DigiKey, Adafruit, Pololu only
- No multimeter line
- Every line has a manufacturer part number, buy link, datasheet link, unit price and justification
- No ATmega32 pin assignments in public files
- Budget reference: Document 8 Table 7-1 (breadboard parts $60, motor and platform $80, programmer and tools $40)
- Do not push

## Review Focus

1. **A buy link opens a different part or variant** (wrong package, wrong voltage): reviewer opens or searches every link.
2. **Motor current versus the L293D rating** (RSK-09): reviewer compares TT motor stall current with the L293DNE datasheet.
3. **Slotted switch gap versus encoder disc thickness, and output level at 5 V:** reviewer checks both.
4. **Quantities short of the Part A proposal** (8 DIP pull-downs, 2 dividers, decoupling): reviewer counts.
5. **Hyperlinks not clickable in Excel:** build check confirms each URL cell carries a hyperlink.

---

## Design diagrams

The spec's component and sequence diagrams apply unchanged; see `docs/superpowers/specs/2026-11-28-reviewed-bom-design.md`, "Low-level design".

---

### Task 1: Research the parts

**Files:** Create `docs/bom/breadboard-bom.json`

**Interfaces:**
- Produces: JSON list of objects with keys `item`, `purpose`, `manufacturer`, `mpn`, `vendor`, `qty`, `unit_usd`, `buy_url`, `datasheet_url`, `justification`, `budget_category` (one of `breadboard`, `motor`, `tools`)

- [ ] **Step 1:** Dispatch the research subagent with the spec's part list and constraints.
- [ ] **Step 2:** Save its table as `docs/bom/breadboard-bom.json`.
- [ ] **Step 3:** Check: `python3 -c "import json;d=json.load(open('docs/bom/breadboard-bom.json'));assert all(r[k] for r in d for k in ['mpn','buy_url','datasheet_url','unit_usd','justification']);print(len(d),'lines ok')"` prints the line count with no assertion error.

### Task 2: Independent hardware review and fixes

**Files:** Modify `docs/bom/breadboard-bom.json`; create `docs/bom/review-log.json` (list of `id`, `item`, `finding`, `severity`, `resolution`)

- [ ] **Step 1:** Dispatch a fresh reviewer subagent with the JSON, the spec, and the Review Focus list.
- [ ] **Step 2:** Fix every Critical and Important finding in the JSON; record all findings and resolutions in `review-log.json`.
- [ ] **Step 3:** Re-run the Task 1 Step 3 check; expected: passes.

### Task 3: Build the Excel and Markdown BOMs

**Files:** Create `docs/bom/build_bom.py`, `docs/breadboard-bom.xlsx`; modify `docs/breadboard-bom.md`

- [ ] **Step 1:** Write `build_bom.py` that reads both JSON files and writes the workbook with sheets **Parts**, **Cost summary** (totals per budget category against Document 8 allocations, with formulas) and **Review log**, and buy and datasheet cells as clickable hyperlinks.
- [ ] **Step 2:** Run it; then check with openpyxl that every buy and datasheet cell has a hyperlink and the Parts total equals the JSON sum.
- [ ] **Step 3:** Update `docs/breadboard-bom.md` from the same data.
- [ ] **Step 4:** Commit locally; do not push.
