value = [96, 83, 12, 47, 95, 6, 34, 71, 58, 19, 90, 27, 41]

array_size = len(value)

first_max = float("-inf")
second_max = float("inf")

for value in value:

    if value > first_max:
        second_max = first_max
        first_max = value

    elif value > second_max and value < first_max:
        second_max = value
    
if second_max == float("-inf"):
    print("no second max available")
print(second_max)