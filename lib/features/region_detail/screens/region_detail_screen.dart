import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../state/providers.dart';

class RegionDetailScreen extends ConsumerWidget {
  const RegionDetailScreen({super.key, required this.regionId});

  final String regionId;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final repoAsync = ref.watch(contentRepositoryProvider);

    return repoAsync.when(
      loading: () => const Scaffold(
          body: Center(child: CircularProgressIndicator())),
      error: (err, stack) =>
          Scaffold(body: Center(child: Text('Chyba: $err'))),
      data: (repo) {
        final region = repo.regionById(regionId);
        if (region == null) {
          return const Scaffold(body: Center(child: Text('Región sa nenašiel.')));
        }
        final dishes = repo.dishesByRegion(regionId);

        return Scaffold(
          appBar: AppBar(title: Text(region.nameSk)),
          body: ListView.builder(
            padding: const EdgeInsets.all(16),
            itemCount: dishes.length,
            itemBuilder: (context, index) {
              final dish = dishes[index];
              final shape = repo.pastaShapeById(dish.pastaShapeId);
              return Card(
                child: ListTile(
                  title: Text(dish.displayName),
                  subtitle:
                      Text(shape != null ? 'Tvar: ${shape.name}' : ''),
                  onTap: () => context.push('/dish/${dish.id}'),
                ),
              );
            },
          ),
        );
      },
    );
  }
}
