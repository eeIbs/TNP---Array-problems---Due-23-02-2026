given_array = [42, 7, 89, 23, 56, 91, 14, 67, 35, 78]

array_size = len(given_array)

k = 3

for index in range(k):
    given_array.insert(0, given_array.pop())

print(given_array)