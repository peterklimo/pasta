import 'package:flutter/gestures.dart';
import 'package:flutter/material.dart';
import 'package:path_drawing/path_drawing.dart';

import '../data/region_svg_paths.dart';
import 'italy_map_painter.dart';

/// Interaktivna mapa Talianska - kazdy region je klikatelna oblast.
///
/// Cesty (Path) sa parsuju raz z [italyRegionSvgPaths] (SVG 'd' retazce) a
/// pouzivaju sa zaroven na vykreslenie aj na detekciu kliknutia (Path.contains),
/// takze vykreslena oblast a klikatelna oblast su vzdy presne rovnake.
///
/// Skalovanie na velkost widgetu riesi FittedBox: vnutorny obsah ma pevnu
/// velkost podla SVG viewBoxu (italyMapViewBoxWidth x italyMapViewBoxHeight),
/// FittedBox ho len vizualne prisposobi - GestureDetector.localPosition preto
/// zostava vo "viewBox" suradniciach a netreba rucne prepocitavat mierku.
class ItalyRegionsMap extends StatefulWidget {
  const ItalyRegionsMap({
    super.key,
    required this.onRegionTap,
    this.selectedRegionId,
  });

  final ValueChanged<String> onRegionTap;
  final String? selectedRegionId;

  @override
  State<ItalyRegionsMap> createState() => _ItalyRegionsMapState();
}

class _ItalyRegionsMapState extends State<ItalyRegionsMap> {
  static Map<String, Path>? _cachedPaths;
  String? _hoveredRegionId;

  Map<String, Path> get _regionPaths {
    final cached = _cachedPaths;
    if (cached != null) return cached;

    final parsed = <String, Path>{
      for (final entry in italyRegionSvgPaths.entries)
        entry.key: parseSvgPathData(entry.value),
    };
    _cachedPaths = parsed;
    return parsed;
  }

  String? _regionAt(Offset localPosition) {
    // Iterujeme v poradi vlozenia; ak by sa niekedy oblasti prekryvali,
    // vyhrava posledny (najvrchnejsi) zasah - pri tejto mape sa regiony
    // neprekryvaju, takze poradie nie je kriticke.
    for (final entry in _regionPaths.entries) {
      if (entry.value.contains(localPosition)) {
        return entry.key;
      }
    }
    return null;
  }

  void _handleTapUp(TapUpDetails details) {
    final id = _regionAt(details.localPosition);
    if (id != null) {
      widget.onRegionTap(id);
    }
  }

  void _handleHover(PointerHoverEvent event) {
    final id = _regionAt(event.localPosition);
    if (id != _hoveredRegionId) {
      setState(() => _hoveredRegionId = id);
    }
  }

  @override
  Widget build(BuildContext context) {
    return FittedBox(
      fit: BoxFit.contain,
      child: SizedBox(
        width: italyMapViewBoxWidth,
        height: italyMapViewBoxHeight,
        child: MouseRegion(
          onHover: _handleHover,
          onExit: (_) => setState(() => _hoveredRegionId = null),
          child: GestureDetector(
            onTapUp: _handleTapUp,
            child: CustomPaint(
              size: const Size(italyMapViewBoxWidth, italyMapViewBoxHeight),
              painter: ItalyMapPainter(
                regionPaths: _regionPaths,
                selectedRegionId: widget.selectedRegionId,
                hoveredRegionId: _hoveredRegionId,
              ),
            ),
          ),
        ),
      ),
    );
  }
}
