given_array = [3, 2, 1, 10, 12, 11, 13, 14]

array_size = len(given_array)

given_array.sort()

candidate_index = 0
end_of_sequence = 0
index = 1

max_length = 0

while index < array_size:
    if index == 0 or given_array[index] != given_array[index - 1] + 1:
        if index != 0:
            if len(given_array[candidate_index:end_of_sequence]) > max_length:
                max_length = len(given_array[candidate_index:end_of_sequence])

        candidate_index = index

    index += 1
    end_of_sequence = index + 1


print(max_length)