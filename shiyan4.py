import sys
sys.setrecursionlimit(2000)

class GraphColoring:
    def __init__(self):
        self.n = 0 #基站数量
        self.k = 0 #颜色数量
        self.matrix = []
        self.solutions = 0

    def input(self):
        print("请输入基站数量 n:")
        self.n = int(input())
        print("请输入可用频段数量 k:")
        self.k = int(input())
        print(f"请输入邻接矩阵:")
        self.matrix = []
        for i in range(self.n):
            row = [int(x) for x in input().split()]
            self.matrix.append(row)

    def is_safe(self, node_index, color_try, current_colors):#判断是否全部可以着色
        for neighbor in range(self.n):
            if self.matrix[node_index][neighbor] == 1 and current_colors[neighbor] == color_try:
                return False
        return True

    def dfs(self, node_index, current_colors):#递归，深度优先
        if node_index == self.n:
            self.solutions += 1
            return
        for color in range(1, self.k + 1):#尝试所有颜色
            if self.is_safe(node_index, color, current_colors):#判断当前节点染色能否
                current_colors[node_index] = color
                self.dfs(node_index + 1, current_colors)
                current_colors[node_index] = 0#颜色重置

    def solve(self):#色多项式计算
        current_colors = [0] * self.n
        self.dfs(0, current_colors)
        if self.solutions > 0:
            print(f"可以在 {self.k} 个频段内完成频段分配！")
            print(f"所有合法的频段分配方案数：{self.solutions}")
        else:
            print(f"无法在 {self.k} 个频段内完成频段分配。")

# --- 主程序入口 ---
if __name__ == "__main__":
    app = GraphColoring()
    app.input()
    app.solve()