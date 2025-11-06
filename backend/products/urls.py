from django.urls import path
from . import views

urlpatterns = [
    path('<int:pk>/', views.product_detail_view, name='product-detail'),  # localhost:8000/products/<id>/
    path('<int:pk>/update/', views.product_update_view, name='product-update'),  # localhost:8000/products/<id>/update/
    path('<int:pk>/delete/', views.product_delete_view, name='product-delete'),  # localhost:8000/products/<id>/delete/
    path('alt/<int:pk>/', views.product_alt_view, name='product-detail'),  # localhost:8000/products/<id>/
    path('', views.product_list_create_view, name='product-list-create'),  # localhost:8000/products/
    path('mixin/', views.product_minxin_view, name='product-mixin'),  # localhost:8000/products/mixin/
    path('mixin/<int:pk>/', views.product_minxin_view, name='product-mixin-detail'),  # localhost:8000/products/mixin/<id>/
]