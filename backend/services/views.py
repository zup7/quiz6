from rest_framework import generics, permissions

from users.permissions import IsSeller

from .models import Service
from .serializers import ServiceSerializer


class ServiceListView(generics.ListAPIView):
	serializer_class = ServiceSerializer
	permission_classes = [permissions.AllowAny]
	queryset = Service.objects.select_related('seller').all().order_by('-created_at')


class ServiceDetailView(generics.RetrieveAPIView):
	serializer_class = ServiceSerializer
	permission_classes = [permissions.AllowAny]
	queryset = Service.objects.select_related('seller').all()


class SellerServiceManageView(generics.ListCreateAPIView):
	serializer_class = ServiceSerializer
	permission_classes = [permissions.IsAuthenticated, IsSeller]

	def get_queryset(self):
		return Service.objects.select_related('seller').filter(seller=self.request.user).order_by('-created_at')

	def perform_create(self, serializer):
		serializer.save(seller=self.request.user)


class SellerServiceDetailView(generics.RetrieveUpdateDestroyAPIView):
	serializer_class = ServiceSerializer
	permission_classes = [permissions.IsAuthenticated, IsSeller]

	def get_queryset(self):
		return Service.objects.select_related('seller').filter(seller=self.request.user)
