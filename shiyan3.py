import numpy as np
import itertools

class GraphExperiment:
    def __init__(self, adj_matrix):#初始化
        self.adj = np.array(adj_matrix)
        self.n = len(adj_matrix)
        self.edges = []
        self.edge_mapping = {}
        self.init_edges()

    def init_edges(self):#边的命名
        count = 1
        for i in range(self.n):
            for j in range(i + 1, self.n):
                if self.adj[i][j] == 1:
                    edge_name = f"e{count}"
                    self.edges.append(((i, j), edge_name))
                    self.edge_mapping[(i, j)] = edge_name
                    self.edge_mapping[(j, i)] = edge_name
                    count += 1
        for edge, name in self.edges:
            print(f"{name}: v{edge[0] + 1}-v{edge[1] + 1}", end="  ")

    def print_incidence_matrix(self):
        print("\n1.关联矩阵：")
        headers = [item[1] for item in self.edges]
        print("\t" + "\t".join(headers))
        for i in range(self.n):
            row_str = [f"v{i + 1}"]
            for (u, v), name in self.edges:
                val = "1" if i == u or i == v else "0"
                row_str.append(val)
            print("\t".join(row_str))

    def print_formatted_matrix(self, matrix):
        print("\t" + "\t".join([f"v{i + 1}" for i in range(self.n)]))
        for i in range(self.n):
            print(f"v{i + 1}", end="\t")
            print("\t".join(map(str, matrix[i])))

    def find_tree(self):
        print("\n2.其中一颗生成树的相邻矩阵：")
        self.tree_adj = np.zeros((self.n, self.n), dtype=int)
        self.visited = [False] * self.n
        self.tree_edges = []
        self._dfs(0)
        self.print_formatted_matrix(self.tree_adj)
        return self.tree_adj, self.tree_edges

    def _dfs(self, u):#深度优先查找生成树
        self.visited[u] = True
        for v in range(self.n):
            if self.adj[u][v] == 1 and not self.visited[v]:
                self.tree_adj[u][v] = 1
                self.tree_adj[v][u] = 1
                self.tree_edges.append((u, v))
                self._dfs(v)

    def cal_det(self, matrix):#行列式计算函数
        n = len(matrix)
        if n == 1:
            return matrix[0][0]
        if n == 2:
            return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
        sum_val = 0
        for k in range(n):
            if matrix[0][k] == 0:
                continue
            sub_matrix = []
            for i in range(1, n):
                new_row = matrix[i][:k] + matrix[i][k + 1:]
                sub_matrix.append(new_row)
            term = matrix[0][k] * self.cal_det(sub_matrix)
            if k % 2 == 0:
                sum_val += term
            else:
                sum_val -= term
        return sum_val

    def count_trees(self):#计算生成树个数
        num_edges = len(self.edges)
        needed_edges = self.n - 1
        if num_edges < needed_edges:
            print("\n3. 生成树个数：0 (不连通)")
            return 0
        M_calc = [[0] * num_edges for _ in range(self.n)]#关联矩阵的构建，方便后续使用
        for k, ((u, v), name) in enumerate(self.edges):
            M_calc[u][k] = 1
            M_calc[v][k] = -1
        M_f = M_calc[:-1]#删去一行，得到基本关联矩阵
        print("\n3. 生成树个数：", end=" ")
        combinations = list(itertools.combinations(range(num_edges), needed_edges))#找到所有排列组合
        tree_count = 0
        for indices in combinations:
            sub_matrix = []
            for row in M_f:
                new_row = [row[col_idx] for col_idx in indices]
                sub_matrix.append(new_row)
            det_value = self.cal_det(sub_matrix)#调用行列式计算函数，计算行列式，为判断是否是生成树做准备
            if det_value != 0:
                tree_count += 1
        print(f"{tree_count}")
        return tree_count

    def find_cycle_and_space(self, tree_edges):
        tree_edge_set = set()
        for u, v in tree_edges:#存放所有边
            sorted_edge = tuple(sorted((u, v)))
            tree_edge_set.add(sorted_edge)
        fund_cycles = []#存放基本回路
        fund_cycles_list=[]
        for item in self.edges:#找弦
            u = item[0][0]
            v = item[0][1]
            name = item[1]
            current_edge_tuple = tuple(sorted((u, v)))#不属于树，即为弦
            if current_edge_tuple not in tree_edge_set:#根据弦开始找圈
                path_nodes = self.get_path(u, v, tree_edges)#先找到一条树上与当前的弦对应两点间的路径
                cycle_edges = set()#用来存这个路径上的边
                cycle_edges.add(name)#加入弦
                for i in range(len(path_nodes) - 1):
                    p1 = path_nodes[i]
                    p2 = path_nodes[i + 1]
                    if (p1, p2) in self.edge_mapping:
                        edge_name = self.edge_mapping[(p1, p2)]
                    else:
                        edge_name = self.edge_mapping[(p2, p1)]
                    cycle_edges.add(edge_name)
                fund_cycles.append(cycle_edges)#得到的圈的存放
                cycle_str = "".join(sorted(list(cycle_edges)))
                fund_cycles_list.append(cycle_str)
        print(f"\n4.基本回路系统：集合元素共{len(fund_cycles)}个")
        print("{" + ", ".join(fund_cycles_list) + "}")
        #下计算环路空间
        all_cycles = []
        all_cycles.append("Φ")#空集特殊处理
        total_basic_cycles = len(fund_cycles)#刚算出的基本回路数量
        for r in range(1, total_basic_cycles + 1):
            combinations = list(itertools.combinations(fund_cycles, r))#找出由r个圈组成的情况
            for combo in combinations:#列出r个圈可能组合成的不同情况
                final_cycle = set(combo[0])#异或运算，求解环路空间的组合可能
                for k in range(1, len(combo)):
                    next_cycle = combo[k]
                    final_cycle = final_cycle ^ next_cycle
                if len(final_cycle) > 0:#去掉相同的边，得到剩下的就是所求
                    cycle_str = "".join(sorted(list(final_cycle)))
                    all_cycles.append(cycle_str)#得到结果
        unique_cycles =list(set(all_cycles))
        print(f"\n\n5.环路空间：集合元素共{len(unique_cycles)}个")
        print("{" + ", ".join(unique_cycles) + "}")

    def get_path(self, start, end, tree_edges):#查找树上两点间的路径，为找基本回路做准备
        neighbors = {}
        for u, v in tree_edges:
            if u not in neighbors: neighbors[u] = []
            if v not in neighbors: neighbors[v] = []
            neighbors[u].append(v)
            neighbors[v].append(u)
        stack = []
        stack.append((start, [start]))
        visited = set()#标记遍历过的点
        while len(stack) > 0:
            current_node, current_path = stack.pop()
            if current_node == end:
                return current_path
            if current_node not in visited:
                visited.add(current_node)
                if current_node in neighbors:
                    for neighbor in neighbors[current_node]:
                        if neighbor not in visited:
                            new_path = current_path + [neighbor]
                            stack.append((neighbor, new_path))
        return []

if __name__ == "__main__":
    print("请输入顶点数量 n:")
    n = int(input())

    print(f"输入 {n}x{n} 邻接矩阵:")
    input_matrix = []
    for i in range(n):
        row = [int(x) for x in input().split()]
        input_matrix.append(row)
    experiment = GraphExperiment(input_matrix)
    experiment.print_incidence_matrix()
    tree_adj, tree_edges = experiment.find_tree()
    experiment.count_trees()
    experiment.find_cycle_and_space(tree_edges)