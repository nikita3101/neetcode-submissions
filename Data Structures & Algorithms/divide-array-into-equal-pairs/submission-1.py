class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        if (len(nums)%2 != 0):
            return False
        dic = Counter(nums)
        print(dic)
        for  v in dic.values():
            if(v % 2 != 0):
            
                return False
        return True