class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        # given an array of numbers, each index value is the number of bananas in that pile 
        # koko can eat any number of bananas per hour, but the aim is to minimize the number of 
        # bananas koko eats per hour
        # that minimum will be the output 

        # naive solution, take the maximum number of bananas in the list
        # and iterate down from that number until you reach a minimum viable solution
        # for example with tc1, 11 is the max, starting at 11 per hour, iterate down to 3 but 3 would be
        # longer than 8 hours so then we go back up to 4

        # a more optimal solution would be to binary search of the rate of eating starting at the max 
        # and starting at the min of the array

        start = 1 # smallest pile of bananas, start of binary search
        end = 0 # largest pile of bananas, end of binary search

        for i in range(len(piles)):
            end = max(end, piles[i])

        best = 0

        while start <= end:
            # left < right 
            mid = (end + start) // 2
            total = 0

            # if the rate of eating is greater than the hours, we want to minimze (valid but could be better)
            # if the rate of eating is less than the hours, we want to increase (invalid)
            # at each rate we would run a for loop to calculate the hours

            for i in range(len(piles)):
                # want the ceiling division
                total += math.ceil(piles[i]/mid)

            if total > h:
                start = mid + 1
            
            if total <= h:
                best = mid
                end = mid - 1

        return best


            