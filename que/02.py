def remove_duplicates(arr):
    if len(arr) == 0:
        return []

    for i in range(len(arr)):
        j = i
        while j < len(arr) - 1:
            if arr[i] == arr[j + 1]:
                arr.pop(j + 1)

            else:
                j = j + 1

    return arr


print(remove_duplicates([1, 2, 3, 2, 4, 3]))
