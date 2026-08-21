import 'restaurant.dart';

enum Difficulty { lahke, stredne, narocne }

Difficulty? difficultyFromJson(String? value) {
  switch (value) {
    case null:
      return null;
    case 'lahke':
      return Difficulty.lahke;
    case 'stredne':
      return Difficulty.stredne;
    case 'narocne':
      return Difficulty.narocne;
    default:
      throw ArgumentError('Neznama narocnost: $value');
  }
}

class Dish {
  final String id;
  final String nameIt;
  final String? nameSk;
  final String regionId;
  final String pastaShapeId;
  final List<String> keyIngredientIds;
  final String description;
  final List<String> recipeSteps;
  final int? prepTimeMinutes;
  final int? cookTimeMinutes;
  final int? servings;
  final Difficulty? difficulty;
  final String imagePath;
  final String? youtubeVideoId;
  final List<Restaurant> restaurants;
  final int? priceLevel;

  const Dish({
    required this.id,
    required this.nameIt,
    this.nameSk,
    required this.regionId,
    required this.pastaShapeId,
    required this.keyIngredientIds,
    this.description = '',
    this.recipeSteps = const [],
    this.prepTimeMinutes,
    this.cookTimeMinutes,
    this.servings,
    this.difficulty,
    this.imagePath = '',
    this.youtubeVideoId,
    this.restaurants = const [],
    this.priceLevel,
  });

  /// Celkovy cas (priprava + varenie) v minutach, ak su oba/aspon jeden znamy.
  int? get totalTimeMinutes {
    if (prepTimeMinutes == null && cookTimeMinutes == null) return null;
    return (prepTimeMinutes ?? 0) + (cookTimeMinutes ?? 0);
  }

  /// Zobrazovany nazov - uprednostni slovensky preklad, inak taliansky original.
  String get displayName => nameSk ?? nameIt;

  /// Odkaz na YouTube video s receptom, ak je k dispozicii.
  String? get youtubeUrl =>
      youtubeVideoId == null ? null : 'https://www.youtube.com/watch?v=$youtubeVideoId';

  /// Miniatura YouTube videa (staticka URL zo standardnej CDN konvencie).
  String? get youtubeThumbnailUrl => youtubeVideoId == null
      ? null
      : 'https://img.youtube.com/vi/$youtubeVideoId/hqdefault.jpg';

  factory Dish.fromJson(Map<String, dynamic> json) => Dish(
        id: json['id'] as String,
        nameIt: json['nameIt'] as String,
        nameSk: json['nameSk'] as String?,
        regionId: json['regionId'] as String,
        pastaShapeId: json['pastaShapeId'] as String,
        keyIngredientIds:
            (json['keyIngredientIds'] as List).cast<String>(),
        description: (json['description'] as String?) ?? '',
        recipeSteps:
            (json['recipeSteps'] as List?)?.cast<String>() ?? const [],
        prepTimeMinutes: json['prepTimeMinutes'] as int?,
        cookTimeMinutes: json['cookTimeMinutes'] as int?,
        servings: json['servings'] as int?,
        difficulty: difficultyFromJson(json['difficulty'] as String?),
        imagePath: (json['imagePath'] as String?) ?? '',
        youtubeVideoId: json['youtubeVideoId'] as String?,
        restaurants: (json['restaurants'] as List?)
                ?.map((e) => Restaurant.fromJson(e as Map<String, dynamic>))
                .toList() ??
            const [],
        priceLevel: json['priceLevel'] as int?,
      );
}
