#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generuje normalizovane JSON datove subory (regions, pasta_shapes, ingredients, dishes)
pre appku "Talianske cestoviny" podla dohodnutej datovej schemy.

Spustenie: python3 build_data.py
Vystup: ./assets/data/regions.json, pasta_shapes.json, ingredients.json, dishes.json
"""
import json
import re
import unicodedata
from pathlib import Path

OUT_DIR = Path(__file__).parent / "assets" / "data"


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
# Kazde jedlo je dict s klucmi:
#   nameIt, region, shape, ingredients, description,
#   recipeSteps, prepTimeMinutes, cookTimeMinutes, servings, difficulty
#   (difficulty je jedno z: "lahke", "stredne", "narocne")
DISHES = [
    {
        "nameIt": "Tajarin al tartufo", "region": "Piemonte", "shape": "Tajarin",
        "youtubeVideoId": "fhRJ61cNd28",
        "ingredients": ["Maslo", "Hľuzovky (truffles)", "Parmezán"],
        "description": "Bohato vajecne rezance podavane jednoducho s maslom a strúhanými hľuzovkami.",
        "recipeSteps": [
            "Z múky a väčšieho počtu žĺtkov vypracujte tuhé cesto, zabaľte ho a nechajte 30 minút odpočívať.",
            "Cesto tenko vyvaľkajte (ideálne strojčekom na cestoviny) a nakrájajte na úzke rezance tajarin.",
            "Uvarte v hojne osolenej vode 2 – 3 minúty, kým rezance nevyplávajú na hladinu.",
            "Scedené rezance premiešajte s rozpusteným maslom priamo na panvici.",
            "Podávajte ihneď s hoblinkami čerstvých hľuzoviek a strúhaným parmezánom.",
        ],
        "prepTimeMinutes": 25, "cookTimeMinutes": 5, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Agnolotti del plin", "region": "Piemonte", "shape": "Agnolotti del plin",
        "youtubeVideoId": "05WbyRIdIaU",
        "ingredients": ["Teľacie mäso", "Bravčové mäso", "Králičie mäso", "Maslo", "Šalvia"],
        "description": "Male stipnute plnene cestoviny typicke pre juzny Piemont.",
        "recipeSteps": [
            "Upečte teľacie, bravčové a králičie mäso dosucha, potom ho jemne pomelte s maslom a šalviou na plnku.",
            "Z múky a vajec pripravte hladké cesto na cestoviny a nechajte ho odpočinúť.",
            "Cesto tenko vyvaľkajte, na pásy naneste malé kôpky plnky a preložte.",
            "Cesto medzi plnkou 'uštipnite' (plin) a poprerezávajte na malé vankúšiky.",
            "Krátko uvarte v osolenej vode a podávajte s rozpusteným maslom a šalviou.",
        ],
        "prepTimeMinutes": 60, "cookTimeMinutes": 5, "servings": 4, "difficulty": "narocne",
    },
    {
        "nameIt": "Fettuccine di castagne con verze e costine", "region": "Valle d'Aosta",
        "shape": "Fettuccine di castagne",
        "youtubeVideoId": "VMTEpNRD9t8",
        "ingredients": ["Kapusta", "Mrkva", "Zeler", "Bravčové mäso"],
        "description": "Rustikalne horske jedlo so sladkastym gastanovym cestom a rebierkami.",
        "recipeSteps": [
            "Rebierka opečte dozlata a potom pomaly duste s mrkvou, zelerom a kapustou do mäkka.",
            "Z gaštanovej a pšeničnej múky pripravte cesto a nakrájajte na fettuccine.",
            "Cestoviny uvarte v osolenej vode do mäkka.",
            "Scedené fettuccine premiešajte s dusenou zeleninou a šťavou z rebierok.",
            "Podávajte horúce, rebierka pridajte navrch.",
        ],
        "prepTimeMinutes": 30, "cookTimeMinutes": 90, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Chnéffléne", "region": "Valle d'Aosta", "shape": "Chnefflene",
        "youtubeVideoId": "dc7anDq2xbw",
        "ingredients": ["Maslo", "Cibuľa", "Speck"],
        "description": "Alpske jedlo s francuzsko-svajciarskym vplyvom, s hnedym maslom a cibulou.",
        "recipeSteps": [
            "Z múky, vajec a mlieka vymiešajte hladké riedke cesto.",
            "Cesto po malých kúskoch preškrabávajte do vriacej osolenej vody, kým nevyplávajú na povrch.",
            "Na masle opražte nadrobno pokrájanú cibuľu a speck dozlata.",
            "Scedené haluštičky premiešajte s opraženou cibuľou a speckom v hnedom masle.",
            "Podávajte hneď, posypané strúhaným syrom.",
        ],
        "prepTimeMinutes": 20, "cookTimeMinutes": 20, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Favò", "region": "Valle d'Aosta", "shape": "Maltagliati",
        "youtubeVideoId": "Uiyyfi4wHGY",
        "ingredients": ["Bôby", "Klobása", "Chlieb", "Slanina", "Syr Fontina"],
        "description": "Husta polievka s bobmi, klobasou a syrom fontina.",
        "recipeSteps": [
            "Namočené bôby uvarte do mäkka spolu s klobásou a slaninou.",
            "Pridajte nakrájaný chlieb a syr fontina, aby polievka zhustla.",
            "Za stáleho miešania duste na miernom ohni, kým sa chlieb nerozvarí.",
            "Dochuťte a nechajte chvíľu odstáť pred podávaním.",
            "Podávajte horúce v hlbokom tanieri s kúskom klobásy navrch.",
        ],
        "prepTimeMinutes": 20, "cookTimeMinutes": 60, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Pizzoccheri", "region": "Lombardia", "shape": "Pizzoccheri",
        "youtubeVideoId": "8ll_bzya8k8",
        "ingredients": ["Pohánková múka", "Zemiaky", "Kapusta", "Maslo", "Syr Casera"],
        "description": "Pohankove rezance s zemiakmi, kapustou a maslom, typicke pre Valtellinu.",
        "recipeSteps": [
            "Zemiaky a kapustu nakrájajte na kúsky a uvarte spolu s pohánkovými rezancami v osolenej vode.",
            "Scedenú zmes vrstvite do zapekacej misy so syrom Casera.",
            "Na masle opražte cesnak a šalviu dozlata.",
            "Poliate horúcim maslom a premiešajte, kým sa syr nerozpustí.",
            "Podávajte ihneď, posypané parmezánom.",
        ],
        "prepTimeMinutes": 20, "cookTimeMinutes": 20, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Casoncelli", "region": "Lombardia", "shape": "Casoncelli",
        "youtubeVideoId": "G7A3heX-f7c",
        "ingredients": ["Bravčové mäso", "Maslo", "Šalvia", "Slanina"],
        "description": "Plnene cestoviny typu ravioli plnene zvyskami peceneho masa.",
        "recipeSteps": [
            "Zvyšky pečeného mäsa pomelte spolu so slaninou a strúhankou na plnku.",
            "Z múky a vajec vypracujte cesto na cestoviny, nechajte odpočinúť.",
            "Cesto tenko vyvaľkajte, vykrajujte krúžky, naplňte a preložte na polmesiačiky.",
            "Uvarte v osolenej vode do mäkka.",
            "Podávajte s rozpusteným maslom, slaninou a šalviou.",
        ],
        "prepTimeMinutes": 60, "cookTimeMinutes": 8, "servings": 4, "difficulty": "narocne",
    },
    {
        "nameIt": "Canederli", "region": "Trentino-Alto Adige", "shape": "Canederli",
        "youtubeVideoId": "Vpie9p3PJWw",
        "ingredients": ["Chlieb", "Mlieko", "Vajcia", "Speck", "Syr Fontina"],
        "description": "Chlebove knedlicky podavane vo vyvare alebo s maslom a salviou.",
        "recipeSteps": [
            "Nakrájaný chlieb zalejte teplým mliekom a nechajte napučať.",
            "Pridajte vajcia, speck, syr fontina a trochu múky, aby cesto držalo tvar.",
            "Vytvarujte guľky a uvarte vo vývare alebo osolenej vode 15 – 20 minút.",
            "Scedené knedličky podávajte vo vývare, alebo prelejte rozpusteným maslom so šalviou.",
        ],
        "prepTimeMinutes": 20, "cookTimeMinutes": 20, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Spätzle", "region": "Trentino-Alto Adige", "shape": "Spatzle",
        "youtubeVideoId": "MzCtVa02kNU",
        "ingredients": ["Vajcia", "Maslo"],
        "description": "Drobne haluskovite cestoviny podavane so zverinovym ragu alebo v polievke.",
        "recipeSteps": [
            "Z múky, vajec a trošky vody vymiešajte hladké husté cesto.",
            "Cesto pretlačte cez strúhadlo na spätzle priamo do vriacej osolenej vody.",
            "Uvarte, kým haluštičky nevyplávajú na povrch, potom scedťe.",
            "Podávajte s rozpusteným maslom, alebo prelejte zverinovým ragú.",
        ],
        "prepTimeMinutes": 15, "cookTimeMinutes": 10, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Bigoli in salsa", "region": "Veneto", "shape": "Bigoli",
        "youtubeVideoId": "y3GzYQIrGgI",
        "ingredients": ["Cibuľa", "Biele víno", "Sardinky"],
        "description": "Hrube celozrnne bigoli s cibulovo-sardelovou omackou.",
        "recipeSteps": [
            "Cibuľu nakrájajte najemno a pomaly duste na oleji do sklovita.",
            "Pridajte rozvarené sardinky a biele víno, dochuťte a nechajte prevariť.",
            "Hrubé bigoli uvarte v osolenej vode do mäkka.",
            "Scedené bigoli premiešajte priamo v panvici s cibuľovo-sardelovou omáčkou.",
        ],
        "prepTimeMinutes": 15, "cookTimeMinutes": 20, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Bigoli s kačacím ragú", "region": "Veneto", "shape": "Bigoli",
        "youtubeVideoId": "HeuAq5yAkpI",
        "ingredients": ["Kačacie mäso", "Paradajky"],
        "description": "Bigoli s bohatym kacacim ragu.",
        "recipeSteps": [
            "Kačacie mäso opečte dozlata a potom pomaly duste s paradajkami niekoľko hodín do mäkka.",
            "Mäso vyberte, odkostite a vráťte späť do omáčky rozdrobené.",
            "Hrubé bigoli uvarte v osolenej vode.",
            "Scedené cestoviny premiešajte s kačacím ragú a podávajte horúce.",
        ],
        "prepTimeMinutes": 20, "cookTimeMinutes": 90, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Cjarsons", "region": "Friuli-Venezia Giulia", "shape": "Cjarsons",
        "youtubeVideoId": "RUpWHelVh9w",
        "ingredients": ["Zemiaky", "Tvaroh", "Hrušky", "Škorica", "Maslo"],
        "description": "Polmesiacikove ravioli so sladko-slanou plnkou, typicke pre Friuli.",
        "recipeSteps": [
            "Zemiaky uvarte a rozmixujte s tvarohom, nasekanými hruškami a škoricou na sladko-slanú plnku.",
            "Z múky a vajec pripravte cesto, tenko vyvaľkajte a vykrajujte kolieska.",
            "Naplňte plnkou, preložte na polmesiačiky a dobre zatlačte okraje.",
            "Uvarte v osolenej vode do mäkka.",
            "Podávajte poliate rozpusteným maslom.",
        ],
        "prepTimeMinutes": 60, "cookTimeMinutes": 8, "servings": 4, "difficulty": "narocne",
    },
    {
        "nameIt": "Tekvicové gnocchi", "region": "Friuli-Venezia Giulia", "shape": "Gnocchi",
        "youtubeVideoId": "RURkr6LP9Hk",
        "ingredients": ["Tekvica", "Maslo", "Šalvia"],
        "description": "Halusky z tekvice podavane s maslom a salviou.",
        "recipeSteps": [
            "Tekvicu upečte a rozmixujte na pyré, zmiešajte s múkou na hladké cesto.",
            "Cesto vyvaľkajte na valčeky a nakrájajte na haluštičky.",
            "Uvarte v osolenej vode, kým nevyplávajú na povrch.",
            "Podávajte poliate rozpusteným maslom a šalviou.",
        ],
        "prepTimeMinutes": 40, "cookTimeMinutes": 5, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Trofie al pesto", "region": "Liguria", "shape": "Trofie",
        "youtubeVideoId": "vd8XYqoKKyA",
        "ingredients": ["Bazalka", "Olivový olej", "Zemiaky", "Zelené fazuľky", "Parmezán", "Píniové oriešky", "Cesnak"],
        "description": "Krutene cestoviny s klasickym janovskym pestom, zemiakmi a fazulkami.",
        "recipeSteps": [
            "Z múky a vody vypracujte cesto a rukou vytvarujte krútené trofie.",
            "Zemiaky a zelené fazuľky nakrájajte a pridajte do hrnca k cestovinám počas varenia.",
            "Bazalku, cesnak, píniové oriešky a olej rozotrite v mažiari alebo mixéri na pesto, primiešajte parmezán.",
            "Scedené cestoviny so zeleninou premiešajte s pestom.",
        ],
        "prepTimeMinutes": 20, "cookTimeMinutes": 15, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Trenette al pesto", "region": "Liguria", "shape": "Trenette",
        "youtubeVideoId": "yM3ejX8NDGI",
        "ingredients": ["Bazalka", "Olivový olej", "Parmezán", "Píniové oriešky", "Cesnak"],
        "description": "Ploche uzke rezance s janovskym pestom.",
        "recipeSteps": [
            "Bazalku, cesnak, píniové oriešky, olej a parmezán rozmixujte na hladké pesto.",
            "Trenette uvarte v osolenej vode podľa návodu.",
            "Scedené cestoviny premiešajte priamo s pestom, prípadne pridajte lyžicu vody z varenia.",
        ],
        "prepTimeMinutes": 15, "cookTimeMinutes": 10, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Tagliatelle alla Bolognese", "region": "Emilia-Romagna", "shape": "Tagliatelle",
        "youtubeVideoId": "KdQrtg4xUJU",
        "ingredients": ["Mleté mäso", "Mrkva", "Cibuľa", "Zeler", "Paradajky", "Červené víno"],
        "description": "Vajecne rezance s klasickym bolonskym ragu.",
        "recipeSteps": [
            "Na oleji opražte najemno pokrájanú mrkvu, cibuľu a zeler.",
            "Pridajte mleté mäso a opečte dozlata.",
            "Podlejte červeným vínom, nechajte odpariť, potom pridajte paradajky.",
            "Ragú pomaly duste na miernom ohni aspoň hodinu a pol.",
            "Uvarené tagliatelle premiešajte s ragú a podávajte posypané parmezánom.",
        ],
        "prepTimeMinutes": 25, "cookTimeMinutes": 120, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Tortellini in brodo", "region": "Emilia-Romagna", "shape": "Tortellini",
        "youtubeVideoId": "aHL0nPOyJKU",
        "ingredients": ["Bravčové mäso", "Prosciutto", "Mortadela", "Parmezán", "Muškátový oriešok"],
        "description": "Plnene prstencove cestoviny podavane vo vyvare.",
        "recipeSteps": [
            "Bravčové mäso, prosciutto a mortadelu pomelte spolu s parmezánom a muškátovým orieškom na plnku.",
            "Z múky a vajec pripravte cesto, tenko vyvaľkajte a nakrájajte na štvorčeky.",
            "Naplňte, preložte a stočte do tvaru tortellini.",
            "Uvarte krátko vo vriacom mäsovom vývare.",
            "Podávajte priamo vo vývare.",
        ],
        "prepTimeMinutes": 90, "cookTimeMinutes": 10, "servings": 4, "difficulty": "narocne",
    },
    {
        "nameIt": "Lasagne al forno", "region": "Emilia-Romagna", "shape": "Lasagne",
        "youtubeVideoId": "R4ikODA8A1s",
        "ingredients": ["Mleté mäso", "Paradajky", "Maslo", "Mlieko", "Parmezán"],
        "description": "Vrstvene zapekane cestoviny s bolonskym ragu a besamelom.",
        "recipeSteps": [
            "Pripravte bolonské ragú (mleté mäso, zelenina, paradajky) a nechajte ho pomaly dusiť.",
            "Z masla, múky a mlieka pripravte hladký béšamel.",
            "Uvarené alebo čerstvé plátky cestovín striedavo vrstvite s ragú, béšamelom a parmezánom.",
            "Zapekajte v rúre dozlata a do prevarenia.",
            "Pred krájaním nechajte niekoľko minút odstáť.",
        ],
        "prepTimeMinutes": 45, "cookTimeMinutes": 45, "servings": 6, "difficulty": "stredne",
    },
    {
        "nameIt": "Pici all'aglione", "region": "Toscana", "shape": "Pici",
        "youtubeVideoId": "YvaB7DWKBSY",
        "ingredients": ["Cesnak", "Olivový olej", "Paradajky"],
        "description": "Hrube rucne valcovane spagety s cesnakovo-paradajkovou omackou.",
        "recipeSteps": [
            "Z múky, vody a trošky oleja vypracujte tuhšie cesto bez vajec.",
            "Rukou vyvaľkajte hrubšie povrazce cesta (pici).",
            "Cesnak podusrte na oleji, pridajte paradajky a nechajte zhustnúť.",
            "Uvarené pici premiešajte s omáčkou a podávajte posypané syrom.",
        ],
        "prepTimeMinutes": 30, "cookTimeMinutes": 15, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Pappardelle al cinghiale", "region": "Toscana", "shape": "Pappardelle",
        "youtubeVideoId": "RB6bNNBRe4U",
        "ingredients": ["Diviačie mäso", "Paradajky", "Červené víno"],
        "description": "Siroke rezance s bohatym ragu z diviaciny.",
        "recipeSteps": [
            "Diviacinu marinujte cez noc v červenom víne s bylinkami.",
            "Mäso opečte dozlata a potom pomaly duste s paradajkami a marinádou niekoľko hodín.",
            "Mäso rozdrobte alebo nakrájajte na kúsky a vráťte do omáčky.",
            "Uvarené pappardelle premiešajte s ragú z diviny.",
        ],
        "prepTimeMinutes": 30, "cookTimeMinutes": 150, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Strangozzi alla Norcina", "region": "Umbria", "shape": "Strangozzi",
        "youtubeVideoId": "Scq6wqRLMys",
        "ingredients": ["Klobása", "Smotana", "Pecorino", "Hľuzovky (truffles)"],
        "description": "Rezance s klobasou z Norcie, smotanou a hluzovkami.",
        "recipeSteps": [
            "Klobásu z Norcie rozdrobte a opečte na panvici.",
            "Podlejte smotanou, pridajte strúhaný pecorino a nechajte zhustnúť.",
            "Strangozzi uvarte v osolenej vode.",
            "Premiešajte s omáčkou a navrch nastrúhajte čerstvé hľuzovky.",
        ],
        "prepTimeMinutes": 15, "cookTimeMinutes": 20, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Umbricelli all'aglione", "region": "Umbria", "shape": "Umbricelli",
        "ingredients": ["Cesnak", "Paradajky", "Čili"],
        "description": "Hrube rucne robene spagety s pikantnou cesnakovo-paradajkovou omackou.",
        "recipeSteps": [
            "Cesnak nakrájajte na plátky a podusrte na oleji spolu s čili.",
            "Pridajte paradajky a duste do zhustnutia omáčky.",
            "Hrubé umbricelli uvarte v osolenej vode.",
            "Scedené cestoviny premiešajte s pikantnou paradajkovo-cesnakovou omáčkou.",
        ],
        "prepTimeMinutes": 25, "cookTimeMinutes": 15, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Vincisgrassi", "region": "Marche", "shape": "Vincisgrassi",
        "youtubeVideoId": "Y1nM_TF9vTk",
        "ingredients": ["Kačacie mäso", "Králičie mäso", "Bravčové mäso", "Vnútornosti", "Parmezán"],
        "description": "Vrstvene cestoviny typu lasagne s bohatym mäsovym ragu.",
        "recipeSteps": [
            "Kačacie, králičie a bravčové mäso spolu s vnútornosťami pomaly duste do mäkka na bohaté ragú.",
            "Pripravte béšamel z masla, múky a mlieka.",
            "Plátky cestovín striedavo vrstvite s ragú, béšamelom a parmezánom.",
            "Zapekajte v rúre do zlatista.",
            "Pred porciovaním nechajte pár minút odstáť.",
        ],
        "prepTimeMinutes": 60, "cookTimeMinutes": 45, "servings": 6, "difficulty": "narocne",
    },
    {
        "nameIt": "Tagliolini in brodo (sladké)", "region": "Marche", "shape": "Tagliolini",
        "ingredients": ["Mlieko", "Cukor", "Vajcia"],
        "description": "Netradicna sladka verzia tagliolini podavana na Nanebovstupenie.",
        "recipeSteps": [
            "Z múky a vajec pripravte cesto, tenko vyvaľkajte a nakrájajte na tenké tagliolini.",
            "Vajcia, mlieko a cukor prešľahajte dohladka.",
            "Vo vriacom vývare krátko uvarte tagliolini.",
            "Vlejte vaječno-mliečnu zmes a jemne prehrievajte, kým nezhustne.",
        ],
        "prepTimeMinutes": 15, "cookTimeMinutes": 10, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Spaghetti alla Carbonara", "region": "Lazio", "shape": "Spaghetti",
        "youtubeVideoId": "_T6jkRvhlkk",
        "ingredients": ["Vajcia", "Guanciale", "Pecorino", "Čierne korenie"],
        "description": "Klasicke rimske spagety s vajcom, guanciale a pecorinom.",
        "recipeSteps": [
            "Guanciale nakrájajte na kocky a opečte dochrumkava bez oleja.",
            "Vajcia rozšľahajte so strúhaným pecorinom a hrubo mletým čiernym korením.",
            "Spaghetti uvarte v osolenej vode al dente.",
            "Scedené spaghetti premiešajte mimo ohňa s guanciale a vaječnou zmesou, kým nevznikne krémová omáčka.",
        ],
        "prepTimeMinutes": 15, "cookTimeMinutes": 15, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Bucatini all'Amatriciana", "region": "Lazio", "shape": "Bucatini",
        "youtubeVideoId": "NLQKrGHlP9o",
        "ingredients": ["Guanciale", "Paradajky", "Pecorino", "Čili"],
        "description": "Bucatini s paradajkovou omackou, guanciale a chilli.",
        "recipeSteps": [
            "Guanciale nakrájajte na kocky a opečte dochrumkava.",
            "Pridajte paradajky a čili, krátko preduste.",
            "Bucatini uvarte v osolenej vode.",
            "Premiešajte s omáčkou a podávajte posypané pecorinom.",
        ],
        "prepTimeMinutes": 15, "cookTimeMinutes": 25, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Cacio e pepe", "region": "Lazio", "shape": "Tonnarelli",
        "youtubeVideoId": "eUpzJs-k0Hg",
        "ingredients": ["Pecorino", "Čierne korenie"],
        "description": "Minimalisticke jedlo z pecorina a cierneho korenia.",
        "recipeSteps": [
            "Tonnarelli uvarte v menej osolenej vode, vodu z varenia si odložte.",
            "Čierne korenie nasucho opražte na panvici, kým nezavonia.",
            "Pecorino rozmiešajte s trochou vody z varenia na hladkú pastu.",
            "Scedené cestoviny mimo ohňa premiešajte s korením a syrovou pastou, kým nevznikne krémová omáčka.",
        ],
        "prepTimeMinutes": 5, "cookTimeMinutes": 12, "servings": 2, "difficulty": "stredne",
    },
    {
        "nameIt": "Spaghetti alla chitarra", "region": "Abruzzo", "shape": "Spaghetti alla chitarra",
        "youtubeVideoId": "ZdZEopWjGXI",
        "ingredients": ["Jahňacie mäso", "Bravčové mäso", "Hovädzie mäso", "Paradajky"],
        "description": "Hranate spagety s bohatym mäsovym ragu.",
        "recipeSteps": [
            "Cesto na cestoviny pretlačte cez strunovú 'gitaru' na hranaté spaghetti alla chitarra.",
            "Jahňacie, bravčové a hovädzie mäso opečte a pomaly duste s paradajkami do mäkka.",
            "Cestoviny uvarte v osolenej vode.",
            "Premiešajte s bohatým mäsovým ragú a podávajte posypané syrom.",
        ],
        "prepTimeMinutes": 30, "cookTimeMinutes": 90, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Sagne e fagioli", "region": "Abruzzo", "shape": "Sagne",
        "youtubeVideoId": "j67RP6FWgRE",
        "ingredients": ["Fazuľa", "Paradajky", "Mrkva", "Zeler"],
        "description": "Husty pokrm z fazule a kratkych tagliatelle.",
        "recipeSteps": [
            "Fazuľu uvarte do mäkka spolu s mrkvou a zelerom.",
            "Pridajte paradajky a nechajte poduste.",
            "Krátke tagliatelle (sagne) uvarte priamo v tejto zmesi do mäkka.",
            "Podávajte horúce ako hustú polievku.",
        ],
        "prepTimeMinutes": 20, "cookTimeMinutes": 60, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Cavatelli al sugo", "region": "Molise", "shape": "Cavatelli",
        "youtubeVideoId": "N3eILU5gZug",
        "ingredients": ["Klobása", "Brokolica", "Pecorino"],
        "description": "Cavatelli s klobasou alebo brokolicou a pecorinom.",
        "recipeSteps": [
            "Klobásu rozdrobte a opečte, prípadne pridajte brokolicu a krátko poduste.",
            "Cavatelli uvarte v osolenej vode do mäkka.",
            "Scedené cestoviny premiešajte s klobásou alebo brokolicou.",
            "Podávajte posypané strúhaným pecorinom.",
        ],
        "prepTimeMinutes": 10, "cookTimeMinutes": 20, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Spaghetti alle vongole", "region": "Campania", "shape": "Spaghetti",
        "youtubeVideoId": "3XZKqVpLBKA",
        "ingredients": ["Mušle vongole", "Cesnak", "Čili", "Biele víno", "Petržlen"],
        "description": "Spagety s morskymi mislami vongole, cesnakom a bielym vinom.",
        "recipeSteps": [
            "Mušle vongole nechajte pár hodín v slanej vode, aby sa zbavili piesku.",
            "Cesnak a čili opražte na oleji, pridajte mušle a podlejte bielym vínom.",
            "Mušle duste pod pokrievkou, kým sa neotvoria.",
            "Uvarené spaghetti premiešajte s mušľami a šťavou, posypte petržlenom.",
        ],
        "prepTimeMinutes": 20, "cookTimeMinutes": 15, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Ziti alla genovese", "region": "Campania", "shape": "Ziti",
        "youtubeVideoId": "1q5i5C35ISE",
        "ingredients": ["Hovädzie mäso", "Cibuľa"],
        "description": "Ziti s dlho dusenou cibulovo-hovadzou omackou 'genovese'.",
        "recipeSteps": [
            "Cibuľu nakrájajte najemno a spolu s hovädzím mäsom pomaly duste niekoľko hodín na miernom ohni, kým cibuľa úplne nezmäkne.",
            "Mäso vyberte, omáčku podľa potreby scedťe alebo nechajte hustú.",
            "Ziti uvarte v osolenej vode.",
            "Premiešajte s cibuľovo-mäsovou omáčkou a podávajte posypané syrom.",
        ],
        "prepTimeMinutes": 20, "cookTimeMinutes": 180, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Spaghetti alla puttanesca", "region": "Campania", "shape": "Spaghetti",
        "youtubeVideoId": "7lYHs90pq3c",
        "ingredients": ["Ančovičky", "Olivy", "Kapary", "Paradajky", "Cesnak"],
        "description": "Pikantne spagety s ancovickami, olivami a kapracami.",
        "recipeSteps": [
            "Cesnak opražte na oleji, pridajte ančovičky a nechajte sa rozpustiť.",
            "Pridajte paradajky, olivy a kapary, krátko preduste.",
            "Spaghetti uvarte v osolenej vode.",
            "Premiešajte s pikantnou omáčkou a podávajte ihneď.",
        ],
        "prepTimeMinutes": 10, "cookTimeMinutes": 20, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Paccheri ai frutti di mare", "region": "Campania", "shape": "Paccheri",
        "youtubeVideoId": "y7ROGdhxkh8",
        "ingredients": ["Morské plody (mix)", "Paradajky", "Cesnak"],
        "description": "Velke rurkovite cestoviny s moraskymi plodmi.",
        "recipeSteps": [
            "Cesnak opražte na oleji, pridajte morské plody a krátko opečte.",
            "Podlejte paradajkami a nechajte krátko poduste.",
            "Paccheri uvarte v osolenej vode al dente.",
            "Premiešajte s morskými plodmi a podávajte s petržlenom.",
        ],
        "prepTimeMinutes": 20, "cookTimeMinutes": 20, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Orecchiette alle cime di rapa", "region": "Puglia", "shape": "Orecchiette",
        "youtubeVideoId": "FGCjgU1JSrs",
        "ingredients": ["Kel siaty (cime di rapa)", "Cesnak", "Ančovičky", "Pecorino"],
        "description": "Cestoviny v tvare usok s kelom siatym a ancovickami.",
        "recipeSteps": [
            "Kel siaty (cime di rapa) očistite a nakrájajte.",
            "Cesnak a ančovičky opražte na oleji, pridajte kel a poduste do mäkka.",
            "Orecchiette uvarte v tej istej vode ako kel.",
            "Scedené cestoviny premiešajte so zeleninou a podávajte posypané pecorinom.",
        ],
        "prepTimeMinutes": 15, "cookTimeMinutes": 15, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Ciceri e tria", "region": "Puglia", "shape": "Tria",
        "youtubeVideoId": "-_IOpaGIpxI",
        "ingredients": ["Cícer", "Paradajky", "Mrkva", "Bobkový list"],
        "description": "Cestoviny s cicerom, z casti vyprazane, z casti varene.",
        "recipeSteps": [
            "Cícer namočte a uvarte do mäkka s bobkovým listom.",
            "Časť cestovín (tria) osmažte na oleji dochrumkava.",
            "Zvyšné cestoviny uvarte klasicky vo vode.",
            "Uvarené a vyprážané cestoviny zmiešajte s cícerom a paradajkami.",
        ],
        "prepTimeMinutes": 25, "cookTimeMinutes": 30, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Strascinati con mollica e peperoni cruschi", "region": "Basilicata", "shape": "Strascinati",
        "youtubeVideoId": "N76SzAJCFD0",
        "ingredients": ["Sušené papriky (peperoni cruschi)", "Strúhanka", "Cesnak"],
        "description": "Cestoviny s chrumkavymi susenymi paprikami a strúhankou.",
        "recipeSteps": [
            "Strúhanku opražte na oleji do zlatista a chrumkava.",
            "Sušené papriky krátko osmažte na horúcom oleji, kým nezhrubnú.",
            "Strascinati uvarte v osolenej vode.",
            "Premiešajte s cesnakom, strúhankou a chrumkavými paprikami.",
        ],
        "prepTimeMinutes": 15, "cookTimeMinutes": 15, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Ravioli alla potentina", "region": "Basilicata", "shape": "Ravioli",
        "ingredients": ["Šunka", "Petržlen", "Ricotta", "Jahňacie mäso"],
        "description": "Plnene ravioli s ovcim masovym ragu.",
        "recipeSteps": [
            "Jahňacie mäso pomaly duste do mäkka a rozdrobte na ragú.",
            "Šunku, petržlen a ricottu zmiešajte na plnku.",
            "Z cesta vykrajujte kolieska, naplňte a preložte na ravioli.",
            "Uvarte v osolenej vode a podávajte poliate jahňacím ragú.",
        ],
        "prepTimeMinutes": 60, "cookTimeMinutes": 8, "servings": 4, "difficulty": "narocne",
    },
    {
        "nameIt": "Fileja alla Silana", "region": "Calabria", "shape": "Fileja",
        "youtubeVideoId": "BDrsOncuhjM",
        "ingredients": ["Hríby", "Klobása", "Paradajky", "Guanciale", "Caciocavallo", "Pecorino"],
        "description": "Dlhe krutene cestoviny s hribami a klobasou z oblasti Sila.",
        "recipeSteps": [
            "Cesto rukou zatočte okolo tenkej ihlice na typický tvar fileja.",
            "Hríby a klobásu opražte na oleji, pridajte paradajky a guanciale.",
            "Cestoviny uvarte v osolenej vode.",
            "Premiešajte s omáčkou a posypte caciocavallo a pecorinom.",
        ],
        "prepTimeMinutes": 25, "cookTimeMinutes": 30, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Rigatoni alla Silana", "region": "Calabria", "shape": "Rigatoni",
        "youtubeVideoId": "t5qWEGcLu8A",
        "ingredients": ["Nduja (pikantná klobása)", "Čili", "Paradajky"],
        "description": "Rigatoni s pikantnou klobasou nduja.",
        "recipeSteps": [
            "Nduju rozpustite na panvici s trochou oleja.",
            "Pridajte paradajky a čili, krátko preduste.",
            "Rigatoni uvarte v osolenej vode.",
            "Premiešajte s pikantnou omáčkou a podávajte horúce.",
        ],
        "prepTimeMinutes": 10, "cookTimeMinutes": 20, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Pasta alla Norma", "region": "Sicilia", "shape": "Rigatoni",
        "youtubeVideoId": "eRBqVJqAtJE",
        "ingredients": ["Baklažán", "Paradajky", "Ricotta salata", "Bazalka"],
        "description": "Cestoviny s vyprazanym baklazanom, paradajkovou omackou a ricottou salata.",
        "recipeSteps": [
            "Baklažán nakrájajte na kocky, osoľte a nechajte odstáť, potom osmažte dozlata.",
            "Pripravte jednoduchú paradajkovú omáčku s cesnakom a bazalkou.",
            "Rigatoni uvarte v osolenej vode.",
            "Premiešajte s paradajkovou omáčkou a vyprážaným baklažánom, posypte ricottou salata.",
        ],
        "prepTimeMinutes": 25, "cookTimeMinutes": 30, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Busiate al pesto trapanese", "region": "Sicilia", "shape": "Busiate",
        "youtubeVideoId": "wQAjMYoUmDQ",
        "ingredients": ["Paradajky", "Mandle", "Cesnak", "Bazalka"],
        "description": "Krutene cestoviny s trapanskym pestom z mandli a paradajok.",
        "recipeSteps": [
            "Paradajky, mandle, cesnak a bazalku rozmixujte na hrubšie trapanské pesto.",
            "Busiate uvarte v osolenej vode al dente.",
            "Scedené cestoviny premiešajte priamo s pestom, podľa potreby zrieďte vodou z varenia.",
        ],
        "prepTimeMinutes": 20, "cookTimeMinutes": 10, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Pasta con le sarde", "region": "Sicilia", "shape": "Bucatini",
        "youtubeVideoId": "cl1WFuQ_t84",
        "ingredients": ["Sardinky", "Divý fenikel", "Hrozienka", "Píniové oriešky", "Šafran"],
        "description": "Bucatini so sardinkami, divym feniklom a safranom.",
        "recipeSteps": [
            "Divý fenikel uvarte v osolenej vode, vodu si odložte.",
            "Na oleji opražte cibuľu, pridajte sardinky, hrozienka, píniové oriešky a šafran.",
            "Bucatini uvarte vo vode od fenikla.",
            "Premiešajte cestoviny so sardinkovou omáčkou a fenikelom.",
        ],
        "prepTimeMinutes": 30, "cookTimeMinutes": 30, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Malloreddus alla Campidanese", "region": "Sardegna", "shape": "Malloreddus",
        "youtubeVideoId": "e5U-HBKZN7o",
        "ingredients": ["Šafran", "Paradajky", "Klobása", "Pecorino"],
        "description": "Drobne ryhovane gnocchetti so safranovo-paradajkovou omackou a klobasou.",
        "recipeSteps": [
            "Klobásu rozdrobte a opečte na oleji.",
            "Pridajte paradajky a šafran, nechajte zhustnúť.",
            "Malloreddus uvarte v osolenej vode.",
            "Premiešajte s omáčkou a posypte strúhaným pecorinom.",
        ],
        "prepTimeMinutes": 15, "cookTimeMinutes": 30, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Fregola con la bottarga", "region": "Sardegna", "shape": "Fregola",
        "youtubeVideoId": "ol_AMSa0Ofs",
        "ingredients": ["Bottarga (rybacia ikra)", "Cesnak", "Petržlen", "Olivový olej"],
        "description": "Sardinske pripekane gulocky z cesta so susenou rybacou ikrou.",
        "recipeSteps": [
            "Fregolu opražte nasucho v panvici, kým mierne nezhnedne.",
            "Podlejte vývarom a duste ako rizoto, kým nezmäkne.",
            "Pridajte cesnak, petržlen a olivový olej.",
            "Pred podávaním navrch nastrúhajte bottargu.",
        ],
        "prepTimeMinutes": 15, "cookTimeMinutes": 15, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Culurgiones", "region": "Sardegna", "shape": "Culurgiones",
        "youtubeVideoId": "12y5MSZOfpQ",
        "ingredients": ["Zemiaky", "Mäta", "Cesnak", "Pecorino"],
        "description": "Plnene cestoviny podobne knedlickam, typicke pre Sardiniu.",
        "recipeSteps": [
            "Zemiaky uvarte, rozpučte a zmiešajte s mätou, cesnakom a pecorinom na plnku.",
            "Z múky a vody pripravte cesto, tenko vyvaľkajte a vykrajujte kolieska.",
            "Naplňte plnkou a rukou zaštipujte do tvaru klasu.",
            "Uvarte v osolenej vode a podávajte poliate rozpusteným maslom alebo paradajkovou omáčkou.",
        ],
        "prepTimeMinutes": 60, "cookTimeMinutes": 15, "servings": 4, "difficulty": "narocne",
    },
]

dishes_out = []
seen_ids = set()
for dish in DISHES:
    name_it = dish["nameIt"]
    region_it = dish["region"]
    shape_name = dish["shape"]
    ingredient_names = dish["ingredients"]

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
        "description": dish["description"],
        "recipeSteps": dish["recipeSteps"],
        "prepTimeMinutes": dish["prepTimeMinutes"],
        "cookTimeMinutes": dish["cookTimeMinutes"],
        "servings": dish["servings"],
        "difficulty": dish["difficulty"],
        "imagePath": f"assets/images/dishes/{did}.jpg",
        "youtubeVideoId": dish.get("youtubeVideoId"),
    })

# ---------------------------------------------------------------------------
# ULOZENIE
# ---------------------------------------------------------------------------
OUT_DIR.mkdir(parents=True, exist_ok=True)


def dump(name, data):
    path = OUT_DIR / name
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
    print(f"{name}: {len(data)} zaznamov -> {path}")


dump("regions.json", regions_out)
dump("pasta_shapes.json", shapes_out)
dump("ingredients.json", ingredients_out)
dump("dishes.json", dishes_out)
