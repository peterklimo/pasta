#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generuje normalizovane JSON datove subory (regions, pasta_shapes, ingredients, dishes)
pre appku "Talianske cestoviny" podla dohodnutej datovej schemy.

Spustenie: python3 build_data.py
Vystup: ./data/regions.json, pasta_shapes.json, ingredients.json, dishes.json
"""
import json
import re
import unicodedata
from pathlib import Path

OUT_DIR = Path(__file__).parent / "data"


def slugify(text: str) -> str:
    text = text.replace("'", "").replace("’", "")
    nfkd = unicodedata.normalize("NFKD", text)
    ascii_text = "".join(c for c in nfkd if not unicodedata.combining(c))
    ascii_text = ascii_text.lower()
    ascii_text = re.sub(r"[^a-z0-9]+", "-", ascii_text).strip("-")
    return ascii_text


# ---------------------------------------------------------------------------
# 1. REGIONY
# ---------------------------------------------------------------------------
REGIONS = [
    # (nameSk, nameIt)
    ("Piemont", "Piemonte"),
    ("Valle d'Aosta", "Valle d'Aosta"),
    ("Lombardsko", "Lombardia"),
    ("Trentino-Alto Adige", "Trentino-Alto Adige"),
    ("Benátsko", "Veneto"),
    ("Friuli-Venezia Giulia", "Friuli-Venezia Giulia"),
    ("Ligúria", "Liguria"),
    ("Emilia-Romagna", "Emilia-Romagna"),
    ("Toskánsko", "Toscana"),
    ("Umbria", "Umbria"),
    ("Marche", "Marche"),
    ("Lazio", "Lazio"),
    ("Abruzzo", "Abruzzo"),
    ("Molise", "Molise"),
    ("Kampánsko", "Campania"),
    ("Apúlia", "Puglia"),
    ("Basilicata", "Basilicata"),
    ("Kalábria", "Calabria"),
    ("Sicília", "Sicilia"),
    ("Sardínia", "Sardegna"),
]

regions_out = []
region_id_by_it = {}
for name_sk, name_it in REGIONS:
    rid = slugify(name_it)
    region_id_by_it[name_it] = rid
    regions_out.append({
        "id": rid,
        "nameSk": name_sk,
        "nameIt": name_it,
        "mapSvgId": rid,  # id regionu v SVG mape, mozno neskor upravit podla konkretneho SVG suboru
        "description": "",
        "imagePath": f"assets/images/regions/{rid}.jpg",
    })

# ---------------------------------------------------------------------------
# 2. TVARY CESTOVIN
# ---------------------------------------------------------------------------
# (nazov, kategoria: "cerstve"/"susene"/"plnene"/"halusky_knedle", kratky popis)
PASTA_SHAPES = [
    ("Tajarin", "cerstve", "Tenke vajecne rezance z Piemontu, bohate na zltka."),
    ("Agnolotti del plin", "plnene", "Male stipnute plnene vrecuska z juzneho Piemontu."),
    ("Fettuccine di castagne", "cerstve", "Rezance z gastanoveho cesta, typicke pre Valle d'Aosta."),
    ("Chnefflene", "halusky_knedle", "Drobne haluskovite cestoviny alpskeho typu."),
    ("Maltagliati", "cerstve", "Nepravidelne narezane kusky plocheho cesta do polievok."),
    ("Pizzoccheri", "cerstve", "Pohankove rezance z oblasti Valtelliny (Lombardsko)."),
    ("Casoncelli", "plnene", "Plnene cestoviny typu ravioli z Lombardska."),
    ("Canederli", "halusky_knedle", "Chlebove knedlicky z Trentino-Alto Adige."),
    ("Spatzle", "halusky_knedle", "Drobne haluskovite cestoviny z alpskych oblasti."),
    ("Bigoli", "susene", "Hrube celozrnne cestoviny z Benatska, pretlacane cez bigolaro."),
    ("Cjarsons", "plnene", "Polmesiacikove plnene ravioli z Friuli-Venezia Giulia."),
    ("Gnocchi", "cerstve", "Halusky zo zemiakov alebo tekvice."),
    ("Trofie", "cerstve", "Kratke krutene cestoviny z Ligurie, typicke k pestu."),
    ("Trenette", "susene", "Ploche uzke rezance z Ligurie."),
    ("Tagliatelle", "cerstve", "Ploche vajecne rezance typicke pre Emilia-Romagna."),
    ("Tortellini", "plnene", "Male prstencove plnene cestoviny z Emilia-Romagna."),
    ("Lasagne", "cerstve", "Ploche vrstvene platy cesta na zapekanie."),
    ("Pici", "cerstve", "Hrube rucne valcovane spagety z Toskanska."),
    ("Pappardelle", "cerstve", "Siroke vajecne rezance z Toskanska."),
    ("Strangozzi", "cerstve", "Rucne robene rezance z Umbrie, podobne tagliatelle."),
    ("Umbricelli", "cerstve", "Hrube rucne robene spagety z Umbrie."),
    ("Vincisgrassi", "cerstve", "Vrstvene cestoviny typu lasagne z regionu Marche."),
    ("Tagliolini", "cerstve", "Velmi tenke vajecne rezance."),
    ("Spaghetti", "susene", "Klasicke okruhle susene cestoviny."),
    ("Bucatini", "susene", "Hrubsie spagety s dierkou v strede, typicke pre Lazio."),
    ("Tonnarelli", "cerstve", "Hranate vajecne cestoviny podobne spagetam."),
    ("Spaghetti alla chitarra", "cerstve", "Hranate spagety rezane na dreveno-drotenej 'gitare' z Abruzza."),
    ("Sagne", "cerstve", "Kratke tagliatelle typicke pre Abruzzo."),
    ("Cavatelli", "cerstve", "Male pretocene cestoviny s drazkou z Molise a juzneho Talianska."),
    ("Ziti", "susene", "Dlhe rurkovite cestoviny, pred varenim sa lamu."),
    ("Paccheri", "susene", "Velke hladke rurkovite cestoviny z Kampanska."),
    ("Orecchiette", "cerstve", "Cestoviny v tvare usok, typicke pre Apuliu."),
    ("Tria", "susene", "Cast cestovin je vyprazana, typicke pre jedlo Ciceri e tria."),
    ("Strascinati", "cerstve", "Pretahovane cestoviny podobne orecchiette, z Basilicaty."),
    ("Ravioli", "plnene", "Stvorcove plnene cestoviny."),
    ("Fileja", "cerstve", "Dlhe krutene cestoviny z Kalabrie."),
    ("Rigatoni", "susene", "Rurkovite ryhovane cestoviny."),
    ("Busiate", "cerstve", "Krutene cestoviny zo Sicilie."),
    ("Malloreddus", "cerstve", "Drobne ryhovane 'gnocchetti' zo Sardinie."),
    ("Fregola", "cerstve", "Drobne pripekane guliocky z cesta, sardinska obdoba kuskusu."),
    ("Culurgiones", "plnene", "Plnene cestoviny podobne knedlickam zo Sardinie."),
]

shapes_out = []
shape_id_by_name = {}
for name, category, desc in PASTA_SHAPES:
    sid = slugify(name)
    shape_id_by_name[name] = sid
    shapes_out.append({
        "id": sid,
        "name": name,
        "category": category,
        "description": desc,
        "imagePath": f"assets/images/shapes/{sid}.jpg",
    })

# ---------------------------------------------------------------------------
# 3. SUROVINY (s kategoriami pre vyhladavanie "co mam doma")
# ---------------------------------------------------------------------------
# (nazovSk, kategoria)
INGREDIENTS = [
    # mäso a mäsové výrobky
    ("Mleté mäso", "maso"), ("Hovädzie mäso", "maso"), ("Bravčové mäso", "maso"),
    ("Jahňacie mäso", "maso"), ("Teľacie mäso", "maso"), ("Králičie mäso", "maso"),
    ("Kačacie mäso", "maso"), ("Husacie mäso", "maso"), ("Diviačie mäso", "maso"),
    ("Vnútornosti", "maso"), ("Guanciale", "maso"), ("Prosciutto", "maso"),
    ("Mortadela", "maso"), ("Slanina", "maso"), ("Speck", "maso"), ("Klobása", "maso"),
    ("Nduja (pikantná klobása)", "maso"), ("Šunka", "maso"),
    # ryby a morské plody
    ("Mušle vongole", "ryby_moreplody"), ("Sardinky", "ryby_moreplody"),
    ("Ančovičky", "ryby_moreplody"), ("Bottarga (rybacia ikra)", "ryby_moreplody"),
    ("Morské plody (mix)", "ryby_moreplody"),
    # zelenina
    ("Paradajky", "zelenina"), ("Cibuľa", "zelenina"), ("Cesnak", "zelenina"),
    ("Mrkva", "zelenina"), ("Zeler", "zelenina"), ("Kapusta", "zelenina"),
    ("Kel siaty (cime di rapa)", "zelenina"), ("Brokolica", "zelenina"),
    ("Baklažán", "zelenina"), ("Zemiaky", "zelenina"),
    ("Sušené papriky (peperoni cruschi)", "zelenina"), ("Zelené fazuľky", "zelenina"),
    ("Divý fenikel", "zelenina"), ("Hríby", "zelenina"), ("Tekvica", "zelenina"),
    # strukoviny a obilniny
    ("Fazuľa", "strukoviny"), ("Cícer", "strukoviny"), ("Bôby", "strukoviny"),
    ("Pohánková múka", "obilniny"), ("Chlieb", "obilniny"), ("Strúhanka", "obilniny"),
    # mliečne a syry
    ("Parmezán", "mliecne"), ("Pecorino", "mliecne"), ("Ricotta", "mliecne"),
    ("Ricotta salata", "mliecne"), ("Caciocavallo", "mliecne"), ("Syr Casera", "mliecne"),
    ("Syr Fontina", "mliecne"), ("Maslo", "mliecne"), ("Smotana", "mliecne"),
    ("Mlieko", "mliecne"), ("Vajcia", "mliecne"),
    # korenie, bylinky, orechy, ostatné
    ("Bazalka", "korenie_byliny"), ("Petržlen", "korenie_byliny"), ("Šalvia", "korenie_byliny"),
    ("Škorica", "korenie_byliny"), ("Mäta", "korenie_byliny"), ("Bobkový list", "korenie_byliny"),
    ("Muškátový oriešok", "korenie_byliny"), ("Šafran", "korenie_byliny"),
    ("Čierne korenie", "korenie_byliny"), ("Čili", "korenie_byliny"),
    ("Píniové oriešky", "orechy"), ("Mandle", "orechy"), ("Hrozienka", "ostatne"),
    ("Olivy", "ostatne"), ("Kapary", "ostatne"), ("Hľuzovky (truffles)", "ostatne"),
    ("Olivový olej", "ostatne"), ("Biele víno", "ostatne"), ("Červené víno", "ostatne"),
    ("Cukor", "ostatne"), ("Gaštany", "ostatne"), ("Hrušky", "ostatne"), ("Tvaroh", "mliecne"),
]

ingredients_out = []
ingredient_id_by_name = {}
for name, category in INGREDIENTS:
    iid = slugify(name)
    ingredient_id_by_name[name] = iid
    ingredients_out.append({
        "id": iid,
        "nameSk": name,
        "category": category,
        "iconPath": f"assets/images/ingredients/{iid}.png",
    })

# ---------------------------------------------------------------------------
# 4. JEDLA / RECEPTY
# ---------------------------------------------------------------------------
# (nameIt, region_nameIt, shape_name, [ingredient names], description)
DISHES = [
    ("Tajarin al tartufo", "Piemonte", "Tajarin",
     ["Maslo", "Hľuzovky (truffles)", "Parmezán"],
     "Bohato vajecne rezance podavane jednoducho s maslom a strúhanými hľuzovkami."),
    ("Agnolotti del plin", "Piemonte", "Agnolotti del plin",
     ["Teľacie mäso", "Bravčové mäso", "Králičie mäso", "Maslo", "Šalvia"],
     "Male stipnute plnene cestoviny typicke pre juzny Piemont."),

    ("Fettuccine di castagne con verze e costine", "Valle d'Aosta", "Fettuccine di castagne",
     ["Kapusta", "Mrkva", "Zeler", "Bravčové mäso"],
     "Rustikalne horske jedlo so sladkastym gastanovym cestom a rebierkami."),
    ("Chnéffléne", "Valle d'Aosta", "Chnefflene",
     ["Maslo", "Cibuľa", "Speck"],
     "Alpske jedlo s francuzsko-svajciarskym vplyvom, s hnedym maslom a cibulou."),
    ("Favò", "Valle d'Aosta", "Maltagliati",
     ["Bôby", "Klobása", "Chlieb", "Slanina", "Syr Fontina"],
     "Husta polievka s bobmi, klobasou a syrom fontina."),

    ("Pizzoccheri", "Lombardia", "Pizzoccheri",
     ["Pohánková múka", "Zemiaky", "Kapusta", "Maslo", "Syr Casera"],
     "Pohankove rezance s zemiakmi, kapustou a maslom, typicke pre Valtellinu."),
    ("Casoncelli", "Lombardia", "Casoncelli",
     ["Bravčové mäso", "Maslo", "Šalvia", "Slanina"],
     "Plnene cestoviny typu ravioli plnene zvyskami peceneho masa."),

    ("Canederli", "Trentino-Alto Adige", "Canederli",
     ["Chlieb", "Mlieko", "Vajcia", "Speck", "Syr Fontina"],
     "Chlebove knedlicky podavane vo vyvare alebo s maslom a salviou."),
    ("Spätzle", "Trentino-Alto Adige", "Spatzle",
     ["Vajcia", "Maslo"],
     "Drobne haluskovite cestoviny podavane so zverinovym ragu alebo v polievke."),

    ("Bigoli in salsa", "Veneto", "Bigoli",
     ["Cibuľa", "Biele víno", "Sardinky"],
     "Hrube celozrnne bigoli s cibulovo-sardelovou omackou."),
    ("Bigoli s kačacím ragú", "Veneto", "Bigoli",
     ["Kačacie mäso", "Paradajky"],
     "Bigoli s bohatym kacacim ragu."),

    ("Cjarsons", "Friuli-Venezia Giulia", "Cjarsons",
     ["Zemiaky", "Tvaroh", "Hrušky", "Škorica", "Maslo"],
     "Polmesiacikove ravioli so sladko-slanou plnkou, typicke pre Friuli."),
    ("Tekvicové gnocchi", "Friuli-Venezia Giulia", "Gnocchi",
     ["Tekvica", "Maslo", "Šalvia"],
     "Halusky z tekvice podavane s maslom a salviou."),

    ("Trofie al pesto", "Liguria", "Trofie",
     ["Bazalka", "Olivový olej", "Zemiaky", "Zelené fazuľky", "Parmezán", "Píniové oriešky", "Cesnak"],
     "Krutene cestoviny s klasickym janovskym pestom, zemiakmi a fazulkami."),
    ("Trenette al pesto", "Liguria", "Trenette",
     ["Bazalka", "Olivový olej", "Parmezán", "Píniové oriešky", "Cesnak"],
     "Ploche uzke rezance s janovskym pestom."),

    ("Tagliatelle alla Bolognese", "Emilia-Romagna", "Tagliatelle",
     ["Mleté mäso", "Mrkva", "Cibuľa", "Zeler", "Paradajky", "Červené víno"],
     "Vajecne rezance s klasickym bolonskym ragu."),
    ("Tortellini in brodo", "Emilia-Romagna", "Tortellini",
     ["Bravčové mäso", "Prosciutto", "Mortadela", "Parmezán", "Muškátový oriešok"],
     "Plnene prstencove cestoviny podavane vo vyvare."),
    ("Lasagne al forno", "Emilia-Romagna", "Lasagne",
     ["Mleté mäso", "Paradajky", "Maslo", "Mlieko", "Parmezán"],
     "Vrstvene zapekane cestoviny s bolonskym ragu a besamelom."),

    ("Pici all'aglione", "Toscana", "Pici",
     ["Cesnak", "Olivový olej", "Paradajky"],
     "Hrube rucne valcovane spagety s cesnakovo-paradajkovou omackou."),
    ("Pappardelle al cinghiale", "Toscana", "Pappardelle",
     ["Diviačie mäso", "Paradajky", "Červené víno"],
     "Siroke rezance s bohatym ragu z diviaciny."),

    ("Strangozzi alla Norcina", "Umbria", "Strangozzi",
     ["Klobása", "Smotana", "Pecorino", "Hľuzovky (truffles)"],
     "Rezance s klobasou z Norcie, smotanou a hluzovkami."),
    ("Umbricelli all'aglione", "Umbria", "Umbricelli",
     ["Cesnak", "Paradajky", "Čili"],
     "Hrube rucne robene spagety s pikantnou cesnakovo-paradajkovou omackou."),

    ("Vincisgrassi", "Marche", "Vincisgrassi",
     ["Kačacie mäso", "Králičie mäso", "Bravčové mäso", "Vnútornosti", "Parmezán"],
     "Vrstvene cestoviny typu lasagne s bohatym mäsovym ragu."),
    ("Tagliolini in brodo (sladké)", "Marche", "Tagliolini",
     ["Mlieko", "Cukor", "Vajcia"],
     "Netradicna sladka verzia tagliolini podavana na Nanebovstupenie."),

    ("Spaghetti alla Carbonara", "Lazio", "Spaghetti",
     ["Vajcia", "Guanciale", "Pecorino", "Čierne korenie"],
     "Klasicke rimske spagety s vajcom, guanciale a pecorinom."),
    ("Bucatini all'Amatriciana", "Lazio", "Bucatini",
     ["Guanciale", "Paradajky", "Pecorino", "Čili"],
     "Bucatini s paradajkovou omackou, guanciale a chilli."),
    ("Cacio e pepe", "Lazio", "Tonnarelli",
     ["Pecorino", "Čierne korenie"],
     "Minimalisticke jedlo z pecorina a cierneho korenia."),

    ("Spaghetti alla chitarra", "Abruzzo", "Spaghetti alla chitarra",
     ["Jahňacie mäso", "Bravčové mäso", "Hovädzie mäso", "Paradajky"],
     "Hranate spagety s bohatym mäsovym ragu."),
    ("Sagne e fagioli", "Abruzzo", "Sagne",
     ["Fazuľa", "Paradajky", "Mrkva", "Zeler"],
     "Husty pokrm z fazule a kratkych tagliatelle."),

    ("Cavatelli al sugo", "Molise", "Cavatelli",
     ["Klobása", "Brokolica", "Pecorino"],
     "Cavatelli s klobasou alebo brokolicou a pecorinom."),

    ("Spaghetti alle vongole", "Campania", "Spaghetti",
     ["Mušle vongole", "Cesnak", "Čili", "Biele víno", "Petržlen"],
     "Spagety s morskymi mislami vongole, cesnakom a bielym vinom."),
    ("Ziti alla genovese", "Campania", "Ziti",
     ["Hovädzie mäso", "Cibuľa"],
     "Ziti s dlho dusenou cibulovo-hovadzou omackou 'genovese'."),
    ("Spaghetti alla puttanesca", "Campania", "Spaghetti",
     ["Ančovičky", "Olivy", "Kapary", "Paradajky", "Cesnak"],
     "Pikantne spagety s ancovickami, olivami a kapracami."),
    ("Paccheri ai frutti di mare", "Campania", "Paccheri",
     ["Morské plody (mix)", "Paradajky", "Cesnak"],
     "Velke rurkovite cestoviny s moraskymi plodmi."),

    ("Orecchiette alle cime di rapa", "Puglia", "Orecchiette",
     ["Kel siaty (cime di rapa)", "Cesnak", "Ančovičky", "Pecorino"],
     "Cestoviny v tvare usok s kelom siatym a ancovickami."),
    ("Ciceri e tria", "Puglia", "Tria",
     ["Cícer", "Paradajky", "Mrkva", "Bobkový list"],
     "Cestoviny s cicerom, z casti vyprazane, z casti varene."),

    ("Strascinati con mollica e peperoni cruschi", "Basilicata", "Strascinati",
     ["Sušené papriky (peperoni cruschi)", "Strúhanka", "Cesnak"],
     "Cestoviny s chrumkavymi susenymi paprikami a strúhankou."),
    ("Ravioli alla potentina", "Basilicata", "Ravioli",
     ["Šunka", "Petržlen", "Ricotta", "Jahňacie mäso"],
     "Plnene ravioli s ovcim masovym ragu."),

    ("Fileja alla Silana", "Calabria", "Fileja",
     ["Hríby", "Klobása", "Paradajky", "Guanciale", "Caciocavallo", "Pecorino"],
     "Dlhe krutene cestoviny s hribami a klobasou z oblasti Sila."),
    ("Rigatoni alla Silana", "Calabria", "Rigatoni",
     ["Nduja (pikantná klobása)", "Čili", "Paradajky"],
     "Rigatoni s pikantnou klobasou nduja."),

    ("Pasta alla Norma", "Sicilia", "Rigatoni",
     ["Baklažán", "Paradajky", "Ricotta salata", "Bazalka"],
     "Cestoviny s vyprazanym baklazanom, paradajkovou omackou a ricottou salata."),
    ("Busiate al pesto trapanese", "Sicilia", "Busiate",
     ["Paradajky", "Mandle", "Cesnak", "Bazalka"],
     "Krutene cestoviny s trapanskym pestom z mandli a paradajok."),
    ("Pasta con le sarde", "Sicilia", "Bucatini",
     ["Sardinky", "Divý fenikel", "Hrozienka", "Píniové oriešky", "Šafran"],
     "Bucatini so sardinkami, divym feniklom a safranom."),

    ("Malloreddus alla Campidanese", "Sardegna", "Malloreddus",
     ["Šafran", "Paradajky", "Klobása", "Pecorino"],
     "Drobne ryhovane gnocchetti so safranovo-paradajkovou omackou a klobasou."),
    ("Fregola con la bottarga", "Sardegna", "Fregola",
     ["Bottarga (rybacia ikra)", "Cesnak", "Petržlen", "Olivový olej"],
     "Sardinske pripekane gulocky z cesta so susenou rybacou ikrou."),
    ("Culurgiones", "Sardegna", "Culurgiones",
     ["Zemiaky", "Mäta", "Cesnak", "Pecorino"],
     "Plnene cestoviny podobne knedlickam, typicke pre Sardiniu."),
]

dishes_out = []
seen_ids = set()
for name_it, region_it, shape_name, ingredient_names, description in DISHES:
    did = slugify(name_it)
    if did in seen_ids:
        did = f"{did}-2"
    seen_ids.add(did)

    missing = []
    if region_it not in region_id_by_it:
        missing.append(f"region '{region_it}'")
    if shape_name not in shape_id_by_name:
        missing.append(f"shape '{shape_name}'")
    for ing in ingredient_names:
        if ing not in ingredient_id_by_name:
            missing.append(f"ingredient '{ing}'")
    if missing:
        raise SystemExit(f"CHYBAJUCA REFERENCIA pre jedlo '{name_it}': {', '.join(missing)}")

    dishes_out.append({
        "id": did,
        "nameIt": name_it,
        "nameSk": None,
        "regionId": region_id_by_it[region_it],
        "pastaShapeId": shape_id_by_name[shape_name],
        "keyIngredientIds": [ingredient_id_by_name[i] for i in ingredient_names],
        "description": description,
        "recipeSteps": [],
        "prepTimeMinutes": None,
        "cookTimeMinutes": None,
        "servings": None,
        "difficulty": None,
        "imagePath": f"assets/images/dishes/{did}.jpg",
    })

# ---------------------------------------------------------------------------
# ULOZENIE
# ---------------------------------------------------------------------------
OUT_DIR.mkdir(parents=True, exist_ok=True)


def dump(name, data):
    path = OUT_DIR / name
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{name}: {len(data)} zaznamov -> {path}")


dump("regions.json", regions_out)
dump("pasta_shapes.json", shapes_out)
dump("ingredients.json", ingredients_out)
dump("dishes.json", dishes_out)
