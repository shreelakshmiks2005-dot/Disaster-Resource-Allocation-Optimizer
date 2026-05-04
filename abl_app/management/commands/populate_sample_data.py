from django.core.management.base import BaseCommand
from abl_app.models import Location, Resource, Demand

class Command(BaseCommand):
    help = 'Populate sample data for the disaster resource allocation system'

    def handle(self, *args, **options):
        # Create sample locations
        locations_data = [
            {'name': 'Downtown Area', 'latitude': 40.7128, 'longitude': -74.0060, 'population_affected': 50000, 'priority_level': 4},
            {'name': 'Suburban District', 'latitude': 40.7589, 'longitude': -73.9851, 'population_affected': 25000, 'priority_level': 3},
            {'name': 'Rural Village', 'latitude': 40.6782, 'longitude': -73.9442, 'population_affected': 10000, 'priority_level': 2},
            {'name': 'Industrial Zone', 'latitude': 40.7505, 'longitude': -73.9934, 'population_affected': 15000, 'priority_level': 3},
        ]

        locations = []
        for loc_data in locations_data:
            location = Location.objects.create(**loc_data)
            locations.append(location)
            self.stdout.write(f'Created location: {location.name}')

        # Create sample resources
        resources_data = [
            {'name': 'Emergency Food Rations', 'type': 'food', 'quantity_available': 10000, 'unit': 'packs'},
            {'name': 'Bottled Water', 'type': 'water', 'quantity_available': 50000, 'unit': 'bottles'},
            {'name': 'Medical Kits', 'type': 'medical', 'quantity_available': 2000, 'unit': 'kits'},
            {'name': 'Tents', 'type': 'shelter', 'quantity_available': 500, 'unit': 'tents'},
        ]

        resources = []
        for res_data in resources_data:
            resource = Resource.objects.create(**res_data)
            resources.append(resource)
            self.stdout.write(f'Created resource: {resource.name}')

        # Create sample demands
        demands_data = [
            {'location': locations[0], 'resource': resources[0], 'required_quantity': 3000, 'priority': 4},  # Downtown - Food
            {'location': locations[0], 'resource': resources[1], 'required_quantity': 15000, 'priority': 4}, # Downtown - Water
            {'location': locations[0], 'resource': resources[2], 'required_quantity': 800, 'priority': 4},   # Downtown - Medical
            {'location': locations[1], 'resource': resources[0], 'required_quantity': 1500, 'priority': 3},  # Suburban - Food
            {'location': locations[1], 'resource': resources[1], 'required_quantity': 7500, 'priority': 3},  # Suburban - Water
            {'location': locations[2], 'resource': resources[0], 'required_quantity': 500, 'priority': 2},   # Rural - Food
            {'location': locations[2], 'resource': resources[1], 'required_quantity': 2500, 'priority': 2},  # Rural - Water
            {'location': locations[3], 'resource': resources[2], 'required_quantity': 300, 'priority': 3},   # Industrial - Medical
            {'location': locations[3], 'resource': resources[3], 'required_quantity': 200, 'priority': 3},   # Industrial - Shelter
        ]

        for dem_data in demands_data:
            demand = Demand.objects.create(**dem_data)
            self.stdout.write(f'Created demand: {demand.location.name} - {demand.resource.name}')

        self.stdout.write(self.style.SUCCESS('Successfully populated sample data'))