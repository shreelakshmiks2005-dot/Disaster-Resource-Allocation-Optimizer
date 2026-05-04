from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Location, Resource, Demand, Allocation
import heapq

def dashboard(request):
    locations = Location.objects.all()
    resources = Resource.objects.all()
    demands = Demand.objects.all()
    allocations = Allocation.objects.all()

    # Calculate total allocated vs available
    resource_summary = []
    for resource in resources:
        allocated = sum(alloc.allocated_quantity for alloc in allocations.filter(resource=resource))
        resource_summary.append({
            'resource': resource,
            'allocated': allocated,
            'remaining': resource.quantity_available - allocated
        })

    context = {
        'locations': locations,
        'resources': resources,
        'demands': demands,
        'allocations': allocations,
        'resource_summary': resource_summary,
    }
    return render(request, 'abl_app/dashboard.html', context)

def optimize_allocation(request):
    if request.method == 'POST':
        # Clear previous allocations
        Allocation.objects.all().delete()

        # Get all demands ordered by priority (higher priority first)
        demands = Demand.objects.all().order_by('-priority', '-location__priority_level')

        # Use greedy algorithm with priority queue
        allocations = []
        resource_usage = {resource.id: 0 for resource in Resource.objects.all()}

        for demand in demands:
            available = demand.resource.quantity_available - resource_usage[demand.resource.id]
            if available > 0:
                allocate = min(demand.required_quantity, available)
                allocations.append(Allocation(
                    location=demand.location,
                    resource=demand.resource,
                    allocated_quantity=allocate
                ))
                resource_usage[demand.resource.id] += allocate

        # Save allocations
        for alloc in allocations:
            alloc.save()

        messages.success(request, f"Optimized allocation completed. {len(allocations)} allocations made.")
        return redirect('dashboard')

    return render(request, 'abl_app/optimize.html')

# CRUD views for Location
def location_list(request):
    locations = Location.objects.all()
    return render(request, 'abl_app/location_list.html', {'locations': locations})

def location_create(request):
    if request.method == 'POST':
        name = request.POST['name']
        latitude = request.POST['latitude']
        longitude = request.POST['longitude']
        population_affected = request.POST['population_affected']
        priority_level = request.POST['priority_level']
        description = request.POST.get('description', '')

        Location.objects.create(
            name=name,
            latitude=float(latitude),
            longitude=float(longitude),
            population_affected=int(population_affected),
            priority_level=int(priority_level),
            description=description
        )
        messages.success(request, "Location created successfully.")
        return redirect('location_list')
    return render(request, 'abl_app/location_form.html')

def location_update(request, pk):
    location = get_object_or_404(Location, pk=pk)
    if request.method == 'POST':
        location.name = request.POST['name']
        location.latitude = float(request.POST['latitude'])
        location.longitude = float(request.POST['longitude'])
        location.population_affected = int(request.POST['population_affected'])
        location.priority_level = int(request.POST['priority_level'])
        location.description = request.POST.get('description', '')
        location.save()
        messages.success(request, "Location updated successfully.")
        return redirect('location_list')
    return render(request, 'abl_app/location_form.html', {'location': location})

def location_delete(request, pk):
    location = get_object_or_404(Location, pk=pk)
    if request.method == 'POST':
        location.delete()
        messages.success(request, "Location deleted successfully.")
        return redirect('location_list')
    return render(request, 'abl_app/location_confirm_delete.html', {'location': location})

# Similar CRUD for Resource, Demand
def resource_list(request):
    resources = Resource.objects.all()
    return render(request, 'abl_app/resource_list.html', {'resources': resources})

def resource_create(request):
    if request.method == 'POST':
        name = request.POST['name']
        type = request.POST['type']
        quantity_available = request.POST['quantity_available']
        unit = request.POST['unit']

        Resource.objects.create(
            name=name,
            type=type,
            quantity_available=int(quantity_available),
            unit=unit
        )
        messages.success(request, "Resource created successfully.")
        return redirect('resource_list')
    return render(request, 'abl_app/resource_form.html')

def demand_list(request):
    demands = Demand.objects.all()
    return render(request, 'abl_app/demand_list.html', {'demands': demands})

def resource_update(request, pk):
    resource = get_object_or_404(Resource, pk=pk)
    if request.method == 'POST':
        resource.name = request.POST['name']
        resource.type = request.POST['type']
        resource.quantity_available = int(request.POST['quantity_available'])
        resource.unit = request.POST['unit']
        resource.save()
        messages.success(request, "Resource updated successfully.")
        return redirect('resource_list')
    return render(request, 'abl_app/resource_form.html', {'resource': resource})

def resource_delete(request, pk):
    resource = get_object_or_404(Resource, pk=pk)
    if request.method == 'POST':
        resource.delete()
        messages.success(request, "Resource deleted successfully.")
        return redirect('resource_list')
    return render(request, 'abl_app/resource_confirm_delete.html', {'resource': resource})

def demand_create(request):
    if request.method == 'POST':
        location_id = request.POST['location']
        resource_id = request.POST['resource']
        required_quantity = request.POST['required_quantity']
        priority = request.POST['priority']

        location = get_object_or_404(Location, pk=location_id)
        resource = get_object_or_404(Resource, pk=resource_id)

        Demand.objects.create(
            location=location,
            resource=resource,
            required_quantity=int(required_quantity),
            priority=int(priority)
        )
        messages.success(request, "Demand created successfully.")
        return redirect('demand_list')

    locations = Location.objects.all()
    resources = Resource.objects.all()
    return render(request, 'abl_app/demand_form.html', {'locations': locations, 'resources': resources})

def demand_update(request, pk):
    demand = get_object_or_404(Demand, pk=pk)
    if request.method == 'POST':
        location_id = request.POST['location']
        resource_id = request.POST['resource']
        required_quantity = request.POST['required_quantity']
        priority = request.POST['priority']

        location = get_object_or_404(Location, pk=location_id)
        resource = get_object_or_404(Resource, pk=resource_id)

        demand.location = location
        demand.resource = resource
        demand.required_quantity = int(required_quantity)
        demand.priority = int(priority)
        demand.save()
        messages.success(request, "Demand updated successfully.")
        return redirect('demand_list')

    locations = Location.objects.all()
    resources = Resource.objects.all()
    return render(request, 'abl_app/demand_form.html', {'demand': demand, 'locations': locations, 'resources': resources})

def demand_delete(request, pk):
    demand = get_object_or_404(Demand, pk=pk)
    if request.method == 'POST':
        demand.delete()
        messages.success(request, "Demand deleted successfully.")
        return redirect('demand_list')
    return render(request, 'abl_app/demand_confirm_delete.html', {'demand': demand})
