class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        if len(nums) == 1: return int(target > nums[0])

        while left <= right:
            mid = (left + right) // 2
            cur_num = nums[mid]
            if target == cur_num: return mid
            elif target > nums[mid]: 
                left = mid + 1
            else: 
                right = mid - 1
        return left