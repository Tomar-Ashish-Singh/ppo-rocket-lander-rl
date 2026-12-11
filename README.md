<div align="center">

# 🚀 Autonomous Rocket Landing via Deep Reinforcement Learning (PPO)

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Gymnasium](https://img.shields.io/badge/Gymnasium-LunarLander--v3-0081A5?style=for-the-badge)](https://gymnasium.farama.org/)
[![Stable-Baselines3](https://img.shields.io/badge/RL-Stable--Baselines3%20PPO-FF6F00?style=for-the-badge)](https://stable-baselines3.readthedocs.io/)
[![Three.js](https://img.shields.io/badge/3D%20Visualizer-Three.js-000000?style=for-the-badge&logo=threedotjs&logoColor=white)](https://threejs.org/)

**An end-to-end Deep Reinforcement Learning flight-control agent trained with Proximal Policy Optimization (PPO), `VecNormalize`, crosswind compensation reward shaping, and an interactive Three.js 3D WebGL telemetry replay.**

[🌐 Live 3D Three.js Visualizer](https://tomar-ashish-singh.github.io/ppo-rocket-lander-rl/) • [📦 Best Model Weights](./models_rocket_rl/best_model/best_model.zip) • [📊 Training Logs](./logs_rocket_rl)

</div>

---

## 🎥 Bullseye Autonomous Landing Demo (`|x| = 0.0020` Center Offset)

The upgraded policy actively arrests lateral crosswind drift (`wind_power = 10.0`), descends dead-center between the landing flags, and cuts all thrusters immediately upon dual-leg touchdown:

https://github.com/Tomar-Ashish-Singh/ppo-rocket-lander-rl/raw/main/rocket_landing_eval.mp4

> **Interactive 3D Replay:** Launch [`index.html`](./index.html) / [`rocket_3d_visualizer.html`](./rocket_3d_visualizer.html) (or visit the [GitHub Pages Live Demo](https://tomar-ashish-singh.github.io/ppo-rocket-lander-rl/)) to inspect the 3D WebGL trajectory.

---

## 📈 Training Progression & Evaluation Benchmarks

### 1. Learning Curve (`1,000,000` Timesteps with `VecNormalize`)
![Bullseye PPO Training Progression](./assets/training_curve.png)

### 2. 30-Episode Deterministic Crosswind Stress Test (`wind_power = 10.0`)
![Evaluation Distribution](./assets/eval_distribution.png)

| Metric | Result | Details |
| :--- | :---: | :--- |
| **Featured Bullseye Demo Score** | **`302.12 pts`** | Center offset **`|x| = 0.0020`** in `295` steps |
| **Peak Evaluation Episode (30-ep test)** | **`245.39 pts`** | Tested under `wind_power=10.0`, `turbulence=1.0` |
| **30-Episode Mean Base Reward** | **`98.01 ± 73.42`** | Unshaped Gymnasium score across 30 unseen wind seeds |
| **Observation Normalization** | `VecNormalize` | Running mean/std normalization (`vec_normalize.pkl`) |
| **Policy Architecture** | `MLP [256, 256]` | Separate Actor (`pi`) & Critic (`vf`) with cosine LR schedule |

---

## 🧠 Key Engineering Upgrades

- **Crosswind-Compensated Guidance (`BullseyeRocketWrapper`):** Applies quadratic + linear center-pad error penalties (`2.5x² + 0.85|x|`) and a `+60.0` bullseye touchdown bonus to eliminate persistent wind drift.
- **Automatic Ground-Contact Engine Cutoff:** Cuts all main and lateral thrusters (`action = 0`) the instant both landing legs register stable ground contact (`|vx| < 0.05, |vy| < 0.05`), preventing post-landing scooting.
- **Observation Normalization (`VecNormalize`):** Stabilizes actor-critic gradients across `1,000,000` timesteps under turbulent wind disturbances.
- **Sim-to-3D WebGL Telemetry Pipeline:** Streams 8-DOF physics states `(x, y, vx, vy, angle, legs, thruster)` into a standalone **Three.js** visualizer.

---

## 📂 Repository Structure

```text
ppo-rocket-lander-rl/
├── assets/
│   ├── training_curve.png         # 1M-step smoothed training progression
│   └── eval_distribution.png      # 30-episode evaluation & step efficiency plots
├── models_rocket_rl/
│   ├── best_model/best_model.zip  # Bullseye PPO checkpoint
│   ├── ppo_rocket_final.zip       # Final 1M-step policy weights
│   └── vec_normalize.pkl          # Saved observation normalization statistics
├── logs_rocket_rl/                # Stable-Baselines3 monitor CSV logs
├── rocket_landing_eval.mp4        # Rendered bullseye rollout video
├── index.html                     # GitHub Pages entry for 3D Three.js visualizer
├── rocket_3d_visualizer.html      # Standalone interactive 3D Three.js visualizer
├── telemetry_trace.json           # Exported 8-DOF trajectory trace
├── run_agent.py                   # Local Python evaluation script with VecNormalize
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
