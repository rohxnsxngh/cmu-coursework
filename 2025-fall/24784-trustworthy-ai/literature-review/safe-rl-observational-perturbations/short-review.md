# Short Review: On the Robustness of Safe Reinforcement Learning under Observational Perturbations

## Contributions

1. **First Formal Analysis of Safe RL Vulnerability**: The paper provides the first systematic theoretical analysis of how optimal safe RL policies are vulnerable to observational adversarial attacks, with formal definitions of feasibility, optimality, and the novel concept of "temptation" in safe RL contexts.

2. **Novel Attack Algorithms**: Introduces Maximum Cost (MC) and Maximum Reward (MR) attackers that are specifically designed for safe RL settings. The counter-intuitive MR attacker is particularly innovative as it exploits tempting policies to induce unsafe behavior while maintaining stealthiness.

3. **Adversarial Training Framework with Theoretical Guarantees**: Develops a principled adversarial training algorithm with proven Bellman contraction properties, showing that policies trained under MC/MR attackers are robust against any bounded adversarial perturbations.

## Questions for the Presenter

1. How do the computational overhead and training time of the proposed adversarial training framework compare to standard safe RL algorithms in practice?

2. The paper focuses on ℓ∞-norm bounded perturbations - how would the theoretical guarantees and attack effectiveness change with other perturbation models like structured noise or semantic attacks?

3. Given that optimal policies satisfy V^π*_c(μ₀) = κ (placing them on the safety boundary), are there alternative safe RL formulations that could avoid this inherent vulnerability?

## What I Learned

This paper taught me about the fundamental structural differences between standard RL and safe RL when it comes to adversarial robustness. The concept of "tempting policies" - policies that achieve higher rewards than optimal ones but violate constraints - provides a new lens for understanding constrained optimization vulnerabilities. I also learned that maximizing reward can be more effective than directly maximizing constraint violations for inducing unsafe behavior, which challenges conventional adversarial thinking. The theoretical insight that optimal safe RL policies naturally reside on safety boundaries makes them inherently vulnerable, highlighting why safety and robustness must be considered jointly rather than sequentially in RL system design.