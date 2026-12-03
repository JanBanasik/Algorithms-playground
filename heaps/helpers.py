def build_heap(A: list) -> None:
    heap_size = len(A)

    for i in range(heap_size // 2 - 1, -1, -1):
        heapify(A, i, heap_size)

def heapify(A: list, i: int, heap_size: int) -> None:
    left = 2 * i + 1
    right = 2 * i + 2
    largest = i

    if left < heap_size and A[left] > A[largest]:
        largest = left
    
    if right < heap_size and A[right] > A[largest]:
        largest = right
    
    if largest != i:
        A[i], A[largest] = A[largest], A[i]
        heapify(A, largest, heap_size)

if __name__ == "__main__":
    A = [5, 3, 8, 4, 2]
    print(build_heap(A))