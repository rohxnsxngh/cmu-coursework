# Short Review: Robust Physical-World Attacks on Deep Learning Visual Classification

## Contributions

1. **RP2 Algorithm for Physical Adversarial Examples**: The paper introduces Robust Physical Perturbations (RP2), a novel algorithm that generates robust physical adversarial examples capable of remaining effective under varying real-world conditions like distance, angle, and lighting changes.

2. **Comprehensive Physical Modeling Framework**: The authors develop a systematic approach that combines both experimental data collection and synthetic transformations to model environmental variability, significantly improving the robustness of physical attacks compared to purely digital methods.

3. **Standardized Evaluation Methodology**: The paper establishes a rigorous two-stage evaluation framework (lab tests followed by field tests) for physical adversarial examples, providing a standardized methodology that was previously lacking in this domain.

## Questions for the Presenter

1. How do the authors address the potential ethical implications of making physical adversarial attacks more robust and accessible to malicious actors?

2. What are the computational requirements for generating RP2 attacks compared to traditional digital adversarial examples, and how does this scale with the complexity of the target model?

3. Could the mask positioning strategy using L1 regularization be adapted to work with other types of physical modifications beyond stickers, such as lighting changes or 3D printed objects?

## What I Learned

From this paper, I gained valuable insights into the practical challenges of transferring adversarial attacks from digital to physical domains. The systematic approach to modeling real-world variability through both experimental data and synthetic transformations provides a template for bridging the sim-to-real gap in other adversarial ML applications. Additionally, the Non-Printability Score concept for handling fabrication constraints offers a practical framework for considering manufacturing limitations in adversarial attack design, which could be applicable to other physical security research involving manufactured objects or printed materials.