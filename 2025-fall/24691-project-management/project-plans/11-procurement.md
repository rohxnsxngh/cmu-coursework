# Project Plan 11 - Procurement Management
**24-691 MechE PM**
**Rohan Singh**

---

## 1. Make or Buy Decision

| Component | Decision | Rationale |
|-----------|----------|-----------|
| Drive Wheels & Motors | **Buy** | Specialized components requiring precision manufacturing; cost-effective from suppliers |
| Structural Components (aluminum extrusions, brackets) | **Buy** | Standard parts readily available; faster than in-house fabrication |
| Corner Assembly Hardware | **Buy** | COTS parts with consistent quality and immediate availability |
| Rocker Bogie Servos | **Buy** | Technical complexity requires certified manufacturer |
| Body Rails & Channels | **Buy** | McMaster-Carr standard components with tight tolerances |
| Electrical Components (capacitors, diodes, connectors) | **Buy** | Standard electronic components; bulk pricing available |
| PCBs | **Buy** | Professional fabrication ensures quality and reliability |
| Body Plates | **Make** | Custom laser-cut parts; in-house control for design iterations |
| 3D Printed Parts | **Make** | Complex geometries require in-house prototyping and iteration |
| Standoff Kit | **Buy** | Standard hardware; no value in custom manufacturing |
| Wiring & Cables | **Buy** | Pre-terminated cables reduce assembly errors |
| Raspberry Pi & Battery | **Buy** | Commercial off-the-shelf components |
| Assembly & Integration | **Make** | Core competency; maintains quality control |

**Summary:** Buy 10 component categories, Make 3 component categories. Strategy optimizes cost, schedule, and quality by purchasing standard/complex components while making custom parts requiring iteration.

---

## 2. Supplier Identification

### Drive System Components

| Part | Supplier | Price | Lead Time | Notes |
|------|----------|-------|-----------|-------|
| Drive Wheels (6x) | ServoCity | $450 | 3-5 days | Heavy-duty rover wheels with hub adapters |
| Gearmotors (6x) | Pololu Robotics | $180 | 2-3 days | 12V DC motors with encoders |

### Structural Components

| Part | Supplier | Price | Lead Time | Notes |
|------|----------|-------|-----------|-------|
| Aluminum Extrusions | McMaster-Carr | $120 | 1-2 days | T-slot extrusions, various lengths |
| Corner Brackets & Hardware | McMaster-Carr | $85 | 1-2 days | Stainless steel fasteners |
| Body Rails | 8020 Inc. | $95 | 3-4 days | Modular framing system |

### Electronic Components

| Part | Supplier | Price | Lead Time | Notes |
|------|----------|-------|-----------|-------|
| Capacitors & Diodes | Digi-Key | $45 | 2-3 days | Bulk electronic components |
| Connectors & Terminals | Digi-Key | $55 | 2-3 days | JST connectors, terminal blocks |
| Wiring Kit | Amazon | $40 | 1-2 days | Pre-cut wire assortment |

### Computing & Control

| Part | Supplier | Price | Lead Time | Notes |
|------|----------|-------|-----------|-------|
| Raspberry Pi 4 (4GB) | Adafruit | $75 | 1-2 days | Primary computing unit |
| Battery Pack (12V LiPo) | HobbyKing | $45 | 3-5 days | 5000mAh capacity |
| Gamepad Controller | Amazon | $45 | 1-2 days | Logitech F310 |

### Custom Fabrication

| Part | Supplier | Price | Lead Time | Notes |
|------|----------|-------|-----------|-------|
| PCB Fabrication | OSH Park | $150 | 7-10 days | 2-layer custom PCBs (3 boards) |
| Body Plates (Laser Cut) | In-House (CMU TechSpark) | $100 | 2-3 days | Acrylic/aluminum plates |
| 3D Printed Parts | In-House (Ultimaker S5) | $80 | 2-4 days | PLA/PETG structural components |

### Hardware & Consumables

| Part | Supplier | Price | Lead Time | Notes |
|------|----------|-------|-----------|-------|
| Standoff Kit | Amazon | $35 | 1-2 days | M3/M4 standoffs and screws |
| Threadlocker (Loctite 243) | McMaster-Carr | $15 | 1-2 days | Medium-strength adhesive |
| Bearings | VXB Bearings | $65 | 2-3 days | Sealed ball bearings for pivot points |

**Total Material Cost:** $1,990

---

## 3. Supplier Evaluation and Selection

### Evaluation Criteria

| Criterion | Weight | Description |
|-----------|--------|-------------|
| **Price** | 25% | Total cost including shipping and handling |
| **Schedule/Lead Time** | 30% | Delivery time to meet project critical path |
| **Technical Capability** | 20% | Quality certifications, specifications met |
| **Reliability/Experience** | 15% | Track record, reviews, return policy |
| **Convenience** | 10% | Ordering process, shipping options, customer service |

### Supplier Selection Matrix

| Supplier | Price Score (25%) | Schedule Score (30%) | Technical Score (20%) | Reliability Score (15%) | Convenience Score (10%) | **Total Score** | **Selected** |
|----------|-------------------|----------------------|-----------------------|-------------------------|-------------------------|-----------------|--------------|
| **McMaster-Carr** | 20/25 | 30/30 | 20/20 | 15/15 | 10/10 | **95/100** | ✓ Structural |
| **Digi-Key** | 22/25 | 27/30 | 20/20 | 15/15 | 10/10 | **94/100** | ✓ Electronics |
| **ServoCity** | 18/25 | 27/30 | 20/20 | 14/15 | 9/10 | **88/100** | ✓ Drive System |
| **OSH Park** | 20/25 | 20/30 | 20/20 | 15/15 | 9/10 | **84/100** | ✓ PCBs |
| **Adafruit** | 19/25 | 28/30 | 19/20 | 15/15 | 10/10 | **91/100** | ✓ Computing |
| **In-House** | 25/25 | 25/30 | 18/20 | 15/15 | 10/10 | **93/100** | ✓ Custom Parts |

### Preferred Supplier Summary

1. **McMaster-Carr** - Primary supplier for all structural components and hardware
   - Rationale: Industry-leading delivery speed, comprehensive catalog, technical documentation

2. **Digi-Key** - Primary supplier for electronic components
   - Rationale: Vast inventory, same-day shipping, technical support, no minimum order

3. **ServoCity** - Drive system components (wheels, motors)
   - Rationale: Robotics-specific products, proven rover applications, technical expertise

4. **OSH Park** - PCB fabrication
   - Rationale: Quality 2-layer boards, community-trusted, reasonable lead times

5. **Adafruit** - Computing and control systems
   - Rationale: Raspberry Pi expertise, educational support, reliable inventory

6. **In-House Fabrication** - Custom 3D printed parts and laser-cut plates
   - Rationale: Design iteration flexibility, cost control, immediate feedback

**Backup Suppliers Identified:** Amazon (general hardware), Pololu (motors), HobbyKing (batteries), local hardware stores (emergency procurement)

---

## 4. Financing

### Payment Schedule and Terms

| Payment Phase | Timing | Amount | Payment Terms | Components |
|---------------|--------|--------|---------------|------------|
| **Phase 1: Initial Procurement** | Week 2 | $950 (47.7%) | Payment upon order placement | Long lead-time items: PCBs ($150), Drive wheels ($450), Motors ($180), Battery ($45), Raspberry Pi ($75), Structural components ($50) |
| **Phase 2: Standard Components** | Week 3 | $740 (37.2%) | Payment upon order placement | Electronics ($100), Aluminum extrusions ($120), Brackets ($85), Body rails ($95), Wiring ($40), Bearings ($65), Controllers ($45), Standoffs ($35), Threadlocker ($15), Connectors ($55), Misc hardware ($85) |
| **Phase 3: Custom Fabrication** | Week 3-4 | $180 (9.0%) | 50% deposit, 50% upon completion | 3D printed parts ($80), Laser-cut body plates ($100) |
| **Phase 4: Contingency/Rework** | As needed | $120 (6.0%) | Payment upon order | Emergency procurement, replacement parts, additional hardware |

### Disbursement Details

**Week 2 Disbursements:**
- OSH Park PCBs: $150 - Full payment upfront (standard policy)
- ServoCity wheels/motors: $630 - Credit card upon order
- Adafruit Raspberry Pi: $75 - PayPal upon order
- HobbyKing battery: $45 - Prepaid (international supplier)
- McMaster-Carr structural: $50 - Net 30 terms (corporate account)

**Week 3 Disbursements:**
- Digi-Key electronics: $155 - Credit card upon order
- McMaster-Carr bulk order: $300 - Net 30 terms
- Amazon hardware: $120 - Payment upon order
- VXB Bearings: $65 - Credit card upon order
- In-house fabrication deposit: $90 (50% of $180) - Internal transfer

**Week 4 Disbursements:**
- In-house fabrication completion: $90 (remaining 50%) - Internal transfer upon receipt

**Contingency Reserve:**
- $120 held in reserve for unplanned procurement
- Authorized for emergency purchases without additional approval

### Payment Method Summary

| Supplier | Payment Method | Terms | Notes |
|----------|----------------|-------|-------|
| McMaster-Carr | Corporate Account | Net 30 | Established credit relationship |
| Digi-Key | Credit Card | Upon order | Immediate processing |
| ServoCity | Credit Card | Upon order | Standard retail terms |
| Adafruit | PayPal/Credit Card | Upon order | Trusted vendor |
| OSH Park | Credit Card | Prepaid | Manufacturing upon payment |
| In-House | Internal Transfer | 50% deposit, 50% upon completion | Material costs only |
| Contingency Vendors | Credit Card | Upon order | Emergency procurement |

### Cash Flow Management

**Total Material Budget:** $1,990
- **Weeks 2-3:** $1,690 (85%) disbursed
- **Week 4:** $180 (9%) disbursed
- **Reserve:** $120 (6%) contingency

**Budget Controls:**
- All purchases require project manager approval
- Receipts and invoices tracked in project spreadsheet
- Weekly budget review in team meetings
- Variance reporting if procurement exceeds $100 over category budget

---

**Document Version:** 1.0
**Date:** November 12, 2025
**Author:** Rohan Singh
