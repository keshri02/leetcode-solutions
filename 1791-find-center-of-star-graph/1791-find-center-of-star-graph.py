class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        count={}
        for u,v in edges:
            count[u]=count.get(u,0)+1
            count[v]=count.get(v,0)+1
        return max(count,key=count.get)
        