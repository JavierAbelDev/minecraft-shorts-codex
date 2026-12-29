"""Convertir intervalos consecutivos en rangos [inicio, fin)."""
import argparse
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


def timeline(rows, fps):
    previous = Decimal(0)
    output = []
    for number, (start, end, action) in enumerate(rows, 1):
        start, end = Decimal(str(start)), Decimal(str(end))
        first, stop = [int((t * fps).to_integral_value(rounding=ROUND_HALF_UP))
                       for t in (start, end)]
        if start != previous or stop <= first or not action.strip():
            raise ValueError(f"Plano {number} inválido. Inicio esperado {previous} s")
        output.append(f"{number:02}  [{first:04}, {stop:04})  {action}")
        previous = end
    if not 45 <= previous <= 115:
        raise ValueError("Duración fuera de 45–115 segundos")
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--fps", type=int, choices=(30, 60), default=60)
    args = parser.parse_args()
    try:
        data = json.loads(args.plan.read_text(encoding="utf-8-sig"), parse_float=Decimal)
        print(*timeline(data, args.fps), sep="\n")
    except (ValueError, OSError, TypeError, ArithmeticError, AttributeError) as exc:
        parser.error(str(exc))
