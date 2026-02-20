given_array = [2, 3, -8, 7, -1, 2, 3]

array_size = len(given_array)

max_sum = given_array[0]
current_sum = 0

best_index = 0 
final_index = 0

new_start = 0

for index in range(array_size):
    current_sum += given_array[index]

    if given_array[index] > current_sum:
        new_start = index
        current_sum = given_array[index]

    if current_sum > max_sum:
        max_sum = current_sum
        best_index = new_start
        final_index = index

print(max_sum)
print(given_array[best_index:final_index + 1])