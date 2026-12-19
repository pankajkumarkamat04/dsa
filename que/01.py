def find_sec_highest(arr):
    n = len(arr)
    if n == 0 or n == 1:
        return "Array Is Not Vaild"

    highest = None
    second_highest = None

    for i in range(n):

        if highest is None:
            highest = arr[i]
        elif arr[i] == highest:
            continue
        elif second_highest is None and highest > arr[i]:
            second_highest = arr[i]
        elif second_highest is None and highest < arr[i]:
            second_highest = highest
            highest = arr[i]
        elif arr[i] < highest and second_highest < arr[i]:
            second_highest = arr[i]
        elif arr[i] > highest:
            second_highest = highest
            highest = arr[i]

    return None if highest == second_highest else second_highest


print(find_sec_highest([10, 10, 9, 8]))
