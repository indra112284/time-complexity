n = int(input("Enter the number of elements: "))
arr = list(map(int, input("Enter the elements: ").split()))
k = int(input("Enter the window size: "))

window_sum = sum(arr[:k])
max_sum = window_sum

for i in range(k, n):
    window_sum = window_sum + arr[i] - arr[i - k]
    if window_sum > max_sum:
        max_sum = window_sum

print("Maximum sum:", max_sum)