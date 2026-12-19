class Graph:
    def __init__(self, vertex):
        self.vertex = [[0] * vertex for _ in range(vertex)]
        self.size = vertex

    def add_edge(self, src, dsit):
        if src > self.size - 1 or dsit > self.size - 1:
            print("Edge Invaild")
            return
        self.vertex[src][dsit] = 1
        self.vertex[dsit][src] = 1

    # def printGraph(self):
    #         for i in range(self.size):
    #             print(" ".join(map(str, self.vertex[i])))

    def dfs(self, src):
        visited = [False] * self.size
        stack = [src]

        while stack:
            v = stack.pop()
            if visited[v] == False:
                print(v, end=" -> ")
                visited[v] = True

            for i in range(self.size):
                if self.vertex[v][i] == 1 and visited[i] == False:
                    stack.append(i)


grp = Graph(6)
grp.add_edge(0, 1)
grp.add_edge(1, 2)
grp.add_edge(2, 3)
grp.add_edge(2, 5)
grp.add_edge(3, 4)
grp.add_edge(4, 5)
grp.dfs(0)
