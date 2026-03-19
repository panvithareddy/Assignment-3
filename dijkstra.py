import heapq

graph = {
    'Delhi': {'Mumbai': 1400, 'Kolkata': 1500, 'Hyderabad': 1250},
    'Mumbai': {'Delhi': 1400, 'Bangalore': 980, 'Chennai': 1330},
    'Kolkata': {'Delhi': 1500, 'Chennai': 1670},
    'Hyderabad': {'Delhi': 1250, 'Bangalore': 570, 'Chennai': 630},
    'Bangalore': {'Mumbai': 980, 'Hyderabad': 570, 'Chennai': 350},
    'Chennai': {'Mumbai': 1330, 'Hyderabad': 630, 'Bangalore': 350, 'Kolkata': 1670}
}

def shortest_path(graph, source, target):
    pq = []
    heapq.heappush(pq, (0, source))
    
    distances = {node: float('inf') for node in graph}
    previous = {}
    
    distances[source] = 0

    while pq:
        current_cost, current_city = heapq.heappop(pq)

        if current_cost > distances[current_city]:
            continue

        if current_city == target:
            break

        for next_city, weight in graph[current_city].items():
            new_cost = current_cost + weight

            if new_cost < distances[next_city]:
                distances[next_city] = new_cost
                previous[next_city] = current_city
                heapq.heappush(pq, (new_cost, next_city))

    route = []
    step = target

    while step in previous or step == source:
        route.append(step)
        if step == source:
            break
        step = previous[step]

    route.reverse()

    return distances[target], route


start = input("From: ")
end = input("To: ")

dist, route = shortest_path(graph, start, end)

print(f"\nRoute found: {' -> '.join(route)}")
print(f"Minimum distance: {dist} km")