given_array = [42, 7, 19, 88, 3, 56, 21, 90, 14, 67, 3, 56]

unique_elements = []

for value in given_array:
    if value in unique_elements:
        print("Duplicate found: ", value)
    else:
        unique_elements.append(value)