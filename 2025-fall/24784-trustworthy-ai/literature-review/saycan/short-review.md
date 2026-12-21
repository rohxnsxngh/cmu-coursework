# Short Review: Do As I Can, Not As I Say: Grounding Language in Robotic Affordances

## Contributions

1. **Novel Language-Affordance Grounding Framework**: SayCan introduces the first successful system combining LLM semantic knowledge with learned affordance functions, enabling robots to execute complex natural language instructions by multiplying language probabilities with affordance probabilities for physical feasibility.

2. **Scalable Real-World Language Following**: Demonstrates 74% execution success on 101 diverse robotic tasks with comprehensive evaluation across multiple instruction types, showing that language models can be effectively grounded in physical robot capabilities at scale.

3. **Emergent Complex Planning Behaviors**: Shows sophisticated capabilities including proper sequencing, contextual object selection, and abstract instruction handling without explicit training, demonstrating that probabilistic combination of language and affordances leads to intelligent planning behavior.

## Questions for the Presenter

1. How does the system handle situations where the LLM suggests semantically reasonable but physically impossible actions that aren't captured by the learned affordance functions?

2. The approach requires 551 predefined skills - what are the main challenges in scaling this to more diverse manipulation tasks or different environments beyond kitchen scenarios?

3. How sensitive is the system's performance to the prompt engineering and dialog structure used to condition the large language model?

## What I Learned

This paper taught me about the fundamental challenge of grounding language model capabilities in physical reality and how learned value functions can serve as effective affordance estimators. I learned that the key insight of combining "Say" (language understanding) with "Can" (physical capability) through probabilistic multiplication creates a natural planning framework where both semantic reasonableness and physical feasibility are considered. The emergent behaviors arising from this simple combination were particularly striking, showing how sophisticated planning can emerge from the interaction between pre-trained language knowledge and learned robot skills. Most importantly, I gained understanding that successful embodied AI requires bridging the gap between rich semantic representations and grounded physical understanding, and that current large language models can provide valuable task decomposition knowledge when properly constrained by physical affordances.