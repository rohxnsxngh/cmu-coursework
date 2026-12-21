# Step 3: Budget Development and Pricing
## NASA JPL Open Source Rover Project
### 24-691 MechE PM Simulation

---

## Overview

This document provides a comprehensive budget breakdown and pricing strategy for the NASA JPL Open Source Rover project. The analysis includes detailed material costs derived from the actual parts list, labor costs based on our effort estimates, and a competitive pricing strategy designed to maximize profitability while remaining competitive in the simulation.

---

## 1. Material and Parts Cost Analysis

### 1.1 Detailed Assembly-Level Cost Breakdown

Based on the comprehensive parts list and supplier pricing research, the following table presents costs organized by rover assembly:

| Assembly Category | Number of Parts | Total Cost | Notes |
|------------------|----------------|------------|-------|
| **Drive Wheel** | 5 components × 6 wheels | $527.66 | Motors, wheels, mounting hardware |
| **Rocker Bogie** | 15 component types | $411.85 | Servos, structural components, bearings |
| **Body** | 21 component types | $253.67 | Rails, beams, bearings, mounting hardware |
| **Electrical** | 34 component types | $90.80 | Capacitors, resistors, connectors, PCB components |
| **General** | 13 component types | $71.79 | Fasteners, nuts, bolts, washers |
| **Corner** | 2 component types | $45.92 | Rails and channels |
| **Subtotal (Priced Components)** | | **$1,401.69** | |

### 1.2 Additional Required Components (Estimated)

The following components are required but lack specific pricing in the parts list. Cost estimates are based on market research and typical supplier pricing:

| Component Category | Estimated Cost | Justification |
|-------------------|----------------|---------------|
| **Printed Circuit Boards (PCBs)** | $150.00 | Brain Board + Motor Board from JLCPCB (standard PCB fab cost for 2 boards with rush service) |
| **Body Plates (Laser Cut)** | $100.00 | 7 acrylic/polycarbonate plates laser cut (Top Rear, Front Standoff, Top Front, Bottom, 2× Side, Back, Gap Slat) |
| **Controller System** | $45.00 | DXS Transmitter + WS2000 USB Dongle (Spektrum gaming-grade controller) |
| **Standoff Kit** | $35.00 | HELIFOUNER 420-piece M2.5/M3/M4 brass standoff assortment kit |
| **Wiring & Cables** | $75.00 | 18AWG, 20AWG, 22AWG wire; cable sleeves; ribbon cable; XT30, JST, Molex, DuPont connectors; bullet connectors |
| **Threadlocker** | $15.00 | Loctite Blue 242 (6mL) - assembly consumable |
| **Raspberry Pi & Power** | $120.00 | Raspberry Pi 4 (4GB) + microSD card + 18650 battery pack with BMS |
| **Shipping & Handling** | $65.00 | Consolidated shipping from multiple suppliers (goBILDA, DigiKey, JLCPCB, Amazon) |
| **Tax (estimated 8%)** | $145.61 | Sales tax on $1,820.30 of taxable materials |
| **Subtotal (Estimates)** | | **$750.61** | |

### 1.3 Total Material Cost Summary

| Category | Amount |
|----------|--------|
| **Verified Parts (from Excel)** | $1,401.69 |
| **Estimated Components** | $750.61 |
| **Total Materials & Parts** | **$2,152.30** |

---

## 2. Labor Cost Analysis

### 2.1 Effort Distribution

Based on our Step 1 analysis, the project requires the following labor allocation:

| Project Phase | Hours | Notes |
|--------------|-------|-------|
| **Planning** | 24.0 | Project planning, supplier research, documentation |
| **Procurement** | 32.0 | Order placement, vendor coordination, receiving |
| **Assembly** | 150.0 | Mechanical assembly, electrical integration, software setup |
| **Testing** | 32.0 | Functional testing, debugging, validation |
| **Project Kickoff** | 6.0 | Initial team meeting (2 hrs × 3 team members) |
| **Contingency (10%)** | 24.4 | Risk buffer for unforeseen challenges |
| **Total Hours** | **268.4** | |

### 2.2 Labor Rate Structure

Our team composition utilizes a blended rate strategy:

| Resource Level | Hourly Rate | Primary Responsibilities |
|---------------|-------------|-------------------------|
| **Level 3 (Expert)** | $150/hr | Planning, complex assembly oversight, testing validation |
| **Level 2 (Independent)** | $125/hr | Procurement, standard assembly, testing execution |
| **Level 1 (Junior)** | $100/hr | Assembly support, documentation, basic testing |

**Blended Rate Applied:** $125/hr (conservative estimate assuming majority Level 2 work with strategic Level 3 involvement)

### 2.3 Total Labor Cost

| Calculation | Amount |
|-------------|--------|
| **Total Hours** | 268.4 hours |
| **Blended Rate** | $125/hour |
| **Total Labor Cost** | **$33,550.00** |

---

## 3. Total Project Cost

### 3.1 Cost Summary

| Cost Category | Amount | Percentage of Total |
|--------------|--------|---------------------|
| **Labor** | $33,550.00 | 94.0% |
| **Materials & Parts** | $2,152.30 | 6.0% |
| **Total Project Cost** | **$35,702.30** | 100.0% |

### 3.2 Cost Structure Analysis

The cost structure reveals that this is a **labor-intensive project**, with labor representing 94% of total costs. This is typical for complex assembly projects requiring skilled technical work. The relatively low material cost (6%) indicates that profit margins will be primarily driven by labor efficiency and markup strategy.

**Key Insights:**
- High labor component provides opportunity for efficiency gains
- Material costs are fixed and well-controlled
- Contingency buffer (10% of labor) provides risk protection without excessive padding
- Blended rate strategy balances expertise needs with cost control

---

## 4. Pricing Strategy

### 4.1 Markup Approach

To remain competitive while ensuring profitability, we apply differentiated markup rates:

| Component | Cost | Markup Rate | Rationale |
|-----------|------|-------------|-----------|
| **Labor** | $33,550.00 | 20% | Standard industry rate for engineering services; accounts for overhead, benefits, administrative costs |
| **Materials** | $2,152.30 | 10% | Conservative markup reflecting pass-through nature of materials with minimal handling overhead |

### 4.2 Price Calculation

| Component | Cost | Markup | Price |
|-----------|------|--------|-------|
| **Labor** | $33,550.00 | 20% | $40,260.00 |
| **Materials & Parts** | $2,152.30 | 10% | $2,367.53 |
| **Total Project Price** | | | **$42,627.53** |

### 4.3 Profitability Analysis

| Metric | Amount | Calculation |
|--------|--------|-------------|
| **Total Revenue** | $42,627.53 | Price to customer |
| **Total Cost** | $35,702.30 | Labor + Materials |
| **Gross Profit** | **$6,925.23** | Revenue - Cost |
| **Profit Margin** | **19.4%** | (Profit / Cost) × 100 |
| **Markup Percentage** | **19.4%** | (Profit / Cost) × 100 |

---

## 5. Competitive Positioning

### 5.1 Strategic Pricing Considerations

Our pricing strategy of **$42,627.53** is designed to:

1. **Balance Competitiveness with Profitability**
   - Price is based on realistic cost estimates with appropriate contingency
   - 19.4% margin provides healthy profit while remaining competitive
   - Avoids "low-ball" bidding that could compromise quality or create financial risk

2. **Demonstrate Cost Understanding**
   - Detailed material cost research shows due diligence
   - Labor estimates are well-justified and defensible
   - Transparent markup strategy reflects professional pricing practices

3. **Optimize for Simulation Scoring**
   - Target: Top 3 in cost competition (4-8 bonus points potential)
   - Conservative estimates reduce risk of cost overruns
   - Contingency buffer protects against negative scoring for budget overruns

### 5.2 Risk Assessment

| Risk Factor | Impact | Mitigation |
|-------------|--------|------------|
| **Material Price Fluctuation** | Low | Fixed supplier quotes secured during procurement phase |
| **Labor Overrun** | Medium | 10% contingency buffer included; detailed task breakdown reduces estimation error |
| **Supplier Delays** | Low | Multiple suppliers identified; local sourcing prioritized |
| **Scope Creep** | Medium | Clear project boundaries defined; change order process established |

### 5.3 Bonus Opportunity Analysis

**Under-Budget Bonus Potential (Max 10 pts):**
- Target: Complete $5,000+ under budget
- Strategy:
  - Negotiate volume discounts with goBILDA (largest supplier)
  - Optimize labor efficiency through parallel work streams
  - Leverage in-house 3D printing to reduce lead times and costs
- Probability: Medium (requires 14% cost reduction)

**Profit Bonus Potential (Max 10 pts):**
- Current profit: $6,925.23
- Target: $50,000+ profit
- Gap: $43,074.77
- Assessment: **Not achievable without significant price increase that would harm cost competitiveness**
- Strategy: Maintain current pricing; prioritize cost competition bonus instead

---

## 6. Budget Allocation Recommendations

### 6.1 Phase-Level Budget Breakdown

| Phase | Labor Hours | Labor Cost | Materials Cost | Phase Total | % of Budget |
|-------|------------|------------|----------------|-------------|-------------|
| **Planning** | 24.0 | $3,000.00 | $0.00 | $3,000.00 | 8.4% |
| **Procurement** | 32.0 | $4,000.00 | $2,152.30 | $6,152.30 | 17.2% |
| **Assembly** | 150.0 | $18,750.00 | $0.00 | $18,750.00 | 52.5% |
| **Testing** | 32.0 | $4,000.00 | $0.00 | $4,000.00 | 11.2% |
| **Other (Kickoff + Contingency)** | 30.4 | $3,800.00 | $0.00 | $3,800.00 | 10.6% |
| **TOTAL** | **268.4** | **$33,550.00** | **$2,152.30** | **$35,702.30** | **100.0%** |

### 6.2 Cash Flow Projection

| Timing | Expense Category | Amount | Cumulative Cost |
|--------|-----------------|--------|-----------------|
| **Week 1-2 (Planning)** | Labor: Planning | $3,000.00 | $3,000.00 |
| **Week 2-4 (Procurement)** | Labor: Procurement | $4,000.00 | $7,000.00 |
| **Week 2-4 (Procurement)** | Materials: All parts | $2,152.30 | $9,152.30 |
| **Week 4-7.5 (Assembly)** | Labor: Assembly | $18,750.00 | $27,902.30 |
| **Week 6.5-8 (Testing)** | Labor: Testing | $4,000.00 | $31,902.30 |
| **Throughout (Overhead)** | Labor: Kickoff + Contingency | $3,800.00 | $35,702.30 |

**Key Insight:** Largest cash outlay occurs in Week 2-4 with procurement (~$6,150) and during assembly phase (~$18,750). Client billing milestones should be aligned to these cash flow needs.

---

## 7. Cost Control Measures

### 7.1 Budget Monitoring Strategy

1. **Weekly Cost Tracking**
   - Compare actual labor hours vs. budgeted hours by phase
   - Track material costs against purchase orders
   - Calculate earned value metrics (SPI, CPI)

2. **Variance Thresholds**
   - **Yellow Flag:** ±5% variance from budget
   - **Red Flag:** ±10% variance from budget
   - Triggers: Immediate investigation and corrective action plan

3. **Approval Gates**
   - Any unbudgeted expenditure >$100 requires PM approval
   - Material substitutions require technical and cost approval
   - Overtime work requires advance authorization

### 7.2 Cost Optimization Opportunities

| Opportunity | Potential Savings | Implementation |
|-------------|------------------|----------------|
| **Bulk Supplier Discount** | $50-$100 | Consolidate goBILDA order; request project discount |
| **In-House PCB Assembly** | $30-$50 | Solder components in-house vs. JLCPCB assembly service |
| **3D Print Optimization** | $20-$40 | Batch printing, optimize support structures |
| **Local Pickup** | $25-$40 | Eliminate shipping for local suppliers |
| **Total Potential Savings** | **$125-$230** | Requires active cost management |

---

## 8. Pricing Justification and Value Proposition

### 8.1 Customer Value Delivered

For **$42,627.53**, the customer receives:

1. **Complete Functional Rover**
   - Fully assembled NASA JPL-spec open source rover
   - 6-wheel rocker-bogie suspension system
   - Autonomous navigation capability via Raspberry Pi
   - Remote control operation

2. **Professional Project Execution**
   - Experienced team with appropriate skill levels
   - Comprehensive testing and validation
   - Quality documentation and assembly records
   - 8-week delivery timeline (competitive)

3. **Risk Mitigation**
   - Built-in contingency for unexpected challenges
   - Quality assurance processes
   - Warranty and support considerations

### 8.2 Competitive Benchmark

| Competitor Scenario | Estimated Price Range | Our Position |
|--------------------|----------------------|--------------|
| **Low-bid competitors** | $35,000 - $40,000 | Higher (we prioritize quality and realistic estimates) |
| **Mid-range competitors** | $40,000 - $45,000 | **Competitive** (within range) |
| **Premium competitors** | $45,000 - $55,000 | Lower (we offer efficiency advantage) |

**Our Sweet Spot:** Mid-range pricing with high-quality execution and realistic cost control

---

## 9. Conclusion and Recommendations

### 9.1 Final Pricing Recommendation

**Proposed Project Price: $42,627.53**

This price represents:
- **19.4% profit margin** (healthy but not excessive)
- **Competitive positioning** for cost-based scoring
- **Realistic cost estimates** with appropriate contingency
- **Low risk of budget overrun** (protects against negative scoring)

### 9.2 Strategic Priorities

1. **Cost Competition Focus**
   - Our pricing targets Top 3 placement (4-8 bonus points)
   - More achievable than profit bonus (requires unrealistic pricing)
   - Supports overall project success objectives

2. **Cost Control Discipline**
   - Implement weekly tracking and variance analysis
   - Pursue identified cost optimization opportunities ($125-$230 savings)
   - Protect contingency buffer for true emergencies only

3. **Schedule-Cost Synergy**
   - Maintain aggressive 8-week schedule (schedule competition bonus)
   - Efficient execution reduces labor costs (supports cost competition)
   - Parallel work streams optimize resource utilization

### 9.3 Success Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| **Final Cost** | ≤$35,702.30 | Actual cost tracking |
| **Cost Variance** | Within ±5% | Weekly EVM analysis |
| **Profit Achieved** | ≥$6,925.23 | Revenue - Cost |
| **Cost Competition Rank** | Top 3 | Simulation leaderboard |

---

## Appendix A: Detailed Material Cost Breakdown

### Drive Wheel Assembly ($527.66)

| Part | Unit Cost | Quantity | Total |
|------|-----------|----------|-------|
| Wasteland Wheel (144mm) | $24.99 | 6 | $149.94 |
| Clamping Mount | $6.99 | 6 | $41.94 |
| Yellow Jacket Gear Motor (26.9:1) | $42.99 | 6 | $257.94 |
| Hyper Hub (8mm REX bore) | $7.99 | 6 | $47.94 |
| 2 Hole U-Channel (72mm) | $4.99 | 6 | $29.94 |
| **Drive Wheel Subtotal** | | | **$527.66** |

### Rocker Bogie Assembly ($411.85)

| Part | Unit Cost | Quantity | Total |
|------|-----------|----------|-------|
| ServoBlock (25T Spline) | $29.99 | 4 | $119.96 |
| Dual Mode Servo (25-2 Torque) | $31.99 | 4 | $127.96 |
| Various structural components | — | — | $163.93 |
| **Rocker Bogie Subtotal** | | | **$411.85** |

### Body Assembly ($253.67)

| Part | Unit Cost | Quantity | Total |
|------|-----------|----------|-------|
| Pillow Block (32mm bore) | $12.99 | 4 | $51.96 |
| Square Beam (29 hole) | $5.09 | 7 | $35.63 |
| Square Beam (41 hole) | $6.99 | 4 | $27.96 |
| Square Beam (12 hole) | $2.99 | 8 | $23.92 |
| Various mounting hardware | — | — | $114.20 |
| **Body Subtotal** | | | **$253.67** |

### Corner Assembly ($45.92)

| Part | Unit Cost | Quantity | Total |
|------|-----------|----------|-------|
| goRAIL (144mm) | $5.49 | 4 | $21.96 |
| Low-Side U-Channel (120mm) | $5.99 | 4 | $23.96 |
| **Corner Subtotal** | | | **$45.92** |

### Electrical Components ($90.80)

| Category | Quantity | Total |
|----------|----------|-------|
| Capacitors (4 types) | 50 units | $9.49 |
| Diodes (2 types) | 12 units | $4.94 |
| Connectors (12 types) | Various | $35.43 |
| Transistors | 10 units | $2.85 |
| Resistors (8 types) | 95 units | $4.61 |
| Switches/LED/Regulators | Various | $22.87 |
| Terminal blocks | Various | $10.61 |
| **Electrical Subtotal** | | **$90.80** |

### General Hardware ($71.79)

| Part | Unit Cost | Quantity | Total |
|------|-----------|----------|-------|
| Hurricane Nuts (25pk) | $9.99 | 1 | $9.99 |
| M4 Screws (6 types) | Various | Various | $42.87 |
| M4 Washers/Nuts/Locknuts | Various | 3 packs | $7.47 |
| Wire Grommets | $1.99 | 1 | $1.99 |
| **General Hardware Subtotal** | | | **$71.79** |

---

## Appendix B: Estimation Assumptions

1. **Labor Rate Assumption:** Blended $125/hr based on Level 2-dominant team composition with strategic Level 3 support
2. **Material Pricing:** Based on current supplier quotes (goBILDA, DigiKey, JLCPCB, Amazon) as of simulation date
3. **Shipping:** Assumes consolidated orders where possible; express shipping where needed for schedule
4. **Tax Rate:** 8% sales tax applied to material purchases (location-dependent)
5. **Contingency:** 10% of labor hours reserved for unforeseen challenges (industry standard)
6. **Markup Rates:** Labor 20%, Materials 10% (industry-standard for engineering services)

---
