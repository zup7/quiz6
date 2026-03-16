from rest_framework import generics, permissions, status
from rest_framework.response import Response

from users.models import CustomUser
from users.permissions import IsAdmin

from .models import SellerApplication
from .serializers import SellerApplicationSerializer


class SubmitApplicationView(generics.CreateAPIView):
	serializer_class = SellerApplicationSerializer
	permission_classes = [permissions.IsAuthenticated]

	def create(self, request, *args, **kwargs):
		application, created = SellerApplication.objects.get_or_create(user=request.user)
		if not created:
			return Response(
				{'detail': 'Application already submitted.'},
				status=status.HTTP_400_BAD_REQUEST,
			)
		serializer = self.get_serializer(application)
		return Response(serializer.data, status=status.HTTP_201_CREATED)


class ListApplicationView(generics.ListAPIView):
	serializer_class = SellerApplicationSerializer
	permission_classes = [permissions.IsAuthenticated, IsAdmin]
	queryset = SellerApplication.objects.select_related('user').all().order_by('-created_at')


class ApproveApplicationView(generics.UpdateAPIView):
	serializer_class = SellerApplicationSerializer
	permission_classes = [permissions.IsAuthenticated, IsAdmin]
	queryset = SellerApplication.objects.select_related('user').all()

	def update(self, request, *args, **kwargs):
		application = self.get_object()
		application.status = SellerApplication.STATUS_APPROVED
		application.decline_reason = ''
		application.save()

		user = application.user
		user.role = CustomUser.ROLE_SELLER
		user.save(update_fields=['role'])

		serializer = self.get_serializer(application)
		return Response(serializer.data, status=status.HTTP_200_OK)


class DeclineApplicationView(generics.UpdateAPIView):
	serializer_class = SellerApplicationSerializer
	permission_classes = [permissions.IsAuthenticated, IsAdmin]
	queryset = SellerApplication.objects.select_related('user').all()

	def update(self, request, *args, **kwargs):
		reason = request.data.get('decline_reason', '').strip()
		if not reason:
			return Response(
				{'decline_reason': 'Decline reason is required.'},
				status=status.HTTP_400_BAD_REQUEST,
			)
		application = self.get_object()
		application.status = SellerApplication.STATUS_DECLINED
		application.decline_reason = reason
		application.save()
		serializer = self.get_serializer(application)
		return Response(serializer.data, status=status.HTTP_200_OK)
