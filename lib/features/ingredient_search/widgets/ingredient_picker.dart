import 'package:flutter/material.dart';

import '../../../data/models/ingredient.dart';

/// Zoznam surovin s checkboxami, zoskupeny podla kategorie, na vyber
/// "co mam doma".
class IngredientPicker extends StatelessWidget {
  const IngredientPicker({
    super.key,
    required this.ingredients,
    required this.selectedIds,
    required this.onChanged,
  });

  final List<Ingredient> ingredients;
  final Set<String> selectedIds;
  final ValueChanged<Set<String>> onChanged;

  @override
  Widget build(BuildContext context) {
    final grouped = <IngredientCategory, List<Ingredient>>{};
    for (final ing in ingredients) {
      grouped.putIfAbsent(ing.category, () => []).add(ing);
    }

    return ListView(
      children: [
        for (final entry in grouped.entries) ...[
          Padding(
            padding: const EdgeInsets.fromLTRB(16, 16, 16, 4),
            child: Text(
              _categoryLabel(entry.key),
              style: Theme.of(context)
                  .textTheme
                  .titleSmall
                  ?.copyWith(fontWeight: FontWeight.bold),
            ),
          ),
          Wrap(
            spacing: 6,
            runSpacing: 0,
            children: [
              for (final ing in entry.value)
                Padding(
                  padding: const EdgeInsets.symmetric(horizontal: 4),
                  child: FilterChip(
                    label: Text(ing.nameSk),
                    selected: selectedIds.contains(ing.id),
                    onSelected: (isSelected) {
                      final next = Set<String>.from(selectedIds);
                      if (isSelected) {
                        next.add(ing.id);
                      } else {
                        next.remove(ing.id);
                      }
                      onChanged(next);
                    },
                  ),
                ),
            ],
          ),
        ],
      ],
    );
  }

  String _categoryLabel(IngredientCategory category) {
    switch (category) {
      case IngredientCategory.maso:
        return 'Mäso a mäsové výrobky';
      case IngredientCategory.rybyMoreplody:
        return 'Ryby a morské plody';
      case IngredientCategory.zelenina:
        return 'Zelenina';
      case IngredientCategory.strukoviny:
        return 'Strukoviny';
      case IngredientCategory.obilniny:
        return 'Obilniny';
      case IngredientCategory.mliecne:
        return 'Mliečne a syry';
      case IngredientCategory.korenieByliny:
        return 'Korenie a bylinky';
      case IngredientCategory.orechy:
        return 'Orechy';
      case IngredientCategory.ostatne:
        return 'Ostatné';
    }
  }
}
