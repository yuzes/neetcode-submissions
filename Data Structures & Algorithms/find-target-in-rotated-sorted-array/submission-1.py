class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # if num[l] < num[r]
        # if num[l] > num[r]
        # concatenate
        n = len(nums)
        l, r = 0, n - 1
        while l <= r:
            mid = (l + r) // 2
            if target == nums[mid]:
                return mid
            if nums[mid] > nums[r]: # pivot on the right of mid
                if target < nums[mid] and target >= nums[l]:
                    r = mid - 1
                else:
                    l = mid + 1
            else: #pivot on left of mid
                if target > nums[mid] and target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1 

        return -1



# [4,5,6,7,0,1,2]