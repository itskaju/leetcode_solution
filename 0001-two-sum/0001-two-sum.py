class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        mp ={}

        for i in range(len(nums)):
            remaining = target - nums[i]

            if remaining in mp:
                return [mp[remaining], i]
            mp[nums[i]] = i

        return []        