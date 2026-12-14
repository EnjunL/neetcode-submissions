class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        #neg nums so top of maxHeap gets
        maxHeap = [-n for n in nums]
        heapq.heapify(maxHeap)

        #k - 1 is the number of larger values to remove b4 the kth-largest value reaches the top.
        for i in range(k-1):
            heapq.heappop(maxHeap)
        return -maxHeap[0]
        