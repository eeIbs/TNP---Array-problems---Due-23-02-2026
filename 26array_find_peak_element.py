given_array = [5, 11, 7, 14, 3, 9, 2]

array_size = len(given_array)

for index in range(array_size):

    if index == 0 and given_array[index] > given_array[index + 1]:
        print(f"Peak element found : {given_array[index]}")

    if index == array_size - 1 and given_array[index] > given_array[index - 1]:
        print(f"Peak element found : {given_array[index]}")

    if given_array[index] > given_array[index - 1] and given_array[index] > given_array[index + 1]:
        print(f"Peak element found : {given_array[index]}")