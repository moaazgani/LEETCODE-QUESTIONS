class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        dict = {}  # dict = {3:0, 2:1, 4:2}

        for i in range(len(nums)):
            if target - nums[i] in dict:
                return (i, dict[target - nums[i]])
            dict[nums[i]] = i
            
res = Solution()
a = res.twoSum([3,2,4], 6)
print(a)
