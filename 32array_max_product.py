given_array = [-12, -3, 3, 2, 1, 10, 12, 11, 13, 14]

array_size = len(given_array)

given_array.sort()

first_max = given_array[array_size - 1]
second_max = given_array[array_size - 2]

first_min = given_array[0]
second_min = given_array[1]


print(max(first_max*second_max, first_min*second_min))