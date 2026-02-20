given_array = [12, 45, 7, 33, 18, 2, 49, 9, 26, 14]

array_size = len(given_array)

minimum_element = given_array[0]
difference = 0


for index in range(array_size):
    if given_array[index] < minimum_element:
        minimum_element = given_array[index]

for index in range(array_size):
    if given_array[index] - minimum_element > difference:
        difference = given_array[index] - minimum_element

print("Max difference is : ", difference)