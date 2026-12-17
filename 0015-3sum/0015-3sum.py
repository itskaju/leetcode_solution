class Solution:
    def threeSum(self, nums:list[int]) -> list[list[int]]:
        if len (nums) < 3:
            return []
        result = []
        nums.sort()     

        for i in range(len(nums) - 2):
            if i != 0 and nums[i] == nums[i-1]:
                continue
            self.twosum(nums, i+1, result, -nums[i])  
        return result
    def twosum(self, nums, k , result, target):
        i = k
        j = len(nums) -1

        while i < j :
            if nums[i] + nums[j] > target :
                j -= 1
            elif nums[i] + nums[j] < target:
                i += 1
            else:
                result.append([-target , nums[i], nums[j]])  
                while i < j and nums[i] == nums[i+1]:
                    i += 1
                while i < j and nums[i] == nums[j-1]:
                    j -= 1

                i += 1
                j -= 1        


