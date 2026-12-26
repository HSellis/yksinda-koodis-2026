sizes = {}
graph = {}
roots = set()

mode = None
with open("input.txt", "r", encoding="utf-8") as source:
    for raw_line in source:
        line = raw_line.strip()
        if not line:
            continue
        if line == "objektid:":
            mode = "objects"
        elif line == "viited:":
            mode = "references"
        elif line == "muutujad:":
            mode = "variables"
        elif mode == "objects":
            object_id, size = map(int, line.split())
            sizes[object_id] = size
            graph.setdefault(object_id, [])
        elif mode == "references":
            source_id, target_id = map(int, line.split())
            graph[source_id].append(target_id)
        elif mode == "variables":
            _, object_id = line.split()
            roots.add(int(object_id))

reachable = set(roots)
stack = list(roots)
while stack:
    object_id = stack.pop()
    for target_id in graph[object_id]:
        if target_id not in reachable:
            reachable.add(target_id)
            stack.append(target_id)

answer = sum(size for object_id, size in sizes.items() if object_id not in reachable)
with open("answer.txt", "w", encoding="utf-8", newline="\n") as output:
    output.write(str(answer))
