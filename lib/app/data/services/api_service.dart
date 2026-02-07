import 'package:dio/dio.dart';

import '../../utils/api_endpoints.dart';

class ApiService {
  final Dio _dio = Dio(BaseOptions(baseUrl: ApiEndpoints.baseUrl));

  Future<Response<dynamic>> get(String endpoint) => _dio.get(endpoint);

  Future<Response<dynamic>> post(String endpoint, Map<String, dynamic> body) =>
      _dio.post(endpoint, data: body);
}
