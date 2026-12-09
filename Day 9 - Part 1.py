# Définition de la classe Grid

class Grid:
    
    def __init__(self, grid):
        grid2 = []
        for line in grid:
            line2 = []
            line = line.strip()
            for row in line:
                line2.append(row)
            grid2.append(line2)
        self.grid = grid2
        return None
    
    def display(self):
        N = len(self.grid)
        print()
        for y in range(N):
            line = ""
            for x in range(N):
                line += self.grid[y][x]
            print(line)
        print()
        return None
    
    def print_time(self):
        costs = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
        total_time = 0
        N = len(self.grid)
        for y in range(N):
            for x in range(N):
                case = self.grid[y][x]
                if case in costs:
                    total_time += costs[case] * (1 + y + 1000 * x)
        return total_time
    
    def get(self, x, y):
        if x < 0 or x >= len(self.grid) or y < 0 or y >= len(self.grid):
            return "#"
        return self.grid[y][x]
    
    def put(self, x, y, case):
        self.grid[y][x] = case
        return None
    
    def size(self):
        return len(self.grid)


# Ouverture du fichier "puzzle input"

with open('input.txt', 'r', encoding="utf-8") as file:
    grid = file.readlines()


#grid = ["...#..", "......", "F...F.", "L..7..", "......", "...#.."]


grid = Grid(grid)

change = True

while change:
    change = False
    for y in range(grid.size()):
        for x in range(grid.size()):
            if grid.get(x, y) == ".":
                up    = grid.get(x, y-1)
                down  = grid.get(x, y+1)
                left  = grid.get(x-1, y)
                right = grid.get(x+1, y)
                
                if up in "#LJ-" and down in "#F7-" and left in "FL-." and right in "J7-.":
                    grid.put(x, y, "-")
                    change = True
                elif up in "F7|." and down in "JL|." and left in "J7#|" and right in "#LF|":
                    grid.put(x, y, "|")
                    change = True
                elif up in "F7|." and down in "#F7-" and left in "FL-." and right in "#LF|":
                    grid.put(x,y, "J")
                    change = True
                elif up in "F7|." and down in "#F7-" and left in "J7#|" and right in "J7-.":
                    grid.put(x, y, "L")
                    change = True
                elif up in "#LJ-" and down in "JL|." and left in "J7#|" and right in "J7-.":
                    grid.put(x, y, "F")
                    change = True
                elif up in "#LJ-" and down in "JL|." and left in "FL-." and right in "#LF|":
                    grid.put(x, y, "7")
                    change = True
                    
                if up in "|F7" and down in "|JL":
                    grid.put(x, y, "|")
                    change = True
                if left in "FL-" and right in "J7-":
                    grid.put(x, y, "-")
                    change = True
                if up in "|F7" and left in "-LF":
                    grid.put(x, y, "J")
                    change = True
                if up in "|F7" and right in "-J7":
                    grid.put(x, y, "L")
                    change = True
                if down in "|JL" and left in "FL-":
                    grid.put(x, y, "7")
                    change = True
                if down in "|JL" and right in "-J7":
                    grid.put(x, y, "F")
                    change = True

print(grid.print_time())