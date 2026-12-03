from random import randint, seed
from time import perf_counter

from sorting.counting_sort import CountingSort
from sorting.heap_sort import HeapSort
from sorting.insertion_sort import InsertionSort
from sorting.merge_sort import MergeSort
from sorting.quick_sort import QuickSort

N = 50000

def time_algorithms():
    seed(42)

    algorithms = [
        InsertionSort(),
        MergeSort(),
        QuickSort(),
        HeapSort(),
        CountingSort()
    ]

    data = [randint(0, N) for _ in range(N)]
    expected = sorted(data)

    for algorithm in algorithms:
        test_data = data.copy()

        start = perf_counter()
        result = algorithm.sort(test_data)
        elapsed = perf_counter() - start

        assert result == expected, "Sorting failed!"

        print(f"{algorithm.__class__.__name__:15} {elapsed:.6f} s")


if __name__ == "__main__":
    time_algorithms()