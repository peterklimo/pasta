import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../data/models/dish.dart';
import '../data/repositories/content_repository.dart';

/// Nacita vsetky dataset subory raz pri starte appky. Obrazovky pockaju
/// na tento provider (AsyncValue) a zobrazia loading/error stav podla potreby.
final contentRepositoryProvider = FutureProvider<ContentRepository>((ref) {
  return ContentRepository.load();
});

/// Aktualne vybrany region na mape (napr. po kliknuti). Null = ziadny.
final selectedRegionIdProvider = StateProvider<String?>((ref) => null);

/// Suroviny, ktore ma pouzivatel "doma" - pouzite pri vyhladavani podla surovin.
final availableIngredientIdsProvider =
    StateProvider<Set<String>>((ref) => <String>{});

/// Rozsah casu prípravy (v minutach) pouzity pri filtrovani "podla casu varenia".
/// Napr. RangeValues(0, 30) = jedla hotove do 30 minut.
final cookingTimeFilterProvider = StateProvider<int?>((ref) => null);

/// Vysledok skorovania jedal podla dostupnych surovin, zoradeny od najlepsej zhody.
class DishMatch {
  final Dish dish;
  final int matchedCount;
  final int totalCount;
  final List<String> missingIngredientIds;

  const DishMatch({
    required this.dish,
    required this.matchedCount,
    required this.totalCount,
    required this.missingIngredientIds,
  });

  double get matchRatio => totalCount == 0 ? 0 : matchedCount / totalCount;
}

final ingredientMatchesProvider = Provider<AsyncValue<List<DishMatch>>>((ref) {
  final repoAsync = ref.watch(contentRepositoryProvider);
  final available = ref.watch(availableIngredientIdsProvider);

  return repoAsync.whenData((repo) {
    if (available.isEmpty) return const <DishMatch>[];

    final matches = repo.dishes.map((dish) {
      final total = dish.keyIngredientIds.toSet();
      final matched = total.intersection(available);
      final missing = total.difference(available);
      return DishMatch(
        dish: dish,
        matchedCount: matched.length,
        totalCount: total.length,
        missingIngredientIds: missing.toList(),
      );
    }).where((m) => m.matchedCount > 0).toList();

    matches.sort((a, b) => b.matchRatio.compareTo(a.matchRatio));
    return matches;
  });
});

/// Jedla filtrovane podla celkoveho casu prípravy (ak je cookingTimeFilterProvider nastaveny).
final timeFilteredDishesProvider = Provider<AsyncValue<List<Dish>>>((ref) {
  final repoAsync = ref.watch(contentRepositoryProvider);
  final maxMinutes = ref.watch(cookingTimeFilterProvider);

  return repoAsync.whenData((repo) {
    if (maxMinutes == null) return repo.dishes;
    return repo.dishes
        .where((d) =>
            d.totalTimeMinutes != null && d.totalTimeMinutes! <= maxMinutes)
        .toList();
  });
});

/// Fulltextovy hladany vyraz podla nazvu jedla.
final nameSearchQueryProvider = StateProvider<String>((ref) => '');

/// Jedla, ktorych nazov (SK aj IT) obsahuje hladany vyraz (bez ohladu na velkost pismen).
/// Prazdny vyraz = prazdny zoznam (nezobrazujeme vsetko, kym pouzivatel nic nezada).
final searchedDishesProvider = Provider<AsyncValue<List<Dish>>>((ref) {
  final repoAsync = ref.watch(contentRepositoryProvider);
  final query = ref.watch(nameSearchQueryProvider).trim().toLowerCase();

  return repoAsync.whenData((repo) {
    if (query.isEmpty) return const <Dish>[];
    return repo.dishes
        .where((d) =>
            d.displayName.toLowerCase().contains(query) ||
            d.nameIt.toLowerCase().contains(query))
        .toList();
  });
});

/// Maximalna financna narocnost (1-5 hviezdiciek), pouzita pri filtrovani "podla ceny".
final priceLevelFilterProvider = StateProvider<int?>((ref) => null);

/// Jedla filtrovane podla financnej narocnosti (ak je priceLevelFilterProvider nastaveny).
final priceFilteredDishesProvider = Provider<AsyncValue<List<Dish>>>((ref) {
  final repoAsync = ref.watch(contentRepositoryProvider);
  final maxLevel = ref.watch(priceLevelFilterProvider);

  return repoAsync.whenData((repo) {
    if (maxLevel == null) return repo.dishes;
    return repo.dishes
        .where((d) => d.priceLevel != null && d.priceLevel! <= maxLevel)
        .toList();
  });
});
