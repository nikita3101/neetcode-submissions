class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.append(newInterval)
        intervals.sort(key= lambda x: x[0])
        #print(intervals)
        res = []
        res.append(intervals[0])
        if len(intervals) > 1:
            k = 0
            print(res)
            i = 1
            for i in range(len(intervals)):
                if res[k][1] >= intervals[i][0]:
                    res[k][0] = min(res[k][0], intervals[i][0])
                    res[k][1] = max(res[k][1], intervals[i][1])
                else:
                    res.append(intervals[i])
                    k = k + 1
        return res