INF = 999999


class Graph:
    def __init__(self):
        self.children = {}      
        self.value = {}         

    def add_node(self, parent, child):
        if parent not in self.children:
            self.children[parent] = []
        self.children[parent].append(child)

    def add_leaf(self, node, value):
        self.value[node] = value


def alpha_beta(g, node, is_max, alpha, beta):
    if node not in g.children:         
        return g.value[node]

    if is_max:
        best = -INF
        for child in g.children[node]:
            val = alpha_beta(g, child, False, alpha, beta)
            if val > best:
                best = val
            if best > alpha:
                alpha = best
            if beta <= alpha:           
                break
        return best
    else:
        best = INF
        for child in g.children[node]:
            val = alpha_beta(g, child, True, alpha, beta)
            if val < best:
                best = val
            if best < beta:
                beta = best
            if beta <= alpha:          
                break
        return best


g = Graph()
g.add_node('A', 'B'); g.add_node('A', 'C')
g.add_node('B', 'D'); g.add_node('B', 'E')
g.add_node('C', 'F'); g.add_node('C', 'G')
g.add_node('D', 'H'); g.add_node('D', 'I')
g.add_node('E', 'J'); g.add_node('E', 'K')
g.add_node('F', 'L'); g.add_node('F', 'M')
g.add_node('G', 'N'); g.add_node('G', 'O')

g.add_leaf('H', 3); g.add_leaf('I', 5)
g.add_leaf('J', 6); g.add_leaf('K', 9)
g.add_leaf('L', 1); g.add_leaf('M', 2)
g.add_leaf('N', 0); g.add_leaf('O', -1)

print("Optimal value:", alpha_beta(g, 'A', True, -INF, INF))