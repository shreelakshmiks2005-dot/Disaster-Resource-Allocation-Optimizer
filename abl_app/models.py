from django.db import models

class Location(models.Model):
    name = models.CharField(max_length=100)
    latitude = models.FloatField()
    longitude = models.FloatField()
    population_affected = models.IntegerField()
    priority_level = models.IntegerField(choices=[(1, 'Low'), (2, 'Medium'), (3, 'High'), (4, 'Critical')])
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Resource(models.Model):
    RESOURCE_TYPES = [
        ('food', 'Food'),
        ('water', 'Water'),
        ('medical', 'Medical Supplies'),
        ('shelter', 'Shelter Materials'),
        ('other', 'Other'),
    ]
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=RESOURCE_TYPES)
    quantity_available = models.IntegerField()
    unit = models.CharField(max_length=20)  # e.g., kg, liters, packs

    def __str__(self):
        return f"{self.name} ({self.quantity_available} {self.unit})"

class Demand(models.Model):
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    resource = models.ForeignKey(Resource, on_delete=models.CASCADE)
    required_quantity = models.IntegerField()
    priority = models.IntegerField(choices=[(1, 'Low'), (2, 'Medium'), (3, 'High'), (4, 'Critical')])

    def __str__(self):
        return f"{self.location.name} - {self.resource.name}: {self.required_quantity}"

class Allocation(models.Model):
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    resource = models.ForeignKey(Resource, on_delete=models.CASCADE)
    allocated_quantity = models.IntegerField()
    allocation_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.location.name} - {self.resource.name}: {self.allocated_quantity}"
