class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        # to reiterate
        # cities are considered a province if they are connected by an edge directly or indirectly 
        # n index is the numbered node, the list at index n is an adjacency list, 1 represents a connection, 0 represents no connection
        # output the number of provinces
        # this is a union find problem

        par = [i for i in range(len(isConnected))]
        # 1,2,3
        rank = [1] * len(isConnected)
        # 1,1,1

        def find(node):
            res = node
        
            while res != par[res]:
                par[res] = par[par[res]]
                res = par[res]

            return res

        def union(n1, n2):
            p1 = find(n1)
            p2 = find(n2)

            if p1 == p2: 
                return 0
            if rank[p1] < rank[p2]:
                par[p1] = p2
                rank[p2] += rank[p1]
            else:
                par[p2] = p1
                rank[p1] += rank[p2]
            
            return 1

        provinces = len(isConnected)
        for i in range(len(isConnected)):
            for c in range(i + 1, len(isConnected[0])):
                if isConnected[i][c] == 1:
                    provinces -= union(i, c)
            
        return provinces














