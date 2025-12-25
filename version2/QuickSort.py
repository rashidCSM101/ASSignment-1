"""
QuickSort Algorithm with Operation Counting
This implementation counts all operations (comparisons, assignments, etc.)
to analyze the time complexity of the algorithm.
"""

# Global variable to count operations
operation_count = 0

def partition(arr, low, high):
    """
    This function takes last element as pivot, places the pivot element
    at its correct position in sorted array, and places all smaller
    elements to left of pivot and all greater elements to right of pivot
    """
    global operation_count

    # Choose the rightmost element as pivot
    pivot = arr[high]  # assignment operation
    operation_count += 1

    # Index of smaller element
    i = low - 1  # operation
    operation_count += 1

    # Traverse through all elements
    for j in range(low, high):  # loop initialization - operation
        operation_count += 1

        # If current element is smaller than or equal to pivot
        if arr[j] <= pivot:  # comparison operation
            operation_count += 1

            # Increment index of smaller element
            i += 1  # increment operation
            operation_count += 1

            # Swap elements
            temp = arr[i]  # assignment operation
            operation_count += 1
            arr[i] = arr[j]  # assignment operation
            operation_count += 1
            arr[j] = temp  # assignment operation
            operation_count += 1
        else:
            operation_count += 1  # comparison still happens even if false

    # Swap the pivot element with the element at i+1
    temp = arr[i + 1]  # assignment operation
    operation_count += 1
    arr[i + 1] = arr[high]  # assignment operation
    operation_count += 1
    arr[high] = temp  # assignment operation
    operation_count += 1

    # Return the partition index
    return i + 1


def quick_sort_helper(arr, low, high):
    """
    Recursive helper function for quick sort
    arr: the array to be sorted
    low: starting index
    high: ending index
    """
    global operation_count

    if low < high:  # comparison operation
        operation_count += 1

        # pi is partitioning index
        pi = partition(arr, low, high)  # operation
        operation_count += 1

        # Separately sort elements before partition and after partition
        quick_sort_helper(arr, low, pi - 1)
        quick_sort_helper(arr, pi + 1, high)
    else:
        operation_count += 1  # comparison still counted even if false


def quick_sort(arr):
    """
    Main quick sort function
    arr: the array to be sorted
    Returns: number of operations performed
    """
    global operation_count
    operation_count = 0  # Reset counter - operation
    operation_count += 1

    # Call the helper function
    quick_sort_helper(arr, 0, len(arr) - 1)

    return operation_count


# Test function
if __name__ == "__main__":
    # Test with a small array
    test_arr = [64, 34, 25, 12, 22, 11, 90]
    print("Original array:", test_arr)

    ops = quick_sort(test_arr)

    print("Sorted array:", test_arr)
    print("Total operations:", ops)
