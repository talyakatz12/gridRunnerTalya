import pygame

CELL = 30
GRID = 20
WIDTH = HEIGHT = CELL * GRID

# Colors
BLACK  = (0, 0, 0)
WALL   = (120, 200, 255)   # תכלת לקירות
PLAYER = (0, 180, 0)       # ירוק לשחקן
GOAL   = (255, 220, 0)     # צהוב ליעד

MAX_STEPS = 300

MAZE = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1],
    [1,0,1,0,1,0,1,1,1,1,0,1,0,1,1,1,0,1,1,1],
    [1,0,1,0,1,0,0,0,0,1,0,1,0,0,0,1,0,1,0,1],
    [1,0,1,0,1,1,1,1,0,1,0,1,1,1,0,1,0,1,0,1],
    [1,0,1,0,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,1],
    [1,0,1,1,1,1,0,1,0,1,1,1,0,1,0,1,1,1,0,1],
    [1,0,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,1,0,1],
    [1,1,1,1,0,1,0,1,1,1,0,1,0,1,0,1,0,1,0,1],
    [1,0,0,1,0,1,0,0,0,1,0,1,0,1,0,1,0,1,0,1],
    [1,0,0,1,0,1,1,1,0,1,0,1,0,1,0,1,0,1,1,1],
    [1,0,0,1,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,1],
    [1,0,1,1,0,1,0,1,1,1,1,1,0,1,0,1,1,1,0,1],
    [1,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,1],
    [1,1,1,1,0,1,1,1,1,1,0,1,1,1,1,1,0,1,0,1],
    [1,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,1],
    [1,0,0,1,1,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1],
    [1,0,0,0,0,0,0,1,0,0,1,0,0,1,0,0,0,0,0,1],
    [1,0,0,1,1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
]


class GridRunnerGame:
    def __init__(self, render=True, fps=10):
        self.render_enabled = render
        self.fps = fps

        self.step_penalty = -0.2
        self.goal_reward = 80.0
        self.fail_penalty = -50.0

        if self.render_enabled:
            pygame.init()
            self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
            pygame.display.set_caption("Grid Runner")
            self.clock = pygame.time.Clock()

        self.reset()

    def reset(self):
        self.player = (1, 1)
        self.goal = (18, 18)
        self.done = False
        self.last_reward = 0.0
        self.steps = 0

        self.walls = {
            (x, y)
            for y in range(GRID)
            for x in range(GRID)
            if MAZE[y][x] == 1
        }

        self.prev_goal_dist = None
        self.last_pos = None

        return self.get_state()

    def move(self, action):
        moves = {
            0: (-1, 0),  # left
            1: (1, 0),   # right
            2: (0, -1),  # up
            3: (0, 1)    # down
        }
        dx, dy = moves[action]
        self._move(dx, dy)

    def _move(self, dx, dy):
        if self.done:
            return

        self.steps += 1
        self.last_reward = self.step_penalty

        if self.steps >= MAX_STEPS:
            self.done = True
            self.last_reward = self.fail_penalty
            return

        x, y = self.player
        nx, ny = x + dx, y + dy

        if not (0 <= nx < GRID and 0 <= ny < GRID) or (nx, ny) in self.walls:
            self.done = True
            self.last_reward = self.fail_penalty
            return

        self.player = (nx, ny)

        gx, gy = self.goal
        goal_dist = abs(nx - gx) + abs(ny - gy)

        if self.prev_goal_dist is not None:
            if goal_dist < self.prev_goal_dist:
                self.last_reward += 0.5
            else:
                self.last_reward -= 0.3

        self.prev_goal_dist = goal_dist

        if self.last_pos == self.player:
            self.last_reward -= 1.0

        self.last_pos = (x, y)

        if self.player == self.goal:
            self.done = True
            self.last_reward = self.goal_reward

    def get_state(self):
        x, y = self.player
        gx, gy = self.goal
        return [
            x, y,
            gx, gy,
            int((x - 1, y) in self.walls),
            int((x + 1, y) in self.walls),
            int((x, y - 1) in self.walls),
            int((x, y + 1) in self.walls),
        ]

    def get_reward(self):
        return float(self.last_reward)

    def is_done(self):
        return self.done

    def render(self):
        if not self.render_enabled:
            return

        pygame.event.pump()
        self.screen.fill(BLACK)

        for (x, y) in self.walls:
            pygame.draw.rect(
                self.screen,
                WALL,
                (x * CELL, y * CELL, CELL, CELL)
            )

        gx, gy = self.goal
        pygame.draw.rect(
            self.screen,
            GOAL,
            (gx * CELL, gy * CELL, CELL, CELL)
        )

        px, py = self.player
        pygame.draw.circle(
            self.screen,
            PLAYER,
            (px * CELL + CELL // 2, py * CELL + CELL // 2),
            CELL // 2 - 2
        )

        pygame.display.flip()
        self.clock.tick(self.fps)
