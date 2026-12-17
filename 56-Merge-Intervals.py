class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        # sort by the first element increasing order
        intervals.sort(key=lambda x: x[0])
        results = [intervals[0]]

        for start, end in intervals[1:]:
            if results[-1][1] >= start:
                results[-1][1] = max(end, results[-1][1])
            else:
                results.append([start, end])

        return results