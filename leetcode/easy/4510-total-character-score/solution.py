class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        total=0
        for i in range(len(chars)):
            count=word.count(chars[i])
            if count>limits[i]:
                total+=limits[i]
            else:
                total+=count
        return total
        
        
        