from sorting.sorting_algorithm import SortingAlgorithm


class QuickSort(SortingAlgorithm):

    def sort(self, data: list) -> list:

        return self.quick_sort(data, 0, len(data) - 1)
    
    def quick_sort(self, A: list, p: int, r: int) -> list:

        if p < r:
            q = self.partition(A, p, r)
            self.quick_sort(A, p, q)
            self.quick_sort(A, q + 1, r)
        return A
    
    def partition(self, A: list, p: int, r: int) -> int:

        x = A[p]
        i = p - 1
        j = r + 1
        while True:
            i +=1
            while A[i] < x: i +=1
            j -=1
            while A[j] > x: j -=1
            if i < j:
                A[i], A[j] = A[j], A[i]
            else:
                return j
    
if __name__ == "__main__":
    algorithm = QuickSort()
    data = [5, 3, 8, 4, 2]
    print(algorithm.sort(data))