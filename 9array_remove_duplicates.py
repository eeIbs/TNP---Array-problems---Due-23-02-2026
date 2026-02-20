given_array = [13, 42, 7, 42, 19, 7, 56, 99, 13, 8, 99, 23, 56, 42, 19]

unique_elements = []

for element in given_array[:]:
    if element not in unique_elements:
        unique_elements.append(element)
        
    else:
        given_array.remove(element)

print(unique_elements)
print(given_array)