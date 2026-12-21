---
marp: true
theme: default
paginate: true
backgroundColor: #ffffff
style: |
  section {
    font-family: 'Segoe UI', 'Arial', sans-serif;
    font-size: 22px;
    padding: 35px 55px;
    background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
  }
  h1 {
    color: #1e3a8a;
    font-size: 40px;
    font-weight: bold;
    margin-bottom: 0.6rem;
    margin-top: 0;
    padding-bottom: 0.3rem;
    border-bottom: 3px solid #3b82f6;
    text-shadow: 1px 1px 2px rgba(0,0,0,0.05);
  }
  h2 {
    color: #1e40af;
    font-size: 30px;
    margin: 0.4rem 0;
    font-weight: 600;
  }
  h3 {
    color: #2563eb;
    font-size: 24px;
    margin: 0.3rem 0 0.2rem 0;
    font-weight: 600;
  }
  .columns {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 1.2rem;
  }
  .highlight {
    background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%);
    padding: 0.4rem 0.7rem;
    border-left: 5px solid #f59e0b;
    border-radius: 4px;
    margin: 0.4rem 0;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    font-size: 20px;
  }
  .success {
    color: #059669;
    font-weight: bold;
  }
  .danger {
    color: #dc2626;
    font-weight: bold;
  }
  .info {
    color: #2563eb;
    font-weight: 600;
  }
  .small {
    font-size: 19px;
  }
  .smaller {
    font-size: 17px;
  }
  .tiny {
    font-size: 15px;
  }
  img {
    max-height: 300px;
    display: block;
    margin: 0.4rem auto;
    border-radius: 8px;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
  }
  table {
    font-size: 16px;
    margin: 0.4rem 0;
    border-collapse: collapse;
    width: 100%;
  }
  table th {
    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
    color: white;
    padding: 0.4rem 0.5rem;
    font-size: 15px;
  }
  table td {
    padding: 0.3rem 0.5rem;
    border-bottom: 1px solid #e5e7eb;
  }
  table tr:nth-child(even) {
    background-color: #f9fafb;
  }
  code {
    font-size: 15px;
  }
  ul {
    margin: 0.2rem 0;
    padding-left: 1.3rem;
  }
  li {
    margin: 0.15rem 0;
    line-height: 1.25;
  }
  p {
    margin: 0.25rem 0;
    line-height: 1.35;
  }
  .compact {
    line-height: 1.15;
  }
  .compact li {
    margin: 0.1rem 0;
  }
  .compact p {
    margin: 0.2rem 0;
  }
  .box {
    background: #f1f5f9;
    border: 2px solid #cbd5e1;
    border-radius: 6px;
    padding: 0.5rem;
    margin: 0.3rem 0;
  }
  strong {
    color: #1e40af;
  }
  footer {
    font-size: 14px;
    color: #64748b;
  }
---

<!-- Slide 1: Title -->
# CausalAF: Causal Autoregressive Flow for Safety-Critical Driving Scenario Generation

<div class="smaller">

**Wenhao Ding¹, Haohong Lin¹, Bo Li², Ding Zhao¹**

¹Carnegie Mellon University
²University of Illinois at Urbana-Champaign

**CoRL 2022** | arXiv:2110.13939v3

</div>

---

<!-- Slide 2: The Problem -->
# The Problem: Testing Autonomous Vehicles

<div class="tiny compact">

<div class="columns">

<div>

### Challenges
- AVs need rigorous safety testing
- Safety-critical scenarios: <span class="danger">extremely rare</span>
- Millions of hours to collect
- Example: Child chasing ball

</div>

<div>

### The Gap
- **Normal**: Millions of miles ✓
- **Critical**: Rare, hard to get ❌
- Crucial for safety validation

</div>

</div>

<div class="highlight">

**How do we test AVs on rare but safety-critical scenarios?**

</div>

</div>

---

<!-- Slide 3: Current Approaches & Limitations -->
# Current Approaches Fall Short

<div class="tiny compact">

<div class="columns">

<div>

### Existing Methods
- Deep Generative Models
  - VAEs, GANs, Flows
- Optimization-based
  - Adversarial search

</div>

<div>

### ❌ The Problem
- Learn **CORRELATIONS**
- Don't understand **WHY**
- Inefficient generation
- Unrealistic scenarios

</div>

</div>

<div class="highlight">

**Key Insight**: Need CAUSATION, not just correlation

</div>

</div>

---

<!-- Slide 4: The Causal Insight -->
# Understanding Causality in Traffic

*Blocked View Scenario Example: see Figure 1 of [the paper](https://arxiv.org/abs/2110.13939v3).*

<div class="tiny compact">

<div class="columns">

<div>

### Blocked View Scenario
**B** blocks view between **A** (autonomous) & **C** (pedestrian)

**Causal Chain:**
B blocks view → A can't see C → Late brake → Collision

</div>

<div>

### Correlation vs Causation

**Correlation**: Memorize "B & C here → collision"

**Causation**: Understand WHY mechanism works

</div>

</div>

</div>

---

<!-- Slide 5: Main Contribution - CausalAF -->
# Introducing CausalAF

<div class="tiny compact">

First framework integrating **structural causality** into generative models

*CausalAF Pipeline: see Figure 1 of [the paper](https://arxiv.org/abs/2110.13939v3).*

<div class="columns">

<div>

### Key Innovations
**1. Behavioral Graphs (G^B)**
- Nodes = objects
- Edges = interactions

**2. Causal Masks**
- **COM**: Causes before effects
- **CVM**: Filter irrelevant info

</div>

<div>

### Pipeline
**G^C** → **G^B** → **τ**

Causal Graph → Behavioral Graph → Scenario

</div>

</div>

</div>

---

<!-- Slide 6: Behavioral Graphs (G^B) -->
# Behavioral Graphs: Representing Scenarios

*Behavioral Graph Examples: see Figure 2 of [the paper](https://arxiv.org/abs/2110.13939v3).*

<div class="tiny compact">

<div class="columns">

<div>

### Definition: **G^B = (V^B, E^B)**

**V^B** (Nodes): Objects
- Vehicle, Pedestrian, Traffic Light, Static

**E^B** (Edges): Interactions
- Relative position [x, y]
- Velocity [vx, vy]

</div>

<div>

### Example
- **A**: Autonomous Vehicle
- **B**: Static Vehicle
- **C**: Pedestrian

Edges: B→A, C→A, A→A

### Method
Autoregressive flows generate sequentially

</div>

</div>

</div>

---

<!-- Slide 7: Causal Graphs (G^C) -->
# Causal Graphs: Encoding Domain Knowledge

*Three Traffic Scenarios with Causal Graphs: see Figure 3 and Table 1 of [the paper](https://arxiv.org/abs/2110.13939v3).*

<div class="tiny compact">

<div class="columns">

<div>

### **G^C = (V^C, E^C)**
Directed Acyclic Graph (DAG)

- Encodes cause-and-effect
- Expert knowledge
- Edge i → j: "i causes j"

</div>

<div>

### Three Scenarios
1. **Intersection**: Traffic light → vehicles
2. **Crossing**: Block view → collision
3. **Highway**: Lane change → collision

</div>

</div>

<div class="highlight">

**Causal graph guides generation**

</div>

</div>

---

<!-- Slide 8: The Magic - Causal Masks -->
# Causal Masks: Enforcing Causality

<div class="tiny compact">

<div class="columns">

<div>

### 1. Causal Order Masks (COM)
**Ensures causes before effects**

- Priority queue: generate nodes only if parents exist
- ✓ Traffic Light → Vehicles → Collision
- ❌ Collision → Vehicles

</div>

<div>

### 2. Causal Visibility Masks (CVM)
**Removes irrelevant information**

- Masks non-parent nodes
- Only causal parents influence generation
- Example: B ∉ Parents(C) → B masked

</div>

</div>

<div class="highlight">

**Analogy**: Recipe - need ingredients before cooking, use only relevant ingredients

</div>

</div>

---

<!-- Slide 9: Generation Process -->
# How CausalAF Generates Scenarios

*Step-by-Step Generation Process: see Figure 2 of [the paper](https://arxiv.org/abs/2110.13939v3).*

<div class="tiny compact">

<div class="columns">

<div>

### Generation Steps
1. Apply **COM** → valid nodes
2. **Generate node** → update queue
3. Apply **CVM** → mask non-parents
4. **Generate edges** to parents only
5. **Repeat** → execute in simulator

</div>

<div>

### Optimization
**REINFORCE** to maximize collision probability

**Objective**: **L_g(τ) = 𝟙(D(τ) < ε)**

where D(τ) = minimal distance

</div>

</div>

</div>

---

<!-- Slide 10: Experimental Setup -->
# Three Safety-Critical Scenarios

<div class="tiny compact">

| Scenario | Description | Causal Structure |
|----------|-------------|------------------|
| **Intersection** | Traffic light turns yellow→red, risk runs red | T → A, T → R; A + R → C |
| **Crossing** | Static blocks view, pedestrian crosses | S → A; A + P → C |
| **Highway** | Static forces lane change | S → A; A + R → C |

<div class="columns">

<div>

### Implementation
- 2D simulator, realistic dynamics
- LiDAR sensors
- 500 episodes, batch 128

</div>

<div>

### Baselines
**L2C**, **MMG**, **SAC**, **STRIVE**, **Baseline**, **Baseline+COM**

</div>

</div>

</div>

---

<!-- Slide 11: Results - Performance -->
# Outstanding Performance

<div class="tiny compact">

| Method | Intersection | Crossing | Highway |
|--------|--------------|----------|---------|
| L2C | 63±28% | 69±41% | 85±10% |
| STRIVE | 64±12% | 55±10% | 67±16% |
| Baseline+COM | 69±52% | 57±48% | 88±04% |
| <span class="success">**CausalAF**</span> | <span class="success">**98±01%**</span> | <span class="success">**83±13%**</span> | <span class="success">**91±06%**</span> |

</div>

<div class="tiny compact">
<div class="columns">

<div>

**Key Findings:**
- <span class="success">35% improvement</span>
- COM & CVM both essential

</div>

<div>

- <span class="success">Lower variance</span>
- Stable training

</div>

</div>
</div>

---

<!-- Slide 12: Results - Training Efficiency -->
# Much More Efficient Learning

*Training Curves Comparison: see Figures 4 and 5 of [the paper](https://arxiv.org/abs/2110.13939v3).*

<div class="tiny compact">

<div class="columns">

<div>

### Why Faster?
- Reduces search space
- Focuses on relevant variables
- Avoids unrealistic scenarios

</div>

<div>

- Faster convergence
- Lower variance
- More stable

**Result**: <span class="success">Fewer resources needed</span>

</div>

</div>

<div class="highlight">

**Causal structure = strong inductive bias**

</div>

</div>

---

<!-- Slide 13: Why Causality Helps -->
# Ablation: The Value of Causal Structure

*Ablation Study with Irrelevant Vehicles: see Figures 4 and 5 of [the paper](https://arxiv.org/abs/2110.13939v3).*

<div class="tiny compact">

<div class="columns">

<div>

### Experiment
Add irrelevant vehicles
(1, 3, 6, 11, 16)
- No causal influence
- Test performance

**Results:**
Baseline: <span class="danger">degrades</span>
CausalAF: <span class="success">stable</span>

</div>

<div>

<div class="highlight">

**CVM successfully filters irrelevant info**

</div>

**Implication:**
Scales to complex scenarios with many objects

</div>

</div>

</div>

---

<!-- Slide 14: Real-World Impact -->
# Improving Autonomous Driving Robustness

*Example Generated Scenarios: see Figure 6 of [the paper](https://arxiv.org/abs/2110.13939v3).*

<div class="tiny compact">

| Algo | Training | Normal | L2C | MMG | CausalAF |
|------|----------|--------|-----|-----|----------|
| SAC | Normal | 5 | 57 | 64 | <span class="danger">**91**</span> |
| SAC | <span class="success">CausalAF</span> | <span class="success">1</span> | <span class="success">3</span> | <span class="success">4</span> | <span class="success">**8**</span> |
| MBRL | Normal | 4 | 78 | 74 | <span class="danger">**98**</span> |
| MBRL | <span class="success">CausalAF</span> | <span class="success">0</span> | <span class="success">1</span> | <span class="success">1</span> | <span class="success">**7**</span> |

</div>

<div class="highlight tiny">

**Key Finding**: Training on CausalAF → <span class="success">10x more robust</span>

</div>

---

<!-- Slide 15: Key Takeaways -->
# Summary: Why CausalAF Matters

<div class="tiny compact">

<div class="columns">

<div>

### Main Contributions

✅ First causal generative model
✅ COM + CVM masks
✅ 98% vs 63% collision

</div>

<div>

✅ Efficient learning
✅ 10x robustness
✅ Interpretable (WHY)

</div>

</div>

<div class="highlight">

**Causality as prior knowledge improves generative modeling**

</div>

</div>

---

<!-- Slide 16: Limitations & Future Directions -->
# Limitations & Future Work

<div class="tiny compact">

<div class="columns">

<div>

### Current Limitations

❌ Manual causal graphs
❌ 2D simulation only
❌ Simple structures

</div>

<div>

### Future Directions

🔮 Automatic causal discovery
🔮 Real-world validation (3D)
🔮 Beyond AVs: robotics, medical AI

</div>

</div>

### Broader Impact
**Bridging causal inference and deep learning**

</div>

---

<!-- Slide 17: Conclusion -->
# Conclusion

<div class="tiny compact">

<div class="highlight">

**CausalAF: Causality is a powerful prior for safety-critical scenarios**

</div>

<div class="columns">

<div>

### Impact
- **Theoretical**: Causal + deep learning
- **Practical**: Testing tool
- **Efficiency**: Fewer resources
- **Safety**: More robust systems

</div>

<div>

### The Big Picture
Understanding **WHY** (not just WHAT):
- Efficient generation
- Realistic test cases
- Safer autonomous systems

</div>

</div>

</div>

---

<!-- Slide 18: Discussion Questions -->
# Discussion: Key Questions to Consider

<div class="tiny compact">

### 1. Causation vs. Correlation: The Fundamental Shift

<div class="box">

- **Why** is learning causal relationships more powerful than learning correlations for safety-critical scenario generation?
- How do **COM and CVM** operationalize causal reasoning in a neural network?
- What happens when we add irrelevant objects? Why does causality help with scalability?

</div>

### 2. Technical Innovation and Trade-offs

<div class="box">

- What are the **advantages and limitations** of requiring manual causal graph specification?
- How does **autoregressive generation** with causal masks ensure both efficiency and realism?
- Could wrong causal assumptions lead to problematic scenarios?

</div>

### 3. Real-World Impact and Future Directions

<div class="box">

- Why does training on CausalAF scenarios improve robustness **10x**?
- How can we extend from **2D simulation to real-world** deployment?
- What other **safety-critical domains** (robotics, medical AI) could benefit from this approach?

</div>

</div>

---

# Thank You!

**Questions?**

**Paper**: arXiv:2110.13939v3
**Code**: Check paper for links

