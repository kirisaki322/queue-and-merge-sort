"""Stable ascending merge sort that returns a new list."""


def merge_sort(items):
    result = list(items)
    buffer = result.copy()

    def sort(start, stop):
        if stop - start < 2:
            return
        middle = (start + stop) // 2
        sort(start, middle)
        sort(middle, stop)

        left, right = start, middle
        for index in range(start, stop):
            if left < middle and (right == stop or not result[right] < result[left]):
                buffer[index] = result[left]
                left += 1
            else:
                buffer[index] = result[right]
                right += 1
        for index in range(start, stop):
            result[index] = buffer[index]

    sort(0, len(result))
    return result
