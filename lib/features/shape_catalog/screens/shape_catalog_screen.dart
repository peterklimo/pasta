import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../state/providers.dart';
import '../widgets/pasta_shape_icon.dart';

class ShapeCatalogScreen extends ConsumerWidget {
  const ShapeCatalogScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final repoAsync = ref.watch(contentRepositoryProvider);

    return Scaffold(
      appBar: AppBar(title: const Text('Katalóg tvarov cestovín')),
      body: repoAsync.when(
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (err, stack) => Center(child: Text('Chyba: $err')),
        data: (repo) => GridView.builder(
          padding: const EdgeInsets.all(16),
          gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
            crossAxisCount: 2,
            mainAxisSpacing: 12,
            crossAxisSpacing: 12,
            childAspectRatio: 0.95,
          ),
          itemCount: repo.pastaShapes.length,
          itemBuilder: (context, index) {
            final shape = repo.pastaShapes[index];
            final dishCount = repo.dishesByPastaShape(shape.id).length;
            return Card(
              child: InkWell(
                onTap: () => context.push('/shape/${shape.id}'),
                child: Padding(
                  padding: const EdgeInsets.all(12),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    mainAxisAlignment: MainAxisAlignment.end,
                    children: [
                      PastaShapeIcon(shapeId: shape.id, size: 56),
                      const SizedBox(height: 8),
                      Text(shape.name,
                          style: Theme.of(context).textTheme.titleMedium),
                      Text('$dishCount jedál'),
                    ],
                  ),
                ),
              ),
            );
          },
        ),
      ),
    );
  }
}
