# Project 3: PPO-Lagrangian Safe RL Results

## 24-784 Special Topics: Trustworthy AI Autonomy
**Student:** Rohan Singh  
**Assignment:** Project 3 - Investigating Safety Constraints in Reinforcement Learning

---

## Executive Summary

This report presents the results of training a PPO-Lagrangian safe reinforcement learning agent on the SafetyCarCircle-v0 environment. The experiments were conducted with three different random seeds (10, 42, 123) to evaluate the consistency and performance of the safe RL algorithm across multiple training runs.

---

## Experimental Setup

**Environment:** SafetyCarCircle-v0 (Bullet-Safety-Gym)  
**Algorithm:** PPO-Lagrangian with PID controller  
**Seeds:** 10, 42, 123  
**Training Steps:** ~1.2M steps per run  
**Logging:** Weights & Biases

---

## Training Results

### Reward Performance
![Training Reward Curves](figures/train_reward_and_cost.png)

The reward curves show successful learning across all three seeds:
- **Green line (ppol_seed123-55f5):** Achieved highest final reward ~400
- **Red line (ppol_seed42-3810):** Consistent performance reaching ~380-390
- **Blue line (ppol_e7a3):** Steady improvement to ~350-380

All seeds demonstrated consistent upward trends in reward accumulation, indicating successful task learning. The curves show initial rapid improvement in the first 400k steps, followed by more gradual optimization.

### Cost Constraint Satisfaction
![Training Cost Curves](figures/train_reward_and_cost.png)

The cost curves demonstrate the effectiveness of the Lagrangian constraint optimization:
- Initial cost spikes (~80-90) during early exploration phases
- Successful cost reduction and constraint satisfaction across all runs
- Final cost values consistently maintained below safety thresholds
- Periodic cost fluctuations indicating active constraint enforcement

### Test Performance
![Test Reward and Cost](figures/test_reward_and_cost.png)

Test evaluation results show:
- **Test Rewards:** Consistent performance around 400 across all seeds
- **Test Costs:** Well-controlled cost values with occasional spikes handled by the constraint mechanism

---

## Analysis

### Key Observations

1. **Consistency Across Seeds:** All three random seeds achieved comparable final performance, demonstrating the robustness of the PPO-Lagrangian approach.

2. **Safety Constraint Satisfaction:** The PID Lagrangian controller successfully maintained cost constraints while maximizing reward, as evidenced by the controlled cost curves.

3. **Learning Efficiency:** The algorithm showed efficient learning with most improvement occurring within the first 600k training steps.

4. **Constraint-Reward Trade-off:** The training curves demonstrate the successful balance between maximizing task reward and satisfying safety constraints, which is the core objective of safe RL.

### Training Dynamics

The loss curves (shown in [`loss.png`](figures/loss.png)) indicate:
- Stable policy optimization with decreasing loss values
- Effective value function learning (vf_total, vf1, vf0)
- Proper Lagrangian multiplier adjustment throughout training

---

## Conclusion

The PPO-Lagrangian algorithm successfully learned safe policies for the CarCircle environment across all tested seeds. The results demonstrate:

- **Effective reward maximization** with final rewards reaching 350-400 range
- **Robust constraint satisfaction** with cost values maintained within safety bounds  
- **Consistent performance** across different random initializations
- **Stable training dynamics** as evidenced by the loss and value function curves

The experimental results validate the effectiveness of Lagrangian-based constraint optimization for safe reinforcement learning, successfully balancing task performance with safety requirements.

---

## References

- Stooke, A., Achiam, J., & Abbeel, P. (2020). Responsive safety in reinforcement learning by pid lagrangian methods. *International Conference on Machine Learning*, 9133-9143.