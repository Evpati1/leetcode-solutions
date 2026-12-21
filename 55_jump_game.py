class Solution:
    def canJump(self, nums: list[int]) -> bool:
        max_reach = 0
        for i in range(len(nums) - 1):
            if nums[i] == 0 and i >= max_reach: break
            if max_reach < i + nums[i]:
                max_reach = i + nums[i]
        return max_reach >= len(nums) - 1