given_array = [42, 7, 93, 18, 56, 81, 24, 67, 12, 39]

array_size = len(given_array)

k = 3

k_smallest_elements = [float("inf")]*k

for value in given_array:

    if value in k_smallest_elements:
        pass

    elif value < k_smallest_elements[k-1]:
        index = k-1
        while index >= 0 and value < k_smallest_elements[index]:
            index -= 1

        index += 1
        insert_position = index
        swap_buffer = value

        while index < k:
            swap_buffer, k_smallest_elements[index] = k_smallest_elements[index], swap_buffer
            index += 1

print(k_smallest_elements[k - 1]) 