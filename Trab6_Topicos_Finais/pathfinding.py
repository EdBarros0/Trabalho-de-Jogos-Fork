def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def reachable(start, neighbors):

    seen = {start}
    queue = [start]

    for cell in queue:
        for neighbor in neighbors(cell):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)

    return seen


def a_star(start, goal, neighbors):

    open_list = [start]
    came_from = {}
    cost = {start: 0}

    while open_list:

        current = min(open_list, key=lambda cell: cost[cell] + heuristic(cell, goal))

        if current == goal:

            path = [current]

            while current in came_from:
                current = came_from[current]
                path.append(current)

            return path[::-1]

        open_list.remove(current)

        for neighbor in neighbors(current):

            new_cost = cost[current] + 1

            if neighbor not in cost or new_cost < cost[neighbor]:

                cost[neighbor] = new_cost
                came_from[neighbor] = current

                if neighbor not in open_list:
                    open_list.append(neighbor)

    return []
