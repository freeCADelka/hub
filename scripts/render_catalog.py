"""Deterministic catalog from schema-validated passports; author claims are not admissions."""
import importlib.util
from pathlib import Path
import json

root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("ecosystem", root / "tools/ecosystem.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
module.validate(root)
categories = json.loads((root / "catalog/categories.json").read_text(encoding="utf-8"))
lines = ["# Каталог / Catalog", "", "Паспорта — заявления авторов. Независимых инженерных допусков пока нет.", "",
         "| Категория / GitHub Topic | Направление |", "|---|---|"]
for key, value in categories.items():
    lines.append(f"| `{key}` | {value} |")
lines += ["", "## Приложения / Applications", "", "| Приложение | Версия | Категории | Статус |", "|---|---|---|---|"]
for path in sorted((root / "catalog/apps").glob("*.yaml")):
    app = module.load_yaml(path)
    name = app["name"].replace("|", "\\|").replace("[", "(").replace("]", ")")
    card = root / "cards" / (app["id"] + ".md")
    label = f"[{name}](cards/{app['id']}.md)" if card.exists() else name
    lines.append(f"| {label} | {app['version']} | {', '.join(app['categories'])} | {app['status']}; not independently admitted |")
lines += ["", "Учебный example-app не содержит инженерных расчётов. Флагманские приложения scad_lira сохраняют C#/.NET Framework.", ""]
(root / "catalog.md").write_text("\n".join(lines), encoding="utf-8")
