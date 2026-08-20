# Talianske cestoviny — Flutter starter projekt

Toto je funkčná kostra appky nadväzujúca na predchádzajúce kroky (zoznam jedál → výber technológie Flutter/Dart → dátová schéma). Obsahuje kompletnú, spustiteľnú štruktúru projektu vrátane interaktívnej mapy regiónov, načítavania dát, a štyroch obrazoviek vyhľadávania (mapa, suroviny, čas varenia, katalóg tvarov).

## Ako spustiť

Vyžaduje nainštalovaný [Flutter SDK](https://docs.flutter.dev/get-started/install) (stabilný kanál). V tomto prostredí, kde bol projekt vygenerovaný, Flutter SDK nie je k dispozícii, takže kód **nebol skompilovaný ani spustený** — bol napísaný a ručne prekontrolovaný (importy, cesty k súborom, typová konzistencia), ale prvé spustenie je potrebné vykonať u teba lokálne alebo v CI:

```bash
flutter pub get
flutter run          # spustí appku na pripojenom Android zariadení/emulátore
```

## Prehľad štruktúry (`lib/`)

```
lib/
├── main.dart                    Vstupný bod, obalí appku do ProviderScope (Riverpod)
├── app.dart                     MaterialApp.router + téma + router
├── core/
│   ├── theme/app_theme.dart     Farebná téma appky (jedno miesto na úpravu)
│   ├── router/app_router.dart   Definícia všetkých ciest (go_router)
│   └── widgets/home_screen.dart Úvodná obrazovka so 4 dlaždicami (mapa/suroviny/čas/tvary)
├── data/
│   ├── models/                  Region, PastaShape, Ingredient, Dish (fromJson)
│   └── repositories/
│       └── content_repository.dart   Načíta všetky assets/data/*.json do pamäte
├── state/
│   └── providers.dart           Riverpod providery: repozitár, výber regiónu,
│                                 vybrané suroviny, skórovanie zhody, filter podľa času
└── features/
    ├── map/
    │   ├── data/region_svg_paths.dart   Autogenerované SVG cesty regiónov (viď nižšie)
    │   └── widgets/
    │       ├── italy_regions_map.dart   Interaktívna mapa (tap → onRegionTap)
    │       └── italy_map_painter.dart   CustomPainter, ktorý mapu vykresľuje
    ├── region_detail/           Zoznam jedál v regióne
    ├── dish_detail/             Detail jedla (suroviny, popis, postup ak je vyplnený)
    ├── ingredient_search/       "Čo mám doma?" — výber surovín + zoradené zhody
    ├── time_search/             Filter podľa času prípravy
    └── shape_catalog/           Katalóg tvarov cestovín + detail s prepojenými jedlami
```

Dátové súbory (`assets/data/*.json`) sú rovnaké ako v `pasta_datova_schema.zip` z predchádzajúceho kroku — tento projekt ich len skopíroval do `assets/data/` a načítava cez `ContentRepository`.

## Mapa regiónov — ako funguje

Namiesto ručne kresleného/vymysleného tvaru Talianska som použil **skutočnú, otvorene licencovanú mapu regiónov**: balík [`@svg-maps/italy`](https://www.npmjs.com/package/@svg-maps/italy) (CC BY 4.0, pôvodne z [mapsvg.com](https://mapsvg.com/maps/italy)). Skript `build_region_map.py` v koreni projektu:

1. stiahne balík priamo z npm registry,
2. premenuje anglické id regiónov na slugy zhodné s `Region.id` v `regions.json` (napr. `aosta-valley` → `valle-daosta`, `piedmont` → `piemonte`),
3. vygeneruje `assets/svg/italy_regions.svg` (vizuálna referencia/možnosť ďalšieho spracovania) a `lib/features/map/data/region_svg_paths.dart` (SVG cesty zabudované priamo do Dart kódu).

Overil som, že **všetkých 20 regiónov z balíka sa 1:1 zhoduje** s naším zoznamom regiónov (žiadny chýbajúci, žiadny naviac).

**Prečo cesty v Dart kóde, a nie `flutter_svg` widget:** `flutter_svg` vie SVG pekne vykresliť, ale nevie samo povedať "na ktorý konkrétny `<path>` používateľ klikol". Preto `ItalyRegionsMap` (`lib/features/map/widgets/italy_regions_map.dart`) robí toto:

- pri prvom zobrazení naparsuje všetky SVG `d` reťazce cez balík `path_drawing` (`parseSvgPathData`) na Flutter `Path` objekty,
- tie isté `Path` objekty sa použijú **aj na vykreslenie** (`CustomPaint` + `ItalyMapPainter`), **aj na detekciu kliknutia** (`Path.contains(...)`) — takže vykreslená a klikateľná oblasť si vždy presne zodpovedajú,
- `FittedBox` okolo `SizedBox` s pevnou veľkosťou podľa SVG `viewBox` (610×793) rieši škálovanie na ľubovoľnú veľkosť obrazovky bez ručného prepočítavania súradníc.

Ak by si neskôr chcel vizuálne bohatšiu mapu (napr. s teplotnou/farebnou škálou podľa počtu jedál), farby v `ItalyMapPainter` sa dajú jednoducho naviazať na dáta namiesto pevných hodnôt.

## Čo je hotové vs. čo ešte treba doplniť

**Hotové a funkčné:**
- Kompletná navigácia medzi všetkými 4 spôsobmi vyhľadávania + detailami
- Interaktívna klikateľná mapa všetkých 20 regiónov (reálne hranice, nie priblíženie)
- Načítanie a prehliadanie 46 jedál, 41 tvarov cestovín, 78 surovín
- Vyhľadávanie podľa surovín so skórovaním zhody a zoznamom chýbajúcich surovín
- Katalóg tvarov cestovín previazaný na jedlá

**Zatiaľ chýba (vedomo, nebolo súčasťou tohto kroku):**
- Presné recepty (kroky, gramáž), časy prípravy/varenia — v `dishes.json` sú tieto polia `null`/prázdne, takže obrazovka "Podľa času varenia" bude zatiaľ prázdna, kým sa časy nedoplnia
- Skutočné obrázky jedál/regiónov/surovín (cesty v `imagePath`/`iconPath` existujú, súbory nie)
- Vizuálny dizajn/UX polish (farby, fonty, animácie) — aktuálne je len funkčná Material 3 kostra
- Testy (priečinok `test/` je pripravený, ale prázdny)
- Overenie kompiláciou vo Flutter SDK (nebolo možné v tomto prostredí, pozri vyššie)

## Závislosti (`pubspec.yaml`)

| Balík | Účel |
|---|---|
| `flutter_riverpod` | správa stavu (repozitár, filtre, výbery) |
| `go_router` | deklaratívne routovanie medzi obrazovkami |
| `path_drawing` | parsovanie SVG `d` ciest na Flutter `Path` (mapa regiónov) |

## Atribúcia

Mapa regiónov Talianska je odvodená z balíka `@svg-maps/italy`, ktorý je postavený na mape [MapSVG](https://mapsvg.com/maps/italy), licencovanej pod [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Poznámka o pôvode je aj priamo v komentári na začiatku `assets/svg/italy_regions.svg`.
