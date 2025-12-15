from django.shortcuts import render
from rest_framework import generics,permissions
from .serializers import StadiumSerializer,BookingSerializer
from .models import Stadium,Booking
from .permission import IsBookingOwnerOrStadiumOwner,IsOwnerOrReadOnly
from rest_framework_simplejwt.views import TokenObtainPairView


class StadiumListCreateView(generics.ListCreateAPIView):
    queryset = Stadium.objects.all()
    serializer_class = StadiumSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        user = self.request.user
        serializer.save(owner=user)

class StadiumRetrieveView(generics.RetrieveAPIView):
    queryset = Stadium.objects.all()
    serializer_class = StadiumSerializer
    permission_classes = [IsOwnerOrReadOnly]

class BookingCreateView(generics.CreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BookingListView(generics.ListAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Booking.objects.filter(stadium__owner=user)
        return Booking.objects.filter(user=user)
    
class OwnerBookingForStadiumList(generics.ListAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]


    def get_queryset(self):
        stadium_pk = self.kwargs.get('stadium_pk')
        user = self.request.user
        return Booking.objects.filter(stadium_id=stadium_pk)





