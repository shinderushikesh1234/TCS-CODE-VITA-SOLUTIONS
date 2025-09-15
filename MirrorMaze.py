import sys

def solve_mirror_maze():
    """
    Finds the maximum number of cells in a closed loop formed by a light beam in a mirror maze.
    """
    try:
        M, N = map(int, sys.stdin.readline().split())
        grid = [sys.stdin.readline().split() for _ in range(M)]
    except (IOError, ValueError):
        return

    # Direction vectors for (right, down, left, up)
    dr = [0, 1, 0, -1]
    dc = [1, 0, -1, 0]

    # Reflection rules: new_direction = reflections[current_direction][mirror_type]
    reflections = {
        '/': {0: 3, 1: 2, 2: 1, 3: 0},
        '\\': {0: 1, 1: 0, 2: 3, 3: 2},
    }

    max_cells = 0

    # Iterate through all cells to find mirrors
    for r_start in range(M):
        for c_start in range(N):
            if grid[r_start][c_start] != '0':
                
                # Try starting the light beam from all four possible entry directions
                for d_start in range(4):
                    r, c, d = r_start, c_start, d_start
                    path_length = 0
                    
                    # Simulate the path until it goes out of bounds or a loop is detected
                    while True:
                        # Check for out of bounds
                        if not (0 <= r < M and 0 <= c < N):
                            break
                        
                        # Check for a loop (return to start with the same direction)
                        if (r, c, d) == (r_start, c_start, d_start) and path_length > 0:
                            max_cells = max(max_cells, path_length)
                            break
                        
                        # Move to the next cell
                        r += dr[d]
                        c += dc[d]
                        
                        # Increment path length (counting cells)
                        path_length += 1
                        
                        # Check for a mirror at the new cell and reflect if needed
                        if 0 <= r < M and 0 <= c < N and grid[r][c] != '0':
                            mirror_type = grid[r][c]
                            d = reflections[mirror_type][d]

    print(max_cells)

if __name__ == "__main__":
    solve_mirror_maze()