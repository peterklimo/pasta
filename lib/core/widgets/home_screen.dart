import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../state/providers.dart';
import '../theme/app_theme.dart';

/// Uvodna obrazovka appky - strucna statistika databazy a navigacne
/// dlazdice na styri sposoby vyhladavania.
class HomeScreen extends ConsumerWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final repoAsync = ref.watch(contentRepositoryProvider);

    return Scaffold(
      appBar: AppBar(title: const Text('Pastaverse')),
      body: repoAsync.when(
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (err, stack) => Center(child: Text('Chyba: $err')),
        data: (repo) => ListView(
          padding: const EdgeInsets.all(16),
          children: [
            Row(
              children: [
                Expanded(
                  child: _StatCard(
                    value: '${repo.dishes.length}',
                    label: 'receptov',
                    icon: Icons.ramen_dining_outlined,
                    color: AppTheme.primaryColor,
                  ),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: _StatCard(
                    value: '${repo.regions.length}',
                    label: 'regiónov',
                    icon: Icons.map_outlined,
                    color: AppTheme.secondaryColor,
                  ),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: _StatCard(
                    value: '${repo.pastaShapes.length}',
                    label: 'tvarov',
                    icon: Icons.category_outlined,
                    color: AppTheme.tertiaryColor,
                  ),
                ),
              ],
            ),
            const SizedBox(height: 20),
            GridView.count(
              shrinkWrap: true,
              physics: const NeverScrollableScrollPhysics(),
              crossAxisCount: 2,
              mainAxisSpacing: 16,
              crossAxisSpacing: 16,
              childAspectRatio: 1.15,
              children: [
                _HomeTile(
                  icon: Icons.map_outlined,
                  label: 'Mapa regiónov',
                  color: AppTheme.primaryColor,
                  onTap: () => context.push('/map'),
                ),
                _HomeTile(
                  icon: Icons.kitchen_outlined,
                  label: 'Čo mám doma?',
                  color: AppTheme.secondaryColor,
                  onTap: () => context.push('/ingredients'),
                ),
                _HomeTile(
                  icon: Icons.timer_outlined,
                  label: 'Podľa času varenia',
                  color: AppTheme.tertiaryColor,
                  onTap: () => context.push('/time'),
                ),
                _HomeTile(
                  icon: Icons.ramen_dining_outlined,
                  label: 'Katalóg tvarov cestovín',
                  color: AppTheme.primaryColor,
                  onTap: () => context.push('/shapes'),
                ),
                _HomeTile(
                  icon: Icons.search,
                  label: 'Hľadať podľa názvu',
                  color: AppTheme.secondaryColor,
                  onTap: () => context.push('/search'),
                ),
                _HomeTile(
                  icon: Icons.euro_outlined,
                  label: 'Podľa finančnej náročnosti',
                  color: AppTheme.tertiaryColor,
                  onTap: () => context.push('/price'),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}

class _StatCard extends StatelessWidget {
  const _StatCard({
    required this.value,
    required this.label,
    required this.icon,
    required this.color,
  });

  final String value;
  final String label;
  final IconData icon;
  final Color color;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(vertical: 14, horizontal: 8),
      decoration: BoxDecoration(
        color: color.withValues(alpha: 0.1),
        borderRadius: BorderRadius.circular(16),
      ),
      child: Column(
        children: [
          Icon(icon, color: color, size: 22),
          const SizedBox(height: 6),
          Text(
            value,
            style: Theme.of(context).textTheme.titleLarge?.copyWith(
                  fontWeight: FontWeight.bold,
                  color: color,
                ),
          ),
          Text(
            label,
            style: Theme.of(context).textTheme.bodySmall,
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
    required this.color,
    required this.onTap,
  });

  final IconData icon;
  final String label;
  final Color color;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Card(
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: onTap,
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Container(
                width: 44,
                height: 44,
                decoration: BoxDecoration(
                  color: color.withValues(alpha: 0.15),
                  shape: BoxShape.circle,
                ),
                child: Icon(icon, color: color),
              ),
              Text(
                label,
                style: Theme.of(context)
                    .textTheme
                    .titleMedium
                    ?.copyWith(fontWeight: FontWeight.w600),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
