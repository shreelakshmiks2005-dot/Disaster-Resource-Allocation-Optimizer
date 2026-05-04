# Disaster Resource Allocation Optimizer

A Django-based web application for optimizing the allocation of disaster relief resources such as food, water, and medical supplies across multiple affected locations.

## Features

- **Location Management**: Add and manage disaster-affected locations with priority levels
- **Resource Tracking**: Track available resources with quantities and units
- **Demand Estimation**: Record resource demands for each location with priority levels
- **Optimization Algorithm**: Greedy algorithm that allocates resources based on priority
- **Dashboard**: Visual dashboard showing resource allocation status
- **Admin Interface**: Django admin interface for data management

## Installation

1. Clone the repository
2. Install Django:
   ```bash
   pip install django
   ```
3. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
4. Populate sample data:
   ```bash
   python manage.py populate_sample_data
   ```
5. Run the development server:
   ```bash
   python manage.py runserver
   ```

## Usage

1. Access the application at `http://127.0.0.1:8000/`
2. Use the navigation to manage locations, resources, and demands
3. Click "Optimize Allocation" to run the optimization algorithm
4. View the dashboard to see allocation results

## Algorithm

The system uses a greedy algorithm that:

1. Sorts demands by priority (higher priority first)
2. Allocates resources to the highest priority demands first
3. Ensures no resource is over-allocated beyond available quantity
4. Maximizes coverage under resource constraints

## Models

- **Location**: Disaster-affected areas with coordinates, population, and priority
- **Resource**: Available relief resources (food, water, medical, shelter)
- **Demand**: Resource requirements for each location
- **Allocation**: Optimized resource distribution results

## Technology Stack

- **Backend**: Django 5.2
- **Database**: SQLite (default)
- **Frontend**: HTML, CSS, Bootstrap 5
- **Algorithm**: Python-based greedy optimization

## Applications

- Disaster management agencies
- Government planning systems
- NGOs and humanitarian organizations
- Emergency response coordination

## Future Enhancements

- Map integration for location visualization
- Real-time demand updates
- Multi-criteria optimization algorithms
- API endpoints for external integrations
- User authentication and role-based access