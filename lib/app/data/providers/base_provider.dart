import 'package:get/get.dart';

import '../models/api_response_model.dart';
import '../services/api_service.dart';

class BaseProvider extends GetxService {
  BaseProvider(this._apiService);

  final ApiService _apiService;

  Future<ApiResponseModel> fetch(String endpoint) async {
    final response = await _apiService.get(endpoint);
    return ApiResponseModel.fromJson(response.data as Map<String, dynamic>);
  }

  Future<ApiResponseModel> submit(String endpoint, Map<String, dynamic> body) async {
    final response = await _apiService.post(endpoint, body);
    return ApiResponseModel.fromJson(response.data as Map<String, dynamic>);
  }
}
