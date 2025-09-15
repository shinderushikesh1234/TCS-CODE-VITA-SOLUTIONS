import sys
import heapq

def solve_circuit_resistance():
    """
    Calculates the equivalent resistance of a circuit.
    This is solved as a shortest path problem with a corrected cost model.
    """
    try:
        N_str = sys.stdin.readline()
        if not N_str:
            return
        N = int(N_str.strip())
        
        circuit = [sys.stdin.readline().strip() for _ in range(N)]
        
    except (IOError, ValueError):
        return

    # Find start and end terminals
    start_pos = None
    end_pos = None
    for r in range(N):
        for c in range(N):
            if circuit[r][c] == '.':
                if start_pos is None:
                    start_pos = (r, c)
                else:
                    end_pos = (r, c)

    # Dijkstra's Algorithm on a cell-based graph
    distances = { (r, c): float('inf') for r in range(N) for c in range(N) }
    
    # The cost starts at 0 at the origin terminal
    distances[start_pos] = 0
    priority_queue = [(0, start_pos)]
    
    # Define movement directions and flow permissions
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    horizontal_flow = set(['-', '+', '.'])
    vertical_flow = set(['|', '+', '.'])

    while priority_queue:
        current_dist, current_node = heapq.heappop(priority_queue)
        
        r, c = current_node
        
        if current_dist > distances[current_node]:
            continue
            
        if current_node == end_pos:
            print(current_dist)
            return
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < N and 0 <= nc < N:
                
                is_valid_move = False
                if dr != 0: # Vertical move
                    if circuit[r][c] in vertical_flow and circuit[nr][nc] in vertical_flow:
                        is_valid_move = True
                else: # Horizontal move
                    if circuit[r][c] in horizontal_flow and circuit[nr][nc] in horizontal_flow:
                        is_valid_move = True
                
                if is_valid_move:
                    # The cost is based on the resistance of the destination cell
                    neighbor_cell_type = circuit[nr][nc]
                    cost = 1 if neighbor_cell_type in '-|' else 0
                    
                    new_dist = current_dist + cost
                    
                    if new_dist < distances[(nr, nc)]:
                        distances[(nr, nc)] = new_dist
                        heapq.heappush(priority_queue, (new_dist, (nr, nc)))

    print(distances[end_pos])

if __name__ == "__main__":
    solve_circuit_resistance()