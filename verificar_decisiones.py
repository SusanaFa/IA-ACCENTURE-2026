"""Comprueba referencias de decisiones y límites sin evaluar su conveniencia."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def parse_decisions(text):
    parts = re.split(r"(?m)^## (D-\d+)\b[^\n]*\n", text)
    return list(zip(parts[1::2], parts[2::2]))


def parse_limits(text):
    rows = []
    for line in text.splitlines():
        columns = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(columns) == 6 and re.fullmatch(r"LIM-\d+", columns[0]):
            rows.append(columns)
    return rows


def main():
    decisions_text = (ROOT / "docs/decisiones.md").read_text(encoding="utf-8")
    limits_text = (ROOT / "docs/limitaciones.md").read_text(encoding="utf-8")
    risks_text = (ROOT / "docs/matriz_riesgos_verificada.md").read_text(encoding="utf-8")
    decisions = parse_decisions(decisions_text)
    limits = parse_limits(limits_text)
    decision_ids = [item[0] for item in decisions]
    limit_ids = [row[0] for row in limits]
    risk_ids = set(re.findall(r"(?m)^\|\s*(R-\d+)\s*\|", risks_text))
    fields = ("Estado", "Contexto", "Decisión", "Alternativa", "Costo")
    complete_decisions = (len(decisions) >= 5 and len(set(decision_ids)) == len(decisions) and
                          all(all(f"**{field}:**" in text for field in fields) for _, text in decisions))
    references = set(re.findall(r"\bLIM-\d+\b", decisions_text))
    reference_ok = bool(references) and references <= set(limit_ids)
    limits_ok = len(limits) >= 5 and len(set(limit_ids)) == len(limits) and all(all(row) for row in limits)
    risks_ok = limits_ok and all(row[5] in risk_ids for row in limits)
    paths_ok = limits_ok and all((ROOT / row[4].strip("`")).is_file() for row in limits)
    checks = [("DEC-1", complete_decisions, "decisiones y campos"),
              ("DEC-2", reference_ok, "referencias a limitaciones"),
              ("DEC-3", limits_ok, "filas de limitaciones"),
              ("DEC-4", risks_ok, "riesgos existentes"),
              ("DEC-5", paths_ok, "archivos de origen existentes")]
    for name, passed, detail in checks:
        print(f"{'PASA' if passed else 'FALLA'} {name}: {detail}")
    print("El contraste de formato no sustituye revisar las decisiones con una persona.")
    return 0 if all(passed for _, passed, _ in checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
