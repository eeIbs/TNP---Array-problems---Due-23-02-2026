given_array = [1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13]

for index, value in enumerate(given_array):
    if index == 0:
        continue
    if value != given_array[index - 1] + 1:
        print("Missing value is: ", given_array[index - 1] + 1)