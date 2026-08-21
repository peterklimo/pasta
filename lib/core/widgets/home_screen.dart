import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

/// Uvodna obrazovka appky - navigacne dlazdice na styri sposoby vyhladavania.
class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Talianske cestoviny')),
      body: GridView.count(
        padding: const EdgeInsets.all(16),
        crossAxisCount: 2,
        mainAxisSpacing: 16,
        crossAxisSpacing: 16,
        children: [
          _HomeTile(
            icon: Icons.map_outlined,
            label: 'Mapa regiónov',
            onTap: () => context.push('/map'),
          ),
          _HomeTile(
            icon: Icons.kitchen_outlined,
            label: 'Čo mám doma?',
            onTap: () => context.push('/ingredients'),
          ),
          _HomeTile(
            icon: Icons.timer_outlined,
            label: 'Podľa času varenia',
            onTap: () => context.push('/time'),
          ),
          _HomeTile(
            icon: Icons.ramen_dining_outlined,
            label: 'Katalóg tvarov cestovín',
            onTap: () => context.push('/shapes'),
          ),
          _HomeTile(
            icon: Icons.search,
            label: 'Hľadať podľa názvu',
            onTap: () => context.push('/search'),
          ),
          _HomeTile(
            icon: Icons.euro_outlined,
            label: 'Podľa finančnej náročnosti',
            onTap: () => context.push('/price'),
          ),
        ],
      ),
    );
  }
}

class _HomeTile extends StatelessWidget {
  const _HomeTile({
    required this.icon,
    required this.label,
    required this.onTap,
  });

  final IconData icon;
  final String label;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Card(
      child: InkWell(
        onTap: onTap,
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(icon, size: 40),
            const SizedBox(height: 8),
            Text(label, textAlign: TextAlign.center),
          ],
        ),
      ),
    );
  }
}
