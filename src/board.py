import random
import copy

class Board:
    def __init__(self, rows=11, cols=11, predefined=None):
        self.rows = rows
        self.cols = cols

        if predefined is not None:
            # inițializare reproducibilă (cerință)
            self.grid = copy.deepcopy(predefined)
        else:
            # inițializare aleatoare 1..4 (cerință)
            self.grid = [
                [random.randint(1, 4) for _ in range(cols)]
                for _ in range(rows)
            ]

    def print(self):
        for r in self.grid:
            print(r)
        print()

    def in_bounds(self, r, c):
        return 0 <= r < self.rows and 0 <= c < self.cols
