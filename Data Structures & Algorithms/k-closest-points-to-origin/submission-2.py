class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #pop k amount until points is k sized then return up the points
        #regarding euclidian, maybe work with a min or a max heap

        #stores distances of all points to origin
        distances = []
        for i in range(len(points)):
            distances.append([(((points[i][0] - 0)**2 + (points[i][1] - 0)**2)** 0.5),i])

        distances = [[-distance, index] for distance, index in distances]
        heapq.heapify(distances)
        #while our heap size is bigger than 
        while len(distances) > k:
            heapq.heappop(distances)
        
        result = []

        return [points[index] for neg_distance, index in distances]
            
