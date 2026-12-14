class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #pop k amount until points is k sized then return up the points
        #regarding euclidian, maybe work with a min or a max heap

        #stores distances of all points to origin
        distances = []
        for i in range(len(points)):
            distances.append([(((points[i][0] - 0)**2 + (points[i][1] - 0)**2)** 0.5),i])

        #negated_distances = []

        # for pair in distances:
        #     distance = pair[0]
        #     index = pair[1]
        #     negated_distances.append([-distance, index])

        # distances = negated_distances

        distances = [[-distance, index] for distance, index in distances]
        heapq.heapify(distances)
        #while our heap size is bigger than 
        while len(distances) > k:
            heapq.heappop(distances)
        
        result = []

        for pair in distances:
            index = pair[1]
            result.append(points[index])

        return result
        #return [points[index] for neg_distance, index in distances]
            
