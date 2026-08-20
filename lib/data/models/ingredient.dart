enum IngredientCategory {
  maso,
  rybyMoreplody,
  zelenina,
  strukoviny,
  obilniny,
  mliecne,
  korenieByliny,
  orechy,
  ostatne,
}

IngredientCategory ingredientCategoryFromJson(String value) {
  switch (value) {
    case 'maso':
      return IngredientCategory.maso;
    case 'ryby_moreplody':
      return IngredientCategory.rybyMoreplody;
    case 'zelenina':
      return IngredientCategory.zelenina;
    case 'strukoviny':
      return IngredientCategory.strukoviny;
    case 'obilniny':
      return IngredientCategory.obilniny;
    case 'mliecne':
      return IngredientCategory.mliecne;
    case 'korenie_byliny':
      return IngredientCategory.korenieByliny;
    case 'orechy':
      return IngredientCategory.orechy;
    case 'ostatne':
      return IngredientCategory.ostatne;
    default:
      throw ArgumentError('Neznama kategoria suroviny: $value');
  }
}

class Ingredient {
  final String id;
  final String nameSk;
  final IngredientCategory category;
  final String iconPath;

  const Ingredient({
    required this.id,
    required this.nameSk,
    required this.category,
    this.iconPath = '',
  });

  factory Ingredient.fromJson(Map<String, dynamic> json) => Ingredient(
        id: json['id'] as String,
        nameSk: json['nameSk'] as String,
        category: ingredientCategoryFromJson(json['category'] as String),
        iconPath: (json['iconPath'] as String?) ?? '',
      );
}
