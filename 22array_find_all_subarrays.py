given_array = [42, 7, 93, 39]

array_size = len(given_array)

start = 0
end = 0

subarray = []

for index in range(array_size):
    while start < array_size:

        subarray.append(given_array[start:end+1])

        if end < array_size - 1:
            end += 1
        
        else:
            start += 1
            end = start
        

print(subarray)
