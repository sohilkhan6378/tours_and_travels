"""Home data API."""
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView

from masterapp.models import Banner, Section, SiteSettings
from masterapp.serializers import BannerSerializer, SectionSerializer, SiteSettingsSerializer
from masterapp.utils import api_response


class HomeAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        settings_obj = SiteSettings.objects.order_by('-id').first()
        data = {
            'site_settings': SiteSettingsSerializer(settings_obj).data if settings_obj else None,
            'banners': BannerSerializer(Banner.objects.filter(is_active=True), many=True).data,
            'sections': SectionSerializer(Section.objects.filter(is_enabled=True, page__isnull=True), many=True).data,
        }
        return api_response('Home data fetched successfully', data)
