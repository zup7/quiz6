from django.urls import path

from .views import (
    AdminUserDetailView,
    AdminUserListView,
    MyTokenObtainPairView,
    RegisterView,
    UserProfileView,
)


urlpatterns = [
    path('login/', MyTokenObtainPairView.as_view(), name='user-login'),
    path('register/', RegisterView.as_view(), name='user-register'),
    path('profile/', UserProfileView.as_view(), name='user-profile'),
    path('admin/users/', AdminUserListView.as_view(), name='admin-user-list'),
    path('admin/users/<int:pk>/', AdminUserDetailView.as_view(), name='admin-user-detail'),
]
