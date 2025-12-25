"""
Random Numbers Generator
This script generates random numbers for testing sorting algorithms.
It creates three text files with different sizes: n=500, n=5000, n=15000
Each file contains numbers for best case (sorted), worst case (reverse sorted),
and average case (random) scenarios.
"""

import random

def generate_numbers(n, filename):
    """
    Generate three sets of numbers for best, worst, and average cases
    n: size of the data
    filename: base name for the output files
    """

    # Generate random numbers for average case
    numbers = []
    for i in range(n):
        numbers.append(random.randint(1, 10000))

    # Best Case: Already sorted numbers
    best_case = []
    for i in range(n):
        best_case.append(i + 1)

    # Worst Case: Reverse sorted numbers
    worst_case = []
    for i in range(n, 0, -1):
        worst_case.append(i)

    # Average Case: Random numbers (already generated)
    average_case = numbers

    # Write best case to file
    best_file = filename + "_best.txt"
    f = open(best_file, 'w')
    for num in best_case:
        f.write(str(num) + "\n")
    f.close()
    print("Created: " + best_file)

    # Write worst case to file
    worst_file = filename + "_worst.txt"
    f = open(worst_file, 'w')
    for num in worst_case:
        f.write(str(num) + "\n")
    f.close()
    print("Created: " + worst_file)

    # Write average case to file
    average_file = filename + "_average.txt"
    f = open(average_file, 'w')
    for num in average_case:
        f.write(str(num) + "\n")
    f.close()
    print("Created: " + average_file)

# Main program
print("Generating test data files for sorting algorithms...")
print("=" * 50)

# Generate data for n=500
print("\nGenerating data for n=500:")
generate_numbers(500, "data_500")

# Generate data for n=5000
print("\nGenerating data for n=5000:")
generate_numbers(5000, "data_5000")

# Generate data for n=15000
print("\nGenerating data for n=15000:")
generate_numbers(15000, "data_15000")

print("\n" + "=" * 50)
print("All test data files generated successfully!")
print("Total files created: 9 (3 sizes × 3 cases)")
