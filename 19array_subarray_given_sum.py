given_array = [42, 7, 93, 18, 56, 81, 24, 67, 12, 39]

array_size = len(given_array)

start = 0
end = 0

given_sum = 155
check_sum = 0


while end < array_size:

    check_sum += given_array[end]

    while check_sum > given_sum and start <= end:
        check_sum -= given_array[start]
        start += 1

    if check_sum == given_sum:
        print("subarray is:", given_array[start:end+1])

    end += 1