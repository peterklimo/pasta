import 'dart:convert';

import 'package:flutter/services.dart' show rootBundle;

import '../models/dish.dart';
import '../models/ingredient.dart';
import '../models/pasta_shape.dart';
import '../models/region.dart';

/// Nacita vsetky staticke dataset subory z assets/data/*.json a drzi ich
/// v pamati. Appka ma iba desiatky/stovky zaznamov, takze jednoduche
/// in-memory zoznamy staciaci a netreba lokalnu databazu (SQLite a pod.).
class ContentRepository {
  ContentRepository._({
    required this.regions,
    required this.pastaShapes,
    required this.ingredients,
    required this.dishes,
  });

  final List<Region> regions;
  final List<PastaShape> pastaShapes;
  final List<Ingredient> ingredients;
  final List<Dish> dishes;

  static Future<ContentRepository> load() async {
    final results = await Future.wait([
      _loadJsonList('assets/data/regions.json'),
      _loadJsonList('assets/data/pasta_shapes.json'),
      _loadJsonList('assets/data/ingredients.json'),
      _loadJsonList('assets/data/dishes.json'),
    ]);

    final regions = results[0].map((e) => Region.fromJson(e)).toList();
    final shapes = results[1].map((e) => PastaShape.fromJson(e)).toList();
    final ingredients = results[2].map((e) => Ingredient.fromJson(e)).toList();
    final dishes = results[3].map((e) => Dish.fromJson(e)).toList();

    return ContentRepository._(
      regions: regions,
      pastaShapes: shapes,
      ingredients: ingredients,
      dishes: dishes,
    );
  }

  static Future<List<Map<String, dynamic>>> _loadJsonList(String path) async {
    final raw = await rootBundle.loadString(path);
    final decoded = jsonDecode(raw) as List;
    return decoded.cast<Map<String, dynamic>>();
  }

  // --- pomocne vyhladavacie metody ------------------------------------

  Region? regionById(String id) =>
      regions.where((r) => r.id == id).firstOrNull;

  PastaShape? pastaShapeById(String id) =>
      pastaShapes.where((s) => s.id == id).firstOrNull;

  Ingredient? ingredientById(String id) =>
      ingredients.where((i) => i.id == id).firstOrNull;

  List<Dish> dishesByRegion(String regionId) =>
      dishes.where((d) => d.regionId == regionId).toList();

  List<Dish> dishesByPastaShape(String shapeId) =>
      dishes.where((d) => d.pastaShapeId == shapeId).toList();
}

extension _FirstOrNull<T> on Iterable<T> {
  T? get firstOrNull => isEmpty ? null : first;
}
