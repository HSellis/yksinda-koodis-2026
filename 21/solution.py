import heapq


with open("21/input.txt", "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

capacity = int(lines[0].split(":", 1)[1].strip())
start = lines[1].split(":", 1)[1].strip()
target = lines[2].split(":", 1)[1].strip()
tank_line = lines[3].split(":", 1)[1].strip()
stations = set(tank_line.split()) if tank_line else set()

graph = {}
for line in lines[4:]:
    a, b, weight_text = line.split()
    weight = int(weight_text)
    graph.setdefault(a, []).append((b, weight))
    graph.setdefault(b, []).append((a, weight))


def segment_distances(source):
    distances = {source: 0}
    heap = [(0, source)]
    edge_distances = {}

    while heap:
        distance, node = heapq.heappop(heap)
        if distance != distances[node]:
            continue
        if distance > capacity:
            continue

        if node != source:
            if node == target:
                edge_distances[target] = distance
                continue
            if node in stations:
                edge_distances[node] = distance
                continue

        for neighbor, weight in graph.get(node, []):
            next_distance = distance + weight
            if next_distance <= capacity and next_distance < distances.get(neighbor, 1 << 60):
                distances[neighbor] = next_distance
                heapq.heappush(heap, (next_distance, neighbor))

    return edge_distances


contract_sources = {start} | stations
contract_graph = {source: segment_distances(source) for source in contract_sources}

distances = {start: 0}
heap = [(0, start)]

while heap:
    distance, node = heapq.heappop(heap)
    if distance != distances[node]:
        continue
    if node == target:
        break

    for neighbor, weight in contract_graph[node].items():
        next_distance = distance + weight
        if next_distance < distances.get(neighbor, 1 << 60):
            distances[neighbor] = next_distance
            heapq.heappush(heap, (next_distance, neighbor))

answer = distances[target]
with open("21/answer.txt", "w", encoding="utf-8") as f:
    f.write(str(answer))
