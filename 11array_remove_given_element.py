given_array = [3, 7, 7, 12, 18, 18, 25, 31, 42, 42, 56, 63, 75, 88, 99]

given_element = 42

while given_element in given_array:
    
    given_array.remove(given_element)

print(given_array)