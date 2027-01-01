"""Genera una agenda de revisión a partir del registro privado."""
import argparse
import csv
from datetime import date
from pathlib import Path


FIELDS = "id,proceso,escenario,evidencia,tolerancia,responsable,estado,accion,fecha_limite,decision,revision"


def evaluate(rows, today):
    seen, agenda = set(), []
    for r in rows:
        key, state = r["id"], r["estado"]
        require(key and key not in seen, f"Identificador vacío o duplicado {key}")
        seen.add(key)
        require(all(r[k] for k in ("proceso", "escenario", "tolerancia", "responsable")),
                f"{key} sin contexto, tolerancia o responsable")
        require(state in {"Abierto", "En tratamiento", "Aceptado", "Cerrado"},
                f"{key} estado desconocido")
        due = day(r["fecha_limite"]) if r["fecha_limite"] else None
        review = day(r["revision"]) if r["revision"] else None
        label = f"{key} | {r['proceso']} | {r['responsable']}"
        if state == "Cerrado":
            require(r["evidencia"] and r["decision"], f"{key} cierre sin evidencia o acta")
            continue
        if state == "Aceptado":
            require(review and r["decision"] and r["evidencia"], f"{key} aceptación incompleta")
        if review and review <= today:
            agenda.append(f"REVISAR {review} | {label} | {r['decision']}")
        if state == "Abierto":
            agenda.append(f"DECIDIR | {label} | {r['accion'] or 'Definir respuesta'}")
        if state == "En tratamiento":
            require(due and r["accion"], f"{key} falta acción o vencimiento")
        if state != "Aceptado" and due and due < today:
            agenda.append(f"VENCIDA {due} | {label} | {r['accion']}")
    return "\n".join([f"{today} | {len(seen)} riesgos | {len(agenda)} avisos", *agenda]), bool(agenda)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def day(value):
    parsed = date.fromisoformat(value)
    require(parsed.isoformat() == value, f"YYYY-MM-DD / AAAA-MM-DD: {value}")
    return parsed


def load(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        require(reader.fieldnames == FIELDS.split(","), f"CSV header / Cabecera: {FIELDS}")
        rows = []
        for row in reader:
            require(None not in row and None not in row.values(), f"CSV line / línea {reader.line_num}")
            rows.append({k: v.strip() for k, v in row.items()})
    require(rows, "Empty CSV / CSV vacío")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--as-of", type=day, default=date.today())
    args = parser.parse_args()
    try:
        report, needs_work = evaluate(load(args.csv), args.as_of)
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
    print(report)
    return int(needs_work)


if __name__ == "__main__":
    raise SystemExit(main())
