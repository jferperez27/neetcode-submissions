class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = [0] * (len(nums) * 2)
        index = 0
        for n in nums:
            ans[index] = n
            ans[index + len(nums)] = n
            index += 1
        return ans