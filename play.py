from stable_baselines3 import PPO
from rl.grid_runner_env import GridRunnerEnv

def main():
    env = GridRunnerEnv(render=True)
    model = PPO.load("grid_runner_model", env=env)

    obs, _ = env.reset()

    while True:
        action, _ = model.predict(obs, deterministic=True)
        obs, reward, terminated, truncated, _ = env.step(action)
        env.render()

        if terminated or truncated:
            obs, _ = env.reset()

if __name__ == "__main__":
    main()
