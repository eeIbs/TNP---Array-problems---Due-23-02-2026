given_array = [3, 2, 1, 10, 12, 11, 13, 14]

array_size = len(given_array)

output_array = []

product = 1

for index in range(array_size):
    for index_j in range(array_size):
        if given_array[index_j] == given_array[index]:
            continue
        else:
            product = product*given_array[index_j]

    output_array.append(product)
    product = 1

print(output_array)
