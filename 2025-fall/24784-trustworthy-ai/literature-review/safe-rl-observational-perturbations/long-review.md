# Long Review: On the Robustness of Safe Reinforcement Learning under Observational Perturbations

**Paper**: On the Robustness of Safe Reinforcement Learning under Observational Perturbations  
**Authors**: Zuxin Liu, Zijian Guo, Zhepeng Cen, Huan Zhang, Jie Tan, Bo Li, Ding Zhao  
**Venue**: ICLR 2023  
**Link**: arXiv:2205.14691v3

## Summary

This paper addresses a critical gap in safe reinforcement learning by investigating the robustness of safe RL policies under observational adversarial attacks. While safe RL methods can achieve outstanding constraint satisfaction in noise-free environments, the authors demonstrate that optimal policies of many safe RL problems are vulnerable to carefully designed observational perturbations. The work introduces two novel attack methods—Maximum Cost (MC) and Maximum Reward (MR) attackers—and proposes an adversarial training framework to improve robustness. A key counter-intuitive finding is that maximizing reward attacks can be as effective as maximizing cost while remaining stealthy by maintaining task performance.

## Key Contributions

1. **First formal analysis of safe RL vulnerability**: Provides theoretical analysis showing that optimal solutions of safe RL problems are vulnerable under observational adversarial attacks, with formal definitions of feasibility, optimality, and the novel concept of "temptation" in safe RL.

2. **Novel attack algorithms with theoretical justifications**: Proposes Maximum Cost (MC) and Maximum Reward (MR) attackers that are more effective than existing methods for standard RL. The MR attacker is particularly innovative as it exploits the existence of tempting policies.

3. **Adversarial training framework**: Develops an adversarial training algorithm with theoretical guarantees, proving Bellman contraction properties and showing that policies trained under MC/MR attackers are robust against any bounded adversarial perturbations.

4. **Counter-intuitive theoretical insights**: Demonstrates through Lemma 2 that optimal policies in tempting safe RL problems satisfy V^π*_c(μ₀) = κ, placing them on the safety boundary and making them inherently vulnerable.

## Technical Approach

### Core Framework
- **Constrained MDP formulation**: Models safe RL as M^κ_Π where the goal is to maximize reward while keeping cost V^π_c(μ₀) ≤ κ
- **Temptation analysis**: Introduces formal definitions of tempting policies Π^T_M that achieve higher rewards than optimal policies but violate constraints
- **Observational adversary**: Deterministic function ν(s) : S → S that corrupts state observations within perturbation set B^p(s)

### Attack Design
- **Maximum Cost (MC) attacker**: ν_MC = arg max_ν V^π◦ν_c(μ₀) directly maximizes constraint violations
- **Maximum Reward (MR) attacker**: ν_MR = arg max_ν V^π◦ν_r(μ₀) exploits tempting policies by maximizing rewards
- **Gradient-based optimization**: Uses backpropagation through Q-functions and policies to solve for adversarial observations efficiently

### Theoretical Analysis
- **Vulnerability bounds**: Theorems 2-3 provide tight bounds on constraint violations under perturbations based on policy Lipschitzness and perturbation magnitude
- **Bellman contraction**: Theorem 4 proves that Bellman operators under deterministic adversaries are contractions, enabling stable adversarial training

## Strengths

1. **Novel problem formulation**: First work to systematically study robustness in safe RL setting, identifying unique challenges different from standard robust RL where safety constraints create fundamentally different vulnerability patterns.

2. **Strong theoretical foundations**: Comprehensive theoretical analysis including existence proofs for optimal deterministic attackers, tight performance bounds, and Bellman contraction properties that justify adversarial training.

3. **Counter-intuitive insights**: The discovery that maximum reward attacks are highly effective in safe RL challenges conventional thinking and provides deep insights into the structure of safe RL problems.

4. **Practical effectiveness**: Extensive experiments across multiple environments (Car, Drone, Ant) and tasks (Run, Circle) demonstrate the vulnerability of existing safe RL methods and effectiveness of proposed defenses.

5. **Comprehensive evaluation**: Systematic comparison with multiple baselines including adapted standard RL robust methods, with thorough ablation studies and generalization to different safe RL algorithms.

6. **Rigorous theoretical treatment**: The formalization of tempting policies and vulnerability provides new theoretical tools for analyzing constrained optimization problems in RL.

## Weaknesses

1. **Limited attack types**: Focus primarily on ℓ∞-norm bounded perturbations and gradient-based attacks. Other perturbation types (structured noise, semantic attacks) are not explored, potentially limiting the comprehensiveness of the vulnerability analysis.

2. **Strong assumptions**: Requires locally Lipschitz policies and well-calibrated Q-functions. The gradient-based attacks assume differentiable policies and value functions, which may not hold for all safe RL algorithms.

3. **Computational overhead**: Adversarial training requires additional Q-function training and iterative attack computation, significantly increasing training time and complexity compared to standard safe RL methods.

4. **Limited real-world validation**: Experiments are conducted in simulation environments. Real-world robustness with actual sensor noise and perception errors remains unclear and would strengthen the practical relevance.

5. **Attack-defense arms race**: The proposed defenses are specifically designed against the proposed attacks. Adaptivity against other types of attacks is not thoroughly investigated, raising questions about robustness to unknown attack methods.

## Technical Comments

- **Theorem 1**: The existence proof for optimal deterministic attackers provides crucial foundation for subsequent analysis and justifies the focus on deterministic perturbations
- **Lemma 2**: The insight that optimal policies satisfy V^π*_c(μ₀) = κ in augmented policy space elegantly explains vulnerability and provides theoretical basis for the MR attack
- **Equation (2)**: The practical attack formulation using gradient descent is computationally efficient and theoretically grounded
- **Adversarial training algorithm**: The theoretical guarantees for the training procedure are well-established through the Bellman contraction property

## Significance and Impact

This work opens an important new research direction at the intersection of safe RL and adversarial robustness. The theoretical insights about tempting policies and the vulnerability of optimal safe RL policies have implications beyond robustness:

- **Safety-critical applications**: Results are directly relevant for deploying RL in autonomous vehicles, robotics, and medical applications where constraint violations can be catastrophic
- **Theoretical understanding**: The formalization of temptation and vulnerability provides new theoretical tools for analyzing safe RL problems
- **Methodological impact**: The adversarial training framework can be integrated into existing safe RL algorithms to improve robustness

The counter-intuitive finding that reward maximization can be more effective than direct cost maximization for inducing unsafe behavior provides fundamental insights into the structure of constrained optimization problems in RL.

## Minor Issues

- Some notation could be clearer (multiple uses of π in different contexts)
- More analysis of computational complexity beyond training time would be valuable
- Discussion of defenses against adaptive attacks could strengthen the contribution
- Additional experiments on higher-dimensional systems would enhance the evaluation

## Overall Assessment

This is an excellent paper that identifies and addresses a critical vulnerability in safe reinforcement learning. The combination of novel theoretical insights, principled algorithm design, and comprehensive experimental validation makes significant contributions to both safe RL and adversarial robustness. The work successfully bridges theory and practice, providing both fundamental understanding of safe RL vulnerabilities and practical solutions.

The counter-intuitive discovery that maximizing reward can effectively induce unsafe behavior while maintaining stealthiness represents a particularly important contribution that will likely influence future research in both safe RL and adversarial ML.

**Rating: Strong Accept** - This paper makes fundamental contributions to safe RL with strong theoretical foundations, novel algorithmic contributions, and comprehensive experimental validation that addresses a critical gap in the field.