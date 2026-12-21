# Review: Adversarial Examples in the Physical World

**Paper**: Adversarial Examples in the Physical World  
**Authors**: Alexey Kurakin, Ian J. Goodfellow, Samy Bengio  
**Venue**: ICLR 2017 Workshop Track  
**Link**: arXiv:1607.02533v4

## Summary

This paper investigates whether adversarial examples can survive the transition from digital to physical world scenarios. The authors demonstrate that adversarial examples crafted for ImageNet Inception classifiers remain effective when printed on paper and photographed with a cell phone camera. They test three adversarial generation methods (Fast Gradient Sign Method, Basic Iterative Method, and Iterative Least-Likely Class) across various epsilon values and analyze their robustness to physical transformations.

## Strengths

1. **Novel Research Direction**: This work opens up an important new avenue of research by bridging the gap between theoretical adversarial examples and real-world threats. Prior work only considered digital attacks.

2. **Practical Experimental Setup**: The experimental methodology is realistic - using printed images, cell phone cameras, and normal lighting conditions without careful control, which better reflects real-world attack scenarios.

3. **Comprehensive Analysis**: The paper systematically compares different adversarial generation methods and studies various image transformations (brightness, contrast, blur, noise, JPEG encoding) to understand what factors affect adversarial robustness.

4. **Black-box Demonstration**: The authors demonstrate transferability by showing their adversarial examples fool a different model (TensorFlow camera demo app), proving practical black-box attack feasibility.

## Weaknesses

1. **Limited Scope**: The evaluation is restricted to one model architecture (Inception v3) and one dataset (ImageNet). The generalizability to other architectures and domains remains unclear.

2. **Artificial Threat Model**: The assumption of full model access (white-box) limits practical applicability. While they mention transferability, the black-box evaluation is limited to a brief demonstration.

3. **Modest Success Rates**: The success rates are significant but not overwhelming - for example, fast method with ε=16 achieves ~36% top-1 accuracy on photographed adversarial examples, meaning ~64% misclassification rate.

4. **Limited Physical Constraints**: The study only considers printed 2D images. Real-world scenarios might involve 3D objects, varying lighting, viewing angles, and distances that could further degrade attack effectiveness.

## Technical Comments

- The destruction rate metric (Equation 1) is well-defined and provides a clear way to quantify robustness loss
- The experimental procedure with QR codes for automatic cropping is clever and reduces manual bias
- The finding that fast method adversarial examples are more robust than iterative methods is counterintuitive and well-explained

## Significance and Impact

This work is highly significant as it:
- Establishes the feasibility of physical adversarial attacks
- Introduces a new threat model for computer vision systems operating in the physical world  
- Spawned an entire research area on physical adversarial examples
- Has direct implications for autonomous vehicles, surveillance systems, and mobile applications

The paper demonstrates that the security concerns around adversarial examples extend beyond purely digital settings, making it a foundational contribution to adversarial ML research.

## Minor Issues

- Some figures could be clearer (especially Figure 3's experimental setup)
- The paper would benefit from more discussion of potential defenses
- Statistical significance testing of results would strengthen the claims

## Verdict

This is a seminal paper that significantly advanced our understanding of adversarial examples by demonstrating their persistence in physical settings. Despite some limitations in scope and methodology, it opened up crucial new research directions and highlighted real-world security implications of adversarial examples. The work is methodologically sound and the findings are practically important for the trustworthy AI community.

**Rating**: Accept - This paper makes an important contribution to understanding physical-world vulnerabilities in machine learning systems.