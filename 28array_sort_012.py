given_array = [2, 0, 1, 2, 2, 0, 1, 0, 1, 2, 0, 1]

array_size = len(given_array) 

next_insert = 0

for index in range(array_size):
    if given_array[index] == 0:
        given_array[index], given_array[next_insert] = given_array[next_insert], given_array[index]
        next_insert += 1

    if given_array[next_insert] == 0:
        continue

for index in range(next_insert, array_size):
    if given_array[index] == 1:
        given_array[index], given_array[next_insert] = given_array[next_insert], given_array[index]
        next_insert += 1

    if given_array[next_insert] == 1:
        continue

print(given_array)