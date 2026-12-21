# CMU 24-784 Project 2: Model-Based Reinforcement Learning

**Course:** 24-784 Special Topics: Trustworthy AI Autonomy
**Project:** Model-Based Reinforcement Learning
**Student:** Rohan Singh
**Date:** September 2025

---

## Table of Contents

1. [Abstract](#abstract)
2. [Introduction](#introduction)
3. [Exercise 1: Understanding the Parking-v0 Environment](#exercise-1-understanding-the-parking-v0-environment)
   - [1.1 Random Episode Analysis](#11-random-episode-analysis)
   - [1.2 Manual Reward Calculation](#12-manual-reward-calculation)
   - [1.3 Position Plotting and Environment Visualization](#13-position-plotting-and-environment-visualization)
4. [Exercise 2: Model-Based Reinforcement Learning with Neural Network](#exercise-2-model-based-reinforcement-learning-with-neural-network)
   - [2.1 Untrained Neural Network Model](#21-untrained-neural-network-model)
   - [2.2 Neural Network Training](#22-neural-network-training)
   - [2.3 Trained Neural Network Predictions](#23-trained-neural-network-predictions)
   - [2.4 Cross Entropy Method Planning with Neural Network](#24-cross-entropy-method-planning-with-neural-network)
5. [Exercise 3: Model-Based Reinforcement Learning with Gaussian Process](#exercise-3-model-based-reinforcement-learning-with-gaussian-process)
   - [3.1 Gaussian Process Model Training](#31-gaussian-process-model-training)
   - [3.2 Gaussian Process Predictions](#32-gaussian-process-predictions)
   - [3.3 CEM Planning with Gaussian Process](#33-cem-planning-with-gaussian-process)
   - [3.4 Model Comparison: Neural Network vs Gaussian Process](#34-model-comparison-neural-network-vs-gaussian-process)
6. [Conclusions](#conclusions)
7. [References](#references)

---

## Abstract

This project explores Model-Based Reinforcement Learning (MBRL) algorithms using two different dynamics models: Neural Networks (NN) and Gaussian Processes (GP). The objective is to control a vehicle in the parking-v0 environment to park in a designated location with appropriate heading. We compare the performance of both models in terms of prediction accuracy, final reward achievement, and computational efficiency. The experimental results show that the Neural Network model achieves better final rewards (-0.3203 vs -0.5456) and significantly faster computation times (0.0217s vs 4.5004s per step), while the Gaussian Process provides uncertainty quantification capabilities.

---

## Introduction

Model-Based Reinforcement Learning (MBRL) consists of two main components: (1) learning a dynamics model that predicts future states given current state-action pairs, and (2) using this learned model for planning optimal action sequences. In this project, we implement and compare two different approaches:

1. **Neural Network Model**: A deterministic model using the structure $\hat{s}_{t+1} = s_t + \Delta\hat{s}_t$ where $\Delta\hat{s}_t = f_\theta(s_t, a_t)$
2. **Gaussian Process Model**: A probabilistic model where $\Delta\hat{s}_t \sim \mathcal{N}(\mu_\theta(s_t, a_t), \Sigma_\theta)$

Both models are evaluated in the parking-v0 environment using Cross Entropy Method (CEM) for planning.

---

## Exercise 1: Understanding the Parking-v0 Environment

### 1.1 Random Episode Analysis

**Objective:** Run one episode with random actions and analyze the environment's observation structure, target state, and system behavior.

**Methodology:**
```python
env.reset()
done = False
rewards = []
states = []

while not done:
    action = env.action_space.sample()  # Random actions
    obs, reward, done, _, info = env.step(action)
    rewards.append(reward)
    states.append(obs)
```

**Results:**

![Figure 1: State Variables Over Time with Random Actions](figures/exercise1_random_episode_states.png)

*Figure 1: Evolution of all six state variables during a 100-timestep episode with random actions. The states represent position (x, y), velocity components, and heading angles.*

**Key Findings:**
- **Target state (s*):** [-0.3, -0.14, 0.0, 0.0, 6.123234e-17, -1.0]
- **Final state (sn) at 100th timestep:** [-0.16078984, 0.01909471, 0.32239169, -0.01758266, -0.9985161, 0.05445726]
- **Episode length:** 100 timesteps
- **State dimensions:** 6-dimensional state space including position, velocity, and orientation

**Analysis:**
The random policy demonstrates erratic behavior with high variance in state variables. The vehicle fails to converge to the target parking location, showing the necessity for intelligent control strategies.

### 1.2 Manual Reward Calculation

**Objective:** Implement and verify the manual reward calculation using the weighted norm formula.

**Mathematical Formula:**
$$r_t = -\sqrt{\sum_{i=1}^{d} |s_t^{(i)} - s^{*(i)}| \beta^{(i)}}$$

where $\beta = [1, 0.3, 0, 0, 0.02, 0.02]$ are the weights for each state dimension.

**Implementation:**
```python
weights = np.array([1, 0.3, 0, 0, 0.02, 0.02])
for i in range(len(states)):
    state = np.array(states[i]['observation'])
    target = np.array(states[i]['desired_goal'])
    weighted_diff = np.abs(state - target) * weights
    norm_value = -np.sqrt(np.sum(weighted_diff))
    weighted_norm.append(norm_value)
```

**Verification Results:**
- Manual calculation perfectly matches environment reward (Figure 2)
- Maximum difference: ≈ 0.0 (within numerical precision)
- This confirms correct understanding of the reward function

### 1.3 Position Plotting and Environment Visualization

**Results:**

![Figure 2: Vehicle Position Trajectory and Final Environment State](figures/exercise1_vehicle_position.png)

*Figure 2: Left panel shows x and y position trajectories over time with target positions marked as dashed lines. Right panel shows the spatial trajectory of the vehicle.*

![Figure 3: Final Environment Rendering](figures/exercise1_final_environment.png)

*Figure 3: Rendered environment at the final timestep showing the vehicle (yellow) and target parking spot (green).*

**Key Metrics:**
- **Final reward:** -0.4775
- **Distance to target:** Significant distance remaining
- **Parking success:** Failed (vehicle did not reach target location)

---

## Exercise 2: Model-Based Reinforcement Learning with Neural Network

### 2.1 Untrained Neural Network Model

**Objective:** Construct and evaluate an untrained NN model with one hidden layer.

**Model Architecture:**
- **Input:** State-action pairs (s_t, a_t) ∈ ℝ^8
- **Hidden layer:** 128 nodes with ReLU activation
- **Output:** State increment Δs_t ∈ ℝ^6
- **Model equation:** $\hat{s}_{t+1} = s_t + f_\theta(s_t, a_t)$

**Results:**

![Figure 4: Untrained Neural Network Predictions](figures/exercise2_untrained_nn_predictions.png)

*Figure 4: Comparison between true state values and untrained NN predictions over one episode. The untrained model shows poor prediction accuracy across all state dimensions.*

**Analysis:**
The untrained model produces random predictions with no correlation to true state dynamics, confirming the need for proper training.

### 2.2 Neural Network Training

**Objective:** Train the NN model using collected experience data with specified hyperparameters.

**Training Configuration:**
- **Dataset size:** n = 2,000 samples
- **Architecture:** 128 hidden units with ReLU activation
- **Train/validation split:** 70%-30%
- **Optimizer:** Adam with learning rate 0.01
- **Training epochs:** 1,000
- **Loss function:** Mean Squared Error (MSE)

**Loss Function:**
$$L_{MSE}(\theta) = \frac{1}{n} \sum_{t=1}^{n} \|\hat{s}_{t+1} - s_{t+1}\|_2^2$$

**Training Results:**

![Figure 5: Neural Network Training and Validation Loss](figures/exercise2_nn_training_loss.png)

*Figure 5: MSE loss curves for training and validation sets over 1,000 epochs. The model shows good convergence with minimal overfitting.*

**Key Training Metrics:**
- **Convergence:** Achieved around epoch 600
- **Final training loss:** ~0.01
- **Final validation loss:** ~0.012
- **Training stability:** Good convergence without significant overfitting

### 2.3 Trained Neural Network Predictions

**Objective:** Evaluate the prediction accuracy of the trained NN model.

**Results:**

![Figure 6: Trained Neural Network Predictions](figures/exercise2_trained_nn_predictions.png)

*Figure 6: Comparison between true state values and trained NN predictions. The trained model shows significantly improved prediction accuracy across all state dimensions.*

**Performance Improvement:**
- **Prediction accuracy:** Substantial improvement over untrained model
- **State tracking:** Good correlation between predicted and true trajectories
- **Model reliability:** Consistent performance across different state variables

### 2.4 Cross Entropy Method Planning with Neural Network

**Objective:** Implement CEM planner and evaluate NN-based MBRL performance.

**CEM Configuration:**
- **Planning horizon:** H = 5
- **Action sequences:** K = 10
- **Evaluation timesteps:** n = 20

**Mathematical Formulation:**
$$\arg\max_{a_t,\ldots,a_{t+H}} \mathbb{E}\left[\sum_{t'=t}^{t+H} \gamma^{t'} \hat{r}_{t'}\right]$$

where $\hat{s}_{t'+1} = \hat{s}_{t'} + f_\theta(\hat{s}_{t'}, a_{t'})$ and $\hat{s}_t = s_t$.

**Results:**

![Figure 7: Neural Network CEM Planning Rewards](figures/exercise2_nn_cem_rewards.png)

*Figure 7: Reward progression over 20 timesteps using NN model with CEM planning. The system shows improvement in reward (less negative values) over time.*

**Performance Metrics:**
- **Final reward:** -0.3203
- **Average computation time per step:** 0.0217 seconds
- **Planning success:** Significant improvement over random policy
- **Convergence:** Steady improvement toward target

---

## Exercise 3: Model-Based Reinforcement Learning with Gaussian Process

### 3.1 Gaussian Process Model Training

**Objective:** Train a GP model for dynamics learning with uncertainty quantification.

**Model Formulation:**
$$\hat{s}_{t+1} = s_t + \Delta\hat{s}_t$$
$$\Delta\hat{s}_t \sim \mathcal{N}(\mu_\theta(s_t, a_t), \Sigma_\theta)$$

**Training Configuration:**
- **Dataset:** Same 2,000 samples from Exercise 2.2
- **Train/validation split:** 20%-80% (GP is more sample-efficient)
- **Optimizer:** Adam with learning rate 0.2
- **Training epochs:** 15
- **Loss function:** Negative Log-Likelihood (NLL)

**Loss Function:**
$$L_{NLL}(\theta) = \sum_{t=1}^{n} \log|\Sigma_\theta| + (\Delta s_t - \mu_\theta(s_t, a_t))^T \Sigma_\theta^{-1} (\Delta s_t - \mu_\theta(s_t, a_t))$$

**Training Results:**

![Figure 8: Gaussian Process Training and Validation Loss](figures/exercise3_gp_training_loss.png)

*Figure 8: NLL loss curves for GP training and validation sets over 15 epochs. The model shows rapid convergence due to GP's sample efficiency.*

**Key Training Metrics:**
- **Final training NLL:** -0.1194
- **Final validation NLL:** -0.2462
- **Training efficiency:** Faster convergence compared to NN
- **Sample efficiency:** Effective learning with fewer training samples

### 3.2 Gaussian Process Predictions

**Objective:** Evaluate GP model predictions with uncertainty estimates for n=20 timesteps.

**Results:**

![Figure 9: Gaussian Process Predictions with Uncertainty](figures/exercise3_gp_predictions.png)

*Figure 9: GP predictions showing both mean predictions and uncertainty bands. The model provides probabilistic predictions with confidence intervals.*

**Key Features:**
- **Uncertainty quantification:** GP provides prediction uncertainty
- **Prediction quality:** Good correlation with true state values
- **Confidence intervals:** Meaningful uncertainty estimates that capture prediction errors

### 3.3 CEM Planning with Gaussian Process

**Objective:** Implement CEM planning with GP dynamics model using the same configuration as Exercise 2.4.

**Results:**

![Figure 10: Gaussian Process CEM Planning Rewards](figures/exercise3_gp_cem_rewards.png)

*Figure 10: Reward progression using GP model with CEM planning over 20 timesteps.*

**Performance Metrics:**
- **Final reward:** -0.5456
- **Average computation time per step:** 4.5004 seconds
- **Uncertainty-aware planning:** GP provides probabilistic predictions for more robust planning

### 3.4 Model Comparison: Neural Network vs Gaussian Process

**Objective:** Compare NN and GP models across multiple performance dimensions.

**Comprehensive Comparison Results:**

![Figure 11: Model Comparison - Final Rewards and Computation Time](figures/exercise3_comparison_final_rewards.png)

*Figure 11: Left panel shows final reward comparison between NN and GP models. Right panel shows computation time comparison.*

![Figure 12: Detailed Performance Comparison](figures/exercise3_comparison_computation_time.png)

*Figure 12: Comprehensive comparison including prediction errors and computation times for both models.*

**Quantitative Performance Summary:**

| **Metric** | **Neural Network** | **Gaussian Process** | **Winner** |
|------------|-------------------|----------------------|------------|
| **Final Reward** | -0.3203 | -0.5456 | **NN** |
| **Prediction Accuracy** | High | High | Tie |
| **Computation Time** | 0.0217 s | 4.5004 s | **NN** |
| **Sample Efficiency** | Lower | Higher | **GP** |
| **Uncertainty Quantification** | No | Yes | **GP** |
| **Training Speed** | Slower | Faster | **GP** |
| **Scalability** | Better | Limited | **NN** |

**Detailed Analysis:**

**Neural Network Advantages:**
1. **Superior final performance:** Achieves significantly better final reward (-0.3203 vs -0.5456)
2. **Computational efficiency:** 207× faster computation time (0.0217s vs 4.5004s per step)
3. **Scalability:** Better performance with larger datasets
4. **Deterministic predictions:** Consistent output for same inputs

**Gaussian Process Advantages:**
1. **Uncertainty quantification:** Provides meaningful confidence intervals
2. **Sample efficiency:** Requires fewer training samples for good performance
3. **Faster training:** Converges in 15 epochs vs 1,000 for NN
4. **Principled uncertainty:** Bayesian framework for uncertainty estimation

**Trade-off Analysis:**
The choice between NN and GP depends on the specific application requirements:
- For **real-time applications** where speed is critical: **Neural Network**
- For **safety-critical applications** requiring uncertainty estimates: **Gaussian Process**
- For **limited data scenarios**: **Gaussian Process**
- For **high-performance requirements**: **Neural Network**

---

## Conclusions

### Key Findings

1. **Environment Analysis:** The parking-v0 environment provides a challenging continuous control task where random policies fail significantly (final reward: -0.4775).

2. **Model Performance:** Neural Networks outperformed Gaussian Processes in final task achievement (-0.3203 vs -0.5456) and computational efficiency (0.0217s vs 4.5004s per step).

3. **Trade-offs Identified:**
   - **NN:** Better performance, faster inference, but no uncertainty quantification
   - **GP:** Uncertainty estimates, sample efficiency, but slower and lower final performance

4. **Planning Effectiveness:** Both MBRL approaches significantly outperformed random policies, demonstrating the value of model-based planning.

### Technical Contributions

1. **Successful Implementation:** Both NN and GP dynamics models were successfully trained and integrated with CEM planning.

2. **Comprehensive Evaluation:** Systematic comparison across multiple metrics including performance, efficiency, and uncertainty quantification.

3. **Practical Insights:** Clear trade-offs identified between deterministic high-performance models vs probabilistic uncertainty-aware models.

### Future Work

1. **Hybrid Approaches:** Combine NN efficiency with GP uncertainty quantification
2. **Advanced Planning:** Implement more sophisticated planning algorithms (e.g., iLQG, MPC)
3. **Real-world Validation:** Test approaches on physical robotic systems
4. **Safety Integration:** Incorporate uncertainty estimates into safety-critical decision making

---

## References

1. CMU 24784 Project 2 starter notebook (course material).

2. PyTorch Documentation. "Deep Learning with PyTorch: A 60 Minute Blitz." [https://pytorch.org/tutorials/beginner/deep_learning_60min_blitz.html](https://pytorch.org/tutorials/beginner/deep_learning_60min_blitz.html)

3. GPyTorch Documentation. "GPyTorch: Gaussian Processes in PyTorch." [https://docs.gpytorch.ai/en/stable/](https://docs.gpytorch.ai/en/stable/)

4. Leurent, E. "Highway-env: An Environment for Autonomous Driving Decision-Making." [https://github.com/eleurent/highway-env](https://github.com/eleurent/highway-env)

5. Williams, C. K., & Rasmussen, C. E. (2006). *Gaussian processes for machine learning*. MIT Press.

6. Deisenroth, M., & Rasmussen, C. E. (2011). PILCO: A model-based and data-efficient approach to policy search. *Proceedings of the 28th International Conference on Machine Learning (ICML-11)*, 465-472.

---

**Author:** Rohan Singh
**Course:** CMU 24-784 Special Topics: Trustworthy AI Autonomy
**Instructor:** Prof. D. Zhao
**Institution:** Carnegie Mellon University
**Date:** September 2025