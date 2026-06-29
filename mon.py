# Find the maximum element in an array

n = int(input("Enter the number of elements: "))

arr = list(map(int, input("Enter the elements: ").split()))

maximum = arr[0]

for i in range(1, n):
    if arr[i] > maximum:
        maximum = arr[i]

print("Maximum element:", maximum)