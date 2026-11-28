"""Build the breadboard BOM workbook and Markdown file from the JSON data.

Usage: python3 docs/bom/build_bom.py
Reads:  docs/bom/breadboard-bom.json, docs/bom/review-log.json
Writes: docs/breadboard-bom.xlsx, docs/breadboard-bom.md
"""

import json
from pathlib import Path

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[2]
PARTS = json.loads((ROOT / "docs/bom/breadboard-bom.json").read_text())
REVIEW = json.loads((ROOT / "docs/bom/review-log.json").read_text())
XLSX = ROOT / "docs/breadboard-bom.xlsx"
MD = ROOT / "docs/breadboard-bom.md"

# Allocations from Document 8, Table 7-1.
CATEGORIES = [
    ("breadboard", "Breadboard prototype parts", 60),
    ("motor", "DC gear motor with encoder, and mechanical platform", 80),
    ("tools", "ISP programmer and small tools", 40),
]

FONT = "Arial"
HEAD = Font(name=FONT, bold=True, color="FFFFFF")
HEAD_FILL = PatternFill("solid", fgColor="1F3864")
BODY = Font(name=FONT)
INPUT = Font(name=FONT, color="0000FF")
LINK = Font(name=FONT, color="0563C1", underline="single")
BOLD = Font(name=FONT, bold=True)
THIN = Side(style="thin", color="BFBFBF")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
USD = '"$"#,##0.00'


def header(ws, row, titles, widths):
    for col, (title, width) in enumerate(zip(titles, widths), start=1):
        cell = ws.cell(row=row, column=col, value=title)
        cell.font, cell.fill, cell.border, cell.alignment = HEAD, HEAD_FILL, BOX, WRAP
        ws.column_dimensions[get_column_letter(col)].width = width
    ws.freeze_panes = ws.cell(row=row + 1, column=1)


def build_parts(wb):
    ws = wb.active
    ws.title = "Parts"
    ws["A1"] = "Sun Tracker PCB: Breadboard Bill of Materials"
    ws["A1"].font = Font(name=FONT, bold=True, size=14)
    ws["A2"] = ("Prices from distributor listings on 28 Nov 2026; confirm when ordering. "
                "Blue cells are inputs. Order by 6 Dec 2026.")
    ws["A2"].font = Font(name=FONT, italic=True)

    titles = ["#", "Item", "Purpose", "Manufacturer", "Part number", "Vendor", "Qty",
              "Unit (US$)", "Price basis", "Total (US$)", "Buy link", "Datasheet",
              "Justification", "Budget category"]
    widths = [5, 24, 34, 18, 20, 11, 6, 11, 10, 12, 14, 14, 60, 16]
    header(ws, 4, titles, widths)

    first = 5
    for i, p in enumerate(PARTS):
        r = first + i
        values = [i + 1, p["item"], p["purpose"], p["manufacturer"], p["mpn"], p["vendor"],
                  p["qty"], p["unit_usd"], p.get("price_note", "listed"), f"=G{r}*H{r}",
                  "Buy", "Datasheet", p["justification"], p["budget_category"]]
        for c, v in enumerate(values, start=1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.font, cell.border, cell.alignment = BODY, BOX, WRAP
        ws.cell(row=r, column=7).font = INPUT
        ws.cell(row=r, column=8).font = INPUT
        ws.cell(row=r, column=8).number_format = USD
        ws.cell(row=r, column=10).number_format = USD
        for col, key in ((11, "buy_url"), (12, "datasheet_url")):
            cell = ws.cell(row=r, column=col)
            cell.hyperlink = p[key]
            cell.font = LINK
    last = first + len(PARTS) - 1
    total_row = last + 1
    ws.cell(row=total_row, column=9, value="Total").font = BOLD
    cell = ws.cell(row=total_row, column=10, value=f"=SUM(J{first}:J{last})")
    cell.font, cell.number_format = BOLD, USD
    ws.cell(row=total_row + 1, column=2,
            value="Excludes shipping and AA batteries (bought locally). Multimeter not listed: already owned.").font = Font(name=FONT, italic=True)
    ws.auto_filter.ref = f"A4:N{last}"
    return first, last


def build_summary(wb, first, last):
    ws = wb.create_sheet("Cost summary")
    header(ws, 1, ["Budget category (Document 8, Table 7-1)", "Estimate (US$)",
                   "Allocation (US$)", "Remaining (US$)"], [52, 16, 16, 16])
    for i, (key, label, alloc) in enumerate(CATEGORIES):
        r = 2 + i
        ws.cell(row=r, column=1, value=label)
        ws.cell(row=r, column=2,
                value=f"=SUMIF(Parts!$N${first}:$N${last},\"{key}\",Parts!$J${first}:$J${last})")
        a = ws.cell(row=r, column=3, value=alloc)
        a.font = INPUT
        a.comment = Comment("Source: Document 8, Table 7-1 (docs/08-project-plan.md).", "BOM")
        ws.cell(row=r, column=4, value=f"=C{r}-B{r}")
    t = 2 + len(CATEGORIES)
    ws.cell(row=t, column=1, value="Total").font = BOLD
    for col, letter in ((2, "B"), (3, "C"), (4, "D")):
        ws.cell(row=t, column=col, value=f"=SUM({letter}2:{letter}{t - 1})").font = BOLD
    for row in ws.iter_rows(min_row=2, max_row=t, max_col=4):
        for cell in row:
            cell.border = BOX
            if cell.font != BOLD and cell.font != INPUT:
                cell.font = BODY
            if cell.column > 1:
                cell.number_format = '"$"#,##0.00;[Red]-"$"#,##0.00'
    ws.cell(row=t + 2, column=1,
            value="Negative remaining means the category is over its allocation; overruns come from the US$140 project margin.").font = Font(name=FONT, italic=True)


def build_review(wb):
    ws = wb.create_sheet("Review log")
    header(ws, 1, ["ID", "Item", "Finding", "Severity", "Resolution"], [8, 24, 60, 12, 60])
    for i, f in enumerate(REVIEW):
        r = 2 + i
        for c, key in enumerate(["id", "item", "finding", "severity", "resolution"], start=1):
            cell = ws.cell(row=r, column=c, value=f[key])
            cell.font, cell.border, cell.alignment = BODY, BOX, WRAP


def build_md():
    totals = {k: 0.0 for k, _, _ in CATEGORIES}
    rows = []
    for i, p in enumerate(PARTS, start=1):
        total = p["qty"] * p["unit_usd"]
        totals[p["budget_category"]] += total
        est = " est." if p.get("price_note") == "est." else ""
        rows.append(f"| {i} | {p['item']} | {p['manufacturer']} {p['mpn']} | {p['vendor']} | "
                    f"{p['qty']} | {p['unit_usd']:.2f}{est} | {total:.2f} | "
                    f"[Buy]({p['buy_url']}) | [Datasheet]({p['datasheet_url']}) | {p['justification']} |")
    grand = sum(totals.values())
    summary = [f"| {label} | {totals[k]:.2f} | {alloc} | {alloc - totals[k]:.2f} |"
               for k, label, alloc in CATEGORIES]
    review = [f"| {f['id']} | {f['item']} | {f['finding']} | {f['severity']} | {f['resolution']} |"
              for f in REVIEW]
    MD.write_text("\n".join([
        "# Sun Tracker PCB: Breadboard Bill of Materials",
        "",
        "This bill of materials covers the breadboard prototype built in phase P0 of the Project Plan "
        "(Document 8). Parts must be ordered by **6 December 2026** to arrive before the 12–13 December "
        "work weekend. All parts come from DigiKey, Adafruit, or Pololu, and every line has a datasheet. "
        "The PCB bill of materials is produced separately by the Trade Studies (Document 4) at gate G1. "
        "An Excel version with the same content is in `docs/breadboard-bom.xlsx`.",
        "",
        "Prices are from distributor listings on 28 November 2026 and must be confirmed when ordering. "
        "Prices marked \"est.\" could not be confirmed from a listing.",
        "",
        "## 1 Power Architecture",
        "",
        "The breadboard uses two supplies with a common ground.",
        "",
        "| Supply | Source | Powers |",
        "|---|---|---|",
        "| 5 V logic | Regulated 5 V wall adapter through a DC-jack-to-terminal adapter | ATmega32A, photoresistor dividers, switches, LEDs, encoder sensor, L293D logic supply (VCC1) |",
        "| 6 V motor | 4 × AA battery pack | L293D motor supply (VCC2) only |",
        "",
        "Keeping the motor on its own supply keeps motor noise off the logic supply and the ADC while "
        "debugging (risk RSK-01). The single-input power design for the PCB is decided in Document 4.",
        "",
        "## 2 Parts List",
        "",
        "*Table 2-1. Breadboard parts*",
        "",
        "| # | Item | Part number | Vendor | Qty | Unit (US$) | Total (US$) | Buy | Datasheet | Justification |",
        "|---|---|---|---|---|---|---|---|---|---|",
        *rows,
        "",
        "AA batteries are bought locally. A multimeter is not listed because one is already owned.",
        "",
        "## 3 Cost Summary",
        "",
        "*Table 3-1. Cost against the Document 8 budget*",
        "",
        "| Budget category (Document 8, Table 7-1) | Estimate (US$) | Allocation (US$) | Remaining (US$) |",
        "|---|---|---|---|",
        *summary,
        f"| Total before shipping | {grand:.2f} | {sum(a for _, _, a in CATEGORIES)} | {sum(a for _, _, a in CATEGORIES) - grand:.2f} |",
        "",
        "## 4 Hardware Review",
        "",
        "Every line was checked by an independent reviewer against its datasheet before this list was "
        "issued. Table 4-1 records the findings and their resolutions.",
        "",
        "*Table 4-1. Review log*",
        "",
        "| ID | Item | Finding | Severity | Resolution |",
        "|---|---|---|---|---|",
        *review,
        "",
        "## 5 Build Notes",
        "",
        "1. **Microcontroller.** The ATmega32A is the current version of the ATmega32 and is pin-compatible with it, so it satisfies constraint C3. Buy ICs from an authorized distributor to avoid counterfeits.",
        "2. **Fuses.** The ATmega32A ships at 1 MHz internal RC with JTAG enabled. Set the low fuse to 0xE4 for 8 MHz internal RC (no crystal needed). JTAG occupies PC2–PC5; disable it with the high fuse set to 0xD9 or with the JTD bit at start-up. Never select an external-clock setting, which would stop the chip until a clock is supplied.",
        "3. **Programming.** Use AVRDUDE with `-c stk500v2 -p m32`. Keep the programmer's default slow ISP clock until the fuses are set, and leave its VCC output off because the breadboard is self-powered. Fit a 10 kΩ pull-up from RESET to 5 V.",
        "4. **Motor driver.** The TT motor's start and stall current exceeds the L293D's 600 mA continuous rating. Parallel the L293D's two channels on each side of the motor for about 1.2 A, and stop the motor if no encoder pulses arrive for about 200 ms. If the L293D still overheats in a stall test, switch to the TB6612FNG carrier. This closes risk RSK-09 in Document 8.",
        "5. **Motor noise.** Fit the 100 µF capacitor at L293D VCC2 and a spare 100 nF capacitor across the motor terminals.",
        "6. **Encoder.** Drive the slotted switch LED through two 330 Ω resistors in parallel (about 23 mA) and pull its output up to 5 V with 10 kΩ. Solder the switch to the Perma-Proto board and mount it beside the motor so the disc rim passes through the slot. Count the disc slots on arrival before setting counts per revolution.",
        "7. **Photoresistors.** Use the 10 kΩ divider resistors indoors and the 1 kΩ resistors in full sunlight.",
        "8. **ADC supply.** AVCC is tied to VCC with a 100 nF capacitor on the breadboard. The datasheet's recommended LC filter is added on the PCB.",
        "",
    ]))


def main():
    wb = Workbook()
    first, last = build_parts(wb)
    build_summary(wb, first, last)
    build_review(wb)
    wb.save(XLSX)
    build_md()
    print(f"wrote {XLSX.name} ({len(PARTS)} parts, {len(REVIEW)} review entries) and {MD.name}")


if __name__ == "__main__":
    main()
