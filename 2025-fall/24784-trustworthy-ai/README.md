# 24-784 - Trustworthy AI Autonomy

> **Academic integrity:** This is my own past coursework, shared for reference only. Do not copy or submit any of it. See [DISCLAIMER](../../DISCLAIMER.md).

**Term:** Fall 2025

## About

A graduate course on making learned autonomy safe to deploy: attacking and certifying perception models, model-based and constrained reinforcement learning, and stress-testing driving agents in simulation. The work here is three individual projects, three team challenges built on the SafeBench/CARLA platform, a bonus on human motion, and reviews of 15 papers.

## Contents

| Folder | Topic | What is there |
| --- | --- | --- |
| [hw1/](hw1/) | Adversarial attacks on a stop-sign classifier | [Notebook](hw1/adversarial_robustness.ipynb), [saliency script](hw1/saliency_map.py), [report](hw1/report.md): random, FGM and PGD perturbations on ResNet-18, AlexNet visualization, Monte Carlo robustness estimates |
| [hw2/](hw2/) | Model-based RL for parking | [Notebook](hw2/model_based_rl.ipynb), [report](hw2/report.md): neural-network and Gaussian-process dynamics models with a cross-entropy-method planner |
| [hw3/](hw3/) | Safe RL with PPO-Lagrangian | [Training notebook](hw3/ppo_lagrangian_training.ipynb) (seed 123), [report](hw3/report.md) comparing three seeds on SafetyCarCircle-v0 |
| [challenge-1/](challenge-1/) | Object-detection evaluation (team) | [Notebook](challenge-1/object_detection_ap.ipynb), [standalone script](challenge-1/evaluate_detections.py), [report](challenge-1/report.md): IoU, precision-recall curves and AP from 0.5 to 0.9 IoU |
| challenge-2 | Adversarial stop-sign patches (team) | Not published, see [below](#not-included) |
| [challenge-3/](challenge-3/) | PID vs. SAC driving agents (team) | [Report](challenge-3/report.md), configs, metrics, training curve and evaluation videos |
| [bonus-human-motion/](bonus-human-motion/) | SMPL-H motion rendering and CARLA mapping | [Report](bonus-human-motion/report.md), renderer, joint-mapping code, two rendered videos |
| [literature-review/](literature-review/) | Paper reviews | Long, short and general review for each of the papers listed below |

Notes on the results:

- **challenge-3:** the PID gains in `basic_config.yaml` do not all match the table in the report (for example `lateral_KP` is 6.0 in the file and 7.0 in the report). Both are left as they were.
- **bonus-human-motion:** the "WHAM output" clip was made by repackaging a HumanEva sequence in WHAM's format, not by running WHAM on a video. The CARLA mapping was written but never run in the simulator.

### Papers reviewed

| Folder | Paper |
| --- | --- |
| [adversarial-examples-physical-world](literature-review/adversarial-examples-physical-world/) | Kurakin, Goodfellow, Bengio, [Adversarial Examples in the Physical World](https://arxiv.org/abs/1607.02533), ICLR 2017 Workshop |
| [robust-physical-world-attacks](literature-review/robust-physical-world-attacks/) | Eykholt et al., [Robust Physical-World Attacks on Deep Learning Visual Classification](https://arxiv.org/abs/1707.08945), CVPR 2018 |
| [randomized-smoothing](literature-review/randomized-smoothing/) | Cohen, Rosenfeld, Kolter, [Certified Adversarial Robustness via Randomized Smoothing](https://proceedings.mlr.press/v97/cohen19c.html), ICML 2019 |
| [openai-five-dota2](literature-review/openai-five-dota2/) | OpenAI (Berner et al.), [Dota 2 with Large Scale Deep Reinforcement Learning](https://arxiv.org/abs/1912.06680), 2019 |
| [qt-opt](literature-review/qt-opt/) | Kalashnikov et al., [QT-Opt: Scalable Deep Reinforcement Learning for Vision-Based Robotic Manipulation](https://arxiv.org/abs/1806.10293), CoRL 2018 |
| [safe-mbrl-stability-guarantees](literature-review/safe-mbrl-stability-guarantees/) | Berkenkamp, Turchetta, Schoellig, Krause, [Safe Model-based Reinforcement Learning with Stability Guarantees](https://arxiv.org/abs/1705.08551), NIPS 2017 |
| [constrained-policy-optimization](literature-review/constrained-policy-optimization/) | Achiam, Held, Tamar, Abbeel, [Constrained Policy Optimization](https://proceedings.mlr.press/v70/achiam17a.html), ICML 2017 |
| [safe-rl-observational-perturbations](literature-review/safe-rl-observational-perturbations/) | Liu et al., [On the Robustness of Safe Reinforcement Learning under Observational Perturbations](https://arxiv.org/abs/2205.14691), ICLR 2023 |
| [saycan](literature-review/saycan/) | Ahn et al., [Do As I Can, Not As I Say: Grounding Language in Robotic Affordances](https://arxiv.org/abs/2204.01691), CoRL 2022 |
| [robotool](literature-review/robotool/) | Xu et al., [Creative Robot Tool Use with Large Language Models](https://arxiv.org/abs/2310.13065), 2023 |
| [tail](literature-review/tail/) | Liu et al., [TAIL: Task-specific Adapters for Imitation Learning with Large Pretrained Models](https://arxiv.org/abs/2310.05905), ICLR 2024 |
| [infinite-mixture-gaussian-processes](literature-review/infinite-mixture-gaussian-processes/) | Xu et al., [Task-Agnostic Online Reinforcement Learning with an Infinite Mixture of Gaussian Processes](https://arxiv.org/abs/2006.11441), NeurIPS 2020 |
| [causalaf](literature-review/causalaf/) | Ding, Lin, Li, Zhao, [CausalAF: Causal Autoregressive Flow for Safety-Critical Driving Scenario Generation](https://arxiv.org/abs/2110.13939), CoRL 2022. Also has my [slides](literature-review/causalaf/presentation.md) (Marp) |
| [deep-importance-sampling](literature-review/deep-importance-sampling/) | Arief et al., [Test Against High-Dimensional Uncertainties: Accelerated Evaluation of Autonomous Vehicles with Deep Importance Sampling](https://arxiv.org/abs/2204.02351), 2022 |
| [online-legal-driving-monitoring](literature-review/online-legal-driving-monitoring/) | Yu et al., [Online legal driving behavior monitoring for self-driving vehicles](https://doi.org/10.1038/s41467-024-44694-5), Nature Communications 2024 |

## Running it

The notebooks were written for Google Colab and install most of their own packages. Nothing was re-run while preparing this repository.

- **hw1:** PyTorch, torchvision, `scratchai-nightly`, `flashtorch`, `mapextrackt`. The second cell downloads the stop-sign photo to `input_images/stop.jpg`; `saliency_map.py` needs that file too.
- **hw2:** `highway-env==1.5`, `gym`, `gpytorch`, PyTorch.
- **hw3:** the notebook clones the [course code](https://github.com/LiousYao/24784-P3), then runs `train_ppol_agent.py --seed <n>`. Logging needs your own Weights & Biases account.
- **challenge-1:** NumPy, pandas, Matplotlib, joblib, plus `results.pkl` from the [course data repository](https://github.com/HenryLHH/24784-c1-data) placed in the folder.
- **challenge-3:** the configs are for [SafeBench](https://github.com/trust-ai/SafeBench) with CARLA 0.9.13.
- **bonus-human-motion:** `smplx`, `open3d`, PyTorch, SciPy, `imageio`. Needs the [SMPL-H body model](https://mano.is.tue.mpg.de/) at `smplx/smplh/SMPLH_MALE.pkl` and HumanEva sequences from [AMASS](https://amass.is.tue.mpg.de/) under `HumanEva/`, both under their own licenses.

## Not included

- **Course material:** assignment handouts, blank starter notebooks, review guidelines and sample reviews. The hw1, hw2, hw3 and challenge-1 notebooks, `evaluate_detections.py` and `render_smplh.py` still contain scaffolding that belongs to the course staff; in `render_smplh.py` my only change is pickle support in `load_poses`.
- **Third-party code (hw3):** the vendored FSRL and Bullet-Safety-Gym folders were identical to the [course repository](https://github.com/LiousYao/24784-P3), so they are linked instead. Upstream projects: [FSRL](https://github.com/liuzuxin/FSRL), [Bullet-Safety-Gym](https://github.com/liuzuxin/Bullet-Safety-Gym). The CARLA skeleton controller from the bonus starter code is also left out; I had not changed it.
- **Data and models:** Challenge 1 detections, the stop-sign photo, SMPL-H models, HumanEva sequences and the `wham_output.pkl` derived from them, and raw Challenge 3 evaluation logs.
- **Papers:** linked above. The CausalAF slides point to the paper's figures instead of reproducing its pages.
- **Challenge 2 report:** withheld because it names my teammates and there is no editable source.
- **Duplicates and private items:** PDF copies of the Markdown reports, personal Drive and Weights & Biases links, and teammates' names in the Markdown reports.
