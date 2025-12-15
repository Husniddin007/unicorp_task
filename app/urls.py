from django.urls import path
from .views import (
StadiumListCreateView, StadiumRetrieveView,
BookingCreateView, BookingListView, OwnerBookingForStadiumList
)
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


urlpatterns = [
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('stadiums/', StadiumListCreateView.as_view(), name='stadium-list-create'),
    path('stadiums/<int:pk>/', StadiumRetrieveView.as_view(), name='stadium-detail'),
    path('bookings/', BookingCreateView.as_view(), name='booking-create'),
    path('my-bookings/', BookingListView.as_view(), name='my-bookings'),
    path('owner/stadiums/<int:stadium_pk>/bookings/', OwnerBookingForStadiumList.as_view(), name='owner-stadium-bookings'),
]