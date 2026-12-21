# Long Review: Creative Robot Tool Use with Large Language Models

**Paper**: Creative Robot Tool Use with Large Language Models
**Authors**: Mengdi Xu, Peide Huang, Wenhao Yu, Shiqi Liu, Xilun Zhang, Yaru Niu, Tingnan Zhang, Fei Xia, Jie Tan, Ding Zhao
**Venue**: arXiv:2310.13065v1 [cs.RO] 19 Oct 2023
**Affiliations**: Carnegie Mellon University, Google DeepMind

## Summary

This paper introduces RoboTool, a comprehensive system that leverages Large Language Models (LLMs) to enable robots to creatively use tools in complex, long-horizon planning tasks involving implicit physical constraints. The system addresses a fundamental challenge in robotics: enabling robots to use tools beyond their conventional functions, similar to how intelligent animals improvise with available objects. RoboTool consists of four key components working in sequence: (1) an Analyzer that interprets natural language to identify key task-related concepts and constraints, (2) a Planner that generates comprehensive strategies based on identified concepts, (3) a Calculator that computes precise parameters for each skill, and (4) a Coder that translates plans into executable Python code. The authors evaluate their approach on a novel creative tool-use benchmark featuring six challenging tasks across robotic arm and quadrupedal robot platforms, demonstrating capabilities in tool selection, sequential tool use, and tool manufacturing.

## Strengths

1. **Novel and Important Problem Formulation**: The paper tackles the challenging problem of creative tool use in robotics, which represents a significant step toward more adaptive and intelligent robotic systems. The focus on using tools beyond their conventional functions based on physical properties (material, shape, geometry) is both novel and practically important.

2. **Well-Designed Modular Architecture**: The four-component system design is well-motivated and addresses specific challenges in LLM-based robotics. Each component handles a distinct aspect of the problem: constraint identification, high-level planning, numerical computation, and code generation. This modularity allows the system to leverage LLM strengths while mitigating their weaknesses.

3. **Comprehensive Evaluation Framework**: The six-task benchmark covering three types of creative tool use (tool selection, sequential tool use, tool manufacturing) across two different robot embodiments provides thorough evaluation. The tasks are genuinely challenging and require creative problem-solving.

4. **Strong Empirical Validation**: The results are impressive with 87% average success rate in simulation and 77% in real-world experiments. The significant performance gap between RoboTool and baselines (e.g., 87% vs 7% for basic Coder) clearly demonstrates the value of the modular approach.

5. **Insightful Error Analysis**: The breakdown of errors into tool-use, logical, and numerical categories provides valuable insights into failure modes and the contribution of each component. The discriminative tool-use analysis showing when the system appropriately chooses not to use tools is particularly valuable.

6. **Real-world Demonstration**: Validation in both simulation and physical experiments across two different robot platforms (Kinova Gen3 arm, Unitree Go1 quadruped) demonstrates practical applicability beyond theoretical contributions.

7. **Creative Behaviors**: The system exhibits genuinely creative behaviors that are impressive, such as using a surfboard as a bridge for gap traversal, employing a hammer as an L-shaped hook for milk carton retrieval, and identifying hidden lever mechanisms for cube lifting.

8. **Implicit Constraint Handling**: The Analyzer's ability to identify implicit constraints (like gap width between sofas or workspace boundaries) without explicit specification demonstrates sophisticated spatial reasoning capabilities enabled by LLMs.

## Weaknesses

1. **Limited Scope and Generalizability**: While the benchmark includes six tasks, they represent relatively constrained scenarios with specific object configurations. The generalizability to more complex, open-ended real-world tool-use scenarios remains unclear. The tasks, while challenging, are still quite structured.

2. **Strong Perceptual Assumptions**: The system assumes known object positions, sizes, and properties, which significantly limits practical deployment. Real-world scenarios require simultaneous perception, object property estimation, and planning under uncertainty.

3. **Lack of Theoretical Foundation**: The paper provides limited theoretical analysis of when and why the modular decomposition works effectively. The success appears largely empirical without deeper understanding of the underlying principles that enable creative tool use.

4. **Limited Baseline Comparisons**: While the authors compare against ablated versions of their system, they don't provide direct experimental comparisons with state-of-the-art TAMP methods or other robot planning systems that could potentially handle similar scenarios.

5. **Prompt Engineering Dependence**: The system's performance heavily relies on carefully crafted prompts for each component and robot embodiment. This requirement for extensive prompt engineering may limit scalability and generalizability to new domains or tasks.

6. **Static Planning Limitation**: The approach generates open-loop plans without explicit feedback mechanisms or replanning capabilities. This could be problematic in dynamic environments or when execution deviates from expected behavior due to perception errors or physical disturbances.

7. **Computational Efficiency**: The paper lacks discussion of computational costs, latency, and scalability considerations. The sequential invocation of multiple LLM components could result in significant computational overhead and response time.

8. **Limited Analysis of Failure Cases**: While error breakdown is provided, there's insufficient analysis of specific failure modes, their underlying causes, and potential mitigation strategies.

## Technical Comments

- The Analyzer component's ability to extract both explicit and implicit concepts is technically impressive, demonstrating sophisticated spatial reasoning capabilities of LLMs
- The Calculator module addresses a well-known limitation of LLMs in precise numerical computation, representing a practical solution to this challenge
- The evaluation methodology with success rate metrics and error categorization provides a solid framework for assessing LLM-based robotics systems
- The finding that simpler adversarial generation methods (fast gradient) are more robust in physical settings parallels interesting findings in this tool-use domain
- The system's ability to generate long-horizon plans (up to 15 steps) while maintaining coherence is noteworthy

## Significance and Impact

This work makes several important contributions to the robotics and AI communities:

- **Establishes Creative Tool Use as a Research Direction**: The paper formalizes creative tool use in robotics and provides a framework for systematic evaluation, potentially spawning new research directions
- **Demonstrates LLM Potential in Robotics**: Shows that properly structured LLM systems can handle complex robotics tasks involving spatial reasoning and long-horizon planning
- **Practical System Design**: Provides a concrete example of how to build effective LLM-based robotics systems through modular architecture
- **Benchmark Contribution**: Introduces evaluation tasks that could become standard benchmarks for creative tool-use research

The work has implications for autonomous robots operating in unstructured environments, search and rescue scenarios, space exploration, and household robotics where adaptive tool use is crucial.

## Comparison to Related Work

The paper builds upon recent advances in LLM-based robotics (SayCan, Code-as-Policies, VoxPoser) while addressing their limitations in handling implicit constraints and creative reasoning. Compared to traditional TAMP methods, this approach offers more flexibility and user-friendliness but may sacrifice some optimality guarantees and robustness.

## Minor Issues

- Some experimental details could be clearer, particularly regarding prompt engineering choices and their sensitivity analysis
- The paper would benefit from computational cost analysis and comparison with traditional planning methods
- More extensive discussion of failure cases and their underlying causes would strengthen the analysis
- The relationship between task complexity and required prompt sophistication deserves deeper exploration
- Some figures could be improved for clarity (especially the system architecture diagram)

## Future Directions

The work opens several promising research directions:
- Integration with online perception and dynamic replanning
- Theoretical analysis of when modular LLM decomposition is effective
- Extension to more complex, open-ended scenarios
- Development of automated prompt generation techniques
- Investigation of multi-modal LLMs for integrated perception and planning

## Overall Assessment

This is a high-quality contribution that advances the state-of-the-art in robot tool use through innovative application of LLMs. The modular system design is well-executed, addressing key challenges in LLM-based robotics while preserving their strengths. The experimental evaluation is comprehensive with both simulation and real-world validation across multiple robot platforms. The demonstrated creative behaviors are genuinely impressive and represent a significant step toward more adaptive robotic systems.

While there are limitations in scope, theoretical understanding, and certain assumptions, the work establishes an important new direction for intelligent robotics with clear practical applications. The paper makes both technical contributions (the modular architecture) and empirical contributions (the benchmark and experimental validation) that will be valuable to the community.

The significance lies not just in the specific technical achievements, but in demonstrating that creative, adaptive behavior in robotics is achievable through proper integration of LLMs with robotic systems. This opens new possibilities for autonomous robots that can improvise and adapt to novel situations.

**Rating**: Accept - This paper makes a substantial contribution to robot planning and tool use with strong experimental validation, novel system design, and clear practical implications. Despite some limitations, it represents important progress toward more intelligent and adaptive robotic systems.