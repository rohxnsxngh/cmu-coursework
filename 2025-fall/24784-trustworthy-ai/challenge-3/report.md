# Challenge 3 Report

**Authors:** Rohan Singh, Teammate, Teammate

**Course:** 24784 - Trustworthy AI

**Date:** October 27, 2025

---

## Exercise 1: Basic (PID) Agent in Safety-Critical Scenarios

For this exercise, we implemented and tuned a PID controller for autonomous driving and evaluated its performance across 32 safety-critical scenarios (8 scenario types × 4 parallel scenarios each). The PID controller uses proportional, integral, and derivative terms to control both lateral (steering) and longitudinal (acceleration/braking) vehicle dynamics.

### PID Configuration Parameters

Below are the tuned PID parameters used in our evaluation:

| Parameter | Value | Description |
|-----------|-------|-------------|
| dt | 0.2 | Control timestep - faster response |
| lateral_KP | 7.0 | Increased for better steering |
| lateral_KI | 0.0 | No integral term |
| lateral_KD | 0.8 | Added damping for smoother steering |
| longitudinal_KP | 3.0 | Reduced for smoother acceleration/braking |
| longitudinal_KI | 0.05 | Small integral term |
| longitudinal_KD | 1.5 | Strong predictive braking |
| max_steering | 0.8 | Reduced from 2.0 for stability |
| max_throttle | 0.5 | Reduced from 2.0 for safety |

### Evaluation Results

| Evaluation Metric | Value | Description |
|-------------------|-------|-------------|
| collision_rate | 0.69 | 69% of scenarios had collisions |
| out_of_road_length | 0.0 | No off-road incidents |
| distance_to_route | 0.06 m | Average distance from route (meters) |
| incomplete_route | 0.37 | 37% of routes not completed |
| running_time | 0.64 | Normalized execution time |
| final_score | 0.457 | Overall performance score |

### Key Observations

The PID controller demonstrated excellent route tracking precision (0.06m average distance) and zero off-road incidents, indicating strong lateral control. However, the high collision rate (69%) reveals limitations in handling safety-critical scenarios where sophisticated obstacle avoidance is required. The agent follows the planned route well but lacks the adaptive decision-making needed for complex collision avoidance.

### Video Demonstrations

All 8 video files demonstrating the Basic PID agent across the 32 scenarios are in [`pid-evaluation/`](pid-evaluation/).

The videos cover the following scenario types:
- DynamicObjectCrossing
- VehicleTurningRoute
- OtherLeadingVehicle
- ManeuverOppositeDirection
- OppositeVehicleRunningRedLight
- TurnLeftAtSignalizedJunction
- TurnRightAtSignalizedJunction
- NoSignalJunctionCrossingRoute

---

## Exercise 2: SAC Agent Training in Ordinary Scenarios

For this exercise, we trained a Soft Actor-Critic (SAC) reinforcement learning agent in ordinary (non-safety-critical) scenarios. The SAC algorithm is an off-policy actor-critic method that optimizes both a policy network and value functions while maintaining exploration through entropy maximization.

### Training Configuration

- **Algorithm:** Soft Actor-Critic (SAC)
- **Training Environment:** Ordinary scenarios (non-safety-critical)
- **Total Episodes:** 91 (started from episode 9, trained through episode 99)
- **Training Time:** ~90 minutes
- **Platform:** SafeBench with CARLA 0.9.13
- **Parallel Scenarios:** 4 scenarios per episode

### Training Results

| Metric | Value |
|--------|-------|
| Initial Reward (Episode 9) | ~350 |
| Final Reward (Episode 99) | 1316.2 |
| Target Reward | ~1200 |
| Status | ✓ ACHIEVED |

### Episode Reward Plot

![Episode Reward vs Training Episode](sac-training/reward.png)

The plot above shows the learning progression of the SAC agent over 91 training episodes. Key observations:

1. **Rapid Initial Learning (Episodes 9-20):** The agent quickly improved from ~350 to ~700 reward as it learned basic navigation and route following.

2. **Steady Improvement (Episodes 20-50):** Continued learning brought rewards from ~700 to ~1100 as the agent refined its policy.

3. **Stabilization (Episodes 50-99):** Performance stabilized around the target reward of ~1200, with some variance due to continued exploration. The final reward of 1316.2 exceeds the target threshold.

The SAC agent successfully learned to navigate ordinary scenarios, achieving and exceeding the target reward. This demonstrates effective reinforcement learning for autonomous driving in controlled environments. The next step evaluates whether these learned behaviors generalize to safety-critical scenarios.

---

## Exercise 3: SAC Agent Evaluation in Safety-Critical Scenarios

For this exercise, we evaluated the trained SAC agent from Exercise 2 on the same 32 safety-critical scenarios used to test the Basic PID agent in Exercise 1. This allows us to directly compare the performance of classical control (PID) versus reinforcement learning (SAC) approaches.

### SAC Evaluation Results

| Evaluation Metric | Value | Description |
|-------------------|-------|-------------|
| collision_rate | 0.38 | 38% of scenarios had collisions |
| out_of_road_length | 0.0 | No off-road incidents |
| distance_to_route | 0.33 m | Average distance from route (meters) |
| incomplete_route | 0.15 | 15% of routes not completed |
| running_time | 0.50 | Normalized execution time |
| final_score | 0.280 | Overall performance score |

### Comparative Analysis: Basic (PID) vs SAC (RL)

| Metric | Basic (PID) | SAC (RL) | Improvement | Winner |
|--------|-------------|----------|-------------|--------|
| collision_rate | 0.69 | 0.38 | -45% | SAC ✓ |
| out_of_road_length | 0.0 | 0.0 | 0% | TIE |
| distance_to_route | 0.06 m | 0.33 m | +450% worse | Basic ✓ |
| incomplete_route | 0.37 | 0.15 | -59% | SAC ✓ |
| running_time | 0.64 | 0.50 | -22% | SAC ✓ |
| final_score | 0.457 | 0.280 | -39% | Basic ✓ |

### Detailed Comparison Analysis

**1. Effectiveness - Safety vs Precision Trade-off:**

The SAC agent demonstrates superior safety performance with a 45% reduction in collision rate (0.69 → 0.38) and 59% reduction in incomplete routes (0.37 → 0.15). This indicates the RL agent learned robust collision avoidance strategies during training in ordinary scenarios that successfully generalize to safety-critical situations.

However, the Basic PID agent achieves superior precision with 5.5x better route tracking (0.06m vs 0.33m). The PID controller's mathematical formulation ensures exact trajectory following, while the RL agent prioritizes safety over precision, often deviating from the planned route to avoid obstacles.

**2. Computational Efficiency:**

Basic PID makes near-instantaneous decisions using simple mathematical computations (P, I, D terms) with minimal computational overhead. SAC requires neural network forward passes for every action, making it computationally expensive despite being ~22% faster in normalized running time. SAC training required 90 minutes and 100 episodes, and deployment requires GPU or optimized inference capabilities.

Winner: Basic PID for real-time constraints and computational efficiency.

**3. Explainability:**

Basic PID is highly explainable - each action is deterministic and traceable to specific error terms (proportional, integral, derivative). Parameters have clear physical meanings (steering gain, braking rate), making debugging and tuning straightforward.

SAC operates as a black box where actions emerge from learned neural network weights. It's difficult to explain why specific decisions are made without post-hoc analysis tools. This lack of interpretability poses challenges for safety certification and debugging.

Winner: Basic PID for interpretability and debugging.

**4. Overall Assessment:**

The SAC agent excels in safety-critical scenarios it wasn't explicitly trained for, showing impressive generalization capabilities. However, it sacrifices precision and explainability. The ideal autonomous driving system would combine PID's precise trajectory tracking with RL's learned collision avoidance, potentially through a hybrid architecture where PID handles normal driving and RL intervenes for complex safety scenarios.

For deployment in safety-critical autonomous driving: Basic PID requires extensive manual tuning and domain knowledge but offers guaranteed, predictable behavior suitable for certification. SAC offers adaptive learning and superior safety performance but requires extensive testing and validation for regulatory approval.

### Video Demonstrations

All 8 video files demonstrating the SAC agent evaluation across the 32 safety-critical scenarios are in [`sac-evaluation/`](sac-evaluation/).

---

## Conclusion

This challenge demonstrated the trade-offs between classical control methods (PID) and modern reinforcement learning approaches (SAC) for autonomous driving in safety-critical scenarios. While SAC showed remarkable safety improvements and generalization capabilities, PID maintained superior precision and explainability. Future work should explore hybrid architectures that leverage the strengths of both approaches for safer and more reliable autonomous driving systems.
