"""API routes for masterapp."""
from django.urls import path

from masterapp.views.auth_api import LoginAPIView, RegisterAPIView
from masterapp.views.booking_api import BookingListCreateAPIView
from masterapp.views.destination_api import DestinationDetailAPIView, DestinationListAPIView
from masterapp.views.home_api import HomeAPIView
from masterapp.views.menu_api import MenuAPIView
from masterapp.views.package_api import PackageDetailAPIView, PackageListAPIView
from masterapp.views.page_api import PageDetailAPIView, PageListAPIView
from masterapp.views.payment_api import PaymentCreateAPIView, PaymentListAPIView

urlpatterns = [
    path('home/', HomeAPIView.as_view()),
    path('menus/', MenuAPIView.as_view()),
    path('pages/', PageListAPIView.as_view()),
    path('pages/<slug:slug>/', PageDetailAPIView.as_view()),
    path('destinations/', DestinationListAPIView.as_view()),
    path('destinations/<slug:slug>/', DestinationDetailAPIView.as_view()),
    path('packages/', PackageListAPIView.as_view()),
    path('packages/<slug:slug>/', PackageDetailAPIView.as_view()),
    path('bookings/', BookingListCreateAPIView.as_view()),
    path('payments/', PaymentListAPIView.as_view()),
    path('payments/create/', PaymentCreateAPIView.as_view()),
    path('auth/register/', RegisterAPIView.as_view()),
    path('auth/login/', LoginAPIView.as_view()),
]
