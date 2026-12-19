def divide(arr, l, r):
    if l >= r:
        return
    m = (l + r) // 2
    divide(arr, l, m)
    divide(arr, m + 1, r)
    merge(arr, l, m, r)


def merge(arr, l, m, r):
    left_half = arr[l : m + 1]
    right_half = arr[m + 1 : r + 1]

    i = 0
    j = 0
    k = l

    while i < len(left_half) and j < len(right_half):
        if left_half[i] <= right_half[j]:
            arr[k] = left_half[i]
            i += 1
        else:
            arr[k] = right_half[j]
            j += 1
        k += 1

    while i < len(left_half):
        arr[k] = left_half[i]
        i += 1
        k += 1

    while j < len(right_half):
        arr[k] = right_half[j]
        j += 1
        k += 1


arr = [10, 7, 15, 9, 13, 25]
divide(arr, 0, len(arr) - 1)
print(arr)
