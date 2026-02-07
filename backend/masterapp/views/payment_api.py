"""Payment APIs."""
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView

from masterapp.models import Payment
from masterapp.serializers import PaymentSerializer
from masterapp.utils import api_response


class PaymentCreateAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = PaymentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response('Payment saved successfully', serializer.data, True, 201)
        return api_response('Payment validation failed', serializer.errors, False, 400)


class PaymentListAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return api_response('Payments fetched successfully', PaymentSerializer(Payment.objects.all(), many=True).data)
