from collections import defaultdict
import sys

# It's good practice to increase recursion limit for deep recursion problems
sys.setrecursionlimit(2000)

memo = {}
recipes = defaultdict(list)

def min_orbs(potion_name):
    """
    Calculates the minimum number of magical orbs required to brew a potion.
    Uses recursion with memoization to avoid re-calculating for the same potion.
    """
    if potion_name in memo:
        return memo[potion_name]

    # If the potion is an ingredient with no recipe, it's a basic item, so 0 orbs are needed.
    if potion_name not in recipes:
        return 0

    min_total_orbs = float('inf')
    
    # Iterate through all possible recipes for the current potion
    for ingredients_list in recipes[potion_name]:
        # Orbs for this specific recipe itself (number of ingredients - 1)
        recipe_orbs = len(ingredients_list) - 1
        
        # Orbs needed for all ingredients
        ingredients_orbs_sum = 0
        for ingredient in ingredients_list:
            ingredients_orbs_sum += min_orbs(ingredient)
        
        # Total orbs for this particular way of making the potion
        current_total_orbs = recipe_orbs + ingredients_orbs_sum
        
        # Update the minimum if this is a better way
        min_total_orbs = min(min_total_orbs, current_total_orbs)

    # Store the result in memoization table and return
    memo[potion_name] = min_total_orbs
    return min_total_orbs

def main():
    """
    Main function to handle input, parsing, and output.
    """
    try:
        # Read the number of recipes
        num_recipes = int(input())
        
        # Read and parse each recipe
        for _ in range(num_recipes):
            recipe_str = input()
            resultant, ingredients_str = recipe_str.split('=')
            ingredients_list = ingredients_str.split('+')
            recipes[resultant].append(ingredients_list)

        # Read the target potion
        target_potion = input()

        # Calculate and print the minimum orbs
        result = min_orbs(target_potion)
        print(result)

    except (IOError, ValueError) as e:
        # Handle potential errors during input
        print(f"An error occurred: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()