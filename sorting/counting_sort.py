from sorting.sorting_algorithm import SortingAlgorithm


class CountingSort(SortingAlgorithm):

    def sort(self, data: list) -> list:

        return self.counting_sort(data, max(data) + 1)
    
    def counting_sort(self, A: list, k: int) -> list:
        # we assume we know the range of elements in the array
        B = [0] * len(A)
        
        C = [0] * k
        for i in range(len(A)):
            C[A[i]] += 1
        
        for i in range(1, k):
            C[i] += C[i - 1]
            
        for i in range(len(A) - 1, -1, -1):
            B[C[A[i]] - 1] = A[i]
            C[A[i]] -= 1
        return B
    
if __name__ == "__main__":
    algorithm = CountingSort()
    data = [5, 3, 8, 4, 2]
    print(algorithm.sort(data))