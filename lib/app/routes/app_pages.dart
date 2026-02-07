import 'package:get/get.dart';

import '../modules/auth/views/auth_view.dart';
import '../modules/booking/views/booking_view.dart';
import '../modules/cms/views/cms_view.dart';
import '../modules/destination/views/destination_view.dart';
import '../modules/home/views/home_view.dart';
import '../modules/package/views/package_view.dart';
import '../modules/profile/views/profile_view.dart';

part 'app_routes.dart';

class AppPages {
  static final routes = <GetPage<dynamic>>[
    GetPage(name: Routes.home, page: () => const HomeView()),
    GetPage(name: Routes.destination, page: () => const DestinationView()),
    GetPage(name: Routes.package, page: () => const PackageView()),
    GetPage(name: Routes.booking, page: () => const BookingView()),
    GetPage(name: Routes.auth, page: () => const AuthView()),
    GetPage(name: Routes.profile, page: () => const ProfileView()),
    GetPage(name: Routes.cms, page: () => const CmsView()),
  ];
}
