# File 1: budget.py in day16

# Write a function called cheap_calls
# It takes costs (a list of whole numbers) and max_cost (a whole number)
# It returns a list of the costs that are max_cost or lessIt returns a 
# list of the costs that are max_cost or less
# Add type hints

def cheap_calls(costs: str, max_cost: int) -> list[int]:
    cro =[]
    for cost in costs:
        if cost <= max_cost:
            cro.append(cost)
    return cro


