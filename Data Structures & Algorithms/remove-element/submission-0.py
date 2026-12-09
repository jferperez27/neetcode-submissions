class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        fast = slow = 0

        while fast != len(nums):
            if nums[fast] == val:
                fast += 1
                continue
            else:
                nums[slow] = nums[fast]
                fast += 1
                slow += 1
        return slow
