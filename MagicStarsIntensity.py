def solve():
    """
    This function solves the Magic Stars Intensity problem.
    """
    import sys
    from collections import defaultdict
    
    def get_line_params(x1, y1, x2, y2):
        """
        Calculates the A, B, and C coefficients for a line equation Ax + By = C.
        """
        A = y2 - y1
        B = x1 - x2
        C = A * x1 + B * y1
        return A, B, C

    def get_cell_count(p1, p2):
        """
        Calculates the number of grid cells a line segment touches.
        """
        return max(abs(p2[0] - p1[0]), abs(p2[1] - p1[1]))

    try:
        N = int(sys.stdin.readline())
        lines = []
        for _ in range(N):
            x1, y1, x2, y2 = map(int, sys.stdin.readline().split())
            lines.append(((x1, y1), (x2, y2)))
        K = int(sys.stdin.readline())
    except (IOError, ValueError):
        return 0

    intersections = defaultdict(list)
    
    # Step 1: Find all intersections and group lines by intersection point
    for i in range(N):
        for j in range(i + 1, N):
            p1_i, p2_i = lines[i]
            p1_j, p2_j = lines[j]
            
            A_i, B_i, C_i = get_line_params(p1_i[0], p1_i[1], p2_i[0], p2_i[1])
            A_j, B_j, C_j = get_line_params(p1_j[0], p1_j[1], p2_j[0], p2_j[1])

            det = A_i * B_j - A_j * B_i

            if det == 0:
                continue  # Parallel lines

            x_num = C_i * B_j - C_j * B_i
            y_num = A_i * C_j - A_j * C_i

            if x_num % det == 0 and y_num % det == 0:
                x_int = x_num // det
                y_int = y_num // det

                # Check if intersection is on both line segments
                is_on_i = (min(p1_i[0], p2_i[0]) <= x_int <= max(p1_i[0], p2_i[0]) and
                           min(p1_i[1], p2_i[1]) <= y_int <= max(p1_i[1], p2_i[1]))
                
                is_on_j = (min(p1_j[0], p2_j[0]) <= x_int <= max(p1_j[0], p2_j[0]) and
                           min(p1_j[1], p2_j[1]) <= y_int <= max(p1_j[1], p2_j[1]))

                if is_on_i and is_on_j:
                    if (i, j) not in intersections[(x_int, y_int)] and (j, i) not in intersections[(x_int, y_int)]:
                        intersections[(x_int, y_int)].append(i)
                        intersections[(x_int, y_int)].append(j)

    total_intensity = 0
    
    # Step 2: Calculate intensity for each K-star
    for point, line_indices in intersections.items():
        # Use a set to count unique lines at the intersection point
        unique_lines = set(line_indices)
        
        if len(unique_lines) == K:
            star_intensities = []
            
            # Check each line that intersects at this K-star
            for line_idx in unique_lines:
                p1, p2 = lines[line_idx]
                
                # Check if the intersection point is an endpoint
                if point == p1 or point == p2:
                    star_intensities.append(get_cell_count(p1, p2))
                else:
                    # Intersection is in the middle, two segments
                    star_intensities.append(get_cell_count(p1, point))
                    star_intensities.append(get_cell_count(point, p2))

            # Step 3: Find the minimum intensity for the star and add to total
            if star_intensities:
                total_intensity += min(star_intensities)

    print(total_intensity)

if __name__ == "__main__":
    solve()