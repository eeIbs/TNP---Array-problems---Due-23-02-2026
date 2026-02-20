given_array = [12, 45, 7, 33, 18, 2, 49, 9, 26, 14]

array_size = len(given_array)

left_index = 0
right_index = 1

target_sum = 51
temporary_sum = given_array[left_index] + given_array[right_index]

while left_index < array_size - 1:

    temporary_sum = given_array[left_index] + given_array[right_index]

    if temporary_sum == target_sum:
        print(f"Target sum found for elements : {given_array[left_index]} and {given_array[right_index]}")


    right_index += 1

    if right_index == array_size:
        left_index += 1
        right_index = left_index + 1

