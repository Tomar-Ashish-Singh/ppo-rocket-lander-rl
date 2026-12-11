# Autonomous Rocket Landing with Deep Reinforcement Learning (PPO)

An end-to-end Deep Reinforcement Learning control system trained using **Proximal Policy Optimization (PPO)** in `Gymnasium (LunarLander-v3)` with custom reward shaping, wind turbulence, and an interactive **Three.js 3D WebGL telemetry visualizer**.

## Key Features
- **Custom Reward Shaping (`RocketLandingRewardWrapper`):** Penalizes unnecessary thruster fuel consumption while rewarding upright attitude stabilization and soft two-leg touchdowns.
- **Stochastic Wind & Turbulence:** Trained across 8 vectorized environments with `wind_power=10.0` and `turbulence_power=1.0`.
- **Interactive 3D Visualizer (`rocket_3d_visualizer.html`):** Replays the trained policy's exact trajectory `(x, y, angle, thruster state)` in Three.js.

## Project Structure
- `models_rocket_rl/` — Saved best PPO checkpoint (`best_model.zip`) and final policy weights.
- `logs_rocket_rl/` — Training and evaluation monitor CSV logs.
- `rocket_landing_eval.mp4` — Rendered rollout video of the trained agent.
- `rocket_3d_visualizer.html` — Standalone browser-based 3D Three.js visualizer.
- `run_agent.py` — Local Python inference script.

## Quickstart
```bash
pip install -r requirements.txt
python run_agent.py
```
