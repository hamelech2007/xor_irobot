from typing import List, Tuple


GRID_SIZE = 5
INST_RIGHT = "right"
INST_LEFT = "left"
INST_UP = "up"
INST_DOWN = "down"
INST_ON = "on"
INST_OFF = "off"
INST_EXPLODE = "explode"
ERROR = "Error"


class IRobot:
    def __init__(self, working_grid: List[List[bool]]) -> None:
        self.x_loc: int = 0
        self.y_loc: int = 0
        self.grid = working_grid
        self.direction: str = INST_RIGHT
        self.working: bool = False
        self.alive: bool = True

    def handle_instruction(self, inst: str) -> bool:
        if not self.alive:
            return True

        if inst in (INST_RIGHT, INST_LEFT, INST_UP, INST_DOWN):
            self.direction = inst
            return True
        if inst in (INST_ON, INST_OFF):
            self.working = (inst == INST_ON)
            return True
        # Makes the entire grid dirty and stops working
        if inst == INST_EXPLODE:
            self.alive = False
            for row in range(len(self.grid)):
                for col in range(len(self.grid[row])):
                    self.grid[row][col] = False
            return True
        steps: int = 0
        try:
            steps = int(inst)
        except ValueError:
            return False

        return self.walk_and_work(steps)

    def walk_and_work(self, steps: int) -> bool:
        if self.direction not in (INST_RIGHT, INST_LEFT, INST_UP, INST_DOWN):
            return False

        if not 0 <= self.y_loc < len(self.grid):
            return False

        if not 0 <= self.x_loc < len(self.grid[self.y_loc]):
            return False

        # Up or left means going back in the grid
        if self.direction in (INST_LEFT, INST_UP):
            steps = -steps

        x_axs = self.direction in (INST_RIGHT, INST_LEFT)
        if not 0 <= (self.x_loc if x_axs else self.y_loc) + steps < len(self.grid[self.y_loc] if x_axs else self.grid):
            return False
        if self.working:
            for i in (range(-1, steps - 1, -1) if steps < 0 else range(1, steps + 1)):
                self.grid[self.y_loc if x_axs else self.y_loc + i][self.x_loc + i if x_axs else self.x_loc] = True

        if x_axs:
            self.x_loc += steps
        else:
            self.y_loc += steps
        return True


def print_grid(grid: List[List[bool]]) -> None:
    for row in grid:
        for square in row:
            print("X" if square else ".", end=" ")
        print()


def main() -> None:
    instruction_str = input("Instructions: ")
    washed_squares = [[False for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
    irobot = IRobot(washed_squares)
    for inst in instruction_str.strip().split(" "):
        if not irobot.handle_instruction(inst):
            print(f"Error in handling instruction: {inst}")
            exit(1)
    print_grid(washed_squares)


if __name__ == "__main__":
    main()
