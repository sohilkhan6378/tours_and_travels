"""Menu API."""
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView

from masterapp.models import Menu
from masterapp.serializers import MenuSerializer
from masterapp.utils import api_response


class MenuAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        menus = Menu.objects.filter(is_active=True)
        return api_response('Menu fetched successfully', MenuSerializer(menus, many=True).data)
