from collections import defaultdict, deque

def count_closed_shapes():
    """
    Reads line segments from standard input, models them as a graph, and counts
    the number of closed shapes (cycles) based on the degree of each vertex.
    """
    try:
        # Read the number of line segments
        num_segments = int(input())
    except (EOFError, ValueError):
        return

    # Data structures for the graph
    point_to_id = {}
    next_id = 0
    adj = defaultdict(list)
    degrees = defaultdict(int)

    # Process each line segment to build the graph
    for _ in range(num_segments):
        try:
            x1, y1, x2, y2 = map(int, input().split())
        except (EOFError, ValueError):
            break

        p1, p2 = (x1, y1), (x2, y2)

        # Assign unique IDs to each coordinate point
        if p1 not in point_to_id:
            point_to_id[p1] = next_id
            next_id += 1
        if p2 not in point_to_id:
            point_to_id[p2] = next_id
            next_id += 1

        id1, id2 = point_to_id[p1], point_to_id[p2]

        # Add edges and update degrees
        adj[id1].append(id2)
        adj[id2].append(id1)
        degrees[id1] += 1
        degrees[id2] += 1

    visited = set()
    closed_shapes_count = 0

    # Traverse the graph to find connected components
    for i in range(next_id):
        if i not in visited:
            component_nodes = []
            queue = deque([i])
            visited.add(i)
            is_cycle = True
            
            # BFS to find all nodes in the current component
            while queue:
                u = queue.popleft()
                component_nodes.append(u)
                
                # A component is a cycle only if every vertex has a degree of 2
                if degrees[u] != 2:
                    is_cycle = False
                
                for v in adj[u]:
                    if v not in visited:
                        visited.add(v)
                        queue.append(v)
            
            # If the component is a cycle (all nodes have degree 2) and is not empty
            if is_cycle and component_nodes:
                closed_shapes_count += 1
                
    print(closed_shapes_count)

if __name__ == "__main__":
    count_closed_shapes()