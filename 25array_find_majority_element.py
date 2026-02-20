given_array = [4, 7, 4, 4, 9, 4, 2, 4, 4, 3, 4]

array_size = len(given_array)

majority_count = 0

element = given_array[0]

for index in range(array_size):

    if majority_count == 0:
        element = given_array[index]

    if given_array[index] == element:
        majority_count += 1
    else:
        majority_count -= 1
        
print(element)