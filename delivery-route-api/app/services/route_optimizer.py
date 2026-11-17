
import copy
import math
from itertools import permutations
from sklearn.cluster import KMeans
import numpy as np

def haversine_distance(point1, point2):

    lat1, lon1 = point1
    lat2, lon2 = point2

    radius = 6371  # Earth radius in KM

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)

    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return radius * c

def create_distance_matrix(locations):

    total_locations = len(locations)

    matrix = np.zeros((total_locations, total_locations))

    for i in range(total_locations):

        for j in range(i + 1, total_locations):

            distance = haversine_distance(
                locations[i],
                locations[j]
            )

            matrix[i][j] = distance
            matrix[j][i] = distance

    return matrix

def get_next_neighbour(row, order_list):
    lowest_index = -1
    lowest_distance = 2**31 - 1
    for index, item in enumerate(row):
        if lowest_distance > item and index not in order_list:
            lowest_distance = item
            lowest_index = index

    return lowest_index, lowest_distance

def nearest_neighbour(distance_matrix):

    total_locations = len(distance_matrix)

    unvisited = set(range(1, total_locations))

    route = [0]

    current_location = 0

    while unvisited:

        nearest = min(
            unvisited,
            key=lambda location: distance_matrix[
                current_location
            ][location]
        )

        route.append(nearest)

        unvisited.remove(nearest)

        current_location = nearest

    route.append(0)

    return route

def find_optimal_route(distance_matrix, start=0):

    locations = list(range(len(distance_matrix)))

    # Remove starting location
    locations.remove(start)

    shortest_distance = float('inf')
    best_route = []

    # Generate all possible routes
    for path in permutations(locations):

        # Add starting point at beginning and end
        route = [start] + list(path) + [start]

        total_distance = 0

        # Calculate total distance
        for i in range(len(route) - 1):
            current = route[i]
            next_location = route[i + 1]

            total_distance += distance_matrix[current][next_location]

        print("Route -> ", route, "Distance -> ", total_distance)

        # Check whether this is the shortest route
        if total_distance < shortest_distance:
            shortest_distance = total_distance
            best_route = route

    return {
        "route": best_route,
        "total_distance": round(shortest_distance, 2)
    }

def two_opt(route, distance_matrix):

    best_route = route.copy()

    improved = True

    while improved:

        improved = False

        best_distance = calculate_route_distance(
            best_route,
            distance_matrix
        )

        for i in range(1, len(best_route) - 2):

            for j in range(i + 1, len(best_route) - 1):

                new_route = best_route.copy()

                new_route[i:j + 1] = reversed(
                    new_route[i:j + 1]
                )

                new_distance = calculate_route_distance(
                    new_route,
                    distance_matrix
                )

                if new_distance < best_distance - 1e-9:

                    best_route = new_route

                    best_distance = new_distance

                    improved = True

                    break

            if improved:
                break

    return best_route

def multi_vehicle_route_allocation(distance_matrix, vehicle_count, depot=0):

    total_locations = len(distance_matrix)

    # All locations except the depot are delivery locations
    unassigned = set(range(total_locations))
    unassigned.remove(depot)

    # Initialize vehicles
    vehicles = [
        {
            "vehicle_id": i + 1,
            "route": [depot],
            "distance": 0
        }
        for i in range(vehicle_count)
    ]

    # Round-robin allocation using Nearest Neighbour
    while unassigned:

        for vehicle in vehicles:

            if not unassigned:
                break

            current_location = vehicle["route"][-1]

            # Find nearest unassigned location
            nearest_location = min(
                unassigned,
                key=lambda location:
                    distance_matrix[current_location][location]
            )

            # Assign location to vehicle
            vehicle["distance"] += (
                distance_matrix[current_location][nearest_location]
            )

            vehicle["route"].append(nearest_location)

            unassigned.remove(nearest_location)

    # Return every vehicle to depot
    for vehicle in vehicles:

        if len(vehicle["route"]) > 1:

            current_location = vehicle["route"][-1]

            vehicle["distance"] += (
                distance_matrix[current_location][depot]
            )

            vehicle["route"].append(depot)

    total_distance = sum(
        vehicle["distance"] for vehicle in vehicles
    )

    return {
        "vehicles": vehicles,
        "total_distance": round(total_distance, 2)
    }

def cluster_locations(delivery_locations, vehicle_count):

    actual_vehicle_count = min(
        vehicle_count,
        len(delivery_locations)
    )

    coordinates = [
        [location.latitude, location.longitude]
        for location in delivery_locations
    ]

    kmeans = KMeans(
        n_clusters=actual_vehicle_count,
        random_state=42,
        n_init=10
    )

    labels = kmeans.fit_predict(coordinates)

    clusters = {
        i: []
        for i in range(actual_vehicle_count)
    }

    for index, label in enumerate(labels):

        clusters[int(label)].append(
            delivery_locations[index]
        )

    return clusters

def calculate_route_distance(route, distance_matrix):

    total_distance = 0

    for i in range(len(route) - 1):

        total_distance += distance_matrix[
            route[i]
        ][route[i + 1]]

    return total_distance

def generate_optimized_routes(request):

    starting_point = (
        request.starting_point.latitude,
        request.starting_point.longitude
    )


    delivery_locations = request.delivery_location

    print(delivery_locations)
    vehicle_count = request.no_of_vehicle

    # Step 1: Cluster delivery locations
    clusters = cluster_locations(
        delivery_locations,
        vehicle_count
    )

    vehicles = []

    overall_distance = 0

    # Step 2: Process each vehicle
    for vehicle_id, deliveries in clusters.items():

        # Starting point + assigned deliveries
        locations = [starting_point]

        locations.extend([
            (location.latitude, location.longitude)
            for location in deliveries
        ])

        # Step 3: Create distance matrix
        distance_matrix = create_distance_matrix(locations)

        # Step 4: Nearest Neighbour
        initial_route = nearest_neighbour(distance_matrix)

        # Step 5: 2-OPT
        optimized_route = two_opt(
            initial_route,
            distance_matrix
        )

        # Step 6: Calculate total distance
        total_distance = calculate_route_distance(
            optimized_route,
            distance_matrix
        )

        overall_distance += total_distance

        # Step 7: Convert route indexes to response locations
        route_locations = []

        for index in optimized_route:

            if index == 0:

                route_locations.append({
                    "id": "starting-point",
                    "latitude": starting_point[0],
                    "longitude": starting_point[1]
                })

            else:

                delivery = deliveries[index - 1]

                route_locations.append({
                    "id": delivery.id,
                    "latitude": delivery.latitude,
                    "longitude": delivery.longitude
                })

        vehicles.append({
            "vehicle_id": vehicle_id + 1,
            "delivery_ids": [
                delivery.id for delivery in deliveries
            ],
            "route": route_locations,
            "total_distance_km": round(total_distance, 2)
        })

    return {
        "total_vehicles": len(vehicles),
        "total_deliveries": len(delivery_locations),
        "total_distance_km": round(overall_distance, 2),
        "vehicles": vehicles
    }

# Following step is to execute route optimzation
# warehouse_location = (13.049642, 80.212540)
# no_of_vehicle = 1
# delivery_locations = [
#     (13.061481, 80.238763),
#     (13.038655, 80.240909),
#     (13.050612, 80.171987),
#     (13.038655, 80.215675),
#     (13.052368, 80.183403),
#     (13.068839, 80.247947),
#     (13.057970, 80.203573),
#     (13.055545, 80.244171),
#     (13.028119, 80.218164),
#     (13.065327, 80.187265),
#     (13.048103, 80.224945),
#     (13.051448, 80.269748)
# ]
#
# # Step 1 : Clustering/grouping location based on no of vehicle
# result = cluster_location(delivery_locations, no_of_vehicle)
# delivery_locations.insert(0, warehouse_location)
# for vehicle_id, assigned_locations in result.items():
#     print(f"Vehicle {vehicle_id}:")
#     # Append warehouse location at first of list
#     assigned_locations.insert(0, warehouse_location)
#
#     # Step 2 : Generating distance matrix for each vehicle location. Using Haversine formula to find shortest geographical displacement
#     distance_matrix = generate_distance_matrix(assigned_locations)
#
#     # Step 3: Find the initial route with Nearest Neighbour algorithm
#     nn_result = nearest_neighbor(distance_matrix, 0)
#
#
#
#     print("After Nearest Neighbour : ",nn_result)
#
#     # Step 4: Optimize route 2 opt algorithm
#     opt_2_result = optimize_route_2opt(distance_matrix, nn_result.get('route', []))
#     print("After 2 Opt Algorithm : ", opt_2_result)
#
#     final_route = opt_2_result.get('route', [])
#
#     final_route_dict = dict(zip(final_route, delivery_locations))
#     print(final_route_dict)


