# Literature Review: SMA-Actuated Tube-Like Soft Robots for Propulsion and Directional Control

## Paper 1: Bistable SMA-driven engine for pulse-jet locomotion in soft aquatic robots

### 1. What is the main contribution in the paper that is relevant to your interest?

The DilBot presents a revolutionary **bistable SMA-driven engine** that directly addresses the fundamental limitation of SMA actuators in aquatic environments - their traditionally slow actuation rate and high energy consumption. The key contributions relevant to SMA-controlled propulsion include:

**Novel Bistable Mechanism**: The paper introduces a bistable mechanism that allows continuous swimming cycles by storing and releasing energy in a controlled manner, eliminating the need for a dedicated reset stroke (Figure 3, page 4). This is achieved through antagonistic SMA springs that reset each other naturally, significantly improving energy efficiency.

**High-Power Propulsion Performance**: The DilBot achieved impressive performance metrics:
- Peak speed of 158 mm/s (0.7 body length/s)
- Maximum thrust of 5.59 N
- Consistent thrust generation with low standard deviations (0.036 N for downstrokes, 0.38 N for upstrokes)

**SpIRAl (Silicone-Insulated Robotic Actuator) Innovation**: The paper introduces encapsulated SMA actuators that provide thermal and electrical insulation for underwater operation while maintaining easy maintenance and reconfiguration capabilities (Figure 4, page 6).

*[Figure not reproduced] See Figure 2 of Bedenik et al. (2025), showing the DilBot's mechanical overview with bistable SMA-driven engine during actuation*

### 2. What is the gap in the paper that is relevant to your interest?

The paper reveals several significant gaps that directly impact SMA-controlled directional systems:

**Limited Directional Control**: While the DilBot demonstrates excellent vertical propulsion, it shows only basic lateral movement capability (8% speed difference between upstroke and downstroke). The paper lacks comprehensive analysis of how the bistable mechanism could be adapted for multi-directional control systems.

**Tethered Operation**: The robot requires a three-wire tether for power (15V, 8A DC), limiting its autonomy and potentially affecting directional control due to cable drag forces. This constraint significantly impacts practical applications for autonomous directional navigation.

**Simplified Control Strategy**: The control system relies on manual power switching every five seconds with fixed timing patterns, lacking the sophisticated control algorithms needed for precise directional maneuvering that would be essential for tube-like robots with bending capabilities.

**Lack of Closed-Loop Feedback**: The system operates in open-loop mode without real-time feedback on position or orientation, making precise directional control challenging for complex navigation tasks.

---

## Paper 2: Shape Memory Alloy-Based Soft Amphibious Robot Capable of Seal-Inspired Locomotion

### 1. What is the main contribution in the paper that is relevant to your interest?

The SEALicone robot presents groundbreaking **multimodal locomotion capabilities** that directly demonstrate how SMA-based systems can achieve sophisticated directional control:

**Dual-Actuator System for Directional Control**: The robot employs two distinct SMA-based actuators:
- **Backbone actuator**: Creates wave-like deformation for propulsion (Figure 2b, page 3)
- **Support actuator**: Generates fusiform deformation for steering and directional changes

**Precise Directional Navigation**: SEALicone demonstrates quantified turning capabilities:
- Terrestrial turning: 5.03° per stride average angular displacement
- Underwater turning: 8.5° per stride (6.1° per second)
- Forward motion speeds up to 20.1 mm per stride

**Multi-Environment Operation**: The robot successfully transitions between terrestrial and aquatic environments (Figure 6, page 7), showcasing the versatility of SMA-based directional control systems.

**Sophisticated Actuation Control**: The paper details how asymmetric manipulation of support actuators enables turning motions through differential drag generation underwater and friction point manipulation on land.

*[Figure not reproduced] See Figure 2 of Hwang & Wang (2022), showing the backbone and support actuators design for directional control*

### 2. What is the gap in the paper that is relevant to your interest?

Several critical gaps limit the applicability to tube-like propulsion systems:

**Limited Underwater Performance**: The maximum underwater speed of 18.8 mm/s is relatively low compared to the propulsion needs of an active tube-like robot, and the 0.56 Hz oscillation frequency may be insufficient for dynamic maneuvering.

**Complex Manufacturing Process**: The dual-actuator system requires intricate fabrication with embedded PVC strain-limiting layers and precise SMA wire positioning, which may not scale effectively for simpler tube-like designs.

**Energy Efficiency Concerns**: The energy density values (1.1 J/kg for backbone, 0.7 J/kg for support actuators) are modest compared to other artificial muscle systems, potentially limiting the operational range of tube-like robots.

**Limited Bending Analysis**: While the paper shows bending capabilities, it lacks detailed analysis of bending angles, response times, and the relationship between SMA activation patterns and directional control precision - crucial parameters for tube steering applications.

---

## Paper 3: Soft Underwater Robot Actuated by Shape-Memory Alloys "JellyRobcib" for Path Tracking through Fuzzy Visual Control

### 1. What is the main contribution in the paper that is relevant to your interest?

The JellyRobcib represents a significant advancement in **autonomous directional control** for SMA-actuated underwater robots:

**Closed-Loop Visual Control System**: The robot integrates fuzzy visual control for autonomous path tracking (Figure 12, page 12), achieving:
- Accuracy of ±1.479 cm for lateral movements
- Repeatability of 0.944 for lateral movements
- Autonomous trajectory following through virtual waypoints

**Multi-Directional SMA Configuration**: The robot employs a strategic arrangement of five SMA spring actuators:
- One central circular SMA (350 microns) for vertical propulsion
- Four lateral SMAs (500 microns) arranged radially at 90° separation for directional control

**Comprehensive Simulation Validation**: The paper includes extensive CFD analysis and material behavior simulations (Figure 5, page 7), providing quantitative validation of the propulsion mechanism with calculated thrust values matching experimental results (3.8 cm/s² CFD vs. 3.38 cm/s² calculated).

**Biomimetic Performance Validation**: Direct comparison with natural jellyfish species shows comparable swimming performance (2.54 cm/s average vs. 2.53-1.24 cm/s for natural species), validating the effectiveness of the SMA-based approach.

![JellyRobcib Control](figures/jellyrobcib-control-loop.png)
*Figure 12 from Cruz Ulloa et al. (2020), CC BY 4.0, showing the fuzzy control loop for directional navigation*

### 2. What is the gap in the paper that is relevant to your interest?

The paper identifies several limitations relevant to tube-like robot applications:

**Limited Actuation Speed**: The SMA actuators require 500 milliseconds for full contraction followed by 2 seconds recovery time, significantly limiting the dynamic response needed for rapid directional changes in tube-like propulsion systems.

**Complex Control Requirements**: The fuzzy control system requires external vision processing and cannot operate simultaneously in multiple directions, forcing sequential correction of "x" then "y" errors, which may be too slow for continuous tube bending applications.

**Power and Tethering Constraints**: The system requires up to 6 Amps at 36 Volts through a physical tether, presenting significant challenges for autonomous operation of tube-like robots in practical applications.

**Temperature-Dependent Performance**: The SMAs are sensitive to water temperature (requiring operation at 24°C), which could limit performance in varying environmental conditions where tube-like robots might operate.

---

## Summary

### Project Interest

Based on this literature review, my research interest focuses on developing an **SMA-actuated tube-like soft robot capable of self-propulsion with integrated directional control through selective tube bending**. The concept combines the high-power bistable actuation principles from the DilBot, the multi-directional control strategies from SEALicone, and the autonomous navigation capabilities demonstrated in JellyRobcib.

The envisioned system would feature:
- A hollow cylindrical body capable of water/air ejection for propulsion
- Circumferentially distributed SMA actuators for selective radial bending
- Integrated control system for simultaneous propulsion and steering
- Potential for autonomous navigation in underwater environments

### How This Project Fills the Identified Gaps

**1. Enhanced Directional Integration**: Unlike the reviewed papers that treat propulsion and steering as separate functions, this project would integrate both capabilities into a unified tube-like structure where bending directly influences both thrust direction and magnitude.

**2. Simplified Actuation Architecture**: Rather than the complex dual-actuator systems seen in SEALicone or the multi-point SMA arrangement in JellyRobcib, the tube design would use strategically placed SMA elements that serve dual purposes - structural actuation and directional control.

**3. Improved Energy Efficiency**: By combining the bistable energy storage principles from DilBot with the tube geometry's natural pressure dynamics, the system could achieve higher energy density and faster response times than current approaches.

**4. Autonomous Operation Capability**: Building on JellyRobcib's control insights but simplifying the sensor requirements, the tube robot could use internal pressure sensors and inertial measurement units for feedback control, eliminating the need for external vision systems.

**5. Multi-Environment Versatility**: The tube design naturally supports operation in various fluid environments (water, air, or mixed media) while maintaining consistent propulsion and control characteristics.

**6. Scalability and Manufacturing**: The tube-like geometry offers simpler manufacturing compared to complex bio-inspired shapes while maintaining effective propulsion and control capabilities.

This project would advance the state-of-the-art in SMA-based underwater robotics by demonstrating that effective propulsion and directional control can be achieved through elegant geometric design rather than complex multi-actuator systems, potentially opening new applications in underwater exploration, pipeline inspection, and autonomous marine vehicle technologies.

---

## Citations

1. Bedenik, G., Morales, A., Pieris, S., da Silva, B., Kurelek, J. W., Greeff, M., & Robertson, M. (2025). Bistable SMA-driven engine for pulse-jet locomotion in soft aquatic robots. *arXiv preprint arXiv:2504.03988*.

2. Hwang, J., & Wang, W. D. (2022). Shape Memory Alloy-Based Soft Amphibious Robot Capable of Seal-Inspired Locomotion. *Advanced Materials Technologies*, 7(6), 2101153.

3. Cruz Ulloa, C., Terrile, S., & Barrientos, A. (2020). Soft Underwater Robot Actuated by Shape-Memory Alloys "JellyRobcib" for Path Tracking through Fuzzy Visual Control. *Applied Sciences*, 10(20), 7160.
