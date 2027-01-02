s = "abc2234hgt56677"

class Solution:
    def secondLargest(self, s: str) -> int:
        digits = []
        for ch in s:
            if ch.isdigit():
                digits.append(int(ch))
        unique_digits = list(set(digits))
        if len(unique_digits) < 2:
            return -1
        unique_digits.sort(reverse=True)
        return unique_digits[1] 

obj = Solution()
result = obj.secondLargest("abc2234hgt56677")
print(result)

