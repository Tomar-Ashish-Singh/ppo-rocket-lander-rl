import gymnasium as gym
from stable_baselines3 import PPO
from stable_baselines3.common.env_util import make_vec_env
from stable_baselines3.common.vec_env import VecNormalize


def main():
    model = PPO.load("./models_rocket_rl/best_model/best_model.zip")

    raw_env = gym.make(
        "LunarLander-v3",
        render_mode="human",
        enable_wind=True,
        wind_power=10.0,
        turbulence_power=1.0,
    )
    norm_wrapper = VecNormalize.load(
        "./models_rocket_rl/vec_normalize.pkl",
        make_vec_env(lambda: gym.make("LunarLander-v3"), n_envs=1),
    )
    norm_wrapper.training = False

    for episode in range(5):
        obs, _ = raw_env.reset()
        done = False
        total_reward = 0.0

        while not done:
            left_leg, right_leg, vx, vy = obs[6], obs[7], obs[2], obs[3]
            if left_leg == 1.0 and right_leg == 1.0 and abs(vx) < 0.05 and abs(vy) < 0.05:
                action_int = 0
            else:
                norm_obs = norm_wrapper.normalize_obs(obs)
                action, _ = model.predict(norm_obs, deterministic=True)
                action_int = int(action)

            obs, reward, terminated, truncated, _ = raw_env.step(action_int)
            total_reward += float(reward)
            done = terminated or truncated

        print(f"Episode {episode + 1} | Reward: {total_reward:.2f} | Final Offset |x|: {abs(obs[0]):.4f}")

    raw_env.close()


if __name__ == "__main__":
    main()
