class Solution:
    def reachNumber(self, target: int) -> int:
        target = abs(target)

        def solve(total, moves):
            if total >= target and (total - target) % 2 == 0:
                return moves

            return solve(total + moves + 1, moves + 1)

        return solve(0, 0)