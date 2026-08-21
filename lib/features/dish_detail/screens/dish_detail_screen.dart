import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:url_launcher/url_launcher.dart';

import '../../../data/models/dish.dart';
import '../../../data/models/restaurant.dart';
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

class _YoutubeThumbnail extends StatelessWidget {
  const _YoutubeThumbnail({required this.dish});

  final Dish dish;

  @override
  Widget build(BuildContext context) {
    final url = dish.youtubeUrl;
    final thumbnailUrl = dish.youtubeThumbnailUrl;
    if (url == null || thumbnailUrl == null) return const SizedBox.shrink();

    return InkWell(
      borderRadius: BorderRadius.circular(12),
      onTap: () =>
          launchUrl(Uri.parse(url), mode: LaunchMode.externalApplication),
      child: ClipRRect(
        borderRadius: BorderRadius.circular(12),
        child: AspectRatio(
          aspectRatio: 16 / 9,
          child: Stack(
            fit: StackFit.expand,
            children: [
              Image.network(
                thumbnailUrl,
                fit: BoxFit.cover,
                errorBuilder: (context, error, stack) => Container(
                  color: Theme.of(context).colorScheme.surfaceContainerHighest,
                ),
              ),
              Container(color: Colors.black.withValues(alpha: 0.15)),
              const Center(
                child: Icon(
                  Icons.play_circle_fill,
                  color: Colors.white,
                  size: 56,
                ),
              ),
              Positioned(
                left: 8,
                bottom: 8,
                child: Text(
                  'Video recept na YouTube',
                  style: Theme.of(context).textTheme.labelLarge?.copyWith(
                        color: Colors.white,
                        shadows: const [
                          Shadow(blurRadius: 4, color: Colors.black),
                        ],
                      ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class _RestaurantTile extends StatelessWidget {
  const _RestaurantTile({required this.restaurant});

  final Restaurant restaurant;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 4),
      child: InkWell(
        onTap: () => launchUrl(
          Uri.parse(restaurant.tripadvisorUrl),
          mode: LaunchMode.externalApplication,
        ),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Padding(
              padding: EdgeInsets.only(top: 2),
              child: Icon(Icons.restaurant_menu, size: 18),
            ),
            const SizedBox(width: 8),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    restaurant.name,
                    style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                          color: Theme.of(context).colorScheme.primary,
                          decoration: TextDecoration.underline,
                        ),
                  ),
                  Text(
                    restaurant.rating != null
                        ? '${restaurant.city} · ${restaurant.rating} ★ (TripAdvisor)'
                        : '${restaurant.city} · TripAdvisor',
                    style: Theme.of(context).textTheme.bodySmall,
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}

/// Zalozka "Recept" - kluczove suroviny, video a postup pripravy.
class _RecipeTab extends StatelessWidget {
  const _RecipeTab({required this.dish, required this.ingredientNames});

  final Dish dish;
  final List<String> ingredientNames;

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        Text('Kľúčové suroviny',
            style: Theme.of(context).textTheme.titleMedium),
        const SizedBox(height: 8),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: [
            for (final name in ingredientNames) Chip(label: Text(name)),
          ],
        ),
        if (dish.youtubeVideoId != null) ...[
          const SizedBox(height: 16),
          _YoutubeThumbnail(dish: dish),
        ],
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
    );
  }
}

/// Zalozka "Reštaurácie" - kde sa da jedlo ochutnat.
class _RestaurantsTab extends StatelessWidget {
  const _RestaurantsTab({required this.restaurants});

  final List<Restaurant> restaurants;

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        for (final restaurant in restaurants) _RestaurantTile(restaurant: restaurant),
      ],
    );
  }
}

/// Spolocna hlavicka zobrazena nad obidvomi zalozkami - region, tvar,
/// casove/cenove udaje, taliansky nazov a slovenske zhrnutie.
class _DishHeader extends StatelessWidget {
  const _DishHeader({required this.dish, required this.region, required this.shape});

  final Dish dish;
  final String? region;
  final String? shape;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 16, 16, 8),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          if (region != null)
            Text('Región: $region',
                style: Theme.of(context).textTheme.titleMedium),
          if (shape != null)
            Text('Tvar cestovín: $shape',
                style: Theme.of(context).textTheme.titleMedium),
          if (dish.nameSk != null)
            Padding(
              padding: const EdgeInsets.only(top: 2),
              child: Text(
                'Taliansky názov: ${dish.nameIt}',
                style: Theme.of(context).textTheme.bodySmall,
              ),
            ),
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
              if (dish.priceLevel != null)
                Chip(
                  avatar: const Icon(Icons.euro_outlined, size: 18),
                  label: Text('★' * dish.priceLevel!),
                ),
            ],
          ),
          const SizedBox(height: 12),
          Text(dish.description),
        ],
      ),
    );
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
        final ingredientNames = dish.keyIngredientIds
            .map((id) => repo.ingredientById(id)?.nameSk ?? id)
            .toList();
        final hasRestaurants = dish.restaurants.isNotEmpty;

        final header = _DishHeader(
          dish: dish,
          region: region?.nameSk,
          shape: shape?.name,
        );
        final recipeTab = _RecipeTab(dish: dish, ingredientNames: ingredientNames);

        if (!hasRestaurants) {
          return Scaffold(
            appBar: AppBar(title: Text(dish.displayName)),
            body: Column(
              children: [
                header,
                Expanded(child: recipeTab),
              ],
            ),
          );
        }

        return DefaultTabController(
          length: 2,
          child: Scaffold(
            appBar: AppBar(
              title: Text(dish.displayName),
              bottom: const TabBar(
                tabs: [
                  Tab(text: 'Recept'),
                  Tab(text: 'Reštaurácie'),
                ],
              ),
            ),
            body: Column(
              children: [
                header,
                Expanded(
                  child: TabBarView(
                    children: [
                      recipeTab,
                      _RestaurantsTab(restaurants: dish.restaurants),
                    ],
                  ),
                ),
              ],
            ),
          ),
        );
      },
    );
  }
}
