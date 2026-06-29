# Two Sum

n = int(input("Enter the number of elements: "))
arr = list(map(int, input("Enter the elements: ").split()))
target = int(input("Enter the target sum: "))

found = False

for i in range(n):
    for j in range(i + 1, n):
        if arr[i] + arr[j] == target:
            print("Indices:", i, j)
            print("Elements:", arr[i], arr[j])
            found = True
            break
    if found:
        break

if not found:
    print("No pair found")