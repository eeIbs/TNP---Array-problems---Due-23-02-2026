given_array = [42, 7, 89, 15, 63, 28, 94, 56, 11, 77]

array_size = len(given_array)

array_sum = 0

for index in range(array_size):
    array_sum += given_array[index]

print(f"Summation is: {array_sum}")