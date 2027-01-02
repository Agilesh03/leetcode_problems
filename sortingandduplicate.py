# num = [1,2,3,4,5,5,9,17,6,2,20,11]

# class Solution:
#     def sortingduplicate(self,num):
#         # sort the list
#         sorted_list = sorted(num)
#         left = 0
#         for right in range (1, len(sorted_list)):
#             if right[sorted_list] != left[sorted_list]:
#                 left += 1
#                 left[sorted_list] = right[sorted_list]
#         return left + 1

# obj = Solution()
# result = obj.sortingduplicate(num)
# print(result)


from enum import unique


nums = [1,2,3,4,5,5,9,17,6,2,20,11]

class Solution:
    def sortingandDuplicates(self, nums):
        # sort the array
        nums.sort()
        # remove duplicate values
        unique = []
        for num in nums:
            if num not in unique:
                unique.append(num)
        return unique


obj = Solution()
result = obj.sortingandDuplicates(nums)
print(result)