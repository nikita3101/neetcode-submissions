class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        if (len(nums)%2 != 0):
            return False
        dic = Counter(nums)
        print(dic)
        for k, v in dic.items():
            if(v % 2 != 0):
            
                return False
        return True