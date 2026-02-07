"""Package APIs."""
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView

from masterapp.models import TourPackage
from masterapp.serializers import TourPackageSerializer
from masterapp.utils import api_response


class PackageListAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        packages = TourPackage.objects.filter(is_active=True)
        return api_response('Packages fetched successfully', TourPackageSerializer(packages, many=True).data)


class PackageDetailAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, slug):
        package = TourPackage.objects.filter(slug=slug, is_active=True).first()
        if not package:
            return api_response('Package not found', {}, False, 404)
        return api_response('Package fetched successfully', TourPackageSerializer(package).data)
