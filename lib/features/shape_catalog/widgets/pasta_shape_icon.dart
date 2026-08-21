import 'dart:math' as math;

import 'package:flutter/material.dart';

/// Vizualny "archetyp" tvaru cestovin - mala sada zakladnych ikoniek, z
/// ktorych sa poskladaju vsetky konkretne tvary v katalogu. Vysledkom je
/// jednotny rucne kresleny styl (rovnaka hrubka a farba ciary) naprieč celym
/// katalogom bez potreby desiatok samostatnych ilustracii.
enum PastaShapeArchetype {
  ribbon,
  strand,
  squareStrand,
  tubeSmooth,
  tubeRidged,
  shell,
  spiral,
  filledSquare,
  filledRing,
  filledHalfMoon,
  dumpling,
  granule,
  sheet,
}

/// (archetyp, relativna hrubka/velkost) pre kazdy tvar cestovin podla id.
const Map<String, (PastaShapeArchetype, double)> pastaShapeIconSpecs = {
  'tajarin': (PastaShapeArchetype.strand, 0.6),
  'agnolotti-del-plin': (PastaShapeArchetype.filledSquare, 0.7),
  'fettuccine-di-castagne': (PastaShapeArchetype.ribbon, 0.9),
  'chnefflene': (PastaShapeArchetype.dumpling, 0.6),
  'maltagliati': (PastaShapeArchetype.ribbon, 0.7),
  'pizzoccheri': (PastaShapeArchetype.ribbon, 1.1),
  'casoncelli': (PastaShapeArchetype.filledSquare, 0.9),
  'canederli': (PastaShapeArchetype.dumpling, 1.3),
  'spatzle': (PastaShapeArchetype.dumpling, 0.5),
  'bigoli': (PastaShapeArchetype.strand, 1.2),
  'cjarsons': (PastaShapeArchetype.filledHalfMoon, 1.0),
  'gnocchi': (PastaShapeArchetype.dumpling, 1.0),
  'trofie': (PastaShapeArchetype.spiral, 0.6),
  'trenette': (PastaShapeArchetype.ribbon, 0.6),
  'tagliatelle': (PastaShapeArchetype.ribbon, 0.9),
  'tortellini': (PastaShapeArchetype.filledRing, 1.0),
  'lasagne': (PastaShapeArchetype.sheet, 1.0),
  'pici': (PastaShapeArchetype.strand, 1.3),
  'pappardelle': (PastaShapeArchetype.ribbon, 1.3),
  'strangozzi': (PastaShapeArchetype.ribbon, 0.8),
  'umbricelli': (PastaShapeArchetype.strand, 1.2),
  'vincisgrassi': (PastaShapeArchetype.sheet, 1.0),
  'tagliolini': (PastaShapeArchetype.strand, 0.4),
  'spaghetti': (PastaShapeArchetype.strand, 0.8),
  'bucatini': (PastaShapeArchetype.strand, 1.0),
  'tonnarelli': (PastaShapeArchetype.squareStrand, 0.9),
  'spaghetti-alla-chitarra': (PastaShapeArchetype.squareStrand, 1.1),
  'sagne': (PastaShapeArchetype.ribbon, 0.7),
  'cavatelli': (PastaShapeArchetype.shell, 0.8),
  'ziti': (PastaShapeArchetype.tubeSmooth, 1.0),
  'paccheri': (PastaShapeArchetype.tubeSmooth, 1.4),
  'orecchiette': (PastaShapeArchetype.shell, 1.0),
  'tria': (PastaShapeArchetype.granule, 1.0),
  'strascinati': (PastaShapeArchetype.shell, 0.9),
  'ravioli': (PastaShapeArchetype.filledSquare, 1.0),
  'fileja': (PastaShapeArchetype.spiral, 1.1),
  'rigatoni': (PastaShapeArchetype.tubeRidged, 1.0),
  'busiate': (PastaShapeArchetype.spiral, 1.0),
  'malloreddus': (PastaShapeArchetype.shell, 0.6),
  'fregola': (PastaShapeArchetype.granule, 0.6),
  'culurgiones': (PastaShapeArchetype.filledHalfMoon, 1.1),
  'penne': (PastaShapeArchetype.tubeRidged, 0.9),
  'ditali': (PastaShapeArchetype.tubeSmooth, 0.6),
  'cappellacci': (PastaShapeArchetype.filledSquare, 0.8),
  'fusilli': (PastaShapeArchetype.spiral, 0.9),
};

/// Kruhova ikonka konkretneho tvaru cestovin, kreslena CustomPainterom podla
/// jeho archetypu - rovnaky vizualny jazyk (farba/hrubka ciary) pre cely
/// katalog.
class PastaShapeIcon extends StatelessWidget {
  const PastaShapeIcon({super.key, required this.shapeId, this.size = 64});

  final String shapeId;
  final double size;

  @override
  Widget build(BuildContext context) {
    final spec = pastaShapeIconSpecs[shapeId];
    final scheme = Theme.of(context).colorScheme;
    return Container(
      width: size,
      height: size,
      decoration: BoxDecoration(
        color: scheme.surfaceContainerHighest,
        shape: BoxShape.circle,
      ),
      padding: EdgeInsets.all(size * 0.2),
      child: spec == null
          ? Icon(Icons.ramen_dining_outlined, color: scheme.primary)
          : CustomPaint(
              painter: _PastaShapePainter(
                archetype: spec.$1,
                thickness: spec.$2,
                color: scheme.primary,
              ),
            ),
    );
  }
}

class _PastaShapePainter extends CustomPainter {
  _PastaShapePainter({
    required this.archetype,
    required this.thickness,
    required this.color,
  });

  final PastaShapeArchetype archetype;
  final double thickness;
  final Color color;

  @override
  void paint(Canvas canvas, Size size) {
    final t = thickness.clamp(0.4, 1.4);
    final strokeWidth = size.shortestSide * 0.09 * t;
    final stroke = Paint()
      ..color = color
      ..style = PaintingStyle.stroke
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round
      ..strokeWidth = strokeWidth;
    final thinStroke = Paint()
      ..color = color
      ..style = PaintingStyle.stroke
      ..strokeCap = StrokeCap.round
      ..strokeWidth = strokeWidth * 0.4;
    final fill = Paint()..color = color.withValues(alpha: 0.16);

    switch (archetype) {
      case PastaShapeArchetype.ribbon:
        _wavyLines(canvas, size, stroke, lines: 3, waves: 1.4, amplitudeFactor: 0.15);
      case PastaShapeArchetype.strand:
        _wavyLines(canvas, size, stroke, lines: 4, waves: 2.4, amplitudeFactor: 0.09);
      case PastaShapeArchetype.squareStrand:
        _wavyLines(canvas, size, stroke, lines: 4, waves: 0.4, amplitudeFactor: 0.04);
      case PastaShapeArchetype.tubeSmooth:
        _tube(canvas, size, stroke, thinStroke, ridged: false);
      case PastaShapeArchetype.tubeRidged:
        _tube(canvas, size, stroke, thinStroke, ridged: true);
      case PastaShapeArchetype.shell:
        _shells(canvas, size, stroke, fill);
      case PastaShapeArchetype.spiral:
        _spiral(canvas, size, stroke);
      case PastaShapeArchetype.filledSquare:
        _filledSquare(canvas, size, stroke, fill, thinStroke);
      case PastaShapeArchetype.filledRing:
        _filledRing(canvas, size, stroke);
      case PastaShapeArchetype.filledHalfMoon:
        _filledHalfMoon(canvas, size, stroke, fill, thinStroke);
      case PastaShapeArchetype.dumpling:
        _dumplings(canvas, size, stroke, fill);
      case PastaShapeArchetype.granule:
        _granules(canvas, size, fill, thinStroke);
      case PastaShapeArchetype.sheet:
        _sheet(canvas, size, stroke, fill);
    }
  }

  void _wavyLines(
    Canvas canvas,
    Size size,
    Paint paint, {
    required int lines,
    required double waves,
    required double amplitudeFactor,
  }) {
    final amplitude = size.height * amplitudeFactor;
    final spacing = size.height / (lines + 1);
    for (var i = 0; i < lines; i++) {
      final baseY = spacing * (i + 1);
      final path = Path();
      const steps = 20;
      for (var s = 0; s <= steps; s++) {
        final progress = s / steps;
        final x = progress * size.width;
        final y = baseY +
            math.sin(progress * waves * 2 * math.pi + i * 1.3) * amplitude;
        if (s == 0) {
          path.moveTo(x, y);
        } else {
          path.lineTo(x, y);
        }
      }
      canvas.drawPath(path, paint);
    }
  }

  void _tube(
    Canvas canvas,
    Size size,
    Paint stroke,
    Paint thinStroke, {
    required bool ridged,
  }) {
    final rect = Rect.fromLTWH(
      size.width * 0.12,
      size.height * 0.32,
      size.width * 0.76,
      size.height * 0.36,
    );
    final rrect = RRect.fromRectAndRadius(rect, Radius.circular(rect.height / 2));
    canvas.drawRRect(rrect, stroke);
    if (ridged) {
      const ridgeCount = 5;
      for (var i = 1; i < ridgeCount; i++) {
        final x = rect.left + rect.width * i / ridgeCount;
        canvas.drawLine(
          Offset(x, rect.top + rect.height * 0.18),
          Offset(x, rect.bottom - rect.height * 0.18),
          thinStroke,
        );
      }
    }
  }

  void _shells(Canvas canvas, Size size, Paint stroke, Paint fill) {
    final positions = [
      Offset(size.width * 0.3, size.height * 0.4),
      Offset(size.width * 0.68, size.height * 0.62),
    ];
    for (final center in positions) {
      final r = size.shortestSide * 0.22;
      final rect = Rect.fromCircle(center: center, radius: r);
      canvas.drawArc(rect, math.pi * 0.15, math.pi * 1.35, true, fill);
      canvas.drawArc(rect, math.pi * 0.15, math.pi * 1.35, false, stroke);
    }
  }

  void _spiral(Canvas canvas, Size size, Paint stroke) {
    final center = Offset(size.width / 2, size.height / 2);
    final maxR = size.shortestSide * 0.42;
    final path = Path();
    const turns = 2.6;
    const steps = 60;
    for (var s = 0; s <= steps; s++) {
      final progress = s / steps;
      final angle = progress * turns * 2 * math.pi;
      final r = progress * maxR;
      final point = center + Offset(math.cos(angle), math.sin(angle)) * r;
      if (s == 0) {
        path.moveTo(point.dx, point.dy);
      } else {
        path.lineTo(point.dx, point.dy);
      }
    }
    canvas.drawPath(path, stroke);
  }

  void _filledSquare(
    Canvas canvas,
    Size size,
    Paint stroke,
    Paint fill,
    Paint thinStroke,
  ) {
    final rect = Rect.fromLTWH(
      size.width * 0.22,
      size.height * 0.22,
      size.width * 0.56,
      size.height * 0.56,
    );
    final rrect = RRect.fromRectAndRadius(rect, Radius.circular(size.width * 0.06));
    canvas.drawRRect(rrect, fill);
    canvas.drawRRect(rrect, stroke);
    canvas.drawLine(
      Offset(rect.left + rect.width * 0.22, rect.center.dy),
      Offset(rect.right - rect.width * 0.22, rect.center.dy),
      thinStroke,
    );
  }

  void _filledRing(Canvas canvas, Size size, Paint stroke) {
    final center = Offset(size.width / 2, size.height / 2);
    canvas.drawCircle(center, size.shortestSide * 0.4, stroke);
    canvas.drawCircle(center, size.shortestSide * 0.16, stroke);
  }

  void _filledHalfMoon(
    Canvas canvas,
    Size size,
    Paint stroke,
    Paint fill,
    Paint thinStroke,
  ) {
    final rect = Rect.fromLTWH(
      size.width * 0.14,
      size.height * 0.2,
      size.width * 0.72,
      size.height * 0.6,
    );
    final path = Path()
      ..moveTo(rect.left, rect.center.dy)
      ..arcTo(rect, math.pi, math.pi, false)
      ..close();
    canvas.drawPath(path, fill);
    canvas.drawPath(path, stroke);
    const dots = 6;
    for (var i = 0; i <= dots; i++) {
      final angle = math.pi + (i / dots) * math.pi;
      final point = rect.center +
          Offset(math.cos(angle), math.sin(angle)) * (rect.width / 2 * 0.72);
      canvas.drawCircle(point, size.shortestSide * 0.015, thinStroke);
    }
  }

  void _dumplings(Canvas canvas, Size size, Paint stroke, Paint fill) {
    final centers = [
      Offset(size.width * 0.32, size.height * 0.4),
      Offset(size.width * 0.66, size.height * 0.35),
      Offset(size.width * 0.48, size.height * 0.68),
    ];
    for (final center in centers) {
      final r = size.shortestSide * 0.16;
      final ovalRect = Rect.fromCenter(center: center, width: r * 1.6, height: r * 1.3);
      canvas.drawOval(ovalRect, fill);
      canvas.drawOval(ovalRect, stroke);
    }
  }

  void _granules(Canvas canvas, Size size, Paint fill, Paint dotStroke) {
    final random = math.Random(7);
    for (var i = 0; i < 14; i++) {
      final center = Offset(
        size.width * (0.15 + random.nextDouble() * 0.7),
        size.height * (0.15 + random.nextDouble() * 0.7),
      );
      final r = size.shortestSide * 0.045;
      canvas.drawCircle(center, r, fill);
      canvas.drawCircle(center, r, dotStroke);
    }
  }

  void _sheet(Canvas canvas, Size size, Paint stroke, Paint fill) {
    final rect = Rect.fromLTWH(
      size.width * 0.18,
      size.height * 0.2,
      size.width * 0.64,
      size.height * 0.6,
    );
    canvas.drawRect(rect, fill);
    canvas.drawRect(rect, stroke);
    for (var i = 1; i < 4; i++) {
      final y = rect.top + rect.height * i / 4;
      canvas.drawLine(Offset(rect.left, y), Offset(rect.right, y), stroke);
    }
  }

  @override
  bool shouldRepaint(covariant _PastaShapePainter oldDelegate) =>
      oldDelegate.archetype != archetype ||
      oldDelegate.thickness != thickness ||
      oldDelegate.color != color;
}
