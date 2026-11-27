"""
Assessment 3.7: Sorting Algorithms
Takes a full name, builds an array of its letters (no duplicates, no symbols),
then sorts it with Insertion Sort.
"""


def build_unsorted_array(full_name):
    """Keep letters only (spaces, digits and symbols are excluded)
    and discard duplicate letters (case-insensitive), keeping first occurrence."""
    letters = []
    for ch in full_name:
        if not ch.isalpha():          # exclude symbols, digits, spaces
            continue
        ch = ch.upper()
        if ch not in letters:         # discard duplicate letters
            letters.append(ch)
    return letters


def insertion_sort(arr):
    """Sort a list in ascending (A to Z) order using Insertion Sort.
    Returns a new list so the unsorted array stays untouched."""
    result = arr.copy()
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        # shift larger elements one position to the right
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key           # insert key in its correct position
    return result


def main():
    full_name = input("Enter your full name: ")

    unsorted_array = build_unsorted_array(full_name)
    sorted_array = insertion_sort(unsorted_array)

    print("\nFull name     :", full_name)
    print("Unsorted array:", unsorted_array)
    print("Sorted array  :", sorted_array)


if __name__ == "__main__":
    main()
