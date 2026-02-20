given_array_one = [3, 7, 12, 18, 25, 30, 42]
given_array_two = [5, 7, 14, 18, 22, 30, 50, 4, 10]

output_array = []

array_one_size = len(given_array_one)
array_two_size = len(given_array_two)

if array_one_size > array_two_size:
    for value in given_array_two:
        if value in given_array_one:
            output_array.append(value)

if array_two_size > array_one_size:
    for value in given_array_one:
        if value in given_array_two:
            output_array.append(value)

print(output_array)