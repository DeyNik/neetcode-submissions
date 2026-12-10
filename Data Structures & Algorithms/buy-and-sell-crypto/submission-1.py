class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left=0
        right=1 #pointer at the very next element helps calculate profit for every other data point
        max_profit=0

        while right<len(prices):
            #compute profit only when it right is greater than left
            if prices[left]<prices[right]:
                current_profit= prices[right] - prices[left]

                if current_profit>max_profit:
                    max_profit = current_profit
            else:
                #if no profit is recorded start from the same point again.
                left=right

            #increment to find the largest next element    
            right+=1

        return max_profit
            