import gymnasium as gym
from stable_baselines3 import PPO

def main():
    model = PPO.load("./models_rocket_rl/best_model/best_model.zip")
    env = gym.make(
        "LunarLander-v3",
        render_mode="human",
        enable_wind=True,
        wind_power=10.0,
        turbulence_power=1.0,
    )

    for episode in range(5):
        obs, _ = env.reset()
        done = False
        total_reward = 0.0
        while not done:
            action, _ = model.predict(obs, deterministic=True)
            obs, reward, terminated, truncated, _ = env.step(int(action))
            total_reward += reward
            done = terminated or truncated
        print(f"Episode {episode + 1} Reward: {total_reward:.2f}")

    env.close()

if __name__ == "__main__":
    main()
