class Solution:
    def getMinDiff(self, arr, k):
        # code here
        arr.sort()
        ans=arr[-1]-arr[0]
        for i in range(len(arr)-1):
            max1=max(arr[-1]-k,arr[i]+k)
            max2=min(arr[0]+k,arr[i+1]-k)
            if max2<0:
                continue
            ans=min(max1-max2,ans)
        return ans
            