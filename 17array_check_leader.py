given_array = [42, 7, 93, 18, 56, 81, 24, 67, 12, 39]

array_size = len(given_array)

right_hand_max = given_array[array_size - 1]

for index, value in enumerate(given_array[::-1]):

    if given_array[::-1][index] > right_hand_max:
        print(f"{given_array[::-1][index]} is a leader element!")
        right_hand_max = given_array[::-1][index]

