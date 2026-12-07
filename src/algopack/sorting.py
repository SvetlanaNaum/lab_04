def bubble_sort(data: list[int]) -> list[int]:
    result = data.copy()

    if len(result) < 2:
        return result

    for i in range(len(result) - 1):
        swapped = False

        for j in range(1, len(result) - i):
            if result[j - 1] > result[j]:
                result[j], result[j - 1] = result[j - 1], result[j]
                swapped = True

        if not swapped:
            break

    return result

def merge_sort(data: list[int]) -> list[int]:

    if len(data) <= 1:
        return data.copy()

    middle = len(data) // 2

    left = data[:middle]
    right = data[middle:]

    left = merge_sort(left)
    right = merge_sort(right)

    return merge(left, right)

def merge(left: list[int], right: list[int]) -> list[int]:

    result = []
    i, j = 0, 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result