from heapq import heappush, heappop


def main():
    with open("12/input.txt", "r", encoding="utf-8") as source:
        lines = [line.strip() for line in source if line.strip()]

    target = lines[0].split(":", 1)[1].strip()
    dependencies = {}

    for line in lines[1:]:
        name, listed = line.split(":", 1)
        name = name.strip()
        listed = listed.strip()
        dependencies[name] = [] if listed == "-" else listed.split()

    reachable = set()
    stack = [target]

    while stack:
        name = stack.pop()
        if name in reachable:
            continue
        reachable.add(name)
        if name in dependencies:
            stack.extend(dependencies[name])

    indegree = {name: 0 for name in reachable}
    dependents = {name: [] for name in reachable}

    for name in reachable:
        for dependency in dependencies.get(name, []):
            if dependency in reachable:
                indegree[name] += 1
                dependents[dependency].append(name)

    available = []
    for name, count in indegree.items():
        if count == 0:
            heappush(available, name)

    result = []
    while available:
        name = heappop(available)
        result.append(name)
        for dependent in dependents[name]:
            indegree[dependent] -= 1
            if indegree[dependent] == 0:
                heappush(available, dependent)

    answer = "VÕIMATU" if len(result) != len(reachable) else " ".join(result)
    with open("12/answer.txt", "w", encoding="utf-8") as output:
        output.write(answer)


if __name__ == "__main__":
    main()
