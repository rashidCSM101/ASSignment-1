# Sorting Algorithms Analysis

This project implements and analyzes three fundamental sorting algorithms: MergeSort, QuickSort, and HeapSort. The implementation includes operation counting for detailed performance analysis across different input sizes and cases (best, average, and worst).

## Algorithms Implemented

### 1. MergeSort
- **Time Complexity**: 
  - Best Case: O(n log n)
  - Average Case: O(n log n)
  - Worst Case: O(n log n)
- **Space Complexity**: O(n)
- **Implementation**: Uses the divide-and-conquer strategy with sentinel values in merge procedure

### 2. QuickSort
- **Time Complexity**:
  - Best Case: O(n log n)
  - Average Case: O(n log n)
  - Worst Case: O(n²)
- **Space Complexity**: O(log n)
- **Implementation**: Uses last element as pivot for partitioning

### 3. HeapSort
- **Time Complexity**:
  - Best Case: O(n log n)
  - Average Case: O(n log n)
  - Worst Case: O(n log n)
- **Space Complexity**: O(1)
- **Implementation**: Uses max heap property for sorting

## Project Structure

```
├── sorting_algorithms.ipynb    # Main Jupyter notebook with implementations
├── data_500_best.txt          # Test data for n=500 (best case)
├── data_500_average.txt       # Test data for n=500 (average case)
├── data_500_worst.txt         # Test data for n=500 (worst case)
├── data_5000_best.txt         # Test data for n=5000 (best case)
├── data_5000_average.txt      # Test data for n=5000 (average case)
├── data_5000_worst.txt        # Test data for n=5000 (worst case)
├── data_15000_best.txt        # Test data for n=15000 (best case)
├── data_15000_average.txt     # Test data for n=15000 (average case)
├── data_15000_worst.txt       # Test data for n=15000 (worst case)
└── Random_numbers_generator.py # Script to generate test data
```

## Features

1. Operation counting for detailed performance analysis
2. Support for multiple input sizes (500, 5000, 15000)
3. Analysis of best, average, and worst cases
4. Comprehensive result tables and summaries
5. Maximum operation tracking for each algorithm
6. Pivot tables for size-based comparisons

## Requirements

- Python 3.x
- NumPy
- Pandas
- Jupyter Notebook

## Usage

1. Open `sorting_algorithms.ipynb` in Jupyter Notebook or VS Code
2. Run all cells to execute the analysis
3. Results will be displayed in tables showing:
   - Complete operation counts for all test cases
   - Maximum operations for each algorithm
   - Summary tables by input size

## Test Data

The project includes test files for three different sizes:
- n = 500 elements
- n = 5000 elements
- n = 15000 elements

For each size, there are three cases:
- Best case (sorted array)
- Average case (random array)
- Worst case (reverse sorted array)

## Test Results

```
Starting tests...

Testing with size n=500
------------------------------------------------------------

  Case: BEST
    MergeSort operations: 22888
    QuickSort operations: 752993
    HeapSort operations: 59508

  Case: AVERAGE
    MergeSort operations: 24225
    QuickSort operations: 21651
    HeapSort operations: 55160

  Case: WORST
    MergeSort operations: 20728
    QuickSort operations: 502993
    HeapSort operations: 50754

Testing with size n=5000
------------------------------------------------------------

  Case: BEST
    MergeSort operations: 295024
    QuickSort operations: 75029993
    HeapSort operations: 829136

  Case: AVERAGE
    MergeSort operations: 317742
    QuickSort operations: 367918
    HeapSort operations: 779057

  Case: WORST
    MergeSort operations: 267420
    QuickSort operations: 50029993
    HeapSort operations: 731947

Testing with size n=15000
------------------------------------------------------------

  Case: BEST
    MergeSort operations: 980344
    QuickSort operations: 675089993
    HeapSort operations: 2798491

  Case: AVERAGE
    MergeSort operations: 1058593
    QuickSort operations: 1014448
    HeapSort operations: 2656657

  Case: WORST
    MergeSort operations: 882204
    QuickSort operations: 450089993
    HeapSort operations: 2517776
```

### Detailed Results Table

```
Size    Case Algorithm  Operations
500    best MergeSort       22888
500    best QuickSort      752993
500    best  HeapSort       59508
500 average MergeSort       24225
500 average QuickSort       21651
500 average  HeapSort       55160
500   worst MergeSort       20728
500   worst QuickSort      502993
500   worst  HeapSort       50754
5000    best MergeSort      295024
5000    best QuickSort    75029993
5000    best  HeapSort      829136
5000 average MergeSort      317742
5000 average QuickSort      367918
5000 average  HeapSort      779057
5000   worst MergeSort      267420
5000   worst QuickSort    50029993
5000   worst  HeapSort      731947
15000    best MergeSort      980344
15000    best QuickSort   675089993
15000    best  HeapSort     2798491
15000 average MergeSort     1058593
15000 average QuickSort     1014448
15000 average  HeapSort     2656657
15000   worst MergeSort      882204
15000   worst QuickSort   450089993
15000   worst  HeapSort     2517776
```

### Key Observations

1. **MergeSort**:
   - Most consistent performance across all cases
   - Operation count grows predictably with input size
   - Best performer for large inputs

2. **QuickSort**:
   - Excellent performance in average case
   - Significantly higher operations in best and worst cases
   - Performance degrades dramatically in sorted/reverse-sorted arrays

3. **HeapSort**:
   - Consistent performance across all cases
   - Operation count higher than MergeSort but more stable than QuickSort
   - Good choice when memory is a constraint

### Maximum Operations Analysis

```
============================================================
Maximum Operations for Each Algorithm:
============================================================

MergeSort:
  Maximum operations: 1058593
  Occurred at: Size=15000, Case=average

QuickSort:
  Maximum operations: 675089993
  Occurred at: Size=15000, Case=best

HeapSort:
  Maximum operations: 2798491
  Occurred at: Size=15000, Case=best
```

This analysis shows:
1. MergeSort reaches its peak in the average case scenario
2. QuickSort has the highest operation count overall, peaking in the best case
3. HeapSort's maximum operations are significantly lower than QuickSort but higher than MergeSort

### Summary Tables by Size

```
============================================================
Summary by Size and Case:
============================================================

Size n=500:
Algorithm  HeapSort  MergeSort  QuickSort
Case                                     
average       55160      24225      21651
best          59508      22888     752993
worst         50754      20728     502993

Size n=5000:
Algorithm  HeapSort  MergeSort  QuickSort
Case                                     
average      779057     317742     367918
best         829136     295024   75029993
worst        731947     267420   50029993

Size n=15000:
Algorithm  HeapSort  MergeSort  QuickSort
Case                                     
average     2656657    1058593    1014448
best        2798491     980344  675089993
worst       2517776     882204  450089993
```

Key insights from the size-based analysis:
1. For small inputs (n=500):
   - QuickSort performs best in average case
   - MergeSort shows consistent performance
   - HeapSort has moderate operation counts

2. For medium inputs (n=5000):
   - Performance gaps between algorithms widen
   - QuickSort's worst and best cases show significant degradation
   - MergeSort maintains the most stable performance

3. For large inputs (n=15000):
   - QuickSort's operation count becomes extremely high in best/worst cases
   - MergeSort continues to show consistent performance
   - HeapSort's operation count grows more predictably