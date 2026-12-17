class Solution:
    def maxSubarraySum(self, arr, k):
        total=0
        d={}
        max1=0
        j=0
        for i in range(len(arr)):
            d[arr[i]]=d.get(arr[i],0)+1
            total+=arr[i]
            if i>=k:
                ch=arr[j]
                total-=ch
                d[ch]=d[ch]-1
                if d[ch]==0:
                    d.pop(ch)
                j+=1
            if i>=k-1:
                max1=max(total,max1)
        return max1
                
                
        # code here 
        