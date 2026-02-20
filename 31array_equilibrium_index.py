given_array = [3, 2, 1, 10, 12, 11, 13, 14]

array_size = len(given_array)

left_sum = 0
right_sum = 0

target_index = 0


for index in range(1, array_size):
    right_sum += given_array[index]

for index in range(array_size):
    if left_sum == right_sum:
        target_index = index
        print(target_index)
        break
    elif index == array_size - 1:
        print("No such index")
        
    left_sum += given_array[index]
    right_sum -= given_array[index]

