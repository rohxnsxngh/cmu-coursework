# Project Plan 07 - Quality Management
**24-691 MechE PM**
**Rohan Singh**

---

## 1. Quality Assurance Plan

The SmartMaint AI-Powered Predictive Maintenance Platform will implement quality management processes throughout the project lifecycle to prevent errors and nonconforming conditions.

### Quality Management Approach

**Preventive Measures:**
- All code changes require peer review before merging to main branch
- Adherence to industry coding standards (PEP 8 for Python, ESLint for JavaScript)
- Automated testing via CI/CD pipeline (Jenkins/GitLab CI)
- Design reviews before implementation to identify issues early

**Part and Material Inspection:**
- Sample inspection of IoT hardware components (sensors, gateways, edge devices) upon receipt
- Verification of specifications and functionality before deployment
- Network equipment tested for compatibility and performance
- Software licenses verified for proper licensing and version compatibility

**Testing Strategy:**
- **Unit Testing**: Minimum 80% code coverage
- **Integration Testing**: Validation of system interfaces, APIs, and data flows
- **Performance Testing**: Load testing for 500 concurrent sensors at 1 Hz
- **Security Testing**: Vulnerability scanning and penetration testing
- **User Acceptance Testing**: Customer validation before production deployment

### Applicable Standards and Regulations

**Workplace Safety (for on-site sensor installation):**
- **OSHA 29 CFR 1910.147**: Lockout/Tagout procedures when installing sensors on industrial equipment
- **OSHA 29 CFR 1910.333**: Electrical safety requirements for working on energized equipment
- **OSHA 29 CFR 1910.269**: Electric power generation, transmission, and distribution safety

**Data Security and Compliance:**
- **ISO/IEC 27001**: Information security management for protecting customer data
- **SOC 2 Type II**: Cloud service security, availability, and confidentiality compliance
- **NIST Cybersecurity Framework**: Cybersecurity best practices for industrial IoT
- **IEC 62443**: Industrial automation and control systems security for IoT communications

**Software Development:**
- **ISO/IEC 25010**: Software quality model (functionality, reliability, usability, maintainability)
- **IEEE 730**: Software quality assurance processes
- **OWASP Top 10**: Web application security standards

### Quality Monitoring

- **Daily**: Automated builds and tests via CI/CD
- **Weekly**: Code quality reports (SonarQube)
- **Bi-weekly**: Sprint reviews for deliverable quality assessment
- **Monthly**: Security scans for vulnerabilities
- **Quarterly**: Third-party security and compliance audits

---

## 2. Part Sample Plan

| Part Name | Pack Qty | Need Qty | Inspect? | Justification |
|-----------|----------|----------|----------|---------------|
| **Cloud Infrastructure Components** |
| AWS EC2 Instance Credits (1 year) | 1 | 1 | No | Service agreement includes SLA guarantees; verified through console access |
| AWS RDS Database Credits (1 year) | 1 | 1 | No | Service agreement includes SLA guarantees; verified through console access |
| AWS S3 Storage Credits (1 year) | 1 | 1 | No | Service agreement includes SLA guarantees; verified through console access |
| AWS Lambda/API Gateway Credits | 1 | 1 | No | Service agreement includes SLA guarantees; verified through console access |
| **Hardware Components** |
| IoT Sensor Gateway Hardware | 1 | 10 | Yes (100%) | Critical component for data ingestion; high cost ($450 each); failure impacts entire system |
| Industrial IoT Sensors (Temperature) | 20 | 100 | Yes (20% sample) | Moderate cost; redundancy available; sample of 20 sensors (1 per pack) |
| Industrial IoT Sensors (Vibration) | 20 | 80 | Yes (20% sample) | Moderate cost; redundancy available; sample of 16 sensors (1 per pack) |
| Industrial IoT Sensors (Pressure) | 20 | 60 | Yes (20% sample) | Moderate cost; redundancy available; sample of 12 sensors (1 per pack) |
| Network Switches (Industrial Grade) | 1 | 5 | Yes (100%) | High cost ($890 each); critical infrastructure component; complete inspection required |
| Ethernet Cables (Cat6, 100ft) | 25 | 250 | Yes (10% sample) | Low cost; low criticality; spares available; sample of 10 cables |
| Edge Computing Devices | 1 | 5 | Yes (100%) | High cost ($1,200 each); critical for edge processing; complete inspection required |
| **Security and Connectivity** |
| SSL/TLS Certificates (3-year) | 1 | 5 | Yes (100%) | Critical for security; must verify proper domain and expiration; low cost to replace if defective |
| **Software and Licenses** |
| JetBrains IntelliJ Ultimate (6 licenses) | 1 | 6 | No | Software license; verified through activation and vendor portal |
| Docker Desktop Enterprise (6 licenses) | 1 | 6 | No | Software license; verified through activation and vendor portal |
| Postman Team Plan | 1 | 1 | No | SaaS subscription; verified through online access |
| GitHub Enterprise (1 year) | 1 | 1 | No | SaaS subscription; verified through online access |
| Tableau Desktop Professional (3 licenses) | 1 | 3 | No | Software license; verified through activation and vendor portal |
| TensorFlow Enterprise Support | 1 | 1 | No | Support contract; verified through vendor portal |
| MLflow Managed Service | 1 | 1 | No | SaaS subscription; verified through online access |
| Kubernetes Management Platform | 1 | 1 | No | SaaS subscription; verified through online access |
| APM Tool - New Relic Pro | 1 | 1 | No | SaaS subscription; verified through online access |
| Security Scanning Tool - Snyk | 1 | 1 | No | SaaS subscription; verified through online access |
| Load Testing Tool - k6 Cloud | 1 | 1 | No | SaaS subscription; verified through online access |
| Figma Professional (3 licenses) | 1 | 3 | No | SaaS subscription; verified through online access |
| Development Workstation Licenses | 1 | 6 | No | Software license; verified through activation |

---

## 3. Part Inspection Plan

| Part Name | Inspections | Criteria | Inspection Tools | Inspector |
|-----------|-------------|----------|------------------|-----------|
| **IoT Sensor Gateway Hardware** | 1. Physical condition<br>2. Power-on self-test<br>3. Network connectivity<br>4. Firmware version<br>5. Protocol support (MQTT, Modbus, OPC-UA) | 1. No physical damage, all ports intact<br>2. Successful boot, LEDs indicate ready status<br>3. Obtains DHCP address, ping < 10ms on local network<br>4. Firmware version matches specifications (v2.4.1 or higher)<br>5. Successfully connects to test broker/server | 1. Visual inspection<br>2. Power supply (12V DC)<br>3. Network cable, switch, laptop<br>4. SSH terminal access<br>5. Test MQTT broker, Modbus simulator, laptop with protocol clients | Hardware Engineer |
| **Industrial IoT Sensors (Temperature)** | 1. Physical condition<br>2. Sensor range<br>3. Accuracy<br>4. Communication interface<br>5. Mounting hardware | 1. No physical damage, proper threading<br>2. Operating range: -40°C to +125°C<br>3. Accuracy: ±0.5°C at 25°C<br>4. 4-20mA output or digital (RS-485/Modbus)<br>5. Mounting bracket and fittings included | 1. Visual inspection<br>2. Datasheet verification<br>3. Temperature calibration bath, reference thermometer<br>4. Multimeter (for analog) or protocol tester (for digital)<br>5. Visual inspection | Instrumentation Technician |
| **Industrial IoT Sensors (Vibration)** | 1. Physical condition<br>2. Frequency range<br>3. Sensitivity<br>4. Output signal<br>5. Mounting hardware | 1. No physical damage, connector intact<br>2. Frequency range: 2 Hz to 10 kHz<br>3. Sensitivity: 100 mV/g ±5%<br>4. Analog output (4-20mA) or digital (ICP/IEPE)<br>5. Magnetic or stud mounting kit included | 1. Visual inspection<br>2. Datasheet verification<br>3. Vibration calibration shaker, reference accelerometer<br>4. Oscilloscope or signal analyzer<br>5. Visual inspection | Instrumentation Technician |
| **Industrial IoT Sensors (Pressure)** | 1. Physical condition<br>2. Pressure range<br>3. Accuracy<br>4. Output signal<br>5. Fittings and seals | 1. No physical damage, proper threading<br>2. Operating range: 0-5000 PSI<br>3. Accuracy: ±0.25% full scale<br>4. 4-20mA output with 0-10V option<br>5. NPT or BSP fittings, O-rings intact | 1. Visual inspection<br>2. Datasheet verification<br>3. Pressure calibrator, reference gauge<br>4. Multimeter, power supply<br>5. Visual inspection | Instrumentation Technician |
| **Network Switches (Industrial Grade)** | 1. Physical condition<br>2. Power-on self-test<br>3. Port functionality<br>4. VLAN configuration support<br>5. Environmental ratings<br>6. Management interface | 1. No physical damage, mounting brackets present<br>2. Successful boot, all port LEDs operational<br>3. All 24 ports auto-negotiate Gigabit Ethernet<br>4. Supports IEEE 802.1Q VLAN tagging<br>5. Operating temp: -40°C to +75°C, IP30 or better<br>6. Web GUI and CLI accessible | 1. Visual inspection<br>2. Power supply (24V DC or 120V AC)<br>3. Ethernet cables, laptop, iperf3 for throughput testing<br>4. VLAN configuration test<br>5. Datasheet verification<br>6. Web browser, SSH client | Network Engineer |
| **Ethernet Cables (Cat6, 100ft)** | 1. Physical condition<br>2. Cable length<br>3. Wire continuity<br>4. Wire mapping<br>5. Cable performance | 1. No cuts, kinks, or jacket damage<br>2. Length: 100 ft ±5 ft<br>3. Continuity < 1 Ω on all 8 conductors<br>4. T568A or T568B standard wiring<br>5. Successfully passes Gigabit Ethernet link test | 1. Visual inspection<br>2. Measuring tape<br>3. Multimeter<br>4. Cable tester with wire mapping<br>5. Two Gigabit Ethernet devices, ping test | Network Technician |
| **Edge Computing Devices** | 1. Physical condition<br>2. BIOS/UEFI boot test<br>3. Hardware specifications<br>4. All I/O ports functional<br>5. Operating system installation<br>6. Thermal performance | 1. No physical damage, all covers secure<br>2. Successful boot to BIOS, no POST errors<br>3. 16GB RAM, 512GB SSD, Intel Core i7 (9th gen or better)<br>4. 4x USB 3.0, 2x Ethernet (Gigabit), RS-232/485 serial<br>5. Ubuntu 22.04 LTS installs successfully<br>6. CPU temp < 75°C under load, fans operational | 1. Visual inspection<br>2. Monitor, keyboard<br>3. BIOS hardware information screen<br>4. USB drive, Ethernet cable, serial loopback adapter<br>5. Ubuntu installation media<br>6. CPU stress test (stress-ng), temperature monitoring | IT Technician |
| **SSL/TLS Certificates (3-year)** | 1. Certificate file integrity<br>2. Domain name validation<br>3. Expiration date<br>4. Certificate chain<br>5. Private key security<br>6. Certificate authority validation | 1. .crt and .key files present, valid format<br>2. Matches ordered domain (e.g., *.smartmaint.com)<br>3. Valid for 3 years from issue date<br>4. Includes intermediate CA certificates<br>5. Private key encrypted, 2048-bit RSA minimum<br>6. Issued by trusted CA (DigiCert, Let's Encrypt, etc.) | 1. OpenSSL command-line tool<br>2. OpenSSL certificate inspection<br>3. OpenSSL date verification<br>4. Certificate chain validator<br>5. OpenSSL key inspection<br>6. Browser or OpenSSL trust store verification | Security Engineer |

---

## 4. Functional Test Plan

### Test 1: End-to-End Data Pipeline Validation

**Objective:** Verify sensor data flows from IoT devices through the system to the dashboard with acceptable latency and accuracy.

**Test Procedure:**
1. Deploy 24 IoT sensors (10 temperature, 8 vibration, 6 pressure) in test environment
2. Activate all sensors simultaneously and monitor data transmission through gateway, edge device, and cloud
3. Verify data arrival in cloud database (AWS RDS) and appearance on web dashboard
4. Measure end-to-end latency from sensor reading to dashboard display
5. Run continuous 7-day test to measure uptime and data loss

**Acceptance Criteria:**
- Data ingestion success rate ≥99.5% over 24-hour period
- End-to-end latency <5 seconds (95th percentile)
- Data accuracy: 100% (no corruption)
- System uptime: 99.9% over 7-day test
- Data loss rate <0.1%

**Tools Required:** IoT sensors, gateways, edge computing device, AWS infrastructure, network monitoring tools (Wireshark, MQTT Explorer), data validation scripts

---

### Test 2: Predictive Algorithm Accuracy Validation

**Objective:** Verify the ML model predicts equipment failures with ≥95% accuracy.

**Test Procedure:**
1. Prepare test dataset with 1,000 historical sensor readings (500 failure cases, 500 normal operation)
2. Feed data into trained ML model and capture predictions
3. Compare predictions against actual outcomes
4. Calculate confusion matrix and compute accuracy, precision, recall, F1 score
5. Measure model inference time for real-time performance

**Acceptance Criteria:**
- Overall accuracy ≥95%: (TP + TN) / Total
- Precision ≥90%: TP / (TP + FP)
- Recall ≥92%: TP / (TP + FN)
- False negative rate ≤8% (critical: missed failures)
- Model inference time <100ms per prediction

**Tools Required:** Trained ML model (TensorFlow/PyTorch), historical dataset, evaluation framework (scikit-learn, MLflow), GPU compute instance

---

### Test 3: System Performance and Load Testing

**Objective:** Verify system handles 500 concurrent sensors at 1 Hz without performance degradation.

**Test Procedure:**
1. Deploy complete cloud infrastructure with auto-scaling enabled
2. Use load testing tool to simulate sensors: incrementally increase from 50 → 100 → 200 → 350 → 500 sensors
3. Monitor system metrics (response times, throughput, error rates, CPU) at each load level
4. Test sustained maximum load for 6 hours
5. Simulate spike load: instant increase from 100 to 500 sensors

**Acceptance Criteria:**
- Maximum sensors supported ≥500 concurrent
- API response time <200ms (95th percentile)
- Data ingestion throughput ≥500 messages/second sustained
- Database query time <100ms (95th percentile)
- CPU utilization <70% average at steady state
- Error rate <0.5%
- No crashes or restarts during 6-hour sustained load

**Tools Required:** Load testing tool (k6, JMeter, Locust), AWS CloudWatch, New Relic APM, database performance monitoring

---

### Test 4: System Functionality After Assembly

**Objective:** Verify complete integrated system operates correctly after all components are assembled and deployed.

**Test Procedure:**
1. Assemble complete system: sensors → gateways → edge devices → cloud → dashboard → mobile app
2. Power on all hardware components and verify network connectivity
3. Simulate equipment failure scenario and verify alert generation
4. Confirm mobile notification delivery to maintenance technician devices
5. Test maintenance scheduling workflow: receive alert → review dashboard → schedule maintenance → mark complete
6. Verify data reporting and analytics functionality

**Acceptance Criteria:**
- All system components power on successfully
- Network connectivity established between all layers
- Failure predictions generate alerts within 30 seconds
- Mobile notifications delivered to iOS and Android devices (≥99% success rate)
- Dashboard displays real-time sensor data with <5 second latency
- Maintenance scheduling workflow completes without errors
- Reports generate successfully with accurate data

**Tools Required:** Complete deployed system, test mobile devices (iOS and Android), network testing tools, stopwatch for timing measurements

---

## 5. Metrics

The following metrics will be monitored to ensure project success and deliverable quality.

### Metric 1: Code Quality and Test Coverage

**Definition:** Measures code maintainability and automated test coverage to ensure software quality.

**Measurement:**
- **Code Coverage**: Percentage of code covered by automated unit tests (pytest-cov for Python, Jest for JavaScript)
- **Code Maintainability**: SonarQube rating (A-F scale based on complexity, duplication, and code smells)
- **Technical Debt Ratio**: Estimated remediation time / total development time
- **Code Review Compliance**: Percentage of pull requests with peer review before merge

**Targets:**
| Metric | Target | Frequency |
|--------|--------|-----------|
| Code coverage | ≥80% | Every commit (CI/CD) |
| Maintainability rating | A or B | Daily (SonarQube) |
| Technical debt ratio | <5% | Weekly |
| Code review compliance | 100% | Per pull request |
| Critical bugs in production | Zero | Continuous |

**Tools:** SonarQube, pytest-cov/Jest, GitHub, Grafana dashboard

**Corrective Action:** If code coverage drops below 75%, mandatory test writing before new features. If technical debt exceeds 8%, allocate 20% sprint capacity to refactoring.

---

### Metric 2: Defect Detection and Resolution Time

**Definition:** Tracks how quickly defects are found and resolved to minimize rework costs.

**Measurement:**
- **Mean Time to Detection (MTTD)**: Average time between defect introduction and discovery
- **Mean Time to Resolution (MTTR)**: Average time from bug report to fix deployment
- **Defect Escape Rate**: Percentage of defects found in production vs. total defects
- **Defect Detection Phase**: Percentage found in requirements/design vs. coding/testing vs. production

**Targets:**
| Metric | Target | Frequency |
|--------|--------|-----------|
| Defect detection in early phases (requirements/design) | ≥40% | Per sprint |
| Defect detection in dev/test phases | ≥55% | Per sprint |
| Defect escape rate (production) | <5% | Monthly |
| MTTR - Critical bugs | <4 hours | Per incident |
| MTTR - High priority bugs | <24 hours | Per incident |
| Defect reopen rate | <10% | Monthly |

**Tools:** Jira (issue tracking), Git history, PagerDuty (incident response)

**Corrective Action:** If defect escape rate exceeds 8%, conduct root cause analysis and improve testing. If MTTR for critical bugs exceeds 8 hours, implement on-call rotation.

---

### Metric 3: System Uptime and Performance

**Definition:** Measures operational reliability and performance of the deployed SmartMaint platform.

**Measurement:**
- **System Uptime**: Percentage of time system is operational (health checks every 60 seconds)
- **API Response Time**: 95th percentile response time at API Gateway
- **Data Ingestion Rate**: Sensor messages successfully processed per second
- **Error Rate**: Percentage of failed requests (4xx, 5xx errors)
- **Alert Latency**: Time from failure prediction to mobile notification delivery

**Targets:**
| Metric | Target | Frequency |
|--------|--------|-----------|
| System uptime | ≥99.9% (max 43 min downtime/month) | Continuous (1-min intervals) |
| API response time (95th percentile) | <200ms | Continuous |
| Data ingestion rate | ≥500 messages/second sustained | Continuous |
| Error rate | <0.5% | Continuous |
| Alert latency | <30 seconds (95th percentile) | Per alert |

**Tools:** AWS CloudWatch, New Relic APM, PagerDuty, Grafana

**Corrective Action:** If uptime drops below 99.5%, conduct incident post-mortem. If API response time exceeds 300ms, implement caching or scale infrastructure. If error rate exceeds 1%, trigger automated rollback.

---

### Metric 4: Schedule Performance Index (SPI)

**Definition:** Earned Value Management metric measuring whether project is on schedule.

**Measurement:**
- **SPI = EV / PV** (Earned Value / Planned Value)
- **Sprint Velocity**: Story points completed per sprint
- **Sprint Commitment Accuracy**: Percentage of committed points actually completed
- **Milestone Achievement Rate**: Percentage of milestones (M1-M8 from Project Plan 05) completed on time

**Targets:**
| Metric | Target | Frequency |
|--------|--------|-----------|
| Schedule Performance Index (SPI) | ≥0.95 (within 5% of plan) | Monthly |
| Sprint velocity | Stable (±10% variation) | Per sprint |
| Sprint commitment accuracy | ≥85% | Per sprint |
| Milestone achievement rate | 100% on-time or early | Per milestone |
| Active blockers | ≤3 at any time | Daily |

**Tools:** Jira (sprint tracking), Microsoft Project (schedule tracking), EVM calculations

**Corrective Action:** If SPI drops below 0.90, conduct schedule recovery planning and re-prioritize features. If milestones at risk, escalate to project sponsor.
