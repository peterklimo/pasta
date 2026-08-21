import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../state/providers.dart';

/// Vyhladavanie podla financnej narocnosti (1-5 hviezdiciek).
class PriceSearchScreen extends ConsumerWidget {
  const PriceSearchScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final maxLevel = ref.watch(priceLevelFilterProvider);
    final dishesAsync = ref.watch(priceFilteredDishesProvider);

    return Scaffold(
      appBar: AppBar(title: const Text('Podľa finančnej náročnosti')),
      body: Column(
        children: [
          Padding(
            padding: const EdgeInsets.all(16),
            child: Wrap(
              spacing: 8,
              children: [
                for (var level = 1; level <= 5; level++)
                  ChoiceChip(
                    label: Text('do ${'★' * level}'),
                    selected: maxLevel == level,
                    onSelected: (isSelected) {
                      ref.read(priceLevelFilterProvider.notifier).state =
                          isSelected ? level : null;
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
                        'Žiadne jedlá nezodpovedajú filtru.',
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
                      subtitle: dish.priceLevel != null
                          ? Text('★' * dish.priceLevel!)
                          : null,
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
