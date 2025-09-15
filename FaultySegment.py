import sys

def solve():
    """
    Main function to solve the FaultySegment problem.
    This version is highly robust against runtime errors.
    """
    
    # Define the 7-segment display patterns for all characters.
    SEGMENT_MAP = {
        (" _ ", "| |", "|_|"): '0',
        ("   ", "  |", "  |"): '1',
        (" _ ", " _|", "|_ "): '2',
        (" _ ", " _|", " _|"): '3',
        ("   ", "|_|", "  |"): '4',
        (" _ ", "|_ ", " _|"): '5',
        (" _ ", "|_ ", "|_|"): '6',
        (" _ ", "  |", "  |"): '7',
        (" _ ", "|_|", "|_|"): '8',
        (" _ ", "|_|", " _|"): '9',
        ("   ", "_|_", " | "): '+',
        ("   ", " _ ", "   "): '-',
        ("\\ /", " | ", "/ \\"): '*',
        ("  /", " / ", "/  "): '%',
        ("   ", " _ ", " _ "): '=',
    }

    # Invert the map for quick lookup of pixel representations
    CHAR_MAP = {v: k for k, v in SEGMENT_MAP.items()}

    def decode_char(char_matrix):
        """
        Decodes a 3x3 character matrix into a single character.
        """
        try:
            grid_tuple = tuple("".join(row) for row in char_matrix)
            return SEGMENT_MAP.get(grid_tuple)
        except (TypeError, ValueError):
            return None

    def evaluate_equation(equation_list):
        """
        Evaluates a list representing an equation from left to right.
        """
        if not equation_list or not equation_list[0]:
            return None
        
        try:
            result = int(equation_list[0])
            i = 1
            while i < len(equation_list):
                op = equation_list[i]
                operand_str = equation_list[i + 1]
                
                if op not in '+-*%':
                    return None
                
                operand = int(operand_str)

                if op == '+':
                    result += operand
                elif op == '-':
                    result -= operand
                elif op == '*':
                    result *= operand
                elif op == '%':
                    if operand == 0:
                        return None
                    result %= operand
                i += 2
        except (ValueError, IndexError):
            return None
        return result

    try:
        n_str = sys.stdin.readline()
        if not n_str: return
        n = int(n_str)
        input_grid = [sys.stdin.readline().rstrip() for _ in range(3)]
    except (IOError, ValueError):
        # Catch errors during input handling
        return

    try:
        char_matrices = []
        for i in range(n):
            char_matrix = [
                input_grid[0][i*3 : (i*3)+3],
                input_grid[1][i*3 : (i*3)+3],
                input_grid[2][i*3 : (i*3)+3]
            ]
            char_matrices.append(char_matrix)

        equation = [decode_char(matrix) for matrix in char_matrices]

        equal_pos = equation.index('=')
        rhs_val = int(equation[equal_pos + 1])

        # Iterate through each character on the LHS to find the faulty one.
        for i in range(equal_pos):
            original_matrix_tuple = tuple("".join(row) for row in char_matrices[i])
            
            for target_char in CHAR_MAP.keys():
                if target_char == equation[i]:
                    continue
                
                target_matrix_tuple = CHAR_MAP[target_char]
                
                diff_count = 0
                for r in range(3):
                    for c in range(3):
                        if original_matrix_tuple[r][c] != target_matrix_tuple[r][c]:
                            diff_count += 1
                
                if diff_count == 1:
                    test_equation = equation[:]
                    test_equation[i] = target_char
                    test_lhs = test_equation[:equal_pos]
                    lhs_result = evaluate_equation(test_lhs)
                    
                    if lhs_result is not None and lhs_result == rhs_val:
                        print(i + 1)
                        return
    except Exception:
        # Catch any unexpected runtime errors within the main logic
        return

if __name__ == "__main__":
    solve()