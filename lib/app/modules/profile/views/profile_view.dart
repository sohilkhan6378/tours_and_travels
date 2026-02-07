import 'package:flutter/material.dart';
import 'package:get/get.dart';

import '../../../data/providers/base_provider.dart';
import '../../../data/services/api_service.dart';
import '../controllers/profile_controller.dart';

class ProfileView extends StatelessWidget {
  const ProfileView({super.key});

  @override
  Widget build(BuildContext context) {
    final controller = Get.put(ProfileController(BaseProvider(ApiService())));
    return Scaffold(
      appBar: AppBar(),
      body: Obx(() {
        if (controller.isLoading.value) {
          return const Center(child: CircularProgressIndicator());
        }
        return ListView.builder(
          itemCount: controller.items.length,
          itemBuilder: (context, index) {
            final item = controller.items[index] as dynamic;
            return Card(
              margin: const EdgeInsets.all(12),
              child: Padding(
                padding: const EdgeInsets.all(16),
                child: Text(item.toString()),
              ),
            );
          },
        );
      }),
    );
  }
}
