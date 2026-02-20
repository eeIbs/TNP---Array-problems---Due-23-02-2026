given_array = [0, 27, 0, 84, 13, 0, 59, 42, 0, 76]

array_size = len(given_array)

next_position = 0

for index in range(array_size):
    if given_array[index] != 0:
        given_array[next_position] = given_array[index]
        next_position += 1
    
given_array[next_position::] = [0]*(array_size - next_position)

print(given_array)