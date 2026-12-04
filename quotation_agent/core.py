import csv
import io
import json
from decimal import Decimal, ROUND_HALF_UP


def money(value):
    return Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def calculate_quote(document):
    currency = document.get("currency", "USD")
    items = []
    subtotal = Decimal("0")
    for raw in document.get("items", []):
        qty = Decimal(str(raw.get("quantity", 0)))
        unit = money(raw.get("unit_price", 0))
        total = money(qty * unit)
        subtotal += total
        items.append({"name": raw.get("name", "Unnamed item"), "quantity": str(qty), "unit_price": str(unit), "total": str(total)})
    charges = []
    charge_total = Decimal("0")
    for raw in document.get("charges", []):
        kind = raw.get("kind", "fixed")
        if kind == "percent":
            amount = money(subtotal * Decimal(str(raw.get("value", 0))) / Decimal("100"))
            label = f"{raw.get('name', 'Charge')} ({raw.get('value', 0)}%)"
        else:
            amount = money(raw.get("value", 0))
            label = raw.get("name", "Charge")
        charges.append({"name": label, "amount": str(amount)})
        charge_total += amount
    total = money(subtotal + charge_total)
    warnings = document.get("needs_confirmation", [])
    return {"currency": currency, "items": items, "subtotal": str(money(subtotal)), "charges": charges, "charge_total": str(money(charge_total)), "total": str(total), "average_per_unit": str(money(total / sum((Decimal(i["quantity"]) for i in items), Decimal("0")))) if items and sum((Decimal(i["quantity"]) for i in items), Decimal("0")) else "0.00", "needs_confirmation": warnings}


def render_markdown(result):
    c = result["currency"]
    lines = ["# B2B Quotation", "", "## Items", "", "| Item | Qty | Unit price | Total |", "|---|---:|---:|---:|"]
    lines += [f"| {i['name']} | {i['quantity']} | {c} {i['unit_price']} | {c} {i['total']} |" for i in result["items"]]
    lines += ["", f"- Subtotal: **{c} {result['subtotal']}**", f"- Additional charges: **{c} {result['charge_total']}**", f"- Grand total: **{c} {result['total']}**", f"- Average per unit: **{c} {result['average_per_unit']}**", ""]
    if result["charges"]:
        lines += ["## Charges", ""] + [f"- {x['name']}: {c} {x['amount']}" for x in result["charges"]] + [""]
    if result["needs_confirmation"]:
        lines += ["## NEEDS_CONFIRMATION", ""] + [f"- {x}" for x in result["needs_confirmation"]]
    return "\n".join(lines) + "\n"


def render_json(result):
    return json.dumps(result, ensure_ascii=False, indent=2) + "\n"


def render_csv(result):
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["item", "quantity", "unit_price", "total"])
    for item in result["items"]:
        writer.writerow([item["name"], item["quantity"], item["unit_price"], item["total"]])
    writer.writerow([])
    writer.writerow(["subtotal", result["subtotal"]])
    writer.writerow(["additional_charges", result["charge_total"]])
    writer.writerow(["grand_total", result["total"]])
    return buffer.getvalue()

