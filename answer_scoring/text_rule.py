"""The text rule: does a logged answer contain the one-value gold result?"""
import datetime
import decimal
import re

NUM = re.compile(r"(?<![\w.])[-\u2212]?\d[\d,]*(?:\.\d+)?(\s*%)?")  # ASCII or Unicode minus


def numbers(text: str):
    """(value, half-unit of the last digit shown) for every number in the text, plus value/100 after a %."""
    for m in NUM.finditer(text):
        raw = m.group(0).replace(",", "").replace("%", "").replace("\u2212", "-").strip()
        dec = len(raw.split(".")[1]) if "." in raw else 0
        v, half = float(raw), 0.5 * 10 ** -dec
        yield v, half
        if m.group(1):
            yield v / 100, half / 100


def contains(text: str, gold) -> bool:
    text = "\n".join(l for l in text.splitlines() if not l.strip().lstrip("*_ ").upper().startswith("CONFIDENCE"))
    if isinstance(gold, bool) or gold is None:
        return str(gold).lower() in text.lower()
    if isinstance(gold, (int, float, decimal.Decimal)):
        g = float(gold)
        return any(abs(v - g) <= max(0.01 * abs(g), half) for v, half in numbers(text))
    if isinstance(gold, (datetime.date, datetime.datetime)):
        return gold.isoformat()[:10] in text
    return str(gold).strip().lower() in text.lower()
