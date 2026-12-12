class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.minHeap = nums  # We'll keep only the k largest values here.
        self.k = k

        heapq.heapify(self.minHeap)  # Rearranges the list to satisfy min-heap order in O(n).
        while len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)  # Remove the smallest until only the k largest remain.

    def add(self, val: int) -> int:
        heapq.heappush(self.minHeap, val)  # Add the new value while keeping min-heap order.
        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)  # Remove the smallest if there are more than k values.

        return self.minHeap[0]  # Smallest of the k largest values: the kth largest overall.