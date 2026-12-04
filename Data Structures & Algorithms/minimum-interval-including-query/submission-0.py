import heapq
from typing import List

class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key=lambda x: x[0])
        sorted_queries = sorted((q, idx) for idx, q in enumerate(queries))
        output = [-1] * len(queries)
        current_interval = 0
        heap = []  
        
        for q, idx in sorted_queries:
            while current_interval < len(intervals) and intervals[current_interval][0] <= q:
                start, end = intervals[current_interval]
                heapq.heappush(heap, (end - start + 1, end))
                current_interval += 1
            

            while heap and heap[0][1] < q:
                heapq.heappop(heap)
            
            if heap:
                output[idx] = heap[0][0]
                
        return output
