"""
HeapSort Algorithm with Operation Counting
This implementation counts all operations (comparisons, assignments, etc.)
to analyze the time complexity of the algorithm.
"""

# Global variable to count operations
operation_count = 0

def heapify(arr, n, i):
    """
    To heapify a subtree rooted with node i which is an index in arr[]
    n is size of heap
    arr: the array to be heapified
    n: size of the heap
    i: root index of subtree to be heapified
    """
    global operation_count

    # Initialize largest as root
    largest = i  # assignment operation
    operation_count += 1

    # Left child index
    left = 2 * i + 1  # operation
    operation_count += 1

    # Right child index
    right = 2 * i + 2  # operation
    operation_count += 1

    # Check if left child exists and is greater than root
    if left < n:  # comparison operation
        operation_count += 1
        if arr[left] > arr[largest]:  # comparison operation
            operation_count += 1
            largest = left  # assignment operation
            operation_count += 1
        else:
            operation_count += 1  # comparison counted even if false
    else:
        operation_count += 1  # comparison counted even if false

    # Check if right child exists and is greater than largest so far
    if right < n:  # comparison operation
        operation_count += 1
        if arr[right] > arr[largest]:  # comparison operation
            operation_count += 1
            largest = right  # assignment operation
            operation_count += 1
        else:
            operation_count += 1  # comparison counted even if false
    else:
        operation_count += 1  # comparison counted even if false

    # If largest is not root, swap and continue heapifying
    if largest != i:  # comparison operation
        operation_count += 1

        # Swap root with largest
        temp = arr[i]  # assignment operation
        operation_count += 1
        arr[i] = arr[largest]  # assignment operation
        operation_count += 1
        arr[largest] = temp  # assignment operation
        operation_count += 1

        # Recursively heapify the affected subtree
        heapify(arr, n, largest)
    else:
        operation_count += 1  # comparison counted even if false


def heap_sort(arr):
    """
    Main heap sort function
    arr: the array to be sorted
    Returns: number of operations performed
    """
    global operation_count
    operation_count = 0  # Reset counter - operation
    operation_count += 1

    n = len(arr)  # assignment operation
    operation_count += 1

    # Build a max heap
    # Start from the last non-leaf node and heapify each node
    # Last non-leaf node is at index (n//2 - 1)
    i = n // 2 - 1  # operation
    operation_count += 1

    while i >= 0:  # comparison operation
        operation_count += 1
        heapify(arr, n, i)
        i -= 1  # decrement operation
        operation_count += 1

    # Extract elements from heap one by one
    i = n - 1  # operation
    operation_count += 1

    while i > 0:  # comparison operation
        operation_count += 1

        # Move current root to end (largest element to its correct position)
        temp = arr[0]  # assignment operation
        operation_count += 1
        arr[0] = arr[i]  # assignment operation
        operation_count += 1
        arr[i] = temp  # assignment operation
        operation_count += 1

        # Call heapify on the reduced heap
        heapify(arr, i, 0)

        i -= 1  # decrement operation
        operation_count += 1

    return operation_count


# Test function
if __name__ == "__main__":
    # Test with a small array
    test_arr = [64, 34, 25, 12, 22, 11, 90]
    print("Original array:", test_arr)

    ops = heap_sort(test_arr)

    print("Sorted array:", test_arr)
    print("Total operations:", ops)
