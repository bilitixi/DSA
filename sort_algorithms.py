
# Bubble Sort
# Time Complexity:
# Best:    O(n)     ← if we use the swapped optimization
# Average: O(n²)
# Worst:   O(n²)
#
# Space Complexity:
# O(1) because we sort in-place
def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


numbers = [5, 2, 8, 1, 9, 3]

print(bubble_sort(numbers))

# Selection Sort
# Time Complexity:
# Best:    O(n²)
# Average: O(n²)
# Worst:   O(n²)
#
# Space Complexity:
# O(1) because we sort in-place
def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


numbers = [5, 2, 8, 1, 9, 3]

print(selection_sort(numbers))


# Quicksort
# Time Complexity:
# Best:    O(n log n)
# Average: O(n log n)
# Worst:   O(n²)
#
# Space Complexity:
# O(log n) average because of recursion
# O(n) worst case because of recursion
def partition(arr, low, high):
    pivot = arr[high]
    
    i = low - 1

    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # Put pivot in its correct position
    i += 1
    arr[i], arr[high] = arr[high], arr[i]

    return i


def quick_sort(arr, low, high):
    if low < high:
        # Partition the array
        pivot_index = partition(arr, low, high)

        # Sort left side
        quick_sort(arr, low, pivot_index - 1)

        # Sort right side
        quick_sort(arr, pivot_index + 1, high)


numbers = [5, 2, 8, 1, 9, 3]

quick_sort(numbers, 0, len(numbers) - 1)

print(numbers)