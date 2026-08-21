import 'package:flutter/material.dart';

/// Farebna tema appky.
///
/// Namiesto jedneho seed farby (co pri Material3 tonalnych paletach vedie
/// k tomu, ze vsetko - karty, chipy, pozadia - vyzera ako odtiene tej istej
/// farby) pouzivame tri seed farby naraz: teple terakotovo-paradajkova ako
/// primarna, tlmena bazalkova zelena ako sekundarna a psenicno-zlata ako
/// terciarna. Material3 z nich odvodi plne harmonizovanu, kontrastne bezpecnu
/// paletu (svetly aj tmavy rezim), takze vysledok je jemny odkaz na talianske
/// farby bez doslovneho "vlajkoveho" vzhladu.
class AppTheme {
  static const primaryColor = Color(0xFFB3402F); // terakotovo-paradajkova
  static const secondaryColor = Color(0xFF4B6B4E); // tlmena bazalkova zelena
  static const tertiaryColor = Color(0xFFC98A2E); // psenicno-zlata

  static ThemeData light() => _build(Brightness.light);
  static ThemeData dark() => _build(Brightness.dark);

  static ThemeData _build(Brightness brightness) {
    final isLight = brightness == Brightness.light;
    // ColorScheme.fromSeed odvodi kompletnu, kontrastne bezpecnu paletu iba
    // z jednej seed farby - sekundarnu/terciarnu preto rucne prepiseme
    // (spolu s ich "on"/container variantami) na zelenu a zlatu, aby paleta
    // nebola len odtienmi cervenej.
    final colorScheme = ColorScheme.fromSeed(
      seedColor: primaryColor,
      brightness: brightness,
      secondary: isLight ? secondaryColor : const Color(0xFF9FCB98),
      onSecondary: isLight ? Colors.white : const Color(0xFF17301A),
      secondaryContainer:
          isLight ? const Color(0xFFDCE8D6) : const Color(0xFF345536),
      onSecondaryContainer:
          isLight ? const Color(0xFF1C2B1B) : const Color(0xFFDCE8D6),
      tertiary: isLight ? tertiaryColor : const Color(0xFFE4B565),
      onTertiary: isLight ? Colors.white : const Color(0xFF3F2C00),
      tertiaryContainer:
          isLight ? const Color(0xFFF3E1BE) : const Color(0xFF5C4413),
      onTertiaryContainer:
          isLight ? const Color(0xFF4A3400) : const Color(0xFFF3E1BE),
      surface: isLight ? const Color(0xFFFBF6EF) : null,
    );

    return ThemeData(
      colorScheme: colorScheme,
      useMaterial3: true,
      scaffoldBackgroundColor: colorScheme.surface,
      appBarTheme: AppBarTheme(
        centerTitle: true,
        backgroundColor: colorScheme.surface,
        surfaceTintColor: Colors.transparent,
        elevation: 0,
        titleTextStyle: TextStyle(
          color: colorScheme.onSurface,
          fontSize: 20,
          fontWeight: FontWeight.w600,
        ),
      ),
      cardTheme: CardThemeData(
        elevation: 0,
        color: colorScheme.surfaceContainerHigh,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(20),
        ),
      ),
      chipTheme: ChipThemeData(
        backgroundColor: colorScheme.surfaceContainerHigh,
        side: BorderSide(color: colorScheme.outlineVariant),
        shape: const StadiumBorder(),
      ),
      tabBarTheme: TabBarThemeData(
        indicatorColor: colorScheme.primary,
        labelColor: colorScheme.primary,
        unselectedLabelColor: colorScheme.onSurfaceVariant,
      ),
      dividerTheme: DividerThemeData(color: colorScheme.outlineVariant),
    );
  }
}
