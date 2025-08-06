class Solution:
    def maxArea(self, height):
        mylist=[]
        for i in range(len(height)):
            for j in range(i+1,len(height)):
                a=min(height[i],height[j])
                b=a*(j-i)
                mylist.append(b)
        print(mylist)

a=Solution()
a.maxArea([4,3,2,1,4])