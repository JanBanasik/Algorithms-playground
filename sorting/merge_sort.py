from sorting.sorting_algorithm import SortingAlgorithm


class MergeSort(SortingAlgorithm):

    def sort(self, data: list) -> list:

        return self.merge_sort(data, 0, len(data) - 1)
    
    def merge_sort(self, A: list, left: int, right: int) -> list:

        if left < right:
            mid = (left + right) // 2
            self.merge_sort(A, left, mid)
            self.merge_sort(A, mid + 1, right)
            self.merge(A, left, mid, right)
        
        return A
    
    def merge(self, A: list, left: int, mid: int, right: int) -> list:

        idL = left
        idR = mid + 1
        idB = 0

        B = [0] * (right - left + 1)

        while idL <= mid and idR <= right:
            if A[idL] <= A[idR]:
                B[idB] = A[idL]
                idL +=1
            else:
                B[idB] = A[idR]
                idR +=1
            idB +=1
        for i in range(idL, mid + 1):
            B[idB] = A[i]
            idB +=1
        for i in range(idR, right + 1):
            B[idB] = A[i]
            idB +=1
        for i in range(len(B)):
            A[i + left] = B[i]
        return A
    
if __name__ == "__main__":
    merge_sort = MergeSort()
    data = [5, 3, 8, 4, 2]
    print(merge_sort.sort(data))