class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        curr = 0
        solution = 0
        for n in nums:
            if n == 1:
                curr += 1
            else:
                solution = max(solution, curr)
                curr = 0
        solution = max(solution, curr)
        return solution