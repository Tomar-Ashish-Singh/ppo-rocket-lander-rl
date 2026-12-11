<div align="center">

# 🚀 Autonomous Rocket Landing via Deep Reinforcement Learning (PPO)

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Gymnasium](https://img.shields.io/badge/Gymnasium-LunarLander--v3-0081A5?style=for-the-badge)](https://gymnasium.farama.org/)
[![Stable-Baselines3](https://img.shields.io/badge/RL-Stable--Baselines3%20PPO-FF6F00?style=for-the-badge)](https://stable-baselines3.readthedocs.io/)
[![Three.js](https://img.shields.io/badge/3D%20Visualizer-Three.js-000000?style=for-the-badge&logo=threedotjs&logoColor=white)](https://threejs.org/)

**An end-to-end Deep Reinforcement Learning flight-control agent trained with Proximal Policy Optimization (PPO), custom reward shaping, stochastic wind disturbances, and an interactive Three.js 3D WebGL telemetry replay.**

[🌐 Live 3D Three.js Visualizer](https://tomar-ashish-singh.github.io/ppo-rocket-lander-rl/rocket_3d_visualizer.html) • [📦 Best Model Checkpoint](./models_rocket_rl/best_model/best_model.zip) • [📊 Training Logs](./logs_rocket_rl)

</div>

---

## 🎥 Live Autonomous Landing Demo

The trained policy autonomously stabilizes roll/pitch attitude, counteracts lateral wind gusts (`wind_power = 10.0`), and executes a soft two-leg touchdown on the target pad:

https://github.com/Tomar-Ashish-Singh/ppo-rocket-lander-rl/raw/main/rocket_landing_eval.mp4

> **Tip:** If your browser blocks inline video playback, download [`rocket_landing_eval.mp4`](./rocket_landing_eval.mp4) directly or open [`rocket_3d_visualizer.html`](./rocket_3d_visualizer.html) for the interactive 3D WebGL simulation.

---

## 📈 Training Progression & Evaluation Benchmarks

### 1. Learning Curve (500,000 Timesteps across 8 Parallel Environments)
![PPO Training Progression](./assets/training_curve.png)

### 2. 30-Episode Deterministic Stress Test (Wind Enabled)
![Evaluation Distribution](./assets/eval_distribution.png)

| Metric | Result | Notes |
| :--- | :---: | :--- |
| **Mean Evaluation Reward (30 eps)** | **`160.07 ± 114.13`** | Solved threshold is `+200.00` |
| **Mission Success Rate (`≥ 200 pts`)** | **`56.7%`** | Tested under `wind_power=10.0`, `turbulence=1.0` |
| **Policy Architecture** | `MLP [128, 128]` | Separate Actor (`pi`) & Critic (`vf`) networks |
| **Total Training Timesteps** | `500,000` | Vectorized across `8` parallel Box2D workers |

---

## 🧠 Engineering Highlights

- **Custom Reward Shaping (`RocketLandingRewardWrapper`):**
  - **Fuel Conservation:** Applies a proportional penalty on main (`0.30 × w`) and lateral (`0.03 × w`) thruster firings to prevent hover-wasting.
  - **Terminal Attitude Stabilization:** Rewards vertical alignment (`|angle| < 0.15 rad`) during final descent (`y < 0.6`).
  - **Soft Touchdown Bonus:** Grants `+15.0` upon simultaneous dual-leg ground contact with low vertical descent speed (`|vy| < 0.25`).
- **Sim-to-3D Telemetry Pipeline:** Records 8-DOF physics states `(x, y, vx, vy, angle, legs, thruster)` during inference and streams them into a standalone **Three.js** WebGL scene.

---

## 📂 Repository Structure

```text
ppo-rocket-lander-rl/
├── assets/
│   ├── training_curve.png         # Smoothed reward progression plot
│   └── eval_distribution.png      # 30-episode evaluation & step efficiency charts
├── models_rocket_rl/
│   ├── best_model/best_model.zip  # Highest-scoring evaluation checkpoint
│   └── ppo_rocket_final.zip       # Final trained policy weights
├── logs_rocket_rl/                # Stable-Baselines3 monitor CSV logs
├── rocket_landing_eval.mp4        # Rendered rollout video of the trained agent
├── rocket_3d_visualizer.html      # Standalone interactive 3D Three.js visualizer
├── telemetry_trace.json           # Exported state-action rollout trajectory
├── run_agent.py                   # Local Python evaluation & live rendering script
└── requirements.txt               # Reproducible Python dependencies
```

---

## ⚡ Local Quickstart

```bash
git clone https://github.com/Tomar-Ashish-Singh/ppo-rocket-lander-rl.git
cd ppo-rocket-lander-rl
pip install -r requirements.txt
python run_agent.py
```
