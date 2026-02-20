given_array = [1, 3, 5, 7, 2, 4, 6, 8, 16, 15, 14, 13, 12, 11, 10, 50]

array_size = len(given_array)


for index in range(array_size):

    if(index > array_size - 1 - index):
        break
    given_array[index], given_array[array_size - 1 - index] = given_array[array_size - 1 - index], given_array[index] 

print(given_array)


"""

1.given_array.reverse()

2. given_array[::-1]

"""

