#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Vygeneruje:
  - assets/svg/italy_regions.svg
  - lib/features/map/data/region_svg_paths.dart

zo zdrojoveho balicka @svg-maps/italy (CC BY 4.0, https://mapsvg.com/maps/italy),
s premenovanymi id elementov tak, aby zodpovedali Region.id v assets/data/regions.json.

Spustenie:
    pip install requests --break-system-packages   # ak requests chyba
    python3 build_region_map.py

Skript stiahne balicek priamo z npm registry (nepotrebuje npm/node nainstalovane).
"""
import json
import os
import tarfile
import io
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REGIONS_JSON = os.path.join(HERE, "assets", "data", "regions.json")
OUT_SVG = os.path.join(HERE, "assets", "svg", "italy_regions.svg")
OUT_DART = os.path.join(HERE, "lib", "features", "map", "data", "region_svg_paths.dart")

NPM_TARBALL_URL = "https://registry.npmjs.org/@svg-maps/italy/-/italy-2.0.0.tgz"

# Mapovanie anglickeho id z balicka @svg-maps/italy na nase Region.id
# (slug odvodeny z talianskeho nazvu regionu, pozri build_data.py v datovej scheme).
ID_MAP = {
    "abruzzo": "abruzzo",
    "aosta-valley": "valle-daosta",
    "apulia": "puglia",
    "basilicata": "basilicata",
    "calabria": "calabria",
    "campania": "campania",
    "emilia-romagna": "emilia-romagna",
    "friuli-venezia-giulia": "friuli-venezia-giulia",
    "lazio": "lazio",
    "liguria": "liguria",
    "lombardy": "lombardia",
    "marche": "marche",
    "molise": "molise",
    "piedmont": "piemonte",
    "sardinia": "sardegna",
    "sicily": "sicilia",
    "trentino-south-tyrol": "trentino-alto-adige",
    "tuscany": "toscana",
    "umbria": "umbria",
    "veneto": "veneto",
}


def fetch_package_index_js() -> str:
    with urllib.request.urlopen(NPM_TARBALL_URL) as resp:
        raw = resp.read()
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as tar:
        member = tar.getmember("package/index.js")
        f = tar.extractfile(member)
        assert f is not None
        return f.read().decode("utf-8")


def parse_locations(index_js_text: str):
    raw = index_js_text.replace("export default ", "").strip()
    if raw.endswith(";"):
        raw = raw[:-1]
    return json.loads(raw)


def main():
    our_regions = json.load(open(REGIONS_JSON, encoding="utf-8"))
    our_by_id = {r["id"]: r for r in our_regions}

    index_js = fetch_package_index_js()
    data = parse_locations(index_js)
    view_box = data["viewBox"]

    paths = {}
    for loc in data["locations"]:
        src_id = loc["id"]
        if src_id not in ID_MAP:
            raise SystemExit(f"Chyba mapovanie pre zdrojove id '{src_id}'")
        new_id = ID_MAP[src_id]
        if new_id not in our_by_id:
            raise SystemExit(f"Cielove id '{new_id}' nie je v regions.json")
        paths[new_id] = loc["path"]

    missing = set(our_by_id) - set(paths)
    if missing:
        raise SystemExit(f"Chybaju cesty pre regiony: {missing}")

    # --- SVG ---
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        "<!--",
        "  Mapa regionov Talianska.",
        "  Zdroj: @svg-maps/italy (https://www.npmjs.com/package/@svg-maps/italy),",
        "  postavene na mape MapSVG (https://mapsvg.com/maps/italy).",
        "  Licencia: Creative Commons Attribution 4.0 International (CC BY 4.0).",
        "  Upravene: premenovane id elementov na slugy pouzivane v datovej scheme appky",
        '  (napr. "aosta-valley" -> "valle-daosta", "piedmont" -> "piemonte").',
        "-->",
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view_box}" aria-label="Mapa regionov Talianska">',
    ]
    for rid in sorted(paths):
        r = our_by_id[rid]
        lines.append(
            f'  <path id="{rid}" aria-label="{r["nameIt"]}" '
            f'data-name-it="{r["nameIt"]}" data-name-sk="{r["nameSk"]}" d="{paths[rid]}" />'
        )
    lines.append("</svg>")

    os.makedirs(os.path.dirname(OUT_SVG), exist_ok=True)
    with open(OUT_SVG, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"SVG ulozeny: {OUT_SVG}")

    # --- Dart ---
    vb_w, vb_h = view_box.split()[2], view_box.split()[3]
    dart_lines = [
        "// AUTOGENEROVANE zo zdroja @svg-maps/italy (CC BY 4.0, https://mapsvg.com/maps/italy).",
        "// Neupravovat rucne - pozri build_region_map.py v koreni projektu.",
        "// Obsahuje SVG 'd' retazce ciest pre kazdy region, indexovane rovnakym id ako",
        "// Region.id v assets/data/regions.json.",
        "",
        f"const double italyMapViewBoxWidth = {vb_w};",
        f"const double italyMapViewBoxHeight = {vb_h};",
        "",
        "const Map<String, String> italyRegionSvgPaths = {",
    ]
    for rid in sorted(paths):
        d = paths[rid].replace("'", "\\'")
        dart_lines.append(f"  '{rid}': '{d}',")
    dart_lines.append("};")

    os.makedirs(os.path.dirname(OUT_DART), exist_ok=True)
    with open(OUT_DART, "w", encoding="utf-8") as f:
        f.write("\n".join(dart_lines) + "\n")
    print(f"Dart data ulozene: {OUT_DART}")


if __name__ == "__main__":
    main()
