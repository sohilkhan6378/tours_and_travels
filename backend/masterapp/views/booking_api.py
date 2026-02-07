"""Booking APIs."""
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView

from masterapp.models import Booking
from masterapp.serializers import BookingSerializer
from masterapp.utils import api_response


class BookingListCreateAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        queryset = Booking.objects.all().order_by('-id')
        return api_response('Bookings fetched successfully', BookingSerializer(queryset, many=True).data)

    def post(self, request):
        serializer = BookingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response('Booking created successfully', serializer.data, True, 201)
        return api_response('Booking validation failed', serializer.errors, False, 400)
