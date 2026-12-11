import gymnasium as gym
from stable_baselines3 import PPO
from stable_baselines3.common.env_util import make_vec_env
from stable_baselines3.common.vec_env import VecNormalize

def main():
    model = PPO.load("./models_rocket_rl/best_model/best_model.zip")
    env = make_vec_env(
        lambda: gym.make(
            "LunarLander-v3",
            render_mode="human",
            enable_wind=True,
            wind_power=10.0,
            turbulence_power=1.0,
        ),
        n_envs=1,
    )
    env = VecNormalize.load("./models_rocket_rl/vec_normalize.pkl", env)
    env.training = False
    env.norm_reward = False

    for episode in range(5):
        obs = env.reset()
        done = [False]
        total_reward = 0.0
        while not done[0]:
            action, _ = model.predict(obs, deterministic=True)
            obs, reward, done, _ = env.step(action)
            total_reward += float(reward[0])
        print(f"Episode {episode + 1} Reward: {total_reward:.2f}")

    env.close()

if __name__ == "__main__":
    main()
