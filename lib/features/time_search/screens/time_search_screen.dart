import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../state/providers.dart';

/// Vyhladavanie podla celkoveho casu pripravy.
///
/// POZNAMKA: v aktualnom datasete (assets/data/dishes.json) su
/// prepTimeMinutes/cookTimeMinutes zatial null pre vsetky jedla - tato
/// obrazovka je funkcna, ale zoznam bude prazdny, kym sa casy nedoplnia
/// (dalsi krok obsahovej prace, pozri README v datovej scheme).
class TimeSearchScreen extends ConsumerWidget {
  const TimeSearchScreen({super.key});

  static const List<int> _presets = [15, 30, 45, 60, 90];

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final maxMinutes = ref.watch(cookingTimeFilterProvider);
    final dishesAsync = ref.watch(timeFilteredDishesProvider);

    return Scaffold(
      appBar: AppBar(title: const Text('Podľa času varenia')),
      body: Column(
        children: [
          Padding(
            padding: const EdgeInsets.all(16),
            child: Wrap(
              spacing: 8,
              children: [
                for (final minutes in _presets)
                  ChoiceChip(
                    label: Text('do $minutes min'),
                    selected: maxMinutes == minutes,
                    onSelected: (isSelected) {
                      ref.read(cookingTimeFilterProvider.notifier).state =
                          isSelected ? minutes : null;
                    },
                  ),
              ],
            ),
          ),
          Expanded(
            child: dishesAsync.when(
              loading: () => const Center(child: CircularProgressIndicator()),
              error: (err, stack) => Center(child: Text('Chyba: $err')),
              data: (dishes) {
                if (dishes.isEmpty) {
                  return const Center(
                    child: Padding(
                      padding: EdgeInsets.all(16),
                      child: Text(
                        'Žiadne jedlá nezodpovedajú filtru (alebo časy prípravy ešte neboli doplnené do datasetu).',
                        textAlign: TextAlign.center,
                      ),
                    ),
                  );
                }
                return ListView.builder(
                  itemCount: dishes.length,
                  itemBuilder: (context, index) {
                    final dish = dishes[index];
                    return ListTile(
                      title: Text(dish.displayName),
                      subtitle: Text('${dish.totalTimeMinutes} min spolu'),
                      onTap: () => context.push('/dish/${dish.id}'),
                    );
                  },
                );
              },
            ),
          ),
        ],
      ),
    );
  }
}
