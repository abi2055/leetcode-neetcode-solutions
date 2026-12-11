class Solution:
    def rob(self, nums: list[int]) -> int:
        rob1 = 0 # -2 index
        rob2 = 0 # -1 index

        for n in nums:
            # 1, 2, 3, 1
            temp = max(rob1 + n, rob2)
            rob1 = rob2
            rob2 = temp
        return rob2
        # trace
        # 1) 0 + 1, 0 -> rob1 = 0, rob2 = 1
        # 2) 0 + 2, 1 -> rob1 = 1, rob2 = 2
        # 3) 1 + 3, 2 -> rob1 = 2, rob2 = 4
        # 4) 2 + 1, 4 - > rob1 = 4, rob2 = 4