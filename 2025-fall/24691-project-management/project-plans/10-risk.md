# Project Plan 10 - Risk Management
**24-691 MechE PM**
**Rohan Singh**

---

## 1. Failure Modes and Effects Analysis (FMEA)

### FMEA Criteria Definitions

#### Severity Criteria

| Index | Level | Criteria |
|-------|-------|----------|
| 1 | Very Low | No loss in function / not noticed by user |
| 2-3 | Low | Slight loss in function / marginal dissatisfaction |
| 4-6 | Moderate | Significant loss in function / user dissatisfaction |
| 7-8 | High | Complete loss of function / high user dissatisfaction |
| 9-10 | Very High | Complete loss of function / results in injury or loss of life |

#### Occurrence Criteria

| Index | Level | Criteria |
|-------|-------|----------|
| 1 | Very Low | 1:1,000,000 |
| 2-3 | Low | 1:20,000 to 1:4,000 |
| 4-6 | Moderate | 1:1,000 to 1:80 |
| 7-8 | High | 1:40 to 1:20 |
| 9-10 | Very High | 1:8 to 1:2 |

#### Detection Criteria

| Index | Level | Criteria |
|-------|-------|----------|
| 1 | Very Low | Failure will be detected prior to loss of function |
| 2-3 | Low | Failure will probably be detected prior to loss of function |
| 4-6 | Moderate | Failure can be detected prior to loss of function |
| 7-8 | High | Failure will probably not be detected prior to loss of function |
| 9-10 | Very High | Failure cannot be detected prior to loss of function and safety |

### FMEA Analysis Table

| Failure Mode | Potential Effects | S | Potential Causes | O | Current Controls | D | RPN | Rank |
|--------------|------------------|---|------------------|---|------------------|---|-----|------|
| **FM1: IoT Sensor Malfunction** | E1: Inaccurate vibration data collection<br>E2: Missing temperature readings<br>E3: False predictive maintenance alerts | 7<br>6<br>8 | Sensor hardware degradation, environmental interference, power fluctuations | 6 | Sensor self-diagnostics, data validation checks | 5 | 210<br>180<br>240 | 2<br>4<br>1 |
| **FM2: Machine Learning Model Drift** | E4: Decreased prediction accuracy below 85%<br>E5: Increased false positive rate<br>E6: Missed critical equipment failures | 8<br>5<br>9 | Data distribution changes, insufficient retraining, seasonal variations | 5 | Monthly model performance monitoring, automated retraining pipeline | 6 | 240<br>150<br>270 | 1<br>6<br>1 |
| **FM3: Cloud Service Outage** | E7: Loss of real-time monitoring capability<br>E8: Dashboard inaccessibility<br>E9: Delayed maintenance notifications | 8<br>6<br>7 | AWS regional failure, network connectivity issues, DDoS attacks | 3 | Multi-region deployment, automatic failover, 99.9% SLA | 4 | 96<br>72<br>84 | 8<br>10<br>9 |
| **FM4: API Integration Failure** | E10: ERP system data sync errors<br>E11: Work order creation failures | 7<br>8 | API version incompatibility, authentication token expiration, rate limiting | 4 | API health monitoring, retry logic, versioning strategy | 5 | 140<br>160 | 7<br>5 |
| **FM5: Database Corruption** | E12: Historical data loss<br>E13: Analytics report generation failure | 9<br>6 | Hardware failure, software bugs, concurrent write conflicts | 2 | Daily automated backups, ACID compliance, redundant storage | 3 | 54<br>36 | 11<br>12 |

### FMEA Risk Priority Ranking

1. **Rank 1 (RPN = 270)**: FM2-E6 - Missed critical equipment failures due to ML model drift
2. **Rank 2 (RPN = 240)**: FM1-E3 - False predictive maintenance alerts from sensor malfunction
3. **Rank 2 (RPN = 240)**: FM2-E4 - Decreased prediction accuracy due to model drift
4. **Rank 4 (RPN = 180)**: FM1-E2 - Missing temperature readings from sensor malfunction
5. **Rank 5 (RPN = 160)**: FM4-E11 - Work order creation failures from API integration issues
6. **Rank 6 (RPN = 150)**: FM2-E5 - Increased false positive rate from model drift
7. **Rank 7 (RPN = 140)**: FM4-E10 - ERP data sync errors from API integration failure
8. **Rank 8 (RPN = 96)**: FM3-E7 - Loss of real-time monitoring from cloud outage
9. **Rank 9 (RPN = 84)**: FM3-E9 - Delayed maintenance notifications from cloud outage
10. **Rank 10 (RPN = 72)**: FM3-E8 - Dashboard inaccessibility from cloud outage
11. **Rank 11 (RPN = 54)**: FM5-E12 - Historical data loss from database corruption
12. **Rank 12 (RPN = 36)**: FM5-E13 - Analytics report generation failure from database corruption

**Critical Findings**: The highest risk areas are ML model drift (RPN 240-270) and IoT sensor malfunctions (RPN 180-240), requiring enhanced monitoring and proactive maintenance strategies.

## 2. Risk Analysis

### Risk Categories and Identification

The following project risks have been identified across four categories: Schedule, Cost, Quality, and Safety. Risks are classified as threats (T) or opportunities (O).

#### Schedule Risks
1. **R1 (T)**: Integration with legacy ERP systems takes longer than estimated due to undocumented APIs
2. **R2 (T)**: ML model training requires extended time due to insufficient quality training data
3. **R3 (O)**: Early completion of IoT sensor integration due to pre-built hardware modules

#### Cost Risks
4. **R4 (T)**: Cloud infrastructure costs exceed budget due to higher than expected data volume
5. **R5 (T)**: Third-party API licensing fees increase mid-project
6. **R6 (O)**: Open-source ML libraries reduce licensing costs

#### Quality Risks
7. **R7 (T)**: ML prediction accuracy fails to meet 95% target during validation testing
8. **R8 (T)**: Data quality issues from legacy sensors compromise model training
9. **R9 (T)**: Security vulnerabilities discovered during penetration testing

#### Safety Risks
10. **R10 (T)**: False negative predictions lead to undetected equipment failures causing safety incidents
11. **R11 (T)**: System downtime during critical production periods exposes workers to unmonitored equipment

### Probability and Impact Matrix

**Scale Definitions:**
- **Probability**: 1 (Very Low ≤10%), 3 (Low 11-30%), 5 (Moderate 31-50%), 7 (High 51-70%), 9 (Very High >70%)
- **Impact**: 1 (Minimal <$2K or <1 week), 3 (Low $2-10K or 1-2 weeks), 5 (Moderate $10-30K or 2-4 weeks), 7 (High $30-60K or 4-8 weeks), 9 (Critical >$60K or >8 weeks)

**Risk Score Thresholds:**
- **Low Risk** (Score 1-10): Accept
- **Medium Risk** (Score 15-35): Mitigate or Transfer
- **High Risk** (Score 45-81): Mitigate or Avoid

```
                    PROBABILITY & IMPACT MATRIX

       │    1    │    3    │    5    │    7    │    9    │
    ───┼─────────┼─────────┼─────────┼─────────┼─────────┤
     9 │    9    │   27    │   45    │   63    │   81    │
       │         │         │  [R11]  │         │         │
    ───┼─────────┼─────────┼─────────┼─────────┼─────────┤
     7 │    7    │   21    │   35    │   49    │   63    │
       │         │  [R2]   │  [R1]   │  [R7]   │         │
    ───┼─────────┼─────────┼─────────┼─────────┼─────────┤
   P 5 │    5    │   15    │   25    │   35    │   45    │
   r   │         │  [R5]   │  [R8]   │  [R4]   │  [R10]  │
   o   │         │  [R9]   │         │         │         │
   b ──┼─────────┼─────────┼─────────┼─────────┼─────────┤
   a 3 │    3    │    9    │   15    │   21    │   27    │
   b   │         │         │         │         │         │
   i   │         │         │         │         │         │
   l ──┼─────────┼─────────┼─────────┼─────────┼─────────┤
   i 1 │    1    │    3    │    5    │    7    │    9    │
   t   │         │  [R3*]  │  [R6*]  │         │         │
   y   │         │         │         │         │         │
       └─────────┴─────────┴─────────┴─────────┴─────────┘
                          Impact
             1         3         5         7         9

       Legend: [R#] = Risk Number, * = Opportunity
```

### Qualitative Risk Analysis

| Risk ID | Description | Category | Type | Probability | Impact | Score | Level | Response Strategy |
|---------|-------------|----------|------|-------------|--------|-------|-------|-------------------|
| R1 | Legacy ERP integration delays | Schedule | Threat | 7 | 5 | 35 | Medium | Mitigate |
| R2 | Extended ML training time | Schedule | Threat | 7 | 3 | 21 | Medium | Mitigate |
| R3 | Early IoT integration completion | Schedule | Opportunity | 1 | 3 | 3 | Low | Exploit |
| R4 | Cloud cost overruns | Cost | Threat | 5 | 7 | 35 | Medium | Mitigate |
| R5 | API licensing fee increase | Cost | Threat | 5 | 3 | 15 | Medium | Transfer |
| R6 | Open-source library savings | Cost | Opportunity | 1 | 5 | 5 | Low | Enhance |
| R7 | ML accuracy below target | Quality | Threat | 7 | 7 | 49 | High | Mitigate |
| R8 | Poor data quality | Quality | Threat | 5 | 5 | 25 | Medium | Mitigate |
| R9 | Security vulnerabilities | Quality | Threat | 5 | 3 | 15 | Medium | Mitigate |
| R10 | False negatives causing incidents | Safety | Threat | 5 | 9 | 45 | High | Avoid/Mitigate |
| R11 | Downtime safety exposure | Safety | Threat | 9 | 5 | 45 | High | Mitigate |

### Quantitative Risk Analysis

**Threshold for Quantitative Analysis**: Risks with scores ≥25 (Medium to High) require detailed quantitative analysis.

| Risk ID | Risk Description | Expected Monetary Value (EMV) | Schedule Impact (Days) | Confidence Level |
|---------|------------------|-------------------------------|------------------------|------------------|
| **R1** | Legacy ERP integration delays | $24,500 (70% × $35,000 cost) | 21 days (70% × 30 days) | 80% |
| **R2** | Extended ML training time | $6,300 (70% × $9,000 cost) | 14 days (70% × 20 days) | 75% |
| **R4** | Cloud cost overruns | $17,500 (50% × $35,000 cost) | 0 days (cost only) | 85% |
| **R7** | ML accuracy below target | $28,000 (70% × $40,000 rework cost) | 35 days (70% × 50 days) | 70% |
| **R8** | Poor data quality | $12,500 (50% × $25,000 cost) | 15 days (50% × 30 days) | 80% |
| **R10** | False negatives causing incidents | $45,000 (50% × $90,000 liability) | 42 days (50% × 84 days) | 65% |
| **R11** | Downtime safety exposure | $22,500 (90% × $25,000 cost) | 21 days (90% × 23 days) | 75% |

**Total Expected Cost Impact**: $156,300
**Total Expected Schedule Impact**: 148 days (across multiple risks, not additive)
**Recommended Contingency Reserve**: $180,000 × 15% = $27,000 (covers top 2 risks)
**Recommended Schedule Buffer**: 25 days (covers highest schedule impact at 60% confidence)

## 3. Risk Response Plan

### Response Strategies by Risk

| Risk ID | Risk | Response Strategy | Specific Response Actions | Owner | Budget | Residual Risk (Prob × Impact) | Secondary Risks |
|---------|------|-------------------|--------------------------|-------|--------|-------------------------------|-----------------|
| **R1** | Legacy ERP integration delays | **Mitigate** | 1. Hire specialized ERP consultant for 2 months<br>2. Allocate 40 hours for API reverse engineering<br>3. Create abstraction layer to isolate ERP dependencies<br>4. Schedule weekly integration checkpoints | Tech Lead | $8,000 | 3 × 3 = 9 (Low) | SR1: Consultant availability delays |
| **R2** | Extended ML training time | **Mitigate** | 1. Implement data augmentation techniques<br>2. Parallelize training across GPU clusters<br>3. Use transfer learning from pre-trained models<br>4. Set up synthetic data generation pipeline | ML Engineer | $4,000 | 3 × 2 = 6 (Low) | SR2: Synthetic data introduces bias |
| **R3** | Early IoT completion (Opportunity) | **Exploit** | 1. Reallocate IoT engineer to integration testing earlier<br>2. Accelerate Phase 5 start date by 2 weeks<br>3. Use saved time for additional sensor calibration | Project Manager | $0 | N/A (Opportunity) | SR3: Resource reallocation disrupts other tasks |
| **R4** | Cloud cost overruns | **Mitigate** | 1. Implement data retention policy (30-day rolling window)<br>2. Enable compression and deduplication<br>3. Set up auto-scaling thresholds and alerts<br>4. Negotiate volume discount with AWS | DevOps Engineer | $2,000 | 3 × 4 = 12 (Medium) | SR4: Aggressive compression affects analytics |
| **R5** | API licensing fee increase | **Transfer** | 1. Purchase price-lock contract with vendor<br>2. Include price escalation clause in SOW<br>3. Identify alternative API providers as backup | Project Manager | $1,500 | 2 × 2 = 4 (Low) | SR5: Contract negotiation delays project |
| **R6** | Open-source savings (Opportunity) | **Enhance** | 1. Conduct thorough evaluation of scikit-learn and PyTorch<br>2. Allocate saved budget to performance optimization<br>3. Contribute to open-source projects for support | ML Engineer | $500 | N/A (Opportunity) | SR6: Open-source library vulnerabilities |
| **R7** | ML accuracy below target | **Mitigate** | 1. Implement ensemble model approach (3 models)<br>2. Increase feature engineering effort by 80 hours<br>3. Hire ML consultant for 2-week optimization sprint<br>4. Set up A/B testing framework with 90/95% accuracy thresholds | ML Engineer | $12,000 | 3 × 4 = 12 (Medium) | SR7: Model complexity increases latency |
| **R8** | Poor data quality | **Mitigate** | 1. Deploy data quality monitoring dashboard<br>2. Implement automated data cleaning pipeline<br>3. Add sensor calibration protocol (quarterly)<br>4. Create data quality SLA with minimum thresholds | Senior Backend Dev | $5,000 | 3 × 3 = 9 (Low) | SR8: Over-cleaning removes valid outliers |
| **R9** | Security vulnerabilities | **Mitigate** | 1. Schedule penetration testing in Week 30<br>2. Implement automated security scanning in CI/CD<br>3. Conduct code review with security focus<br>4. Obtain SOC2 Type II certification | DevOps Engineer | $8,000 | 2 × 2 = 4 (Low) | SR9: Security hardening impacts performance |
| **R10** | False negatives causing incidents | **Avoid + Mitigate** | 1. Implement safety threshold of 98% sensitivity for critical assets<br>2. Add human-in-the-loop verification for high-risk predictions<br>3. Deploy redundant monitoring system<br>4. Create escalation protocol for low-confidence predictions | QA Lead | $15,000 | 2 × 5 = 10 (Low) | SR10: Manual verification slows response time |
| **R11** | Downtime safety exposure | **Mitigate** | 1. Design 99.9% uptime architecture with failover<br>2. Implement edge computing for critical monitoring<br>3. Deploy offline mode with local caching<br>4. Create 24/7 on-call rotation during deployment | DevOps Engineer | $10,000 | 3 × 3 = 9 (Low) | SR11: Complex architecture increases bugs |

### Risk Response Summary

**Total Risk Response Budget**: $66,000 (36.7% of project budget)

**Residual Risk Assessment**:
- High risks successfully reduced to Low (R7, R10) or Medium (R4, R7) levels
- All critical safety and quality risks have specific mitigation plans with assigned owners
- Opportunities (R3, R6) have enhancement plans to maximize value

**Secondary Risk Management**:
- All secondary risks identified and will be added to risk register
- Monthly risk review meetings will monitor both primary and secondary risks
- Escalation path established: Team Lead → Project Manager → Sponsor (for risks >$10K impact)

**Monitoring and Control**:
- Weekly risk review in project team meetings
- Risk register updated bi-weekly with status changes
- Trigger conditions defined for each high-priority risk
- Monthly risk report to stakeholders with heat map visualization

---

**Document Version**: 1.0
**Date**: November 6, 2025
**Next Review**: Weekly (Team Meetings) | Monthly (Stakeholder Reviews)
