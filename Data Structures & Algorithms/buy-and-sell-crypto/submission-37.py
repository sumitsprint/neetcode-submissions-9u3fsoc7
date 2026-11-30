class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        m_p =prices[0]
        m_pr = 0

        for price in prices:
            m_p = min(m_p, price)
            profit = price - m_p
            m_pr = max(m_pr, profit)
        return m_pr  

        
        
        