class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # print(f"Max Size: {k}")
        heap = []
        output = []
        '''
        subNums = nums[l:r]
        # print(f"Sub: {subNums}")
        for i in range(len(subNums)):
            curr = max(subNums[i], curr)
        maxNums.append(curr)
        '''

        for i in range(len(nums)):
            heapq.heappush(heap, (-nums[i], i))
            if i >= k - 1:
                while heap[0][1] <= i - k:
                    heapq.heappop(heap)
                output.append(-heap[0][0])

        return output


