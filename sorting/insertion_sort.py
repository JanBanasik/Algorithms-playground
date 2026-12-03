from sorting.sorting_algorithm import SortingAlgorithm


class InsertionSort(SortingAlgorithm):

    def sort(self, data: list) -> list:

        return self.insertion_sort(data)
    
    def insertion_sort(self, A: list) -> list:
        for i in range(1, len(A)):
            key = A[i]
            j = i - 1
            while j >= 0 and A[j] > key:
                A[j + 1] = A[j]
                j -=1
            A[j + 1] = key
        return A

if __name__ == "__main__":
    algorithm = InsertionSort()
    data = [5, 3, 8, 4, 2]
    print(algorithm.sort(data))