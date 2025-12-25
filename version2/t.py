def quick_sort(arr, low, high):
    if low < high:
        j = partition(arr, low, high)
        quick_sort(arr, low, j)
        quick_sort(arr, j + 1, high)


def partition(arr, low, high):
    pivot = arr[low]
    i = low
    j = high

    while True:
        # simulate "do i++ while arr[i] <= pivot"
        while True:
            i += 1
            if i >= high or arr[i] > pivot:
                break

        # simulate "do j-- while arr[j] > pivot"
        while True:
            j -= 1
            if j <= low or arr[j] <= pivot:
                break

        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
        else:
            break

    # place pivot in its correct position
    arr[low], arr[j] = arr[j], arr[low]
    return j


# Example run
if __name__ == "__main__":
    A = [10, 14, 8, 12, 18, 6, 3, 4, 5]
    quick_sort(A, 0, len(A))
    print("Sorted array:", A)
