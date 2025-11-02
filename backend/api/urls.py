from django.urls import path
from . import views
# from .views import api_home

urlpatterns = [
    # path('', views.api_home, name='api-home'),   # localhost:8000/api/
    # path('another-view/', views.another_view, name='another-view'),  # localhost:8000/api/another_view/
    # path('another-view-2/', views.another_view2, name='another-view-2'),  # localhost:8000/api/another_view_2/
    path('rest-framework-view/', views.rest_framework_view, name='rest-framework-view'),  # localhost:8000/api/rest_framework_view/
]
