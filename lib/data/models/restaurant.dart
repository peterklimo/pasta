class Restaurant {
  final String name;
  final String city;
  final String tripadvisorUrl;
  final String? rating;

  const Restaurant({
    required this.name,
    required this.city,
    required this.tripadvisorUrl,
    this.rating,
  });

  factory Restaurant.fromJson(Map<String, dynamic> json) => Restaurant(
        name: json['name'] as String,
        city: json['city'] as String,
        tripadvisorUrl: json['tripadvisorUrl'] as String,
        rating: json['rating'] as String?,
      );
}
