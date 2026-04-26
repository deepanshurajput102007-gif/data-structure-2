import time
import random

# -----------------------------
# INSERTION SORT
# -----------------------------
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


# -----------------------------
# MERGE SORT
# -----------------------------
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


# -----------------------------
# QUICK SORT
# -----------------------------
def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)
    return arr


def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


# -----------------------------
# TIME MEASUREMENT
# -----------------------------
def measure_time(sort_func, arr):
    arr_copy = arr.copy()
    start = time.time()

    if sort_func == quick_sort:
        sort_func(arr_copy, 0, len(arr_copy) - 1)
    else:
        sort_func(arr_copy)

    end = time.time()
    return (end - start) * 1000  # milliseconds


# -----------------------------
# DATASET GENERATOR
# -----------------------------
def generate_datasets():
    sizes = [1000, 5000, 10000]
    datasets = {}

    for size in sizes:
        random.seed(42)

        datasets[f"random_{size}"] = [random.randint(1, 100000) for _ in range(size)]
        datasets[f"sorted_{size}"] = list(range(size))
        datasets[f"reverse_{size}"] = list(range(size, 0, -1))

    return datasets


# -----------------------------
# MAIN FUNCTION
# -----------------------------
def main():
    # correctness check
    test = [5, 2, 9, 1, 5, 6]

    print("Correctness Check:")
    print("Insertion:", insertion_sort(test.copy()))
    print("Merge:", merge_sort(test.copy()))
    print("Quick:", quick_sort(test.copy(), 0, len(test) - 1))
    print()

    datasets = generate_datasets()

    results = []

    for name, data in datasets.items():
        print(f"\nDataset: {name}")

        t1 = measure_time(insertion_sort, data)
        t2 = measure_time(merge_sort, data)
        t3 = measure_time(quick_sort, data)

        print(f"Insertion Sort: {t1:.2f} ms")
        print(f"Merge Sort: {t2:.2f} ms")
        print(f"Quick Sort: {t3:.2f} ms")

        results.append((name, t1, t2, t3))

    # save output
    with open("output.txt", "w") as f:
        f.write("Dataset\tInsertion\tMerge\tQuick\n")
        for r in results:
            f.write(f"{r[0]}\t{r[1]:.2f}\t{r[2]:.2f}\t{r[3]:.2f}\n")


if __name__ == "__main__":
    main()
