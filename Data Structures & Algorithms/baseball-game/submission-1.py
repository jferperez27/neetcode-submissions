class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []
        index = 0

        for n in operations:
            if n == "+":
                score.append(score[index - 1] + score[index - 2])
                index += 1
            elif n == "D":
                score.append((score[index - 1]) * 2)
                index += 1
            elif n == "C":
                score.pop(index - 1)
                index -= 1
            else:
                score.append(int(n))
                index += 1

        return sum(score)