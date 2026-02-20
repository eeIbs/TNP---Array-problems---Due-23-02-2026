given_array = [42, 7, 19, 88, 3, 56, 21, 90, 14, 67, 3, 56]

array_size = len(given_array)

min_index = 0
max_index = array_size - 1

output_array = []


given_array.sort()

while min_index < max_index:
    output_array.append(given_array[min_index])
    output_array.append(given_array[max_index])

    min_index += 1
    max_index -= 1

print(output_array)