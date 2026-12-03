from heaps.helpers import build_heap, heapify
from sorting.sorting_algorithm import SortingAlgorithm


class HeapSort(SortingAlgorithm):

    def sort(self, data: list) -> list:

        return self.heap_sort(data)
    
    def heap_sort(self, A: list) -> list:
        build_heap(A)
        for i in range(len(A) - 1, 0, -1):
            A[0], A[i] = A[i], A[0]
            heapify(A, 0, i)
        return A


if __name__ == "__main__":
    algorithm = HeapSort()
    data = [5, 3, 8, 4, 2]
    print(algorithm.sort(data))