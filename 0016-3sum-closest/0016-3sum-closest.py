class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        n = len(nums)
        closestSum = 100000

        nums.sort()

        for k in range(n-2):
            i = k +1
            j = n-1
            while i < j :
                total = nums[k] + nums[i] + nums[j]

                if abs(target - total) < abs (target - closestSum):
                    closestSum = total
                if total < target :
                    i += 1
                else:
                    j -= 1
        return  closestSum                    
        