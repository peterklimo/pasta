import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../state/providers.dart';
import '../widgets/ingredient_picker.dart';

/// Vyhladavanie podla dostupnych surovin.
///
/// Na mobile nema zmysel deliť obrazovku na dva uzke stlpce (vyber surovin
/// + vysledky vedla seba) - obe casti potrebuju plnu sirku. Namiesto toho su
/// oddelene ako dve zalozky.
class IngredientSearchScreen extends ConsumerWidget {
  const IngredientSearchScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final repoAsync = ref.watch(contentRepositoryProvider);
    final selected = ref.watch(availableIngredientIdsProvider);
    final matchesAsync = ref.watch(ingredientMatchesProvider);

    return DefaultTabController(
      length: 2,
      child: Scaffold(
        appBar: AppBar(
          title: const Text('Čo mám doma?'),
          bottom: TabBar(
            tabs: [
              Tab(text: 'Suroviny (${selected.length})'),
              Tab(
                text: matchesAsync.maybeWhen(
                  data: (matches) => 'Recepty (${matches.length})',
                  orElse: () => 'Recepty',
                ),
              ),
            ],
          ),
        ),
        body: repoAsync.when(
          loading: () => const Center(child: CircularProgressIndicator()),
          error: (err, stack) => Center(child: Text('Chyba: $err')),
          data: (repo) => TabBarView(
            children: [
              IngredientPicker(
                ingredients: repo.ingredients,
                selectedIds: selected,
                onChanged: (next) => ref
                    .read(availableIngredientIdsProvider.notifier)
                    .state = next,
              ),
              matchesAsync.when(
                loading: () => const Center(child: CircularProgressIndicator()),
                error: (err, stack) => Center(child: Text('Chyba: $err')),
                data: (matches) {
                  if (selected.isEmpty) {
                    return const Center(
                      child: Padding(
                        padding: EdgeInsets.all(16),
                        child: Text(
                          'Vyber si suroviny v záložke "Suroviny" a uvidíš najbližšie recepty.',
                          textAlign: TextAlign.center,
                        ),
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
            ],
          ),
        ),
      ),
    );
  }
}
