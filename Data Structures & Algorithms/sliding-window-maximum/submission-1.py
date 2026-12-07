class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # brute force: for each sliding window find the maximum -> O(n * k)
        # put elemenet of sliding window in pq, O(log k) to pop value
        # lazy deletion

        heap = [] # lazy deletion
        result = []
        n = len(nums)
        for i in range(n):
            heapq.heappush(heap, (-nums[i], i))
            if i >= k - 1:
                while heap[0][1] <= i - k:
                    heapq.heappop(heap)
                result.append(-heap[0][0])
        return result

            
