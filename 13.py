#Searching

#Linear Searching
"""
def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i   
    return -1

arr = [34, 41, 29, 62, 27, 91, 43, 18, 25, 9]
key = 25

result = linear_search(arr, key)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")
"""

#Binary Searching

def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1


arr = [18, 29, 35, 40, 53, 59, 61, 62, 87, 90]
key = 62

result = binary_search(arr, key)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")