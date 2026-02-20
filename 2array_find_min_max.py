given_array = [12, 45, 7, 33, 18, 2, 49, 9, 26, 14]

array_size = len(given_array)

maximum_element = given_array[0]
minimum_element = given_array[0]


for index in range(array_size):
    if given_array[index] > maximum_element:
        maximum_element = given_array[index]
    if given_array[index] < minimum_element:
        minimum_element = given_array[index]

print(f"maximum value: {maximum_element}\nminimum value: {minimum_element}")


"""
1.
given_array.sort()
print(given_array[0]) # min value
print(given_array[array_size-1]) # max value

"""