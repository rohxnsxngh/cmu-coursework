# Long Review: Do As I Can, Not As I Say: Grounding Language in Robotic Affordances

**Paper**: Do As I Can, Not As I Say: Grounding Language in Robotic Affordances  
**Authors**: Michael Ahn, Anthony Brohan, Noah Brown, Yevgen Chebotar, Omar Cortes, Byron David, Chelsea Finn, Chuyuan Fu, Keerthana Gopalakrishnan, Karol Hausman, Alex Herzog, Daniel Ho, Jasmine Hsu, Julian Ibarz, Brian Ichter, Alex Irpan, Eric Jang, Rosario Jauregui Ruano, Kyle Jeffrey, Sally Jesmonth, Nikhil J Joshi, Ryan Julian, Dmitry Kalashnikov, Yuheng Kuang, Kuang-Huei Lee, Sergey Levine, Yao Lu, Linda Luu, Carolina Parada, Peter Pastor, Jornell Quiambao, Kanishka Rao, Jarek Rettinghouse, Diego Reyes, Pierre Sermanet, Nicolas Sievers, Clayton Tan, Alexander Toshev, Vincent Vanhoucke, Fei Xia, Ted Xiao, Peng Xu, Sichun Xu, Mengyuan Yan, Andy Zeng  
**Venue**: CoRL 2022  
**Link**: arXiv:2204.01691v2

## Summary

This paper introduces SayCan, a method that combines large language models (LLMs) with learned affordance functions to enable robots to execute complex, long-horizon natural language instructions. The key insight is that LLMs possess rich semantic knowledge about tasks but lack grounding in physical reality, while value functions trained through reinforcement learning can provide this grounding by estimating the feasibility of primitive skills. SayCan multiplies LLM probabilities for skill usefulness with affordance probabilities for skill executability, creating a system where the LLM provides high-level task understanding ("Say") while value functions ensure physical feasibility ("Can"). The approach is evaluated on 101 real-world robotic tasks in kitchen environments, achieving 74% execution success rate and demonstrating emergent complex behaviors like planning, sequencing, and contextual reasoning.

## Key Contributions

1. **Novel grounding framework**: First system to successfully combine LLM semantic knowledge with learned robotic affordances, enabling natural language instruction following with physical feasibility constraints built into the planning process.

2. **Scalable real-world system**: Demonstrates 74% execution success on 101 diverse robotic tasks including long-horizon instructions, with comprehensive evaluation across multiple instruction types from single primitives to complex multi-step sequences.

3. **Emergent complex behaviors**: Shows that multiplying language and affordance probabilities leads to sophisticated behaviors including proper sequencing, contextual object selection, and handling of abstract instructions without explicit training.

4. **Interpretable planning**: Provides full transparency in decision-making by showing both language model scores and affordance values, enabling users to understand why specific actions are chosen at each step.

## Technical Approach

### Core Algorithm
- **Probabilistic combination**: π = arg max π∈Π p(cπ|s, ℓπ)p(ℓπ|i) where p(cπ|s, ℓπ) is the affordance function and p(ℓπ|i) is the LLM probability
- **Iterative planning**: After executing skill π, append ℓπ to the instruction and repeat until "done" is selected
- **Value function grounding**: Uses RL-trained Q-functions as affordance functions p(cπ|s, ℓπ) for skill feasibility

### Implementation Details
- **Language conditioning**: Both BC policies and RL value functions are conditioned on natural language skill descriptions using pre-trained sentence encoders
- **Skill repertoire**: 551 skills across 7 families (picking, placing, navigation) with 17 objects and 5 locations in kitchen environment
- **Prompt engineering**: Structured dialog format with 17 examples teaching the LLM to break down instructions into executable skill sequences

### System Architecture
- **Distributed training**: Value functions trained using MT-Opt with simulation-to-real transfer via RetinaGAN
- **Mixed policy types**: Combines learned manipulation policies (BC/RL), scripted placement policies, and classical navigation planners
- **Large-scale evaluation**: 540B parameter PaLM model tested on mobile manipulator across two kitchen environments

## Strengths

1. **Groundbreaking integration**: Successfully bridges the semantic understanding of LLMs with physical robot capabilities, solving a fundamental challenge in embodied AI that pure language or pure RL approaches cannot address alone.

2. **Comprehensive real-world validation**: Extensive evaluation on 101 tasks across diverse instruction types (natural language, structured commands, long-horizon sequences) with systematic analysis of failure modes and performance factors.

3. **Scalability demonstration**: Shows performance improves with larger language models (8B → 62B → 540B parameters) and successfully handles multilingual instructions, suggesting broad applicability and future improvement potential.

4. **Practical system engineering**: Addresses real implementation challenges including skill integration, affordance calibration, prompt engineering, and handling of diverse policy types within a unified framework.

5. **Emergent intelligent behavior**: Demonstrates sophisticated capabilities like understanding implicit context ("I worked out" → healthy snacks), proper sequencing, and handling negations with chain-of-thought prompting.

6. **Interpretability**: The probabilistic framework provides clear insight into decision-making processes, with both language and affordance scores visible to users.

## Weaknesses

1. **Limited skill repertoire**: Restricted to 551 predefined skills in kitchen domain with only 17 objects, limiting generalization to broader manipulation tasks or different environments without significant retraining and data collection.

2. **Approximation gaps**: Significant difference between theoretical guarantees and practical implementation - linearized LLM scoring, calibrated rather than principled affordance functions, and heuristic skill termination conditions.

3. **Computational requirements**: Requires large-scale data collection (580k demonstrations), expensive distributed training infrastructure, and large LLMs (540B parameters), making reproduction challenging for many research groups.

4. **Brittle prompt dependence**: System performance heavily dependent on carefully engineered prompts with specific formatting, examples, and dialog structure, suggesting potential fragility to instruction variations.

5. **Limited closed-loop adaptation**: No mechanism to recover from skill failures or adapt to environmental changes during execution, relying entirely on initial planning without re-planning capabilities.

6. **Static affordance modeling**: Affordance functions don't adapt or update based on execution experience, potentially missing opportunities for online learning and improvement.

## Technical Comments

- **Algorithm 1**: The iterative planning algorithm elegantly combines probabilistic reasoning with practical execution, though the "done" termination condition could be more principled
- **Affordance calibration**: The hand-tuned normalization parameters (v_max, v_min) for different skill types suggest that more principled calibration methods could improve performance
- **Evaluation methodology**: The human rating system for plan and execution success provides practical evaluation but introduces subjectivity in success criteria
- **Prompt design**: The careful construction of dialog examples demonstrates the importance of prompt engineering in LLM-based systems

## Significance and Impact

This work represents a major breakthrough in embodied AI by demonstrating the first successful large-scale integration of language models with robot learning. The key insight - that LLM task knowledge can be grounded through learned affordance functions - has opened new research directions combining natural language processing with robotics.

The practical impact is substantial: enabling robots to understand and execute complex natural language instructions moves us significantly closer to general-purpose robotic assistants. The approach's generality (demonstrated across multiple instruction types and extended to new skills like drawer manipulation) suggests broad applicability beyond the specific kitchen domain.

The work has influenced subsequent research in language-conditioned robotics, multimodal instruction following, and LLM grounding, establishing a new paradigm for combining large-scale pre-trained models with embodied learning.

## Comparison to Related Work

SayCan builds upon extensive prior work in both language-conditioned robotics and large language models, but makes the novel contribution of multiplicative combination of language and affordance probabilities. This differs from additive approaches or pure language-based planning by ensuring both semantic appropriateness and physical feasibility are simultaneously considered.

## Minor Issues

- Some implementation details could be clearer (exact affordance function calibration procedures)
- More analysis of failure modes and robustness to environmental variations would strengthen the contribution  
- Discussion of computational costs and scaling challenges for practical deployment would be valuable
- The evaluation could benefit from comparison with purely language-based planning approaches

## Overall Assessment

This is an exceptional paper that makes fundamental contributions to both robotics and natural language processing by successfully combining LLM semantic understanding with physical robot capabilities. The technical innovation is significant, the experimental validation is comprehensive, and the practical implications are profound. While the system has limitations in skill repertoire and requires substantial computational resources, the core insight and demonstrated capabilities represent a major advance toward practical language-following robots.

The work successfully demonstrates that current AI technologies, when thoughtfully combined, can achieve sophisticated embodied intelligence far beyond what either component could accomplish alone.

**Rating: Strong Accept** - This paper makes groundbreaking contributions to embodied AI with strong technical innovation, comprehensive evaluation, and significant practical impact, opening new research directions in language-grounded robotics.