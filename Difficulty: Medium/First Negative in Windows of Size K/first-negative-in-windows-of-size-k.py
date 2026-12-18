class Solution:
    def firstNegInt(self, arr: list[int], k: int) -> list[int]:
        
         # code here
        d={}
        result=[]
        j=0
        for i in range(len(arr)):
            if arr[i]<0:
                d[i]=arr[i]
            if i>=k:
                if j in d:
                    d.pop(j)
                j+=1
            if i>=k-1:
                if d:
                    result.append(next(iter(d.values())))
                else:
                    result.append(0)
        return result
            