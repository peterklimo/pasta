import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../state/providers.dart';
import '../widgets/italy_regions_map.dart';

class MapScreen extends ConsumerWidget {
  const MapScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final repoAsync = ref.watch(contentRepositoryProvider);
    final selectedRegionId = ref.watch(selectedRegionIdProvider);

    return Scaffold(
      appBar: AppBar(title: const Text('Regióny Talianska')),
      body: repoAsync.when(
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (err, stack) => Center(child: Text('Chyba pri načítaní dát: $err')),
        data: (repo) {
          final selectedRegion = selectedRegionId == null
              ? null
              : repo.regionById(selectedRegionId);

          return Column(
            children: [
              Expanded(
                child: Padding(
                  padding: const EdgeInsets.all(16),
                  child: ItalyRegionsMap(
                    selectedRegionId: selectedRegionId,
                    onRegionTap: (regionId) {
                      ref.read(selectedRegionIdProvider.notifier).state =
                          regionId;
                    },
                  ),
                ),
              ),
              if (selectedRegion != null)
                _SelectedRegionBar(
                  regionName: selectedRegion.nameSk,
                  dishCount: repo.dishesByRegion(selectedRegion.id).length,
                  onOpen: () => context.push('/region/${selectedRegion.id}'),
                ),
            ],
          );
        },
      ),
    );
  }
}

class _SelectedRegionBar extends StatelessWidget {
  const _SelectedRegionBar({
    required this.regionName,
    required this.dishCount,
    required this.onOpen,
  });

  final String regionName;
  final int dishCount;
  final VoidCallback onOpen;

  @override
  Widget build(BuildContext context) {
    return Material(
      color: Theme.of(context).colorScheme.surfaceContainerHighest,
      child: ListTile(
        title: Text(regionName),
        subtitle: Text('$dishCount typických jedál'),
        trailing: const Icon(Icons.chevron_right),
        onTap: onOpen,
      ),
    );
  }
}
