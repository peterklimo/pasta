import 'package:go_router/go_router.dart';

import '../../features/dish_detail/screens/dish_detail_screen.dart';
import '../../features/ingredient_search/screens/ingredient_search_screen.dart';
import '../../features/map/screens/map_screen.dart';
import '../../features/price_search/screens/price_search_screen.dart';
import '../../features/region_detail/screens/region_detail_screen.dart';
import '../../features/search/screens/search_screen.dart';
import '../../features/shape_catalog/screens/shape_catalog_screen.dart';
import '../../features/shape_catalog/screens/shape_detail_screen.dart';
import '../../features/time_search/screens/time_search_screen.dart';
import '../widgets/home_screen.dart';

final appRouter = GoRouter(
  initialLocation: '/',
  routes: [
    GoRoute(path: '/', builder: (context, state) => const HomeScreen()),
    GoRoute(path: '/map', builder: (context, state) => const MapScreen()),
    GoRoute(
      path: '/region/:regionId',
      builder: (context, state) => RegionDetailScreen(
        regionId: state.pathParameters['regionId']!,
      ),
    ),
    GoRoute(
      path: '/dish/:dishId',
      builder: (context, state) => DishDetailScreen(
        dishId: state.pathParameters['dishId']!,
      ),
    ),
    GoRoute(
      path: '/ingredients',
      builder: (context, state) => const IngredientSearchScreen(),
    ),
    GoRoute(
      path: '/time',
      builder: (context, state) => const TimeSearchScreen(),
    ),
    GoRoute(
      path: '/shapes',
      builder: (context, state) => const ShapeCatalogScreen(),
    ),
    GoRoute(
      path: '/shape/:shapeId',
      builder: (context, state) => ShapeDetailScreen(
        shapeId: state.pathParameters['shapeId']!,
      ),
    ),
    GoRoute(
      path: '/search',
      builder: (context, state) => const SearchScreen(),
    ),
    GoRoute(
      path: '/price',
      builder: (context, state) => const PriceSearchScreen(),
    ),
  ],
);
