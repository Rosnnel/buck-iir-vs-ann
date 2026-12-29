"""Compara MAE publicados por tramo. No necesita bibliotecas externas."""
import csv
from pathlib import Path
from collections import defaultdict
from decimal import Decimal

pairs = defaultdict(dict)
for r in csv.DictReader(Path(__file__).with_name("resultados.csv").open()):
    group, kind = pairs[r["caso"]], r["controlador"]
    assert kind not in group and int(r["n"]) > 0 and Decimal(r["duration_s"]) >= 5
    group[kind] = r
assert len(pairs) == 6
for key in ("mae_counts", "last5_mae_counts"):
    print(key, "· menor error en cuentas ADC")
    for name, group in pairs.items():
        assert set(group) == {"ANN", "IIR"}
        diff = Decimal(group["IIR"][key]) - Decimal(group["ANN"][key])
        best = "ANN" if diff > 0 else "IIR" if diff < 0 else "empate"
        print(f"{name:22} {best:6} {abs(diff):8.3f}")
