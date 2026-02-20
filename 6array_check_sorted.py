given_array = [13, 42, 7, 42, 19, 7, 56, 99, 13, 8, 99, 23, 56, 42, 19]

array_size = len(given_array)

def is_sorted(given_array: list, array_size: int) -> bool:
    for index in range(1, array_size):
        if given_array[index - 1] > given_array[index]:
            return False
    return True

print(is_sorted(given_array, array_size))