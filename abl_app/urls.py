from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('optimize/', views.optimize_allocation, name='optimize_allocation'),

    # Location URLs
    path('locations/', views.location_list, name='location_list'),
    path('locations/create/', views.location_create, name='location_create'),
    path('locations/<int:pk>/update/', views.location_update, name='location_update'),
    path('locations/<int:pk>/delete/', views.location_delete, name='location_delete'),

    # Resource URLs
    path('resources/', views.resource_list, name='resource_list'),
    path('resources/create/', views.resource_create, name='resource_create'),
    path('resources/<int:pk>/update/', views.resource_update, name='resource_update'),
    path('resources/<int:pk>/delete/', views.resource_delete, name='resource_delete'),

    # Demand URLs
    path('demands/', views.demand_list, name='demand_list'),
    path('demands/create/', views.demand_create, name='demand_create'),
    path('demands/<int:pk>/update/', views.demand_update, name='demand_update'),
    path('demands/<int:pk>/delete/', views.demand_delete, name='demand_delete'),
]