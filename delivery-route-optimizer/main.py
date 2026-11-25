
import copy
import math
from itertools import permutations
from sklearn.cluster import KMeans

def calculate_distance(lat1, lon1, lat2, lon2):

    earth_radius = 6371  # Kilometers

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)

    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    delta_lat = lat2 - lat1
    delta_lon = lon2 - lon1

    a = (
        math.sin(delta_lat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(delta_lon / 2) ** 2
    )

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )

    return earth_radius * c

def generate_distance_matrix(locations):
    result_list = []
    for i in range(len(locations)):
        row_result = []
        for j in range(len(locations)):
            distance = calculate_distance(*locations[i], *locations[j])
            row_result.append(round(distance, 2))

        result_list.append(row_result)

    return result_list


def get_next_neighbour(row, order_list):
    lowest_index = -1
    lowest_distance = 2**31 - 1
    for index, item in enumerate(row):
        if lowest_distance > item and index not in order_list:
            lowest_distance = item
            lowest_index = index

    return lowest_index, lowest_distance

def nearest_neighbor(input_ls, start=0):
    next_row_index = start
    route_order = [0]
    total_distance = 0
    for i in range(len(input_ls) - 1):
        next_neighbour = get_next_neighbour(input_ls[next_row_index], route_order)
        next_row_index = next_neighbour[0]
        route_order.append(next_row_index)
        total_distance = total_distance + next_neighbour[1]

    #Retrun to warehouse
    last_row_index = route_order[-1]
    distance_to_warehouse = input_ls[last_row_index][0]
    total_distance = total_distance + distance_to_warehouse
    route_order.append(0)

    return {
        "route": route_order,
        "total_distance": round(total_distance, 2)
    }


#print(nearest_neighbor(main_list))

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


#print(find_optimal_route(main_list))


def optimize_route_2opt(distance_matrix, initial_route):

    route = initial_route.copy()

    def calculate_distance_2opt(route_internal):
        total_distance = 0

        for i in range(len(route_internal) - 1):
            total_distance += distance_matrix[route_internal[i]][route_internal[i + 1]]

        return total_distance

    improved = True

    while improved:
        improved = False

        for i in range(1, len(route) - 2):

            for j in range(i + 1, len(route) - 1):

                # Reverse the section between i and j
                new_route = (
                    route[:i]
                    + route[i:j + 1][::-1]
                    + route[j + 1:]
                )

                # Calculate the new distance
                new_distance = calculate_distance_2opt(new_route)
                current_distance = calculate_distance_2opt(route)

                # Keep the new route if distance decreases
                if new_distance < current_distance:
                    route = new_route
                    improved = True

    return {
        "route": route,
        "total_distance": round(calculate_distance_2opt(route), 2)
    }

# neighbour_route = nearest_neighbor(main_list)
# print(neighbour_route)
# opt_2_route = optimize_route_2opt(main_list, neighbour_route.get("route", []))
# print(opt_2_route)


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

def cluster_location(locations, vehicle_count):

    coordinates = [[latitude, longitude] for latitude, longitude in locations]

    kmeans = KMeans(
        n_clusters=vehicle_count,
        random_state=42,
        n_init=10
    )

    labels = kmeans.fit_predict(coordinates)
    print(labels)

    vehicle_routes = {}

    for vehicle_id in range(vehicle_count):
        vehicle_routes[vehicle_id + 1] = []

    for index, cluster_id in enumerate(labels):
        vehicle_routes[cluster_id + 1].append(
            locations[index]
        )

    return vehicle_routes


warehouse_location = (13.049642, 80.212540)
no_of_vehicle = 1
delivery_locations = [
    (13.061481, 80.238763),
    (13.038655, 80.240909),
    (13.050612, 80.171987),
    (13.038655, 80.215675),
    (13.052368, 80.183403),
    (13.068839, 80.247947),
    (13.057970, 80.203573),
    (13.055545, 80.244171),
    (13.028119, 80.218164),
    (13.065327, 80.187265),
    (13.048103, 80.224945),
    (13.051448, 80.269748)
]

# Step 1 : Clustering/grouping location based on no of vehicle
result = cluster_location(delivery_locations, no_of_vehicle)
delivery_locations.insert(0, warehouse_location)
for vehicle_id, assigned_locations in result.items():
    print(f"Vehicle {vehicle_id}:")
    # Append warehouse location at first of list
    assigned_locations.insert(0, warehouse_location)

    # Step 2 : Generating distance matrix for each vehicle location. Using Haversine formula to find shortest geographical displacement
    distance_matrix = generate_distance_matrix(assigned_locations)

    # Step 3: Find the initial route with Nearest Neighbour algorithm
    nn_result = nearest_neighbor(distance_matrix, 0)



    print("After Nearest Neighbour : ",nn_result)

    # Step 4: Optimize route 2 opt algorithm
    opt_2_result = optimize_route_2opt(distance_matrix, nn_result.get('route', []))
    print("After 2 Opt Algorithm : ", opt_2_result)

    final_route = opt_2_result.get('route', [])

    final_route_dict = dict(zip(final_route, delivery_locations))
    print(final_route_dict)


# items = [1,2,3,4]
# result = permutations(items)
# print(list(result))