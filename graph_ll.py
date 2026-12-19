class Graph:
    def __init__(self):
        self.adj_list = {}

    def add_vertex(self, vertex):
        if vertex not in self.adj_list:
            self.adj_list[vertex] = []

    def add_edge(self, src, dist):

        self.add_vertex(src)
        self.add_vertex(dist)

        self.adj_list[src].append(dist)
        self.adj_list[dist].append(src)

    def printGraph(self):

        for src, dist in self.adj_list.items():
            print(src,"->", " -> ".join(map(str, dist)))


grp = Graph()
grp.add_edge(0, 1)
grp.add_edge(1, 2)
grp.add_edge(2, 3)
grp.add_edge(2, 5)
grp.add_edge(3, 4)
grp.add_edge(4, 5)
grp.printGraph()
