given_array = [42, 17, 23, 42, 8, 17, 99, 23, 56, 99, 12, 8, 42]

array_size = len(given_array)

given_array.sort()

element_frequency = 0


for index in range(1, array_size):
    if given_array[index] == given_array[index - 1]:
        element_frequency += 1

    else:
        print("element " + str(given_array[index - 1]) + " : " + str(element_frequency))
        element_frequency = 1
