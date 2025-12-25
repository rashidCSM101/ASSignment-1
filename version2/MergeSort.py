"""
MergeSort Algorithm with Operation Counting
This implementation counts all operations (comparisons, assignments, etc.)
to analyze the time complexity of the algorithm.
"""

# Global variable to count operations
operation_count = 0

def merge(arr, left, mid, right):
    """
    Merge two sorted subarrays into one sorted array
    arr: the array to be sorted
    left: starting index of left subarray
    mid: ending index of left subarray
    right: ending index of right subarray
    """
    global operation_count

    # Calculate sizes of two subarrays
    n1 = mid - left + 1  # operation
    operation_count += 1
    n2 = right - mid  # operation
    operation_count += 1

    # Create temporary arrays
    L = []  # operation
    operation_count += 1
    R = []  # operation
    operation_count += 1

    # Copy data to temporary arrays L[] and R[]
    for i in range(n1):  # operation for loop initialization
        operation_count += 1
        L.append(arr[left + i])  # operation
        operation_count += 1

    for j in range(n2):  # operation for loop initialization
        operation_count += 1
        R.append(arr[mid + 1 + j])  # operation
        operation_count += 1

    # Merge the temporary arrays back into arr[left..right]
    i = 0  # Initial index of first subarray - operation
    operation_count += 1
    j = 0  # Initial index of second subarray - operation
    operation_count += 1
    k = left  # Initial index of merged subarray - operation
    operation_count += 1

    # Main merging loop
    while i < n1 and j < n2:  # comparison operations
        operation_count += 2  # two comparisons in while condition

        if L[i] <= R[j]:  # comparison operation
            operation_count += 1
            arr[k] = L[i]  # assignment operation
            operation_count += 1
            i += 1  # increment operation
            operation_count += 1
        else:
            arr[k] = R[j]  # assignment operation
            operation_count += 1
            j += 1  # increment operation
            operation_count += 1

        k += 1  # increment operation
        operation_count += 1

    # Copy remaining elements of L[] if any
    while i < n1:  # comparison operation
        operation_count += 1
        arr[k] = L[i]  # assignment operation
        operation_count += 1
        i += 1  # increment operation
        operation_count += 1
        k += 1  # increment operation
        operation_count += 1

    # Copy remaining elements of R[] if any
    while j < n2:  # comparison operation
        operation_count += 1
        arr[k] = R[j]  # assignment operation
        operation_count += 1
        j += 1  # increment operation
        operation_count += 1
        k += 1  # increment operation
        operation_count += 1


def merge_sort_helper(arr, left, right):
    """
    Recursive helper function for merge sort
    arr: the array to be sorted
    left: starting index
    right: ending index
    """
    global operation_count

    if left < right:  # comparison operation
        operation_count += 1

        # Find the middle point
        mid = (left + right) // 2  # operation
        operation_count += 1

        # Sort first and second halves
        merge_sort_helper(arr, left, mid)
        merge_sort_helper(arr, mid + 1, right)

        # Merge the sorted halves
        merge(arr, left, mid, right)


def merge_sort(arr):
    """
    Main merge sort function
    arr: the array to be sorted
    Returns: number of operations performed
    """
    global operation_count
    operation_count = 0  # Reset counter - operation
    operation_count += 1

    # Call the helper function
    merge_sort_helper(arr, 0, len(arr) - 1)

    return operation_count


# Test function
if __name__ == "__main__":
    # Test with a small array
    test_arr = [64, 34, 25, 12, 22, 11, 90]
    print("Original array:", test_arr)

    ops = merge_sort(test_arr)

    print("Sorted array:", test_arr)
    print("Total operations:", ops)
