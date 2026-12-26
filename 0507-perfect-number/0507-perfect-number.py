class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num <= 1:
            return False

        sum_val, i = 1, 2

        while i * i <= num:
            if num % i == 0:
                sum_val += i + (num // i if i * i != num else 0)
            i += 1

        return sum_val == num