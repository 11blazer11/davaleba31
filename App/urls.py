from django.urls import path
from .views import UsersView, ProductView, UserDetail, ProductDetail

urlpatterns = [
    path('user/', UsersView.as_view(), name='user'),
    path('user/<int:pk>/', UserDetail.as_view(), name='user-detail'),
    path('product/', ProductView.as_view(), name='product'),
    path('product/<int:pk>/', ProductDetail.as_view(), name='product-detail'),
]
