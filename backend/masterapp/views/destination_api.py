"""Destination APIs."""
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView

from masterapp.models import Destination
from masterapp.serializers import DestinationSerializer
from masterapp.utils import api_response


class DestinationListAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        destinations = Destination.objects.filter(is_active=True)
        return api_response('Destinations fetched successfully', DestinationSerializer(destinations, many=True).data)


class DestinationDetailAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, slug):
        destination = Destination.objects.filter(slug=slug, is_active=True).first()
        if not destination:
            return api_response('Destination not found', {}, False, 404)
        return api_response('Destination fetched successfully', DestinationSerializer(destination).data)
