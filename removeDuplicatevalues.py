

nums = [1,1,2,3,4,5,6,6,8,8]

class Solution:
    def removeDuplicatevalues(self,nums):
        if not nums:
            return 0
        left = 0
        for right in range(1 , len(nums)):
            if nums[right] != nums[left]:
                left += 1
                nums[left] = nums[right]
        return left + 1

obj = Solution()
result = obj.removeDuplicatevalues(nums)
print(result)
print(nums[:result])
