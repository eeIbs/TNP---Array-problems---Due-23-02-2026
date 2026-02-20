given_array_one = [42, 7, 19, 88, 3, 56, 21, 90, 14, 67]
given_array_two = [90, 42, 14, 3, 67, 21, 7, 56, 88, 19]

array_one_size = len(given_array_one)
array_two_size = len(given_array_two)

if array_one_size != array_two_size:
    print("Not equal")
    exit()

else:
    for value in given_array_one:
        if value not in given_array_two:
            print("Not equal")
            exit()
    print("Both arrays are equal!")