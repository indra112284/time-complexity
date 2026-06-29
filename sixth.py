# Search in Rotated Sorted Array

n = int(input("Enter the number of elements: "))
arr = list(map(int, input("Enter the elements: ").split()))
target = int(input("Enter the element to search: "))

low = 0
high = n - 1
found = False

while low <= high:
    mid = (low + high) // 2

    if arr[mid] == target:
        print("Element found at index", mid)
        found = True
        break

    # Left half is sorted
    if arr[low] <= arr[mid]:
        if arr[low] <= target < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1

    # Right half is sorted
    else:
        if arr[mid] < target <= arr[high]:
            low = mid + 1
        else:
            high = mid - 1

if not found:
    print("Element not found")