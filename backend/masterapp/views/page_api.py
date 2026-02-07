"""CMS page APIs."""
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView

from masterapp.models import Page
from masterapp.serializers import PageSerializer
from masterapp.utils import api_response


class PageListAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        pages = Page.objects.filter(is_published=True)
        return api_response('Pages fetched successfully', PageSerializer(pages, many=True).data)


class PageDetailAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, slug):
        page = Page.objects.filter(slug=slug, is_published=True).first()
        if not page:
            return api_response('Page not found', {}, False, 404)
        return api_response('Page fetched successfully', PageSerializer(page).data)
