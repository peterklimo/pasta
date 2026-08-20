import 'package:flutter/material.dart';

/// Vykresli vsetky regiony Talianska ako vyplnene Path objekty.
/// Rovnake Path objekty sa pouzivaju aj na hit-testing v [ItalyRegionsMap],
/// takze vykreslenie a detekcia kliknutia su vzdy presne zosuladene.
class ItalyMapPainter extends CustomPainter {
  ItalyMapPainter({
    required this.regionPaths,
    required this.selectedRegionId,
    required this.hoveredRegionId,
    this.baseColor = const Color(0xFFEADFC8),
    this.selectedColor = const Color(0xFFC0392B),
    this.hoveredColor = const Color(0xFFE0B084),
    this.borderColor = const Color(0xFF4A3B2A),
  });

  final Map<String, Path> regionPaths;
  final String? selectedRegionId;
  final String? hoveredRegionId;
  final Color baseColor;
  final Color selectedColor;
  final Color hoveredColor;
  final Color borderColor;

  @override
  void paint(Canvas canvas, Size size) {
    final borderPaint = Paint()
      ..color = borderColor
      ..style = PaintingStyle.stroke
      ..strokeWidth = 0.8;

    for (final entry in regionPaths.entries) {
      final id = entry.key;
      final path = entry.value;

      Color fill = baseColor;
      if (id == selectedRegionId) {
        fill = selectedColor;
      } else if (id == hoveredRegionId) {
        fill = hoveredColor;
      }

      canvas.drawPath(path, Paint()..color = fill);
      canvas.drawPath(path, borderPaint);
    }
  }

  @override
  bool shouldRepaint(covariant ItalyMapPainter oldDelegate) {
    return oldDelegate.selectedRegionId != selectedRegionId ||
        oldDelegate.hoveredRegionId != hoveredRegionId ||
        oldDelegate.regionPaths != regionPaths;
  }
}
