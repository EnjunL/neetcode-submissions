class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        #minHeap with K leargest ints
        self.minHeap = nums
        self.k = k
        #creates sorted property and run in O(N)
        heapq.heapify(self.minHeap)
        while len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)
    def add(self, val: int) -> int:
        heapq.heappush(self.minHeap,val)
        if len(self.minHeap)> self.k:
            heapq.heappop(self.minHeap)
        return self.minHeap[0]