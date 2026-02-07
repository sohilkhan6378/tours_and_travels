import 'package:get/get.dart';

import '../../../data/providers/base_provider.dart';

class DestinationController extends GetxController {
  DestinationController(this._provider);

  final BaseProvider _provider;
  final RxBool isLoading = false.obs;
  final RxList<dynamic> items = <dynamic>[].obs;

  @override
  void onInit() {
    super.onInit();
    loadData();
  }

  Future<void> loadData() async {
    isLoading.value = true;
    try {
      final response = await _provider.fetch('/destinations/');
      final data = response.data;
      if (data is List) {
        items.assignAll(data);
      } else if (data is Map<String, dynamic>) {
        items.assignAll([data]);
      } else {
        items.clear();
      }
    } finally {
      isLoading.value = false;
    }
  }
}
