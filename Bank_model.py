from collections import deque

class Branch:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance
        self.children = []

    def add_branch(self, branch):
        self.children.append(branch)

    def total_balance(self):
        total = self.balance

        for child in self.children:
            total += child.total_balance()

        return total


class TransferGraph:
    def __init__(self):
        self.graph = {}

    def add_transfer(self, from_branch, to_branch):
        if from_branch not in self.graph:
            self.graph[from_branch] = []

        self.graph[from_branch].append(to_branch)

    def bfs(self, start):
        visited = set()
        queue = deque([start])

        while queue:
            node = queue.popleft()

            if node not in visited:
                print(node)
                visited.add(node)

                for neighbor in self.graph.get(node, []):
                    if neighbor not in visited:
                        queue.append(neighbor)

