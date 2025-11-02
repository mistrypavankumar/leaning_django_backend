from django.urls import path
from . import views

urlpatterns = [
    path('<int:pk>/', views.product_detail_view, name='product-detail'),  # localhost:8000/products/<id>/
    path('alt/<int:pk>/', views.product_alt_view, name='product-detail'),  # localhost:8000/products/<id>/
    path('', views.product_list_create_view, name='product-list-create'),  # localhost:8000/products/
]