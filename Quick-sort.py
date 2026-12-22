
def quick_sort(arr, low, high):
    if low < high:
        pivot = arr[high]
        left = low - 1

        for right in range(low, high):
            if arr[right] <= pivot:
                left += 1
                arr[left], arr[right] = arr[right], arr[left]

        arr[left + 1], arr[high] = arr[high], arr[left + 1]
        p = left + 1
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)


arr = [10, 7, 8, 9, 1, 5]
print("Original array:", arr)
quick_sort(arr, 0, len(arr) - 1)
print("Sorted array:", arr)
