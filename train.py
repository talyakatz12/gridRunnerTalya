from stable_baselines3 import PPO
from rl.grid_runner_env import GridRunnerEnv

def main():
    env = GridRunnerEnv(render=False)

    model = PPO(
        "MlpPolicy",
        env,
        verbose=1,
        n_steps=2048,
        learning_rate=3e-4,
        gamma=0.99
    )

    model.learn(total_timesteps=50_000)
    model.save("grid_runner_model")

    print("אימון נשמר")

if __name__ == "__main__":
    main()
