import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../data/models/dish.dart';
import '../../../state/providers.dart';

String _difficultyLabel(Difficulty difficulty) {
  switch (difficulty) {
    case Difficulty.lahke:
      return 'Ľahké';
    case Difficulty.stredne:
      return 'Stredné';
    case Difficulty.narocne:
      return 'Náročné';
  }
}

class DishDetailScreen extends ConsumerWidget {
  const DishDetailScreen({super.key, required this.dishId});

  final String dishId;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final repoAsync = ref.watch(contentRepositoryProvider);

    return repoAsync.when(
      loading: () => const Scaffold(
          body: Center(child: CircularProgressIndicator())),
      error: (err, stack) =>
          Scaffold(body: Center(child: Text('Chyba: $err'))),
      data: (repo) {
        Dish? dish;
        for (final d in repo.dishes) {
          if (d.id == dishId) {
            dish = d;
            break;
          }
        }
        if (dish == null) {
          return const Scaffold(body: Center(child: Text('Jedlo sa nenašlo.')));
        }

        final region = repo.regionById(dish.regionId);
        final shape = repo.pastaShapeById(dish.pastaShapeId);

        return Scaffold(
          appBar: AppBar(title: Text(dish.displayName)),
          body: ListView(
            padding: const EdgeInsets.all(16),
            children: [
              if (region != null)
                Text('Región: ${region.nameSk}',
                    style: Theme.of(context).textTheme.titleMedium),
              if (shape != null)
                Text('Tvar cestovín: ${shape.name}',
                    style: Theme.of(context).textTheme.titleMedium),
              const SizedBox(height: 12),
              Wrap(
                spacing: 8,
                runSpacing: 8,
                children: [
                  if (dish.totalTimeMinutes != null)
                    Chip(
                      avatar: const Icon(Icons.timer_outlined, size: 18),
                      label: Text('${dish.totalTimeMinutes} min spolu'
                          ' (príprava ${dish.prepTimeMinutes ?? 0}'
                          ' + varenie ${dish.cookTimeMinutes ?? 0})'),
                    ),
                  if (dish.servings != null)
                    Chip(
                      avatar: const Icon(Icons.restaurant_outlined, size: 18),
                      label: Text('${dish.servings} porcie'),
                    ),
                  if (dish.difficulty != null)
                    Chip(
                      avatar: const Icon(Icons.bar_chart, size: 18),
                      label: Text(_difficultyLabel(dish.difficulty!)),
                    ),
                ],
              ),
              const SizedBox(height: 12),
              Text(dish.description),
              const SizedBox(height: 16),
              Text('Kľúčové suroviny',
                  style: Theme.of(context).textTheme.titleMedium),
              const SizedBox(height: 8),
              Wrap(
                spacing: 8,
                runSpacing: 8,
                children: [
                  for (final ingId in dish.keyIngredientIds)
                    Chip(
                      label: Text(repo.ingredientById(ingId)?.nameSk ?? ingId),
                    ),
                ],
              ),
              const SizedBox(height: 16),
              if (dish.recipeSteps.isEmpty)
                const Text(
                  'Podrobný postup prípravy zatiaľ nie je vyplnený.',
                  style: TextStyle(fontStyle: FontStyle.italic),
                )
              else ...[
                Text('Postup', style: Theme.of(context).textTheme.titleMedium),
                for (var i = 0; i < dish.recipeSteps.length; i++)
                  Padding(
                    padding: const EdgeInsets.only(top: 4),
                    child: Text('${i + 1}. ${dish.recipeSteps[i]}'),
                  ),
              ],
            ],
          ),
        );
      },
    );
  }
}
