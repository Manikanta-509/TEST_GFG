class Solution:
    def isArrayPresent(self, a, b):
        # code here
        d={}
        c={}
        for i in a:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for i in b:
            if i in c:
                c[i]+=1
            else:
                c[i]=1
        for key,value in c.items():
            if key not in d or d[key]<value:
                return False
        return True
    
    
    
