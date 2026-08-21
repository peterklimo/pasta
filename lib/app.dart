import 'package:flutter/material.dart';

import 'core/router/app_router.dart';
import 'core/theme/app_theme.dart';

class PastaApp extends StatelessWidget {
  const PastaApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp.router(
      title: 'Talianske cestoviny',
      debugShowCheckedModeBanner: false,
      theme: AppTheme.light(),
      darkTheme: AppTheme.dark(),
      routerConfig: appRouter,
      // Bez tohto obsah zasahuje pod systemovy navigacny pruh (3-tlacidlovy
      // aj gestovy) na Androide - Scaffold.body sa sam o bezpecnu oblast
      // nestara, iba bottomNavigationBar/bottomSheet.
      builder: (context, child) => SafeArea(
        top: false,
        child: child ?? const SizedBox.shrink(),
      ),
    );
  }
}
