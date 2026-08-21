import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../state/providers.dart';

/// Fulltextove vyhladavanie jedal podla nazvu.
class SearchScreen extends ConsumerWidget {
  const SearchScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final query = ref.watch(nameSearchQueryProvider);
    final dishesAsync = ref.watch(searchedDishesProvider);

    return Scaffold(
      appBar: AppBar(
        title: TextField(
          autofocus: true,
          textInputAction: TextInputAction.search,
          decoration: const InputDecoration(
            hintText: 'Hľadať jedlo podľa názvu...',
            border: InputBorder.none,
          ),
          onChanged: (value) =>
              ref.read(nameSearchQueryProvider.notifier).state = value,
        ),
        actions: [
          if (query.isNotEmpty)
            IconButton(
              icon: const Icon(Icons.clear),
              onPressed: () =>
                  ref.read(nameSearchQueryProvider.notifier).state = '',
            ),
        ],
      ),
      body: dishesAsync.when(
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (err, stack) => Center(child: Text('Chyba: $err')),
        data: (dishes) {
          if (query.trim().isEmpty) {
            return const Center(
              child: Padding(
                padding: EdgeInsets.all(16),
                child: Text('Začni písať názov jedla, napr. "carbonara".'),
              ),
            );
          }
          if (dishes.isEmpty) {
            return const Center(
              child: Text('Nič sme nenašli.'),
            );
          }
          return ListView.builder(
            itemCount: dishes.length,
            itemBuilder: (context, index) {
              final dish = dishes[index];
              return ListTile(
                title: Text(dish.displayName),
                subtitle: Text(dish.nameIt),
                onTap: () => context.push('/dish/${dish.id}'),
              );
            },
          );
        },
      ),
    );
  }
}
