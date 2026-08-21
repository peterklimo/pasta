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

# (nazov, kategoria, popis, zlozenie cesta)
PASTA_SHAPES = [
    ("Tajarin", "cerstve", "Tenke vajecne rezance z Piemontu, bohate na zltka.",
     "Hladká pšeničná múka a veľký podiel vaječných žĺtkov."),
    ("Agnolotti del plin", "plnene", "Male stipnute plnene vrecuska z juzneho Piemontu.",
     "Vaječné cesto (múka a vajcia) plnené zvyškami pečeného mäsa."),
    ("Fettuccine di castagne", "cerstve", "Rezance z gastanoveho cesta, typicke pre Valle d'Aosta.",
     "Gaštanová múka, pšeničná múka a vajcia."),
    ("Chnefflene", "halusky_knedle", "Drobne haluskovite cestoviny alpskeho typu.",
     "Hladká múka, vajcia a mlieko - riedke haluškové cesto."),
    ("Maltagliati", "cerstve", "Nepravidelne narezane kusky plocheho cesta do polievok.",
     "Vaječné cesto (múka a vajcia), nepravidelne narezané."),
    ("Pizzoccheri", "cerstve", "Pohankove rezance z oblasti Valtelliny (Lombardsko).",
     "Pohánková múka, pšeničná múka a voda."),
    ("Casoncelli", "plnene", "Plnene cestoviny typu ravioli z Lombardska.",
     "Vaječné cesto plnené zvyškami pečeného mäsa a strúhankou."),
    ("Canederli", "halusky_knedle", "Chlebove knedlicky z Trentino-Alto Adige.",
     "Starý chlieb, mlieko, vajcia a múka."),
    ("Spatzle", "halusky_knedle", "Drobne haluskovite cestoviny z alpskych oblasti.",
     "Hladká múka, vajcia a voda alebo mlieko."),
    ("Bigoli", "susene", "Hrube celozrnne cestoviny z Benatska, pretlacane cez bigolaro.",
     "Celozrnná alebo pšeničná múka a vajcia (niekedy kačacie)."),
    ("Cjarsons", "plnene", "Polmesiacikove plnene ravioli z Friuli-Venezia Giulia.",
     "Vaječné cesto plnené zemiakmi, tvarohom, bylinkami a ovocím."),
    ("Gnocchi", "cerstve", "Halusky zo zemiakov alebo tekvice.",
     "Varené zemiaky (prípadne tekvica) a múka."),
    ("Trofie", "cerstve", "Kratke krutene cestoviny z Ligurie, typicke k pestu.",
     "Pšeničná múka a voda, ručne krútené."),
    ("Trenette", "susene", "Ploche uzke rezance z Ligurie.",
     "Pšeničná múka a voda, bez vajec."),
    ("Tagliatelle", "cerstve", "Ploche vajecne rezance typicke pre Emilia-Romagna.",
     "Hladká pšeničná múka a vajcia."),
    ("Tortellini", "plnene", "Male prstencove plnene cestoviny z Emilia-Romagna.",
     "Vaječné cesto plnené bravčovým mäsom, prosciuttom, mortadelou a parmezánom."),
    ("Lasagne", "cerstve", "Ploche vrstvene platy cesta na zapekanie.",
     "Hladká pšeničná múka a vajcia."),
    ("Pici", "cerstve", "Hrube rucne valcovane spagety z Toskanska.",
     "Pšeničná múka, voda a trocha oleja, bez vajec."),
    ("Pappardelle", "cerstve", "Siroke vajecne rezance z Toskanska.",
     "Hladká pšeničná múka a vajcia."),
    ("Strangozzi", "cerstve", "Rucne robene rezance z Umbrie, podobne tagliatelle.",
     "Pšeničná múka a voda, bez vajec."),
    ("Umbricelli", "cerstve", "Hrube rucne robene spagety z Umbrie.",
     "Pšeničná múka a voda, ručne valcované."),
    ("Vincisgrassi", "cerstve", "Vrstvene cestoviny typu lasagne z regionu Marche.",
     "Hladká pšeničná múka a vajcia."),
    ("Tagliolini", "cerstve", "Velmi tenke vajecne rezance.",
     "Hladká pšeničná múka a vajcia, veľmi tenko krájané."),
    ("Spaghetti", "susene", "Klasicke okruhle susene cestoviny.",
     "Tvrdá pšeničná múka (semolina) a voda."),
    ("Bucatini", "susene", "Hrubsie spagety s dierkou v strede, typicke pre Lazio.",
     "Tvrdá pšeničná múka (semolina) a voda."),
    ("Tonnarelli", "cerstve", "Hranate vajecne cestoviny podobne spagetam.",
     "Hladká pšeničná múka a vajcia, hranatý prierez."),
    ("Spaghetti alla chitarra", "cerstve", "Hranate spagety rezane na dreveno-drotenej 'gitare' z Abruzza.",
     "Vaječné cesto rezané na strunovej 'gitare'."),
    ("Sagne", "cerstve", "Kratke tagliatelle typicke pre Abruzzo.",
     "Hladká pšeničná múka a vajcia."),
    ("Cavatelli", "cerstve", "Male pretocene cestoviny s drazkou z Molise a juzneho Talianska.",
     "Tvrdá pšeničná múka (semolina) a voda, bez vajec."),
    ("Ziti", "susene", "Dlhe rurkovite cestoviny, pred varenim sa lamu.",
     "Tvrdá pšeničná múka (semolina) a voda."),
    ("Paccheri", "susene", "Velke hladke rurkovite cestoviny z Kampanska.",
     "Tvrdá pšeničná múka (semolina) a voda."),
    ("Orecchiette", "cerstve", "Cestoviny v tvare usok, typicke pre Apuliu.",
     "Tvrdá pšeničná múka (semolina) a voda, bez vajec."),
    ("Tria", "susene", "Cast cestovin je vyprazana, typicke pre jedlo Ciceri e tria.",
     "Tvrdá pšeničná múka a voda, časť sa vypráža na oleji."),
    ("Strascinati", "cerstve", "Pretahovane cestoviny podobne orecchiette, z Basilicaty.",
     "Tvrdá pšeničná múka (semolina) a voda."),
    ("Ravioli", "plnene", "Stvorcove plnene cestoviny.",
     "Vaječné cesto plnené podľa receptu (mäso, syr alebo zelenina)."),
    ("Fileja", "cerstve", "Dlhe krutene cestoviny z Kalabrie.",
     "Tvrdá pšeničná múka a voda, ručne točené okolo tenkého drôtu."),
    ("Rigatoni", "susene", "Rurkovite ryhovane cestoviny.",
     "Tvrdá pšeničná múka (semolina) a voda."),
    ("Busiate", "cerstve", "Krutene cestoviny zo Sicilie.",
     "Tvrdá pšeničná múka a voda, ručne krútené okolo ihlice."),
    ("Malloreddus", "cerstve", "Drobne ryhovane 'gnocchetti' zo Sardinie.",
     "Krupica z tvrdej pšenice, voda a niekedy šafran."),
    ("Fregola", "cerstve", "Drobne pripekane guliocky z cesta, sardinska obdoba kuskusu.",
     "Krupica z tvrdej pšenice a voda, opekaná do zlatista."),
    ("Culurgiones", "plnene", "Plnene cestoviny podobne knedlickam zo Sardinie.",
     "Cesto z tvrdej pšeničnej múky a vody, plnené zemiakmi, mätou a syrom."),
    ("Penne", "susene", "Kratke sikmo rezane rurkovite cestoviny.",
     "Tvrdá pšeničná múka (semolina) a voda."),
    ("Ditali", "susene", "Velmi kratke rurkovite cestoviny do polievok, typicke pre pasta e ceci/fagioli.",
     "Tvrdá pšeničná múka (semolina) a voda."),
    ("Cappellacci", "plnene", "Plnene cestoviny v tvare malych klobucikov, specialita Ferrary (Emilia-Romagna).",
     "Vaječné cesto plnené tekvicou a parmezánom."),
    ("Fusilli", "cerstve", "Kratke skrutkovite cestoviny, v juznom Taliansku rucne tocene okolo tenkeho drotu (ferretto).",
     "Tvrdá pšeničná múka a voda, ručne točené okolo tenkého drôtu."),
]

shapes_out = []
shape_id_by_name = {}
for name, category, desc, composition in PASTA_SHAPES:
    sid = slugify(name)
    shape_id_by_name[name] = sid
    shapes_out.append({
        "id": sid,
        "name": name,
        "category": category,
        "description": desc,
        "composition": composition,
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
    ("Cuketa", "zelenina"), ("Provolone", "mliecne"), ("Mozzarella", "mliecne"),
    ("Rozmarín", "korenie_byliny"), ("Sépia (kalamár)", "ryby_moreplody"),
    ("Atrament sépie", "ryby_moreplody"),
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
    {
        "nameIt": "Spaghetti aglio, olio e peperoncino", "region": "Campania", "shape": "Spaghetti",
        "youtubeVideoId": "ckAbKgZkDQk",
        "ingredients": ["Cesnak", "Olivový olej", "Čili", "Petržlen"],
        "description": "Najjednoduchsie talianske spagety - cesnak, olivovy olej a chilli, klasika neapolskych noci.",
        "recipeSteps": [
            "Cesnak nakrájajte na tenké plátky.",
            "Na väčšom množstve olivového oleja pomaly opražte cesnak a čili, kým cesnak nezožltne (nesmie zhorknúť).",
            "Spaghetti uvarte v osolenej vode al dente, vodu z varenia si odložte.",
            "Scedené spaghetti premiešajte s cesnakovo-čili olejom, podľa potreby zrieďte vodou z varenia.",
            "Podávajte posypané petržlenom.",
        ],
        "prepTimeMinutes": 5, "cookTimeMinutes": 15, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Spaghetti alla Nerano", "region": "Campania", "shape": "Spaghetti",
        "youtubeVideoId": "2fL9RVrO0p0",
        "ingredients": ["Cuketa", "Provolone", "Bazalka", "Olivový olej"],
        "description": "Cukinove spagety s roztopenym provolone, specialita pobrezia Amalfi z obce Nerano.",
        "recipeSteps": [
            "Cuketu nakrájajte na tenké plátky a osmažte na oleji dozlata.",
            "Časť vysmážanej cukety rozmixujte s trochou vody na krémovú základňu.",
            "Spaghetti uvarte v osolenej vode al dente.",
            "Scedené spaghetti premiešajte s cuketovým krémom, zvyšnou cuketou a nastrúhaným provolone, kým nevznikne krémová omáčka.",
            "Podávajte ihneď s čerstvou bazalkou.",
        ],
        "prepTimeMinutes": 20, "cookTimeMinutes": 20, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Gnocchi alla sorrentina", "region": "Campania", "shape": "Gnocchi",
        "youtubeVideoId": "nBOcgkMTCtE",
        "ingredients": ["Zemiaky", "Paradajky", "Mozzarella", "Bazalka"],
        "description": "Zemiakove halusky zapekane s paradajkovou omackou a mozzarellou, specialita Sorrenta.",
        "recipeSteps": [
            "Zemiaky uvarte, rozpučte a zmiešajte s múkou na hladké cesto na halušky.",
            "Cesto vyvaľkajte na valčeky a nakrájajte na gnocchi.",
            "Gnocchi uvarte v osolenej vode, kým nevyplávajú na povrch.",
            "Premiešajte s paradajkovou omáčkou a poukladajte do zapekacej misy s mozzarellou.",
            "Zapekajte v rúre, kým sa syr nerozpustí a nezozlatne.",
        ],
        "prepTimeMinutes": 30, "cookTimeMinutes": 20, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Rigatoni alla gricia", "region": "Lazio", "shape": "Rigatoni",
        "youtubeVideoId": "KBuDXwLPUpc",
        "ingredients": ["Guanciale", "Pecorino", "Čierne korenie"],
        "description": "Predchodca amatriciany bez paradajok - iba guanciale a pecorino, rimska klasika.",
        "recipeSteps": [
            "Guanciale nakrájajte na kocky a opečte dochrumkava na vlastnom tuku.",
            "Rigatoni uvarte v osolenej vode, vodu z varenia si odložte.",
            "Scedené rigatoni premiešajte s guanciale mimo ohňa.",
            "Pridajte strúhaný pecorino a trochu vody z varenia, kým nevznikne krémová omáčka.",
            "Podávajte posypané hrubo mletým čiernym korením.",
        ],
        "prepTimeMinutes": 10, "cookTimeMinutes": 15, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Penne all'arrabbiata", "region": "Lazio", "shape": "Penne",
        "youtubeVideoId": "eyYeoQT4OX8",
        "ingredients": ["Paradajky", "Cesnak", "Čili", "Olivový olej"],
        "description": "Pikantne penne s paradajkovou omackou, cesnakom a chilli.",
        "recipeSteps": [
            "Cesnak a čili opražte na olivovom oleji, kým cesnak nezožltne.",
            "Pridajte paradajky a duste, kým omáčka nezhustne.",
            "Penne uvarte v osolenej vode al dente.",
            "Premiešajte s pikantnou omáčkou a podávajte posypané petržlenom.",
        ],
        "prepTimeMinutes": 10, "cookTimeMinutes": 20, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Pasta e ceci", "region": "Lazio", "shape": "Ditali",
        "youtubeVideoId": "W79gT1j91d8",
        "ingredients": ["Cícer", "Paradajky", "Cesnak", "Rozmarín", "Olivový olej"],
        "description": "Husta rimska polievka z cesnaku, cíceru a drobných cestovín.",
        "recipeSteps": [
            "Cesnak a rozmarín opražte na olivovom oleji.",
            "Pridajte cícer a paradajky, podlejte vodou a duste do zmäknutia.",
            "Časť cíceru rozmixujte, aby polievka zhustla.",
            "Pridajte ditali a uvarte priamo v polievke do mäkka.",
            "Podávajte horúce, pokvapkané olivovým olejom.",
        ],
        "prepTimeMinutes": 15, "cookTimeMinutes": 40, "servings": 4, "difficulty": "lahke",
    },
    {
        "nameIt": "Cappellacci di zucca", "region": "Emilia-Romagna", "shape": "Cappellacci",
        "youtubeVideoId": "gXpAasKXcpY",
        "ingredients": ["Tekvica", "Parmezán", "Maslo", "Šalvia", "Muškátový oriešok"],
        "description": "Plnene cestoviny v tvare klobúčikov s tekvicovou plnkou, specialita Ferrary.",
        "recipeSteps": [
            "Tekvicu upečte, rozmixujte na pyré a zmiešajte s parmezánom a muškátovým orieškom na plnku.",
            "Z múky a vajec pripravte cesto, tenko vyvaľkajte a vykrajujte štvorčeky.",
            "Naplňte plnkou a preložte do tvaru malých klobúčikov.",
            "Uvarte v osolenej vode do mäkka.",
            "Podávajte poliate rozpusteným maslom so šalviou a strúhaným parmezánom.",
        ],
        "prepTimeMinutes": 60, "cookTimeMinutes": 8, "servings": 4, "difficulty": "narocne",
    },
    {
        "nameIt": "Spaghetti al nero di seppia", "region": "Veneto", "shape": "Spaghetti",
        "youtubeVideoId": "Uj2mV7qkH6Y",
        "ingredients": ["Sépia (kalamár)", "Atrament sépie", "Cesnak", "Biele víno", "Petržlen"],
        "description": "Cierne spagety farbene atramentom sepie, typicke pre benatske pobrezie.",
        "recipeSteps": [
            "Sépiu očistite, telo nakrájajte na prúžky, atrament si odložte.",
            "Cesnak opražte na oleji, pridajte sépiu a krátko opečte.",
            "Podlejte bielym vínom a atramentom sépie, nechajte prevariť.",
            "Spaghetti uvarte v osolenej vode al dente.",
            "Premiešajte s čiernou omáčkou a podávajte posypané petržlenom.",
        ],
        "prepTimeMinutes": 25, "cookTimeMinutes": 20, "servings": 4, "difficulty": "stredne",
    },
    {
        "nameIt": "Maccheroni al ferretto", "region": "Calabria", "shape": "Fileja",
        "youtubeVideoId": "Lj6511s3KD8",
        "ingredients": ["Paradajky", "Bravčové mäso", "Pecorino", "Cesnak"],
        "description": "Rucne tocene cestoviny okolo tenkeho drotu (ferretto), kalabrijska klasika s masovou omackou.",
        "recipeSteps": [
            "Cesto rukou zatočte okolo tenkej ihlice (ferretto) na dlhé duté cestoviny.",
            "Bravčové mäso opečte a pomaly duste s paradajkami a cesnakom do mäkka.",
            "Cestoviny uvarte v osolenej vode.",
            "Premiešajte s mäsovou omáčkou a posypte strúhaným pecorinom.",
        ],
        "prepTimeMinutes": 45, "cookTimeMinutes": 60, "servings": 4, "difficulty": "narocne",
    },
    {
        "nameIt": "Fusilli al ferretto", "region": "Basilicata", "shape": "Fusilli",
        "youtubeVideoId": "pq1onPKU1hM",
        "ingredients": ["Paradajky", "Strúhanka", "Pecorino", "Cesnak"],
        "description": "Rucne tocene skrutkovite cestoviny s paradajkovou omackou a chrumkavou strúhankou, typicke pre Basilicatu.",
        "recipeSteps": [
            "Cesto rukou natočte okolo tenkého drôtu (ferretto) na skrutkovité fusilli.",
            "Strúhanku opražte na oleji do zlatista a chrumkava.",
            "Cesnak opražte na oleji, pridajte paradajky a duste do zhustnutia.",
            "Fusilli uvarte v osolenej vode.",
            "Premiešajte s paradajkovou omáčkou a posypte chrumkavou strúhankou a pecorinom.",
        ],
        "prepTimeMinutes": 45, "cookTimeMinutes": 20, "servings": 4, "difficulty": "narocne",
    },
]

# ---------------------------------------------------------------------------
# 5. RESTAURACIE (kde ochutnat) - vyskumane cez web search, prepojene podla
# dish id. Odkazy su realne TripAdvisor URL najdene vyhladavanim, nie
# vygenerovane/odhadnute (TripAdvisor URL obsahuju interne numericke ID,
# ktore sa neda uhadnut). Nie kazde jedlo ma najdene restauracie (chyba pri
# vzacnejsich regionalnych specialitach) - vtedy sa jednoducho vynechalo.
RESTAURANTS_BY_ID = {
    "tajarin-al-tartufo": [
        {"name": "Locanda in Cannubi", "city": "Barolo", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g1410653-d3460146-Reviews-Locanda_in_Cannubi-Barolo_Province_of_Cuneo_Piedmont.html", "rating": "4.5"},
        {"name": "Osteria del Boccondivino", "city": "Bra", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g194699-d789163-Reviews-Osteria_del_Boccondivino-Bra_Province_of_Cuneo_Piedmont.html", "rating": "4.3"},
        {"name": "Ristorante Italia", "city": "Serralunga d'Alba", "tripadvisorUrl": "https://www.tripadvisor.it/Restaurant_Review-g1410632-d3322865-Reviews-Albergo_Ristorante_Italia-Serralunga_d_Alba_Province_of_Cuneo_Piedmont.html", "rating": None},
    ],
    "agnolotti-del-plin": [
        {"name": "Osteria Veglio", "city": "La Morra", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g815384-d1581737-Reviews-Osteria_Veglio-La_Morra_Province_of_Cuneo_Piedmont.html", "rating": "4.4"},
        {"name": "Tre Galline", "city": "Torino", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187855-d779019-Reviews-Tre_Galline-Turin_Province_of_Turin_Piedmont.html", "rating": "4.2"},
    ],
    "fettuccine-di-castagne-con-verze-e-costine": [
        {"name": "Lou Ressignon", "city": "Cogne", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g736252-d1368533-Reviews-Lou_Ressignon-Cogne_Valle_d_Aosta.html", "rating": "4.6"},
        {"name": "Osteria da Nando", "city": "Aosta", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187863-d2020574-Reviews-Osteria_da_Nando-Aosta_Valle_d_Aosta.html", "rating": None},
    ],
    "chnefflene": [
        {"name": "Lou Ressignon", "city": "Cogne", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g736252-d1368533-Reviews-Lou_Ressignon-Cogne_Valle_d_Aosta.html", "rating": "4.6"},
        {"name": "Osteria da Nando", "city": "Aosta", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187863-d2020574-Reviews-Osteria_da_Nando-Aosta_Valle_d_Aosta.html", "rating": None},
    ],
    "favo": [
        {"name": "Lou Ressignon", "city": "Cogne", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g736252-d1368533-Reviews-Lou_Ressignon-Cogne_Valle_d_Aosta.html", "rating": "4.6"},
        {"name": "Osteria da Nando", "city": "Aosta", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187863-d2020574-Reviews-Osteria_da_Nando-Aosta_Valle_d_Aosta.html", "rating": None},
    ],
    "pizzoccheri": [
        {"name": "Vecchia Combo", "city": "Bormio", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g194697-d1523692-Reviews-Vecchia_Combo-Bormio_Province_of_Sondrio_Lombardy.html", "rating": "4.4"},
        {"name": "Ristorante Combolo", "city": "Teglio", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g1632628-d2141912-Reviews-Ristorante_Combolo-Teglio_Province_of_Sondrio_Lombardy.html", "rating": "4.4"},
        {"name": "Ristorante La Rasiga", "city": "Bormio", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g194697-d2064977-Reviews-Ristorante_La_Rasiga-Bormio_Province_of_Sondrio_Lombardy.html", "rating": "4.1"},
    ],
    "casoncelli": [
        {"name": "Osteria da Berto", "city": "Leffe", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g968310-d2469501-Reviews-Osteria_da_Berto-Leffe_Province_of_Bergamo_Lombardy.html", "rating": "4.5"},
        {"name": "Trattoria dei Casoncelli", "city": "Torre Boldone", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g1653175-d4258934-Reviews-Trattoria_dei_Casoncelli-Torre_Boldone_Province_of_Bergamo_Lombardy.html", "rating": "4.2"},
        {"name": "Antica Trattoria La Colombina", "city": "Bergamo", "tripadvisorUrl": "https://www.tripadvisor.it/Restaurant_Review-g187830-d1157303-Reviews-Trattoria_La_Colombina-Bergamo_Province_of_Bergamo_Lombardy.html", "rating": "4.0"},
    ],
    "canederli": [
        {"name": "Franziskanerstuben", "city": "Bolzano", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187857-d1056993-Reviews-Franziskanerstuben-Bolzano_Province_of_South_Tyrol_Trentino_Alto_Adige.html", "rating": "4.3"},
        {"name": "Forsterbräu Trento", "city": "Trento", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187861-d1128630-Reviews-Forsterbrau_Trento-Trento_Province_of_Trento_Trentino_Alto_Adige.html", "rating": "4.2"},
        {"name": "Ristorante Cavallino Bianco (Weisses Rössl)", "city": "Bolzano", "tripadvisorUrl": "https://www.tripadvisor.it/Restaurant_Review-g187857-d806076-Reviews-or30-Ristorante_Cavallino_Bianco-Bolzano_Province_of_South_Tyrol_Trentino_Alto_Adi.html", "rating": None},
    ],
    "spatzle": [
        {"name": "Franziskanerstuben", "city": "Bolzano", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187857-d1056993-Reviews-Franziskanerstuben-Bolzano_Province_of_South_Tyrol_Trentino_Alto_Adige.html", "rating": "4.3"},
        {"name": "Ristorante Cavallino Bianco (Weisses Rössl)", "city": "Bolzano", "tripadvisorUrl": "https://www.tripadvisor.it/Restaurant_Review-g187857-d806076-Reviews-or30-Ristorante_Cavallino_Bianco-Bolzano_Province_of_South_Tyrol_Trentino_Alto_Adi.html", "rating": None},
    ],
    "bigoli-in-salsa": [
        {"name": "Cantina Do Spade", "city": "Venice", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187870-d1034679-Reviews-Cantina_Do_Spade-Venice_Veneto.html", "rating": "4.2"},
        {"name": "Trattoria da Rino", "city": "Venice", "tripadvisorUrl": "https://www.tripadvisor.com/LocationPhotoDirectLink-g187870-d2489959-i108942749-Trattoria_da_Rino-Venice_Veneto.html", "rating": None},
    ],
    "bigoli-s-kacacim-ragu": [
        {"name": "Osteria Monelli", "city": "Vicenza", "tripadvisorUrl": "https://www.tripadvisor.it/Restaurant_Review-g187872-d2178066-Reviews-Osteria_Monelli-Vicenza_Province_of_Vicenza_Veneto.html", "rating": "3.9"},
        {"name": "Ristorante La Sciabola", "city": "Padua", "tripadvisorUrl": "https://www.tripadvisor.com/LocationPhotoDirectLink-g187867-d8554988-i495402954-Ristorante_La_Sciabola-Padua_Province_of_Padua_Veneto.html", "rating": None},
        {"name": "Osteria al Portego", "city": "Venice", "tripadvisorUrl": "https://www.tripadvisor.com/LocationPhotoDirectLink-g187870-d1034685-i45425522-Osteria_al_Portego-Venice_Veneto.html", "rating": None},
    ],
    "cjarsons": [
        {"name": "Trattoria Carnia Da Modesto", "city": "Tolmezzo", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g790408-d3662889-Reviews-Trattoria_Carnia_Da_Modesto-Tolmezzo_Province_of_Udine_Friuli_Venezia_Giulia.html", "rating": None},
        {"name": "Trattoria Locanda Da Dino", "city": "Ovaro", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g2623987-d3628676-Reviews-Trattoria_Locanda_Da_Dino-Ovaro_Province_of_Udine_Friuli_Venezia_Giulia.html", "rating": None},
        {"name": "Staipo da Canobio", "city": "Forni Avoltri", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g1720848-d3783348-Reviews-Staipo_da_Canobio-Forni_Avoltri_Province_of_Udine_Friuli_Venezia_Giulia.html", "rating": None},
    ],
    "tekvicove-gnocchi": [
        {"name": "Trattoria Da Gianni", "city": "Gorizia", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g635871-d1006773-Reviews-Trattoria_Da_Gianni-Gorizia_Province_of_Gorizia_Friuli_Venezia_Giulia.html", "rating": "4.0"},
        {"name": "Hostaria Malcanton", "city": "Trieste", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187813-d2521226-Reviews-Hostaria_Malcanton-Trieste_Province_of_Trieste_Friuli_Venezia_Giulia.html", "rating": "4.1"},
        {"name": "Ristorante Al Fogolar", "city": "Tavagnacco", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g1972358-d2254711-Reviews-Ristorante_Al_Fogolar-Tavagnacco_Province_of_Udine_Friuli_Venezia_Giulia.html", "rating": "4.2"},
    ],
    "trofie-al-pesto": [
        {"name": "Trattoria dell'Acciughetta", "city": "Genoa", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187823-d7747927-Reviews-Trattoria_dell_Acciughetta-Genoa_Italian_Riviera_Liguria.html", "rating": "4.4"},
        {"name": "Da Genio", "city": "Genoa", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187823-d1101753-Reviews-Da_Genio-Genoa_Italian_Riviera_Liguria.html", "rating": None},
        {"name": "Il Genovese", "city": "Genoa", "tripadvisorUrl": "https://www.tripadvisor.com/ShowUserReviews-g187823-d1990448-r164432284-II_Genovese-Genoa_Italian_Riviera_Liguria.html", "rating": None},
    ],
    "trenette-al-pesto": [
        {"name": "Trattoria Della Raibetta", "city": "Genoa", "tripadvisorUrl": "https://www.tripadvisor.it/ShowUserReviews-g187823-d1641009-r771994107-Trattoria_Della_Raibetta-Genoa_Italian_Riviera_Liguria.html", "rating": None},
        {"name": "Trattoria da Triglietta", "city": "Genoa", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187823-d4454614-Reviews-or15-Trattoria_da_Triglietta-Genoa_Italian_Riviera_Liguria.html", "rating": None},
    ],
    "tagliatelle-alla-bolognese": [
        {"name": "Trattoria Gianni", "city": "Bologna", "tripadvisorUrl": "https://www.tripadvisor.com/ShowUserReviews-g187801-d1118892-r398791982-Trattoria_Gianni-Bologna_Province_of_Bologna_Emilia_Romagna.html", "rating": None},
        {"name": "Trattoria Anna Maria", "city": "Bologna", "tripadvisorUrl": "https://www.tripadvisor.com/ShowUserReviews-g187801-d1064728-r560699881-Trattoria_Anna_Maria-Bologna_Province_of_Bologna_Emilia_Romagna.html", "rating": None},
        {"name": "Trattoria Bolognese", "city": "Bologna", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187801-d3859527-Reviews-Trattoria_Bolognese-Bologna_Province_of_Bologna_Emilia_Romagna.html", "rating": None},
    ],
    "tortellini-in-brodo": [
        {"name": "Ristorante da Nello", "city": "Bologna", "tripadvisorUrl": "https://www.tripadvisor.com/ShowUserReviews-g187801-d1087334-r180025701-Ristorante_da_Nello-Bologna_Province_of_Bologna_Emilia_Romagna.html", "rating": None},
        {"name": "Ristorante Bolognese", "city": "Bologna", "tripadvisorUrl": "https://www.tripadvisor.com/ShowUserReviews-g187801-d1099746-r129424973-Ristorante_Bolognese-Bologna_Province_of_Bologna_Emilia_Romagna.html", "rating": None},
    ],
    "lasagne-al-forno": [
        {"name": "Le Moline", "city": "Bologna", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187801-d23640587-Reviews-Le_Moline-Bologna_Province_of_Bologna_Emilia_Romagna.html", "rating": "4.6"},
        {"name": "Al Sangiovese", "city": "Bologna", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187801-d1550805-Reviews-Al_Sangiovese-Bologna_Province_of_Bologna_Emilia_Romagna.html", "rating": "4.5"},
        {"name": "Trattoria Del Tempo Buono", "city": "Bologna", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187801-d7807697-Reviews-Trattoria_Del_Tempo_Buono-Bologna_Province_of_Bologna_Emilia_Romagna.html", "rating": "4.5"},
    ],
    "pici-allaglione": [
        {"name": "Osteria La Porta", "city": "Monticchiello (Pienza)", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g787975-d1176520-Reviews-Osteria_La_Porta-Monticchiello_Pienza_Tuscany.html", "rating": "4.5"},
        {"name": "Locanda Val d'Orcia", "city": "Campiglia d'Orcia (Castiglione d'Orcia)", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g2357672-d28009364-Reviews-Locanda_Val_d_Orcia-Campiglia_d_Orcia_Castiglione_D_Orcia_Tuscany.html", "rating": None},
    ],
    "pappardelle-al-cinghiale": [
        {"name": "Osteria del Cinghiale Bianco", "city": "Florence", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187895-d1058852-Reviews-Osteria_del_Cinghiale_Bianco-Florence_Tuscany.html", "rating": "4.4"},
        {"name": "Antica Trattoria Papei", "city": "Siena", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187902-d1088332-Reviews-Antica_Trattoria_Papei-Siena_Tuscany.html", "rating": "3.9"},
        {"name": "Trattoria Il Cinghiale", "city": "Capalbio", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g1015997-d2312369-Reviews-Trattoria_Il_Cinghiale-Capalbio_Province_of_Grosseto_Tuscany.html", "rating": "3.9"},
    ],
    "strangozzi-alla-norcina": [
        {"name": "Trattoria dei Priori", "city": "Norcia", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g194835-d1822031-Reviews-Trattoria_dei_Priori-Norcia_Province_of_Perugia_Umbria.html", "rating": "4.3"},
        {"name": "Taverna del Boscaiolo", "city": "Norcia", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g194835-d1457930-Reviews-Taverna_del_Boscaiolo-Norcia_Province_of_Perugia_Umbria.html", "rating": "4.2"},
    ],
    "umbricelli-allaglione": [
        {"name": "L'Umbricello del Coccio", "city": "Magione", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g644286-d1729541-Reviews-L_Umbricello_del_Coccio-Magione_Province_of_Perugia_Umbria.html", "rating": "4.3"},
        {"name": "Adagio Ristorante", "city": "Monte Castello di Vibio", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g1201606-d27965908-Reviews-Adagio_Ristorante-Monte_Castello_di_Vibio_Province_of_Perugia_Umbria.html", "rating": None},
    ],
    "vincisgrassi": [
        {"name": "Il Cortile", "city": "Macerata", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g616177-d1315064-Reviews-Il_Cortile-Macerata_Province_of_Macerata_Marche.html", "rating": "4.0"},
        {"name": "Ristorante Osteria dei Fiori", "city": "Macerata", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g616177-d1484657-Reviews-Ristorante_Osteria_dei_Fiori-Macerata_Province_of_Macerata_Marche.html", "rating": "3.8"},
        {"name": "Locanda Le Logge", "city": "Urbisaglia", "tripadvisorUrl": "https://www.tripadvisor.it/ShowUserReviews-g1915980-d1822881-r807424292-Locanda_Le_Logge-Urbisaglia_Province_of_Macerata_Marche.html", "rating": None},
    ],
    "spaghetti-alla-carbonara": [
        {"name": "Nannarella", "city": "Rome (Trastevere)", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187791-d14173461-Reviews-Nannarella-Rome_Lazio.html", "rating": "4.7"},
        {"name": "La Carbonara", "city": "Rome (Monti)", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187791-d1016936-Reviews-La_Carbonara-Rome_Lazio.html", "rating": "4.0"},
        {"name": "Trattoria Perilli", "city": "Rome (Testaccio)", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187791-d785276-Reviews-Trattoria_Perilli-Rome_Lazio.html", "rating": "3.9"},
    ],
    "bucatini-allamatriciana": [
        {"name": "Trattoria Vecchia Roma", "city": "Rome (Esquilino)", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187791-d1584357-Reviews-Trattoria_Vecchia_Roma-Rome_Lazio.html", "rating": "4.4"},
        {"name": "Trattoria Perilli", "city": "Rome (Testaccio)", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187791-d785276-Reviews-Trattoria_Perilli-Rome_Lazio.html", "rating": "3.9"},
        {"name": "Trattoria Grotta Amatriciana", "city": "Rome (Esquilino)", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187791-d1233436-Reviews-Trattoria_Grotta_Amatriciana-Rome_Lazio.html", "rating": None},
    ],
    "cacio-e-pepe": [
        {"name": "Ristorante Roma Sparita", "city": "Rome (Trastevere)", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187791-d1191220-Reviews-Ristorante_Roma_Sparita-Rome_Lazio.html", "rating": "4.1"},
        {"name": "Felice a Testaccio", "city": "Rome (Testaccio)", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187791-d1519608-Reviews-Felice_A_Testacio-Rome_Lazio.html", "rating": "4.0"},
        {"name": "Trattoria Da Cesare al Casaletto", "city": "Rome (Gianicolense)", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187791-d2298563-Reviews-Trattoria_Da_Cesare_Al_Casaletto-Rome_Lazio.html", "rating": "4.0"},
    ],
    "spaghetti-alla-chitarra": [
        {"name": "Locanda Aquilana da Lincosta", "city": "L'Aquila", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g194790-d3454647-Reviews-Locanda_Aquilana_da_Lincosta-L_Aquila_Province_of_L_Aquila_Abruzzo.html", "rating": "4.5"},
    ],
    "sagne-e-fagioli": [
        {"name": "Kitchenetta", "city": "Ortona", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g194842-d5970417-Reviews-KITCHENETTA-Ortona_Province_of_Chieti_Abruzzo.html", "rating": "4.5"},
    ],
    "cavatelli-al-sugo": [
        {"name": "Da Mario", "city": "Campobasso", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187799-d3263734-Reviews-Da_Mario-Campobasso_Province_of_Campobasso_Molise.html", "rating": "3.7"},
    ],
    "spaghetti-alle-vongole": [
        {"name": "Vini e Cucina", "city": "Naples", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187785-d3578683-Reviews-Vini_e_Cucina-Naples_Province_of_Naples_Campania.html", "rating": "4.5"},
        {"name": "A' Lucianella", "city": "Naples", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187785-d7264967-Reviews-A_Lucianella-Naples_Province_of_Naples_Campania.html", "rating": "4.0"},
        {"name": "Da Dora", "city": "Naples", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187785-d1091058-Reviews-Da_Dora-Naples_Province_of_Naples_Campania.html", "rating": "3.8"},
    ],
    "ziti-alla-genovese": [
        {"name": "Zito 41", "city": "Naples", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187785-d21338841-Reviews-Zito_41-Naples_Province_of_Naples_Campania.html", "rating": "4.2"},
        {"name": "Osteria della Mattonella", "city": "Naples", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187785-d1091235-Reviews-Osteria_della_Mattonella-Naples_Province_of_Naples_Campania.html", "rating": "4.1"},
        {"name": "Mimì alla Ferrovia", "city": "Naples", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187785-d1034511-Reviews-Mimi_Alla_Ferrovia-Naples_Province_of_Naples_Campania.html", "rating": "3.9"},
    ],
    "spaghetti-alla-puttanesca": [
        {"name": "Antica Trattoria da Ettore", "city": "Naples", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187785-d2236150-Reviews-Antica_Trattoria_da_Ettore-Naples_Province_of_Naples_Campania.html", "rating": "4.4"},
        {"name": "Osteria della Mattonella", "city": "Naples", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187785-d1091235-Reviews-Osteria_della_Mattonella-Naples_Province_of_Naples_Campania.html", "rating": "4.1"},
    ],
    "paccheri-ai-frutti-di-mare": [
        {"name": "A' Lucianella", "city": "Naples", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187785-d7264967-Reviews-A_Lucianella-Naples_Province_of_Naples_Campania.html", "rating": "4.0"},
        {"name": "Da Dora", "city": "Naples", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187785-d1091058-Reviews-Da_Dora-Naples_Province_of_Naples_Campania.html", "rating": "3.8"},
    ],
    "orecchiette-alle-cime-di-rapa": [
        {"name": "Ristorante Pizzeria Il Pinnacolo", "city": "Alberobello", "tripadvisorUrl": "https://www.tripadvisor.it/Restaurant_Review-g580227-d1826284-Reviews-Ristorante_Pizzeria_Il_Pinnacolo-Alberobello_Province_of_Bari_Puglia.html", "rating": "4.1"},
        {"name": "Osteria Le Arpie", "city": "Bari", "tripadvisorUrl": "https://www.tripadvisor.it/Restaurant_Review-g187874-d897062-Reviews-Osteria_Le_Arpie-Bari_Province_of_Bari_Puglia.html", "rating": "4.0"},
    ],
    "ciceri-e-tria": [
        {"name": "Cicerietria", "city": "Otranto", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g652004-d10598117-Reviews-Cicerietria-Otranto_Province_of_Lecce_Puglia.html", "rating": "4.2"},
        {"name": "La Vecchia Osteria", "city": "Lecce", "tripadvisorUrl": "https://www.tripadvisor.it/Restaurant_Review-g194791-d1746614-Reviews-La_Vecchia_Osteria-Lecce_Province_of_Lecce_Puglia.html", "rating": "4.0"},
    ],
    "strascinati-con-mollica-e-peperoni-cruschi": [
        {"name": "Trattoria Il Peperoncino", "city": "Potenza", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187773-d8835901-Reviews-Il_Peperoncino-Potenza_Province_of_Potenza_Basilicata.html", "rating": "4.3"},
        {"name": "Trattoria Da Mimmo il Ciclista", "city": "Potenza", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187773-d2316089-Reviews-Trattoria_Da_Mimmo_il_Ciclista-Potenza_Province_of_Potenza_Basilicata.html", "rating": None},
    ],
    "ravioli-alla-potentina": [
        {"name": "Trattoria da Peppe", "city": "Potenza", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187773-d3457562-Reviews-Trattoria_da_Peppe-Potenza_Province_of_Potenza_Basilicata.html", "rating": "4.5"},
        {"name": "C'era Una Volta", "city": "Potenza", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187773-d2302120-Reviews-C_era_Una_Volta-Potenza_Province_of_Potenza_Basilicata.html", "rating": "4.4"},
        {"name": "Antica Osteria Marconi", "city": "Potenza", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187773-d743350-Reviews-Antica_Osteria_Marconi-Potenza_Province_of_Potenza_Basilicata.html", "rating": "4.4"},
    ],
    "fileja-alla-silana": [
        {"name": "Antica Filanda ai Giganti della Sila", "city": "Spezzano della Sila", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g1078078-d10686849-Reviews-Antica_Filanda_ai_Giganti_della_Sila-Spezzano_della_Sila_Province_of_Cosenza_Ca.html", "rating": None},
    ],
    "pasta-alla-norma": [
        {"name": "U Fucularu", "city": "Catania", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187888-d1867732-Reviews-U_Fucularu-Catania_Province_of_Catania_Sicily.html", "rating": "4.5"},
        {"name": "Trattoria Da Peppino", "city": "Catania", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187888-d2342736-Reviews-Trattoria_Da_Peppino-Catania_Province_of_Catania_Sicily.html", "rating": "4.1"},
        {"name": "Nuova Trattoria del Forestiero", "city": "Catania", "tripadvisorUrl": "https://www.tripadvisor.com/ShowUserReviews-g187888-d2316851-r675158403-Nuova_Trattoria_del_Forestiero-Catania_Province_of_Catania_Sicily.html", "rating": None},
    ],
    "busiate-al-pesto-trapanese": [
        {"name": "Antichi Sapori Ristorante", "city": "Trapani", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g494955-d1457926-Reviews-Antichi_Sapori_Ristorante-Trapani_Province_of_Trapani_Sicily.html", "rating": "4.5"},
        {"name": "Trattoria del Corso", "city": "Trapani", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g494955-d798853-Reviews-Trattoria_del_Corso-Trapani_Province_of_Trapani_Sicily.html", "rating": "4.0"},
    ],
    "pasta-con-le-sarde": [
        {"name": "Ciccio in Pentola", "city": "Palermo", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187890-d10587450-Reviews-Ciccio_in_Pentola-Palermo_Province_of_Palermo_Sicily.html", "rating": "4.4"},
        {"name": "Cagliostro Ristorante", "city": "Palermo", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187890-d1088425-Reviews-Cagliostro_Ristorante-Palermo_Province_of_Palermo_Sicily.html", "rating": "4.1"},
        {"name": "Focacceria Antichi Sapori", "city": "Palermo", "tripadvisorUrl": "https://www.tripadvisor.it/ShowUserReviews-g187890-d10169861-r810223471-Focacceria_Antichi_Sapori-Palermo_Province_of_Palermo_Sicily.html", "rating": None},
    ],
    "malloreddus-alla-campidanese": [
        {"name": "Pani e Casu", "city": "Cagliari", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187881-d7612593-Reviews-or30-Pani_e_Casu_Cagliari-Cagliari_Province_of_Cagliari_Sardinia.html", "rating": None},
        {"name": "Su Cumbidu", "city": "Cagliari", "tripadvisorUrl": "https://www.tripadvisor.com.sg/LocationPhotoDirectLink-g187881-d1806890-i43738063-Su_Cumbidu-Cagliari_Province_of_Cagliari_Sardinia.html", "rating": None},
    ],
    "fregola-con-la-bottarga": [
        {"name": "Trattoria Portixedda", "city": "Oristano", "tripadvisorUrl": "https://www.tripadvisor.com/Restaurant_Review-g187884-d2475394-Reviews-Trattoria_Portixedda-Oristano_Province_of_Oristano_Sardinia.html", "rating": "4.4"},
        {"name": "Antica Cagliari Bistrot", "city": "Cagliari", "tripadvisorUrl": "https://www.tripadvisor.it/ShowUserReviews-g187881-d13564491-r971080168-Antica_Cagliari_Bistrot-Cagliari_Province_of_Cagliari_Sardinia.html", "rating": "4.2"},
        {"name": "Ristorante Il Caminetto", "city": "Cabras", "tripadvisorUrl": "https://www.tripadvisor.it/ShowUserReviews-g1144101-d1144122-r386593576-Ristorante_Il_Caminetto-Cabras_Province_of_Oristano_Sardinia.html", "rating": None},
    ],
    "culurgiones": [
        {"name": "Il Rifugio", "city": "Nuoro", "tripadvisorUrl": "https://www.tripadvisor.it/ShowUserReviews-g187882-d1482741-r588383069-Il_Rifugio-Nuoro_Province_of_Nuoro_Sardinia.html", "rating": None},
        {"name": "Ristorante Sant'Anghelu Di Mesina", "city": "Urzulei", "tripadvisorUrl": "https://www.tripadvisor.it/ShowUserReviews-g1544152-d3717759-r183462790-Ristorante_Sant_Anghelu_Di_Mesina-Urzulei_Province_of_Ogliastra_Sardinia.html", "rating": None},
        {"name": "Rustico", "city": "Nuoro", "tripadvisorUrl": "https://www.tripadvisor.it/ShowUserReviews-g187882-d3589877-r148301815-Rustico-Nuoro_Province_of_Nuoro_Sardinia.html", "rating": None},
    ],
}

# ---------------------------------------------------------------------------
# 6. FINANCNA NAROCNOST (1 = najlacnejsie, 5 = najdrahsie) - odhad podla ceny
# klucovych surovin (hluzovky/morske plody/zverina/bottarga/safran = drahsie,
# zakladne cesto/zelenina/strukoviny = lacnejsie).
NAME_SK_BY_ID = {
    "tajarin-al-tartufo": "Tajarin s hľuzovkami",
    "agnolotti-del-plin": "Agnolotti del plin (mäsové vrecúška)",
    "fettuccine-di-castagne-con-verze-e-costine": "Gaštanové rezance s kapustou a rebierkami",
    "chnefflene": "Alpské haluštičky s cibuľou",
    "favo": "Bôbová polievka Favò",
    "pizzoccheri": "Pohánkové rezance so zemiakmi a kapustou",
    "casoncelli": "Casoncelli (plnené cestoviny so zvyškami pečeného mäsa)",
    "canederli": "Chlebové knedličky Canederli",
    "spatzle": "Alpské haluštičky Spätzle",
    "bigoli-in-salsa": "Bigoli s cibuľovo-sardelovou omáčkou",
    "bigoli-s-kacacim-ragu": "Bigoli s kačacím ragú",
    "cjarsons": "Cjarsons (sladko-slané ravioli)",
    "tekvicove-gnocchi": "Tekvicové gnocchi",
    "trofie-al-pesto": "Trofie s bazalkovým pestom",
    "trenette-al-pesto": "Trenette s bazalkovým pestom",
    "tagliatelle-alla-bolognese": "Tagliatelle s bolonským ragú",
    "tortellini-in-brodo": "Tortellini vo vývare",
    "lasagne-al-forno": "Zapekané lazane",
    "pici-allaglione": "Pici s cesnakovo-paradajkovou omáčkou",
    "pappardelle-al-cinghiale": "Pappardelle s diviačím ragú",
    "strangozzi-alla-norcina": "Strangozzi po norcijsky (s klobásou a hľuzovkami)",
    "umbricelli-allaglione": "Umbricelli s pikantnou cesnakovou omáčkou",
    "vincisgrassi": "Vincisgrassi (vrstvené cestoviny s mäsovým ragú)",
    "tagliolini-in-brodo-sladke": "Sladké tagliolini vo vývare",
    "spaghetti-alla-carbonara": "Špagety carbonara",
    "bucatini-allamatriciana": "Bucatini po amatricansky",
    "cacio-e-pepe": "Cestoviny so syrom a čiernym korením",
    "spaghetti-alla-chitarra": "Hranaté špagety s mäsovým ragú",
    "sagne-e-fagioli": "Cestoviny s fazuľou",
    "cavatelli-al-sugo": "Cavatelli s klobásou a brokolicou",
    "spaghetti-alle-vongole": "Špagety s mušľami vongole",
    "ziti-alla-genovese": "Ziti s hovädzo-cibuľovou omáčkou",
    "spaghetti-alla-puttanesca": "Špagety puttanesca",
    "paccheri-ai-frutti-di-mare": "Paccheri s morskými plodmi",
    "orecchiette-alle-cime-di-rapa": "Orecchiette s kelom siatym",
    "ciceri-e-tria": "Cestoviny s cícerom",
    "strascinati-con-mollica-e-peperoni-cruschi": "Strascinati so strúhankou a chrumkavými paprikami",
    "ravioli-alla-potentina": "Ravioli po potenzsky (s jahňacím ragú)",
    "fileja-alla-silana": "Fileja po silansky (s hríbmi a klobásou)",
    "rigatoni-alla-silana": "Rigatoni po silansky",
    "pasta-alla-norma": "Cestoviny alla Norma (s baklažánom)",
    "busiate-al-pesto-trapanese": "Busiate s trapanským pestom",
    "pasta-con-le-sarde": "Cestoviny so sardinkami",
    "malloreddus-alla-campidanese": "Malloreddus po campidansky",
    "fregola-con-la-bottarga": "Fregola so sušenou rybacou ikrou",
    "culurgiones": "Culurgiones (plnené knedličky)",
    "spaghetti-aglio-olio-e-peperoncino": "Špagety s cesnakom, olejom a čili",
    "spaghetti-alla-nerano": "Špagety alla Nerano (s cuketou)",
    "gnocchi-alla-sorrentina": "Zapekané halušky po sorrentsky",
    "rigatoni-alla-gricia": "Rigatoni alla gricia (s bravčovým bôčikom)",
    "penne-allarrabbiata": "Pikantné penne s paradajkovou omáčkou",
    "pasta-e-ceci": "Cestovinová polievka s cícerom",
    "cappellacci-di-zucca": "Klobúčiky s tekvicovou plnkou",
    "spaghetti-al-nero-di-seppia": "Čierne špagety so sépiovým atramentom",
    "maccheroni-al-ferretto": "Ručne točené makaróny s mäsovou omáčkou",
    "fusilli-al-ferretto": "Ručne točené fusilli s paradajkovou omáčkou",
}

PRICE_LEVEL_BY_ID = {
    "tajarin-al-tartufo": 5,
    "agnolotti-del-plin": 4,
    "fettuccine-di-castagne-con-verze-e-costine": 3,
    "chnefflene": 2,
    "favo": 2,
    "pizzoccheri": 2,
    "casoncelli": 3,
    "canederli": 2,
    "spatzle": 1,
    "bigoli-in-salsa": 2,
    "bigoli-s-kacacim-ragu": 4,
    "cjarsons": 2,
    "tekvicove-gnocchi": 2,
    "trofie-al-pesto": 3,
    "trenette-al-pesto": 3,
    "tagliatelle-alla-bolognese": 3,
    "tortellini-in-brodo": 4,
    "lasagne-al-forno": 3,
    "pici-allaglione": 1,
    "pappardelle-al-cinghiale": 5,
    "strangozzi-alla-norcina": 5,
    "umbricelli-allaglione": 1,
    "vincisgrassi": 5,
    "tagliolini-in-brodo-sladke": 1,
    "spaghetti-alla-carbonara": 2,
    "bucatini-allamatriciana": 2,
    "cacio-e-pepe": 1,
    "spaghetti-alla-chitarra": 4,
    "sagne-e-fagioli": 1,
    "cavatelli-al-sugo": 2,
    "spaghetti-alle-vongole": 4,
    "ziti-alla-genovese": 3,
    "spaghetti-alla-puttanesca": 2,
    "paccheri-ai-frutti-di-mare": 5,
    "orecchiette-alle-cime-di-rapa": 2,
    "ciceri-e-tria": 1,
    "strascinati-con-mollica-e-peperoni-cruschi": 1,
    "ravioli-alla-potentina": 4,
    "fileja-alla-silana": 3,
    "rigatoni-alla-silana": 2,
    "pasta-alla-norma": 2,
    "busiate-al-pesto-trapanese": 2,
    "pasta-con-le-sarde": 4,
    "malloreddus-alla-campidanese": 3,
    "fregola-con-la-bottarga": 5,
    "culurgiones": 2,
    "spaghetti-aglio-olio-e-peperoncino": 1,
    "spaghetti-alla-nerano": 3,
    "gnocchi-alla-sorrentina": 2,
    "rigatoni-alla-gricia": 2,
    "penne-allarrabbiata": 1,
    "pasta-e-ceci": 1,
    "cappellacci-di-zucca": 3,
    "spaghetti-al-nero-di-seppia": 4,
    "maccheroni-al-ferretto": 3,
    "fusilli-al-ferretto": 1,
}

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
        "nameSk": NAME_SK_BY_ID.get(did),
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
        "restaurants": RESTAURANTS_BY_ID.get(did, []),
        "priceLevel": PRICE_LEVEL_BY_ID.get(did),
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
