# Literature Review #2: Modular Soft Robotics with Flexible Connectors

## Project Context
This literature review examines three highly-aligned papers related to our project on developing soft LEGO-like building blocks where even the connectors that connect these pieces are soft and flexible.

---

## Paper 1: Soft LEGO: Bottom-Up Design Platform for Soft Robotics

### 1. What are the primary questions they asked?

The authors addressed the fundamental question: **How can we make soft robotics more accessible and modular by integrating LEGO's iconic interlocking mechanism with pneumatic soft robotic components?**

Specifically, they sought to answer:
- Can soft robotic components be designed with standardized connectors similar to LEGO bricks?
- How can we optimize the design parameters (bending angles, center of rotation, actuation pressure) for modular soft pneumatic actuators?
- Can a "play-like assembling process" enable rapid prototyping and reconfiguration of soft robots?

### 2. How did the authors make their soft robotic components?

**Manufacturing Method**: Multi-material 3D printing in a single printing process

**Materials**:
- Multiple materials printed simultaneously (specific materials not detailed in available content)
- Integrated pneumatic chambers within brick structures

**Component Types**:
1. **Pneumatically inflatable soft brick**: Contains internal air chambers that generate motion when pressurized
2. **Flexible bending brick**: Incorporates flexures that enable controlled bending during pneumatic actuation
3. **Channel brick**: Serves as the interface between external air hoses and the soft components

**Design Optimization**:
- Used Taguchi method combined with Finite Element Analysis (FEA) to optimize design parameters
- Analyzed bending angles, center of rotation, and pneumatic response characteristics
- Designed components to be compatible with standard LEGO interlocking mechanisms

**Key Innovation**: Single-process fabrication eliminating the need for multi-step molding or assembly, making the system accessible to non-experts.

### 3. What is the main contribution in the paper that is relevant to your interest?

The paper's most significant contribution to modular soft robotics is the **demonstration that soft robotic functionality can be packaged into discrete, interchangeable modules with standardized mechanical interfaces**.

**Key Relevant Contributions**:

1. **Modular Design Framework**: The authors established design principles for creating soft robotic components that maintain both:
   - Mechanical compliance and deformation capabilities (soft robotics features)
   - Rigid interlocking interfaces (LEGO-compatible connectors)

2. **Hybrid Hard-Soft Integration**: The paper demonstrates successful integration through:
   - Toy robot prototype showing assembly versatility
   - Hybrid gripper combining hard LEGO components with soft actuators
   - Proof that soft and rigid elements can work together in modular systems

3. **Accessibility Through Standardization**: By adopting LEGO's universal interface, the system enables:
   - Rapid reconfiguration without specialized tools or expertise
   - Intuitive assembly process familiar to broad user demographics
   - Potential for combining with existing LEGO ecosystem components

**Relevant Figures** (as described in paper):
- Design parameter optimization charts showing relationship between geometry and bending performance
- Assembly diagrams demonstrating the modular connection mechanism
- Prototype demonstrations of toy robot and gripper applications

### 4. What is the gap in the paper's contributions that you want your project to address?

**Critical Gap: Rigid Connectors in Soft Systems**

While the Soft LEGO system successfully creates modular soft actuators, it relies on **rigid LEGO-compatible connectors** for interfacing between components. This creates several limitations:

1. **Mechanical Compliance Discontinuity**: The hard connectors create stress concentration points where soft and rigid materials meet, potentially leading to:
   - Premature failure at connection interfaces
   - Reduced overall system compliance
   - Limitations on complex deformation patterns

2. **Limited Connector Flexibility**: Rigid connectors cannot:
   - Adapt to misalignment during assembly
   - Accommodate large deformations in connected structures
   - Contribute to the overall actuation or sensing capabilities

3. **Restricted Design Space**: The hard connector requirement constrains:
   - Maximum bending angles near connection points
   - Types of motions achievable in assembled structures
   - Ability to create fully soft, continuously deformable robots

4. **Single Material Interface**: The system doesn't explore soft-to-soft connections, missing opportunities for:
   - Embedded compliance in connector design
   - Shock absorption at connection points
   - Reversible adhesion or self-healing connection mechanisms

**Our Project's Contribution**: We aim to develop **fully soft connectors** that maintain modularity while providing:
- Continuous compliance throughout the assembled structure
- Flexible connections that can accommodate large deformations
- Snap-fit mechanisms made entirely from soft materials
- Potential for self-aligning and self-healing connection interfaces

This addresses the fundamental limitation that while Soft LEGO made the actuators soft, the connections themselves remain rigid, limiting the full potential of soft robotic systems.

---

## Paper 2: Reconfigurable Soft Robots by Building Blocks

### 1. What are the primary questions they asked?

The authors posed the central question: **Can soft robots be designed as modular, reconfigurable systems that can be easily assembled, disassembled, and restructured into different robot morphologies?**

More specifically:
- How can we create soft robotic building blocks that connect both mechanically and electrically in a single snap-fit action?
- Can we develop a systematic design methodology linking component parameters to robot behavior?
- Is it possible to optimize building block selection and arrangement for specific tasks using computational methods?
- Can modular soft robots achieve performance comparable to purpose-built soft robots?

### 2. How did the authors make their soft robotic components?

**Manufacturing Process** (Multi-step fabrication):

**Step 1 - Structural Components**:
- 3D printed linking-caps that serve as the connection interfaces
- Inserted NiTi (Nitinol) rods in four diameter options: 0.31, 0.44, 0.62, and 0.763 mm
- Rods glued into linking-caps to create elastic backbone structure

**Step 2 - Dielectric Elastomer Actuator (DEA) Preparation**:
- Used ELASTOSIL 2030 and VHB 4910 as base materials
- Pre-stretched DEA films with controlled stretch ratios (λ1 values ranging from 1.5 to 2.1)
- Wrapped stretched DEA around the linking-caps with NiTi backbone

**Step 3 - Electrical Integration**:
- Applied carbon paint and carbon grease as electrodes
- Integrated electrical terminals into linking-caps for power delivery
- Covered assembly with ultrathin plastic protective sheets

**Materials Used**:
- **Actuators**: ELASTOSIL 2030, VHB 4910 (dielectric elastomers)
- **Backbone**: NiTi (shape memory alloy) rods
- **Connectors**: 3D-printed linking-caps (material not specified)
- **Electrodes**: Carbon-based conductive materials

**Key Innovation**: The linking-caps feature **snap-fit connectors that simultaneously establish mechanical and electrical connections**, eliminating separate wiring needs.

**Module Specifications**:
- Individual building block weight: 0.9-1.1 grams
- Highly lightweight and reconfigurable
- Can rotate relative to each other (angle ϕ) to create 2D and 3D structures

### 3. What is the main contribution in the paper that is relevant to your interest?

The paper's groundbreaking contribution is the **first demonstration of truly reconfigurable soft robots through snap-together modular building blocks with integrated mechanical-electrical connections**.

**Key Relevant Contributions**:

1. **Dual-Function Snap-Fit Connectors**:
   - Novel connector design that simultaneously locks components mechanically AND establishes electrical contacts
   - Enables tool-free assembly and disassembly
   - Eliminates complex wiring between modules
   - **Critical relevance**: Demonstrates feasibility of sophisticated functionality in connector design

2. **Parametric Design Framework**:
   - Established quantitative relationships between design parameters and performance:
     - DEA stretch ratio (λ1) → actuation strain
     - NiTi rod diameter → bending stiffness
     - Rod length → workspace range
   - Used finite element modeling to predict building block behavior
   - Enables systematic design rather than trial-and-error

3. **Computational Optimization for Assembly**:
   - Developed particle swarm optimization (PSO) algorithm to select optimal building block combinations
   - Can automatically determine best configuration for desired robot shape/task
   - Demonstrated with robotic finger and continuum robot examples

4. **Demonstrated Reconfigurability**:
   - Same building blocks reconfigured into:
     - Robotic fingers for grasping
     - Continuum robots for reaching tasks
     - Various 2D and 3D configurations
   - Proves concept of "universal" soft robotic building blocks

**Relevant Figures** (as described):
- **Figure 1**: Four key building block elements (DEA actuator, elastic backbone rods, linking-caps with snap-fits, electrical terminals)
- **Figure 2**: Manufacturing process flow and assembly sequence
- **Figures showing performance**: Bending angle vs. voltage, workspace analysis, reconfiguration examples

### 4. What is the gap in the paper's contributions that you want your project to address?

**Major Gap: Semi-Rigid Connector Design**

While this paper represents a significant advance in modular soft robotics, the linking-caps (connectors) appear to be **3D-printed rigid or semi-rigid structures**. This creates several limitations for our soft LEGO concept:

1. **Connector Compliance Mismatch**:
   - Hard linking-caps create discrete rigid nodes in otherwise soft structure
   - Stress concentrations at DEA-cap interface during large deformations
   - Limited ability for the connection itself to contribute to actuation or compliance
   - Potential failure points during repeated assembly/disassembly cycles

2. **Constrained Deformation Modes**:
   - Rigid connectors restrict the types of deformations possible
   - Building blocks can bend between caps but not at connection points
   - Limits continuous curvature and "worm-like" motions
   - Cannot achieve certain bio-inspired morphologies requiring distributed compliance

3. **Single Actuation Mechanism**:
   - DEA actuation only; connectors are passive
   - Missed opportunity for connectors to provide additional functionality:
     - Shape-changing connections
     - Variable stiffness joints
     - Sensing capabilities at connection points

4. **Assembly Precision Requirements**:
   - Snap-fit mechanisms typically require:
     - Precise alignment during insertion
     - Specific insertion force/direction
     - May be difficult with fully soft, deformable components
   - Paper doesn't address how to maintain reliable connections with compliant materials

5. **Limited Connector Versatility**:
   - Appears to use single connector design
   - Doesn't explore different connection types (rotational, linear, universal joints)
   - All connections seem equivalent rather than task-specific

**Our Project's Contribution**:

We will address these gaps by developing **fully soft, compliant connectors** with the following features:

1. **Continuous Material Compliance**: Eliminate rigid nodes by using soft materials throughout, including connectors
2. **Active Connector Functionality**: Explore connectors that can change stiffness, sense forces, or contribute to actuation
3. **Self-Aligning Soft Snap-Fits**: Design soft interlocking mechanisms that accommodate misalignment and provide tactile feedback
4. **Diverse Connector Library**: Create multiple connector types (flexible hinge, universal joint, rigid-when-needed) all made from soft materials
5. **Integrated Sensing**: Embed simple sensing (like conductive soft materials) to detect connection status

**Key Innovation We're Adding**: While Atia et al. made the *actuators* soft and modular, we're making the *connectors* soft and functional, enabling truly continuous soft robotic systems that maintain full modularity.

---

## Paper 3: SoftSnap: Rapid Prototyping of Untethered Soft Robots Using Snap-Together Modules

### 1. What are the primary questions they asked?

The authors addressed: **How can we enable rapid prototyping and reconfiguration of untethered soft robots through modular snap-together components?**

Specific research questions:
- Can we create a modular system that integrates computation, actuation, and structure in snap-together units?
- How can we predict and design the deformation behavior of cable-driven soft structures?
- Can computational tools enable inverse design (specifying desired shape → determining cable routing)?
- Is it possible to create diverse robot morphologies (starfish, snake, gripper) from identical modules?

### 2. How did the authors make their soft robotic components?

**Manufacturing Technologies**:
- Fused Deposition Modeling (FDM) 3D printing for soft structures
- Resin 3D printing for rigid components

**Component Architecture**:

**1. Passive Skeleton (Soft Structure)**:
- Material: TPU (Thermoplastic Polyurethane) filament
- Features: Threading holes throughout the structure
- Function: Deforms when cables are pulled through threading patterns
- 3D printed in single monolithic piece

**2. Motor Module (Actuation)**:
- Housing: 3D-printed resin material
- Motor: GA12-N20 (50,000 RPM, 1:100 gear ratio)
- Power: 80130 lithium-ion battery (3.7V, 200mAh, 30C)
- Control: Custom PCB with embedded microcontroller
- Function: Cable winding to create actuation

**3. Snap Connectors**:
- Material: PLA (Polylactic Acid) filament
- Design: Two-directional snap-fit mechanism
- Function: Enable modular reconfiguration of skeleton geometry
- **Key feature**: Allow formation of different structures (linear, square, pentagonal, circular)

**Cable-Driven Actuation Approach**:
- Cables threaded through specific patterns in TPU skeleton
- Motor winds cable to create tension
- Skeleton deforms based on cable routing
- Different threading patterns → different deformation modes

**Module Specifications**:
- Each module contains: computation + actuation + battery + structure
- Untethered operation (no external power or control)
- Snap-together assembly without tools

**Computational Design Tools**:
- Quasi-static finite element simulator to predict deformations
- Inverse design algorithm: input desired curve → outputs threading pattern
- Enables design before physical prototyping

### 3. What is the main contribution in the paper that is relevant to your interest?

This paper makes three critical contributions directly relevant to modular soft robotics with connectors:

**1. Integrated Modular Architecture**

The most significant contribution is demonstrating that **fully functional, autonomous soft robots can be built from identical snap-together modules** that each contain:
- Power source (battery)
- Actuation mechanism (motor + cable)
- Computation (microcontroller)
- Deformable structure (TPU skeleton)

**Relevance**: Proves that complexity can be hidden inside modules while maintaining simple external interfaces (connectors).

**2. Reconfigurable Snap-Fit Connector System**

The two-directional PLA connectors enable:
- **Morphological reconfiguration**: Same modules arranged in different patterns (linear, square, pentagon, ring)
- **Tool-free assembly**: Snap-together without adhesives or fasteners
- **Structural diversity**: Demonstrated 5 distinct robot types:
  - Starfish-like robot (pentagonal arrangement)
  - Brittle star robot (pentagonal with different threading)
  - Snake robot (linear arrangement)
  - 3D gripper (square arrangement)
  - Ring-shaped robot (circular arrangement)

**Relevance**: Shows that connector geometry directly determines robot topology and capabilities.

**3. Computational Design Framework**

**Quasi-static simulator**:
- Predicts deformation based on cable threading patterns
- Computational cost scales as 3^n (n = number of holes)
- Achieves ~6mm RMSE between simulation and experiment

**Inverse design tool**:
- User specifies desired curve
- Algorithm finds optimal threading pattern
- Enables design-before-build workflow

**Relevance**: Demonstrates that modular soft robots need computational tools to manage design complexity—critical for systems with many connection possibilities.

**Demonstrated Performance**:
- Successfully manipulated lightweight objects (small ball, fabric)
- Various locomotion modes (crawling, gripping, shape-changing)
- Autonomous operation without tethers

**Relevant Figures** (as described):
- **Figure 1**: Overview of modular system showing multiple configurations (starfish, brittle star, snake, gripper, ring)
- **Figure 4**: Detailed module design (passive skeleton, motor module, connector design)
- **Figure 5**: Threading pattern comparisons (simulation vs. experiment) showing deformation prediction accuracy

### 4. What is the gap in the paper's contributions that you want your project to address?

**Critical Gaps for Soft Connector Development**:

**1. Rigid PLA Connectors**

The most significant limitation: **connectors are 3D-printed rigid PLA**, creating several problems:

- **Compliance discontinuity**: Hard connection points in soft robot body
- **Stress concentrations**: TPU skeleton deforms but rigid connectors don't, causing strain localization
- **Limited connector participation**: Connectors are purely structural, don't contribute to actuation or sensing
- **Failure risk**: Repeated snap/unsnap cycles may fatigue rigid plastic, especially with soft material mating surfaces

**2. Planar/2D Design Limitation**

Authors explicitly acknowledge: "skeleton design primarily operates in 2D, limiting motion complexity"

- Connectors only enable planar arrangements
- 3D deformations limited to cable-driven bending within plane
- Cannot create true 3D topologies (spherical, helical, branching structures)
- **Our opportunity**: Soft connectors could enable 3D angular connections

**3. Single Connection Type**

System uses one standardized connector design:

- All connections mechanically equivalent
- No variation in stiffness, compliance, or degrees of freedom
- Missed opportunity for specialized connectors:
  - Flexible hinges for specific bending directions
  - Stiff connectors for load-bearing joints
  - Rotational vs. fixed connections

**4. No Connector Functionality Beyond Mechanical**

Connectors are passive structural elements:

- No sensing capabilities (connection status, forces, alignment)
- No actuation contribution
- No variable stiffness or tunable compliance
- Pure mechanical linkage with no "intelligence"

**5. Lightweight Object Limitation**

Authors note system is "suitable only for lightweight object manipulation":

- Limited by cable actuation approach
- Rigid connectors don't help with force transmission
- **Soft connectors opportunity**: Could provide mechanical advantage, shock absorption, or force distribution

**6. Assembly Precision Requirements**

While claimed as "tool-free," rigid snap-fits require:

- Precise alignment during insertion
- Sufficient force for snap engagement
- Risk of damage if misaligned
- **Soft connector advantage**: Could self-align, accommodate errors, provide tactile feedback

**Our Project's Unique Contributions**:

We will address these gaps by developing:

**1. Fully Soft Snap-Fit Connectors**:
- Made from elastomeric materials (not rigid PLA)
- Maintain snap-fit functionality while providing continuous compliance
- Reduce stress concentrations through material compliance

**2. 3D Connection Capabilities**:
- Soft connectors with angular compliance
- Enable out-of-plane connections and true 3D assemblies
- Multiple degrees of freedom per connection

**3. Functional Connector Library**:
- **Compliant hinges**: Preferential bending directions
- **Universal joints**: Multi-axis rotation
- **Variable stiffness**: Soft connectors that can stiffen when needed
- **Sensing-enabled**: Conductive elastomers to detect connection and forces

**4. Self-Aligning Connector Design**:
- Compliance allows automatic alignment during insertion
- Larger tolerances than rigid snap-fits
- Tactile feedback through material deformation

**5. Force Distribution**:
- Soft connectors that can absorb impacts
- Distribute loads across connection area
- Potentially enable manipulation of heavier objects through mechanical compliance

**Key Differentiator**: While SoftSnap made the *body* soft and the *modules* smart, we're making the *connectors* soft and functional, enabling:
- Truly continuous soft robot structures
- Enhanced robustness through compliant connections
- New design possibilities through connector diversity
- Better integration with soft actuator materials

---

## Collective Gap Analysis and Project Contribution

### Underlying and Unifying Feature: Connector Compliance Paradox

Across all three reviewed papers, there emerges a consistent **Mechanics** pattern:

**The Connector Compliance Paradox**: While researchers have successfully created modular soft robotic systems with deformable actuators, all three papers rely on **rigid or semi-rigid connectors** as the interface between soft components. This creates a fundamental mechanical discontinuity:

1. **Soft LEGO (Lee et al., 2018)**: Uses hard LEGO-compatible interlocking bricks as connectors
2. **Reconfigurable Soft Robots (Atia et al., 2022)**: Employs 3D-printed rigid linking-caps with snap-fits
3. **SoftSnap (Zhao et al., 2024)**: Utilizes rigid PLA snap connectors between TPU modules

**Why This Matters (Mechanics Perspective)**:

The rigid-soft interface creates:
- **Stress concentration points** at material boundaries where stiffness changes abruptly
- **Compliance discontinuities** that limit overall system deformation and adaptability
- **Failure-prone interfaces** where repeated loading causes delamination or fracture
- **Restricted design space** where connectors cannot contribute to actuation, sensing, or energy absorption
- **Limited bio-inspired capabilities** since natural soft systems (octopus, caterpillar) have distributed compliance

**The Unifying Gap**: None of the reviewed papers explore **soft-to-soft connections with maintained modularity**.

### Figure of Merit (FoM): Connector Compliance Ratio (CCR)

To quantitatively describe connector compliance in modular soft robotic systems, we propose the **Connector Compliance Ratio (CCR)**:

CCR = (Connector Elastic Modulus) / (Module Elastic Modulus)

**Definition and Interpretation**:

- **CCR = 1**: Connector and module have identical stiffness (ideal continuous compliance)
- **CCR >> 1**: Connector much stiffer than module (current state-of-the-art)
- **CCR < 1**: Connector more compliant than module (specialized compliant joints)

**Quantitative Analysis of Reviewed Literature**:

| Paper | Module Material | Module Modulus (Est.) | Connector Material | Connector Modulus (Est.) | CCR |
|-------|----------------|----------------------|-------------------|------------------------|-----|
| Soft LEGO | Multi-material (soft) | ~1-10 MPa | LEGO ABS plastic | ~2,000 MPa | **200-2000** |
| Reconfigurable Soft Robots | VHB 4910 DEA | ~0.3 MPa | 3D printed plastic | ~1,500 MPa | **~5,000** |
| SoftSnap | TPU filament | ~20 MPa | PLA filament | ~3,500 MPa | **175** |

**Observations**:

All reviewed papers have **CCR >> 1** (ranging from 175 to 5,000), indicating connectors are 2-4 orders of magnitude stiffer than the soft components they connect.

**Our Project's Target**:

We aim to achieve **CCR ≈ 1-10** through:

1. **Material Selection**: Using elastomers (silicone, TPU) for connectors
   - Target connector modulus: 1-20 MPa
   - Matching or slightly exceeding module stiffness for structural integrity

2. **Geometric Compensation**: Designing connector geometry to tune effective stiffness
   - Thicker sections where needed for snap-fit retention
   - Thin, flexible sections for angular compliance

3. **Functional Grading**: Creating connectors with variable stiffness regions
   - Soft exterior for compliance
   - Reinforced core for connection strength

**Additional FoMs We Will Track**:

1. **Connection Strength**: Force required to separate snap-fit connection (target: >5N for handling robustness)
2. **Angular Compliance**: Maximum angular deflection before connector failure (target: >30° in soft connectors vs. <5° in rigid)
3. **Assembly Tolerance**: Misalignment tolerance during insertion (target: ±2mm for soft vs. ±0.2mm for rigid)
4. **Cycle Durability**: Number of snap/unsnap cycles before failure (target: >1000 cycles)

### Project Contribution Summary

**What We're Building**: A library of fully soft, modular connector designs for soft LEGO-like robotic building blocks where:
- Connectors are made from elastomeric materials (silicones, TPUs)
- Snap-fit functionality is achieved through compliant mechanisms
- Connectors provide continuous compliance throughout assembled structures
- Multiple connector types enable different joint behaviors (hinge, universal, stiff)

**How This Fills the Literature Gap**:

1. **Eliminates Compliance Discontinuity** (Mechanics):
   - Achieves CCR ≈ 1-10 instead of 100-5000
   - Continuous mechanical properties throughout robot body
   - Reduced stress concentrations at interfaces

2. **Expands Design Capabilities** (Manufacturing):
   - Demonstrates multi-material 3D printing of functional soft connectors
   - Develops design rules for compliant snap-fit mechanisms
   - Creates manufacturable geometries that balance flexibility and retention force

3. **Enables New Functionalities** (Materials):
   - Explores smart materials for connectors (shape memory polymers, self-healing elastomers)
   - Integrates sensing through conductive soft materials
   - Investigates variable stiffness through material composition

4. **Advances Modular Soft Robotics**:
   - Proves that modularity doesn't require rigid interfaces
   - Demonstrates reconfigurable soft robots with truly continuous compliance
   - Opens new applications requiring impact absorption, adaptive stiffness, or bio-inspired morphologies

**Expected Impact**: By solving the connector compliance paradox, we enable the next generation of modular soft robots that maintain the reconfigurability advantages demonstrated in the literature while achieving the full-body compliance that defines soft robotics. This bridges the gap between modular hard robotics (high reconfigurability, discrete mechanics) and monolithic soft robots (continuous compliance, limited reconfigurability).

---

## Citations

1. Lee, J.-Y., Eom, J., Choi, W.-Y., & Cho, K.-J. (2018). Soft LEGO: Bottom-Up Design Platform for Soft Robotics. In *2018 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)* (pp. 7513-7520). Madrid, Spain. https://doi.org/10.1109/IROS.2018.8593546

2. Atia, M., Takahashi, R., Yoshikawa, Y., Takarada, W., Kikutani, T., & Shimizu, K. (2022). Reconfigurable Soft Robots by Building Blocks. *Advanced Science*, *9*(33), 2203217. https://doi.org/10.1002/advs.202203217

3. Zhao, L., Jiang, Y., She, C.-Y., Chen, M., & Balkcom, D. (2024). SoftSnap: Rapid Prototyping of Untethered Soft Robots Using Snap-Together Modules. *Soft Robotics*. Advance online publication. https://doi.org/10.1089/soro.2024.0170 (Also available as arXiv:2410.19169)
