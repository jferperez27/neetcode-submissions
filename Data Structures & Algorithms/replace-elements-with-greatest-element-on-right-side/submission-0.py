class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        i = len(arr) - 1
        biggest = 0

        while i >= 0:
            if i == len(arr) - 1:
                biggest = max(biggest, arr[i])
                arr[i] = -1
            else:
                old = arr[i]
                arr[i] = biggest
                biggest = max(biggest, old)
            i -= 1

        return arr