from rest_framework import generics, permissions, status
from rest_framework.response import Response

from .models import Order
from .serializers import OrderSerializer


class CreateOrderView(generics.CreateAPIView):
	serializer_class = OrderSerializer
	permission_classes = [permissions.IsAuthenticated]

	def create(self, request, *args, **kwargs):
		transaction_id = request.data.get('paypal_transaction_id')
		if Order.objects.filter(paypal_transaction_id=transaction_id).exists():
			return Response(
				{'detail': 'Duplicate transaction id.'},
				status=status.HTTP_400_BAD_REQUEST,
			)
		serializer = self.get_serializer(data=request.data)
		serializer.is_valid(raise_exception=True)
		serializer.save(buyer=request.user)
		return Response(serializer.data, status=status.HTTP_201_CREATED)


class UserOrderHistoryView(generics.ListAPIView):
	serializer_class = OrderSerializer
	permission_classes = [permissions.IsAuthenticated]

	def get_queryset(self):
		return Order.objects.select_related('service').filter(buyer=self.request.user).order_by('-date_purchased')
