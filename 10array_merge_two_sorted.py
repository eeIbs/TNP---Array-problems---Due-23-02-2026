given_array_one = [3, 7, 7, 12, 18, 18, 25, 31, 42, 42, 56, 63, 75, 88, 99]
given_array_two = [2, 5, 5, 9, 14, 14, 22, 27, 33, 33, 47, 58, 64, 72, 85, 91]

output_array = []

array_one_travelled = 0
array_two_travelled = 0

array_one_size = len(given_array_one)
array_two_size = len(given_array_two)

if array_one_size > array_two_size:
    while array_two_travelled < array_two_size:
        if given_array_one[array_two_travelled] < given_array_two[array_two_travelled]:
            output_array.append(given_array_one[array_two_travelled])
            output_array.append(given_array_two[array_two_travelled])
            array_two_travelled += 1

        elif given_array_one[array_two_travelled] >= given_array_two[array_two_travelled]:
            output_array.append(given_array_two[array_two_travelled])
            output_array.append(given_array_one[array_two_travelled])
            array_one_travelled += 1
    
else:
    while array_one_travelled < array_one_size:
        if given_array_one[array_one_travelled] < given_array_two[array_one_travelled]:
            output_array.append(given_array_one[array_one_travelled])
            output_array.append(given_array_two[array_one_travelled])
            array_one_travelled += 1

        elif given_array_one[array_one_travelled] >= given_array_two[array_one_travelled]:
            output_array.append(given_array_two[array_one_travelled])
            output_array.append(given_array_one[array_one_travelled])
            array_two_travelled += 1


print(given_array_one)