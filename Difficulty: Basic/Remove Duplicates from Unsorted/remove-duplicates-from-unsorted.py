class Solution:
    def removeDuplicate(self, arr):
        freq={}
        for i in arr:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        res=[]
        for i in arr:
            if i in freq:
                res.append(i)
                freq.pop(i)
        return res
        # code here
    

