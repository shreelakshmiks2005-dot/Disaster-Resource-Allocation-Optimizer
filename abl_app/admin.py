from django.contrib import admin
from .models import Location, Resource, Demand, Allocation

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ['name', 'latitude', 'longitude', 'population_affected', 'priority_level']

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ['name', 'type', 'quantity_available', 'unit']

@admin.register(Demand)
class DemandAdmin(admin.ModelAdmin):
    list_display = ['location', 'resource', 'required_quantity', 'priority']

@admin.register(Allocation)
class AllocationAdmin(admin.ModelAdmin):
    list_display = ['location', 'resource', 'allocated_quantity', 'allocation_date']
