# Short Review: Dota 2 with Large Scale Deep Reinforcement Learning

## Contributions

1. **First Superhuman AI in Complex Esports**: OpenAI Five achieved a landmark milestone by defeating the Dota 2 world champions (Team OG), demonstrating that scaled RL techniques can handle environments with long time horizons, partial observability, and complex multi-agent dynamics.

2. **Large-Scale Distributed RL System**: Developed an unprecedented training infrastructure processing ~2 million frames every 2 seconds using up to 1,536 GPUs, with batch sizes reaching 2.95 million timesteps and consuming 770±50 PFlops/s-days of compute.

3. **Surgery Techniques for Continual Learning**: Introduced novel "surgery" methods enabling function-preserving transformations to continue training across environment and model changes without restarting, enabling 10 months of continuous training with ~20 surgeries.

## Questions for the Presenter

1. How do the surgery techniques handle catastrophic forgetting when major game balance changes or new heroes are introduced, and what are the theoretical guarantees for maintaining performance?

2. Given the enormous computational requirements (770+ PFlops/s-days), what are the key algorithmic or architectural innovations that make such massive scale necessary rather than more efficient alternatives?

3. The paper uses semantic observations rather than pixels - how would the training dynamics and final performance change if the agent had to learn from pixel-based inputs like humans?

## What I Learned

This work taught me about the immense scale required to achieve superhuman performance in complex real-time strategy environments. I learned that the team spirit parameter and credit assignment mechanisms are crucial for coordinating multi-agent behavior in partially observable settings. The engineering innovations around managing data staleness, sample reuse, and asynchronous training provide valuable insights for any large-scale RL project. Most importantly, the paper demonstrates that current RL algorithms, when scaled appropriately with sufficient compute and engineering effort, can handle far more complex domains than previously thought possible, suggesting that scale can sometimes substitute for algorithmic innovations in solving challenging AI problems.