class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        #a max heap, then pop the two heaviest, add only if biggest vs biggest2 not the same so (add biggest-biggest2nd)

        heap = [-s for s in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            x = -heapq.heappop(heap)
            y = -heapq.heappop(heap)
            if x > y:
                heapq.heappush(heap,(-1)*(x-y))
            print(heap)
        if len(heap) == 1:
                return -heap[0]
        return 0            


