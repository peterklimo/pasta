import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../state/providers.dart';
import '../widgets/ingredient_picker.dart';

class IngredientSearchScreen extends ConsumerWidget {
  const IngredientSearchScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final repoAsync = ref.watch(contentRepositoryProvider);
    final selected = ref.watch(availableIngredientIdsProvider);
    final matchesAsync = ref.watch(ingredientMatchesProvider);

    return Scaffold(
      appBar: AppBar(title: const Text('Čo mám doma?')),
      body: repoAsync.when(
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (err, stack) => Center(child: Text('Chyba: $err')),
        data: (repo) => Row(
          children: [
            Expanded(
              flex: 3,
              child: IngredientPicker(
                ingredients: repo.ingredients,
                selectedIds: selected,
                onChanged: (next) => ref
                    .read(availableIngredientIdsProvider.notifier)
                    .state = next,
              ),
            ),
            const VerticalDivider(width: 1),
            Expanded(
              flex: 2,
              child: matchesAsync.when(
                loading: () => const Center(child: CircularProgressIndicator()),
                error: (err, stack) => Center(child: Text('Chyba: $err')),
                data: (matches) {
                  if (selected.isEmpty) {
                    return const Center(
                      child: Padding(
                        padding: EdgeInsets.all(16),
                        child: Text('Vyber si suroviny vľavo a uvidíš najbližšie recepty.'),
                      ),
                    );
                  }
                  if (matches.isEmpty) {
                    return const Center(
                      child: Text('Zatiaľ žiadna zhoda.'),
                    );
                  }
                  return ListView.builder(
                    itemCount: matches.length,
                    itemBuilder: (context, index) {
                      final m = matches[index];
                      final missingNames = m.missingIngredientIds
                          .map((id) => repo.ingredientById(id)?.nameSk ?? id)
                          .join(', ');
                      return ListTile(
                        title: Text(m.dish.displayName),
                        subtitle: Text(
                          m.missingIngredientIds.isEmpty
                              ? 'Máš všetky suroviny!'
                              : 'Chýba: $missingNames',
                        ),
                        trailing: Text('${m.matchedCount}/${m.totalCount}'),
                        onTap: () => context.push('/dish/${m.dish.id}'),
                      );
                    },
                  );
                },
              ),
            ),
          ],
        ),
      ),
    );
  }
}
