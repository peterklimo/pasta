import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../state/providers.dart';
import '../widgets/pasta_shape_icon.dart';

class ShapeDetailScreen extends ConsumerWidget {
  const ShapeDetailScreen({super.key, required this.shapeId});

  final String shapeId;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final repoAsync = ref.watch(contentRepositoryProvider);

    return repoAsync.when(
      loading: () => const Scaffold(
          body: Center(child: CircularProgressIndicator())),
      error: (err, stack) =>
          Scaffold(body: Center(child: Text('Chyba: $err'))),
      data: (repo) {
        final shape = repo.pastaShapeById(shapeId);
        if (shape == null) {
          return const Scaffold(body: Center(child: Text('Tvar sa nenašiel.')));
        }
        final dishes = repo.dishesByPastaShape(shapeId);

        return Scaffold(
          appBar: AppBar(title: Text(shape.name)),
          body: ListView(
            padding: const EdgeInsets.all(16),
            children: [
              Center(child: PastaShapeIcon(shapeId: shape.id, size: 120)),
              const SizedBox(height: 16),
              Text(shape.description),
              if (shape.composition.isNotEmpty) ...[
                const SizedBox(height: 16),
                Text('Zloženie cesta',
                    style: Theme.of(context).textTheme.titleMedium),
                const SizedBox(height: 4),
                Text(shape.composition),
              ],
              const SizedBox(height: 16),
              Text('Jedlá s týmto tvarom',
                  style: Theme.of(context).textTheme.titleMedium),
              for (final dish in dishes)
                ListTile(
                  title: Text(dish.displayName),
                  subtitle: Text(
                    repo.regionById(dish.regionId)?.nameSk ?? '',
                  ),
                  onTap: () => context.push('/dish/${dish.id}'),
                ),
            ],
          ),
        );
      },
    );
  }
}
