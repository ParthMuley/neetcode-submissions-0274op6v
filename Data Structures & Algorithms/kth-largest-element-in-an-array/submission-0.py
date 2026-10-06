class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        priority_queue=[]
        result=0
        for i in nums:
            heapq.heappush(priority_queue,-i)
        for i in range(k):
            result=heapq.heappop(priority_queue)
        return result*-1
        