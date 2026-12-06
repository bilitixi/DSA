
# Binary Search
# IMPORTANT:
# The array MUST be sorted.
#
# Time Complexity:
# Best:    O(1)       <- target is the middle element
# Average: O(log n)
# Worst:   O(log n)
#
# Space Complexity:
# O(1)       <- iterative version
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1


numbers = [1, 2, 3, 5, 8, 9]

result = binary_search(numbers, 8)

print(result)
# Linear Search
# Time Complexity:
# Best:    O(1)    <- target is the first element
# Average: O(n)
# Worst:   O(n)    <- target is last or not found
#
# Space Complexity:
# O(1)     <- no extra data structures
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i

    return -1


numbers = [5, 2, 8, 1, 9, 3]

result = linear_search(numbers, 8)

print(result)