"""
Main Program - Sorting Algorithm Complexity Analysis
This program runs MergeSort, QuickSort, and HeapSort on different data sizes
and cases (best, worst, average) and reports the operation counts.
"""

# Import the sorting algorithms
import MergeSort
import QuickSort
import HeapSort


def read_data_from_file(filename):
    """
    Read numbers from a text file and return as a list
    filename: name of the file to read
    Returns: list of integers
    """
    data = []
    try:
        f = open(filename, 'r')
        for line in f:
            # Convert each line to integer and add to list
            num = int(line.strip())
            data.append(num)
        f.close()
        return data
    except:
        print("Error reading file:", filename)
        return None


def test_sorting_algorithm(algorithm_name, sort_function, data, case_name, size):
    """
    Test a sorting algorithm and display results
    algorithm_name: name of the algorithm (for display)
    sort_function: the sorting function to call
    data: the data to sort
    case_name: name of the case (best/worst/average)
    size: size of the data
    """
    # Make a copy of the data to avoid modifying the original
    data_copy = []
    for item in data:
        data_copy.append(item)

    # Run the sorting algorithm and get operation count
    operations = sort_function(data_copy)

    # Display results
    print("  " + case_name + " case: " + str(operations) + " operations")

    return operations


def run_tests_for_size(size, filename_prefix):
    """
    Run all sorting algorithms for a specific data size
    size: the size of the data (e.g., 500, 5000, 15000)
    filename_prefix: prefix for the data files (e.g., "data_500")
    """
    print("\n" + "=" * 70)
    print("TESTING WITH DATA SIZE: n = " + str(size))
    print("=" * 70)

    # Test each case (best, worst, average)
    cases = ["best", "worst", "average"]

    for case in cases:
        print("\n" + "-" * 70)
        print("CASE: " + case.upper())
        print("-" * 70)

        # Read data from file
        filename = filename_prefix + "_" + case + ".txt"
        data = read_data_from_file(filename)

        if data is None:
            print("Skipping due to file read error")
            continue

        # Test MergeSort
        print("\nMergeSort:")
        merge_ops = test_sorting_algorithm("MergeSort", MergeSort.merge_sort,
                                          data, case, size)

        # Test QuickSort
        print("\nQuickSort:")
        quick_ops = test_sorting_algorithm("QuickSort", QuickSort.quick_sort,
                                          data, case, size)

        # Test HeapSort
        print("\nHeapSort:")
        heap_ops = test_sorting_algorithm("HeapSort", HeapSort.heap_sort,
                                         data, case, size)

        # Display comparison
        print("\nComparison for " + case + " case:")
        print("  MergeSort: " + str(merge_ops) + " operations")
        print("  QuickSort: " + str(quick_ops) + " operations")
        print("  HeapSort:  " + str(heap_ops) + " operations")

        # Find which algorithm performed best
        min_ops = merge_ops
        best_algo = "MergeSort"

        if quick_ops < min_ops:
            min_ops = quick_ops
            best_algo = "QuickSort"

        if heap_ops < min_ops:
            min_ops = heap_ops
            best_algo = "HeapSort"

        print("  -> Best algorithm: " + best_algo + " with " + str(min_ops) + " operations")


def display_summary():
    """
    Display a summary of the complexity analysis
    """
    print("\n\n" + "=" * 70)
    print("SUMMARY - THEORETICAL TIME COMPLEXITY")
    print("=" * 70)

    print("\nMergeSort:")
    print("  Best Case:    O(n log n)")
    print("  Average Case: O(n log n)")
    print("  Worst Case:   O(n log n)")

    print("\nQuickSort:")
    print("  Best Case:    O(n log n)")
    print("  Average Case: O(n log n)")
    print("  Worst Case:   O(n²)")

    print("\nHeapSort:")
    print("  Best Case:    O(n log n)")
    print("  Average Case: O(n log n)")
    print("  Worst Case:   O(n log n)")

    print("\n" + "=" * 70)


# Main program execution
if __name__ == "__main__":
    print("=" * 70)
    print("SORTING ALGORITHM COMPLEXITY ANALYSIS")
    print("Assignment: MergeSort, QuickSort, and HeapSort")
    print("=" * 70)

    # Test with n=500
    run_tests_for_size(500, "data_500")

    # Test with n=5000
    run_tests_for_size(5000, "data_5000")

    # Test with n=15000
    run_tests_for_size(15000, "data_15000")

    # Display theoretical complexity summary
    display_summary()

    print("\nAnalysis complete!")
    print("=" * 70)
