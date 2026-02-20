given_array = [3, 4, -1, 1, 9, 2, 6, 0, -5, 7] 

array_size = len(given_array) 

for positive in range(1, array_size + 1): 
    if positive not in given_array: 
        print("first missing positive is : ", positive) 
        break