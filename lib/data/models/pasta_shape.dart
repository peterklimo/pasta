enum PastaShapeCategory { cerstve, susene, plnene, haluskyKnedle }

PastaShapeCategory pastaShapeCategoryFromJson(String value) {
  switch (value) {
    case 'cerstve':
      return PastaShapeCategory.cerstve;
    case 'susene':
      return PastaShapeCategory.susene;
    case 'plnene':
      return PastaShapeCategory.plnene;
    case 'halusky_knedle':
      return PastaShapeCategory.haluskyKnedle;
    default:
      throw ArgumentError('Neznama kategoria tvaru cestovin: $value');
  }
}

class PastaShape {
  final String id;
  final String name;
  final PastaShapeCategory category;
  final String description;
  final String composition;
  final String imagePath;

  const PastaShape({
    required this.id,
    required this.name,
    required this.category,
    this.description = '',
    this.composition = '',
    this.imagePath = '',
  });

  factory PastaShape.fromJson(Map<String, dynamic> json) => PastaShape(
        id: json['id'] as String,
        name: json['name'] as String,
        category: pastaShapeCategoryFromJson(json['category'] as String),
        description: (json['description'] as String?) ?? '',
        composition: (json['composition'] as String?) ?? '',
        imagePath: (json['imagePath'] as String?) ?? '',
      );
}
