# Short Review: Adversarial Examples in the Physical World

## Contributions

1. **Bridge Digital-Physical Gap**: This work establishes the first systematic investigation of whether adversarial examples can survive the transition from digital to physical world scenarios, proving that adversarial examples crafted for ImageNet Inception classifiers remain effective when printed and photographed.

2. **Comparative Analysis of Attack Methods**: The paper provides comprehensive analysis of three adversarial generation methods (Fast Gradient Sign Method, Basic Iterative Method, and Iterative Least-Likely Class) under physical transformations, revealing counter-intuitive findings about robustness differences.

3. **Real-World Experimental Methodology**: Introduces practical experimental setup using printed images, cell phone cameras, and normal lighting conditions without careful control, establishing a realistic framework for evaluating physical adversarial attacks.

## Questions for the Presenter

1. The paper shows that fast method adversarial examples are more robust than iterative methods in physical settings - could you elaborate on the theoretical reasons behind this counter-intuitive finding?

2. How would the attack success rates change if evaluated on modern defense mechanisms or architectures beyond Inception v3, given the significant advances in adversarial robustness since 2017?

3. What are the practical implications for deploying vision systems in safety-critical applications like autonomous vehicles, considering these physical attack vectors?

## What I Learned

This foundational paper taught me about the critical security gap between digital and physical adversarial examples. I learned that the "destruction rate" metric provides a useful quantitative measure for robustness loss during physical transformations. The experimental methodology with QR codes for automatic cropping demonstrated clever ways to reduce manual bias in physical attack evaluations. Most importantly, I gained an understanding that adversarial vulnerabilities extend far beyond controlled digital settings, making this a security concern for any computer vision system operating in the real world, including mobile applications, surveillance systems, and autonomous vehicles.