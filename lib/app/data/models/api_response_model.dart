class ApiResponseModel {
  ApiResponseModel({required this.status, required this.message, this.data});

  final bool status;
  final String message;
  final dynamic data;

  factory ApiResponseModel.fromJson(Map<String, dynamic> json) {
    return ApiResponseModel(
      status: json['status'] == true,
      message: json['message']?.toString() ?? '',
      data: json['data'],
    );
  }
}
