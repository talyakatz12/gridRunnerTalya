import gymnasium as gym
from gymnasium import spaces
import numpy as np
from game.grid_runner_game import GridRunnerGame

class GridRunnerEnv(gym.Env):
    def __init__(self, render=False):
        super().__init__()
        self.game = GridRunnerGame(render=render)

        self.action_space = spaces.Discrete(4)

        self.observation_space = spaces.Box(
            low=0,
            high=20,
            shape=(8,),
            dtype=np.float32
        )

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        obs = np.array(self.game.reset(), dtype=np.float32)
        return obs, {}

    def step(self, action):
        self.game.move(int(action))

        obs = np.array(self.game.get_state(), dtype=np.float32)
        reward = self.game.get_reward()
        terminated = self.game.is_done()
        truncated = False

        return obs, reward, terminated, truncated, {}


    def render(self):
        self.game.render()
