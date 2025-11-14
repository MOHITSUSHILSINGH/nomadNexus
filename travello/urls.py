from  django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    # API endpoints for CRUD operations
    path('api/destinations/', views.api_destinations_list, name='api_destinations_list'),
    path('api/destinations/<int:pk>/', views.api_destination_detail, name='api_destination_detail'),
]