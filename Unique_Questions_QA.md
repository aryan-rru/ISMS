# ISMS Comprehensive Q&A (All Unique Questions)

This document contains a consolidated, deduplicated list of all unique questions asked across the four ISMS exam papers (2024 Regular & Repeat, 2025 Regular & Repeat) alongside comprehensive answers.

---

## 1. Audits & IT Audit Processes

**Q1. Explain the IT Audit process in detail (including planning and conduct phases) and draw a neat sketch.**
**Answer:**
An IT Audit evaluates an organization's IT infrastructure, policies, and operations. It assures that systems are effectively protecting information assets.
_Sketch/Flow:_ `Planning & Preparation` ➔ `Fieldwork (Conduct)` ➔ `Reporting` ➔ `Follow-Up`.

1. **Planning (Plan Phase):** The auditor defines the audit's scope, objective, and criteria. They gather initial documentation (policies), prepare an audit plan, assign resources, and communicate with the auditee.
2. **Fieldwork (Conduct Phase):** The auditor actively gathers evidence through interviews, reviewing system configurations, and sampling data to test if the controls operate effectively.
3. **Reporting:** The auditor drafts a report detailing observations and non-conformities, then discusses findings with management.
4. **Follow-Up:** A subsequent review to ensure the auditee has taken corrective action on identified issues.

**Q2. Explain the significance of AUDIT in an IT organization and multiple types of Audits.**
**Answer:**
_Significance:_ Auditing provides independent assurance to stakeholders that risks are mitigated, security controls are working, and regulatory compliance is met. It identifies weaknesses before they are exploited.
_Types of Audits:_

- **Internal Audit (First-Party):** Conducted by the organization's own employees to measure internal compliance and prep for external audits.
- **Supplier Audit (Second-Party):** Conducted by an organization on its vendors/suppliers to ensure they meet security requirements.
- **External/Certification Audit (Third-Party):** Conducted by independent bodies (e.g., BSI) for formal certification (like ISO 27001).

**Q3. How is the IT Act supplementary to IT Audits (Why is it important)?**
**Answer:**
The Indian IT Act (2000) provides legal recognition for electronic transactions, digital signatures, and defines cybercrimes (like hacking, data theft). From an audit perspective, it is important because it dictates regulatory baselines. Auditors must verify that organizations meet the IT Act's mandatory data retention, encryption standards, and privacy requirements, making the Act a critical standard to audit against.

**Q4. Assume you are an auditor; a CEO asks you to convert a non-conformity into an observation. What do you do? Define non-conformity with an example.**
**Answer:**

- **Non-Conformity:** A clear failure to fulfill a requirement of the standard or an internal policy. _Example:_ An organization's policy requires quarterly firewall reviews, but no review has occurred in 12 months.
- **Observation:** An area of concern that doesn't strictly violate a rule but could lead to one, or a minor isolated oversight.
- **What to do:** As an auditor, ethical integrity and objectivity are paramount. You cannot downgrade a clear, systemic non-conformity into an observation just because a CEO asks, as that voids the audit's integrity. It can only be downgraded if the auditee provides objective evidence showing the requirement _was_ actually met or the deviation was a one-off anomaly without risk impact.

**Q5. Correlate Vulnerability Management with IT Audits. How do Nessus and Snort results help in Audits?**
**Answer:**
Vulnerability management is the continuous process of identifying, evaluating, and mitigating system vulnerabilities. Audits verify if this process exists and works.

- **Nessus:** A vulnerability scanning tool that tests systems for missing patches, default passwords, and flaws. Auditors use Nessus reports as _empirical evidence_ to prove whether patch management policies actually work.
- **Snort:** An Intrusion Detection System (IDS). Auditors use Snort alert logs to verify that the network actively detects malicious traffic and that administrators review these logs properly.

**Q6. Why is assurance important in IT Audits?**
**Answer:**
Assurance gives management, shareholders, and clients the confidence that an organization's IT systems will remain secure, available, and confidential. It acts as an objective guarantee that risks are well managed, rather than just relying on internal "promises".

---

## 2. Risk Management (ISO 31000 & 27001)

**Q7. Explain Risk, Risk Assessment, and Risk Treatment per ISO 31000/ISO 27001.**
**Answer:**

- **Risk:** The effect of uncertainty on objectives. Calculated as `Likelihood × Impact`.
- **Risk Assessment (ISO 27001):** The process of _Identifying_ risks (finding vulnerabilities and threats to assets), _Analyzing_ risks (calculating likelihood and impact), and _Evaluating_ risks (comparing the risk level to the organization's threshold).
- **Risk Treatment:** Applying controls to handle the identified risks. Strategies include:
  1. **Mitigation (Reduce):** Using firewalls, policies, or encryption to lower risk.
  2. **Avoidance:** Stopping the risky activity entirely.
  3. **Transfer (Share):** Cyber insurance or outsourcing to cloud providers.
  4. **Acceptance:** Accepting the risk formally if the cost of mitigating exceeds the impact.

**Q8. Difference between Inherent Risk and Residual Risk.**
**Answer:**

- **Inherent Risk:** The initial level of risk before any security controls or mitigation strategies are applied. (e.g., Hosting a database on the public internet without a firewall).
- **Residual Risk:** The remaining risk left over _after_ security controls have been implemented. Management must decide if this residual risk is acceptable.

**Q9. Difference between Risk Appetite & Risk Tolerance.**
**Answer:**

- **Risk Appetite:** The broad, overarching amount of risk management is willing to take in pursuit of business goals. (e.g., "We accept medium operational risk to launch features faster").
- **Risk Tolerance:** The specific, measurable limit of acceptable variation around a specific objective. (e.g., "We will tolerate maximum of 2 hours of downtime per year").

**Q10. Importance of risk management and the role of a risk advisor per ISO 31000.**
**Answer:**
Risk management is critical to prioritize resources, prevent financial losses, and ensure business continuity.
_Role of an Advisor:_ An advisor helps management understand the risk landscape by identifying blind spots, facilitating risk assessments, recommending a risk treatment plan that aligns with the business strategy, and ensuring communication across departments.

---

## 3. Business Continuity & Disaster Recovery (BCDR)

**Q11. Explain different types of backups, rotation schemes, and the BCDR backup process.**
**Answer:**

- **Full Backup:** Backs up all data. Takes longest to do, quickest to restore.
- **Incremental Backup:** Backs up only data changed since the _last backup_ of any kind. Quickest to do, longest to restore (requires Full + all Incrementals).
- **Differential Backup:** Backs up data changed since the _last Full backup_.
- **Rotation Scheme (GFS):** Grandfather-Father-Son approach involves Daily Incrementals (Son), Weekly Fulls (Father), and Monthly offsite Fulls (Grandfather).
- **Process:** Determine what to back up (scope), choose the frequency based on RPO, securely store data (preferably offsite/air-gapped), and test restorations routinely.

**Q12. Explain RTO, RPO, MTD, and WRT.**
**Answer:**

- **RPO (Recovery Point Objective):** The maximum accepted amount of data loss, measured in time (e.g., losing up to 4 hours of transaction historical data).
- **RTO (Recovery Time Objective):** The maximum targeted duration to restore the IT system after an outage.
- **WRT (Work Recovery Time):** Time needed to test and configure the restored system before giving it back to end-users.
- **MTD (Maximum Tolerable Downtime):** The absolute maximum time the business can survive without the system. `MTD = RTO + WRT`.

**Q13. Explain Disaster Recovery Plan Steps and Shared Sites.**
**Answer:**
_Disaster Recovery (DR):_ The technical steps taken to regain access to IT infrastructure after an emergency.
_DR Plan Steps:_ 1. Declare Disaster 2. Activate DR teams 3. Assess damage 4. Restore from Backups at Alternate Site 5. Test systems 6. Return to primary site once fixed.
_Shared Sites:_

- **Hot Site:** Fully configured facility, live data replication, ready in minutes/hours.
- **Warm Site:** Has hardware/network, but needs data restored from backups. Ready in days.
- **Cold Site:** Empty room with power/HVAC. Bring-your-own hardware. Ready in weeks.

**Q14. Explain the method of calculating Business Impact Analysis (BIA) along with its utility.**
**Answer:**
_Utility:_ BIA prioritizes business functions, revealing which systems must be recovered first during a disaster.
_Calculation Method:_ Evaluate each business process to determine the financial (lost revenue, penalties) and operational (reputation, legal) impact of downtime over time (1 day, 1 week, etc.). Based on the impact severity, the organization sets MTD, RTO, and RPO for each IT system supporting that process.

---

## 4. Privacy Laws: DPDP, GDPR, HIPAA

**Q15. Detail the Digital Personal Data Protection (DPDP) Act (Major pointers, clauses, penalties) and define Data Principal & Data Processor.**
**Answer:**

- **DPDP Act:** India's primary framework regulating digital personal data processing. It mandates that data is processed lawfully, transparently, and requires informed consent.
- **Data Principal:** The individual whose data is collected (e.g., a customer).
- **Data Fiduciary:** The entity that decides how and why data is processed.
- **Data Processor:** An entity processing data on behalf of the fiduciary (e.g., A cloud hosting provider).
- **Penalties:** Heavy fines up to ₹250 crores for failure to take reasonable security safeguards to prevent a personal data breach.

**Q16. What is GDPR, and difference between DPDA and GDPR?**
**Answer:**

- **GDPR:** EU's comprehensive data privacy law featuring strict rules, huge fines (4% of global turnover), and deep privacy rights ("Right to be forgotten").
- **Differences:** GDPR applies to EU data broadly, including manual offline data, and creates strict categories for "sensitive" data. DPDP focuses specifically on digital data, employs "Consent Managers", and does not strictly delineate sensitive vs standard personal data with differing compliance thresholds like GDPR does.

**Q17. Explain HIPAA in detail.**
**Answer:**
The Health Insurance Portability and Accountability Act (HIPAA) forms the U.S. standard for protecting sensitive patient data. It requires healthcare providers and their associates to implement strict physical, network, and process security measures (Security Rule) and restricts how health data (PHI) can be shared without patient authorization (Privacy Rule).

**Q18. Define DPO and PII.**
**Answer:**

- **DPO (Data Protection Officer):** An independent corporate officer designated to ensure data protection compliance and act as the point of contact for subjects and regulators.
- **PII (Personally Identifiable Information):** Any information that can be used directly or indirectly to identify a specific individual (e.g., Name, Social Security Number, Biometrics).

---

## 5. Security Frameworks (ISO 27001, NIST, COBIT, CIS, SANS)

**Q19. Explain NIST Cyber Security Framework (CSF) in detail and how to implement it (CSF 2.0).**
**Answer:**
NIST CSF is a set of best practices to manage cybersecurity risk natively tied to business goals.
_Core Functions (CSF 2.0):_

1. **Govern:** Establish cybersecurity strategy and supply chain risk policies.
2. **Identify:** Categorize assets, assess risk.
3. **Protect:** Implement safeguards (Access controls, training).
4. **Detect:** Implement continuous monitoring to spot threats.
5. **Respond:** Have a plan to contain an incident.
6. **Recover:** Restore capabilities post-incident.
   _Implementation:_ Assess current state ("Current Profile"), determine desired risk posture ("Target Profile"), find the gap between them, and create an action plan using NIST controls to close the gap.

**Q20. Key pointers of amendments in ISO 27001 standard (2013 to 2022) and map PDCA to its clauses.**
**Answer:**
_Amendments:_ Reduced 114 controls to 93, categorized into 4 themes: Organizational, People, Physical, Technological. Introduced heavily updated controls for Cloud security, Threat Intelligence, and Data Masking.
_PDCA Mapping:_

- **Plan:** Clauses 4 (Org Context), 5 (Leadership), 6 (Planning - Risk Assessment).
- **Do:** Clauses 7 (Support), 8 (Operations - Risk Treatment/Execution).
- **Check:** Clause 9 (Performance Evaluation - Audits, Monitoring).
- **Act:** Clause 10 (Improvement - Fixing non-conformities).

**Q21. Explain the importance of Statement of Applicability (SoA) and difference between ISMS & Standard.**
**Answer:**

- **SoA:** It lists all Annex A controls of ISO 27001, stating whether the organization selected or excluded them (and why). It acts as the definitive security blueprint for auditors.
- **Standard vs ISMS:** ISO 27001 is a _Standard_ (A globally agreed document of requirements). An _ISMS_ is the actual implementation (custom policies, trained staff, configured firewalls) that an organization operates to meet those requirements.

**Q22. Explain COBIT and difference between SANS & CIS.**
**Answer:**

- **COBIT:** A framework for IT governance by ISACA. It aligns IT processes with larger business objectives and ensures IT investments generate measurable business value while mitigating risk.
- **SANS vs CIS:** SANS focuses heavily on cybersecurity education, training, and academic research. The Center for Internet Security (CIS) produces definitive technical best practices globally recognized as the "CIS Critical Security Controls" and configuration benchmarks for hardening operating systems.

---

## 6. InfoSec Definitions, Policies & Certification

**Q23. Define Asset, Information, Information Security, and ISMS.**
**Answer:**

- **Asset:** Anything that has value to an organization. (Classified as Physical, Information, Software, Human).
- **Information:** Processed data that carries meaning and context.
- **Information Security:** The practice of protecting information by ensuring its Confidentiality, Integrity, and Availability.
- **ISMS (Information Security Management System):** The set of policies, controls, and procedures systematically managed to secure an organization's information assets.

**Q24. Define Threat, Vulnerability, Information Security Event vs Incident.**
**Answer:**

- **Vulnerability:** A flaw or weakness in software/hardware (e.g., unpatched router).
- **Threat:** Any potential danger that could exploit a vulnerability (e.g., a malware strain or a hacker).
- **Event:** A state change or occurrence in a system (e.g., a server backup completes, or a user logs in).
- **Incident:** One or more events that successfully breach security policies or cause harm (e.g., user account gets hijacked and data is stolen).

**Q25. Define SoW. Write a SoW for an ideal organization. What IT security infrastructure management would you look into if you owned an IT org?**
**Answer:**

- **SoW (Statement of Work):** A document detailing specific activities, deliverables, and timelines for a vendor or auditor. _Example SoW:_ "The auditor will conduct a grey-box penetration test over 2 weeks across the enterprise cloud perimeter, delivering an executive summary and technical vulnerability report by Dec 1st."
- **IT Infrastructure Management as an Owner:** I would focus on centralized Identity & Access Management (Zero Trust), endpoint security (EDR/Antivirus), continuous vulnerability scanning, network segmentation, and strong Backup/DR infrastructure.

**Q26. Importance of Policies in an organization. Make 5 policies of different domains.**
**Answer:**
Policies dictate management's intent, providing the rules employees must follow, minimizing legal liabilities.
_5 Policies:_

1. **Access Control Policy:** Outlines who has access to which systems (Principle of least privilege).
2. **Clear Desk & Clear Screen Policy:** Prevents physical theft by ensuring desks are clear of papers and screens lock after inactivity.
3. **Acceptable Use Policy (AUP):** Details what employees can and cannot do on company computers/internet.
4. **Data Backup Policy:** Mandates how often data is backed up and stored.
5. **Incident Response Policy:** Dictates the immediate steps to take during a cyber breach.

**Q27. Explain Certification process vs Accreditation. Step-by-step process a CISO uses to get certified.**
**Answer:**

- **Certification:** An independent auditor validating an organization meets a standard (like ISO 27001).
- **Accreditation:** The process where the certification body is formally evaluated and authorized to give out certificates.
- **CISO Steps to get Certified:**
  1. Define scope and establish ISMS (Context, policies, risk assessment).
  2. Implement SoA controls.
  3. Conduct internal audit and management review.
  4. Engage external auditor for **Stage 1 Audit** (Document review).
  5. Undergo **Stage 2 Audit** (Evidence gathering onsite).
  6. Remediate non-conformities to get certified.
