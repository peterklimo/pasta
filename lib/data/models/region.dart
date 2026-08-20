class Region {
  final String id;
  final String nameSk;
  final String nameIt;
  final String mapSvgId;
  final String description;
  final String imagePath;

  const Region({
    required this.id,
    required this.nameSk,
    required this.nameIt,
    required this.mapSvgId,
    this.description = '',
    this.imagePath = '',
  });

  factory Region.fromJson(Map<String, dynamic> json) => Region(
        id: json['id'] as String,
        nameSk: json['nameSk'] as String,
        nameIt: json['nameIt'] as String,
        mapSvgId: json['mapSvgId'] as String,
        description: (json['description'] as String?) ?? '',
        imagePath: (json['imagePath'] as String?) ?? '',
      );
}
