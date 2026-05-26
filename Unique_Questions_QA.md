# ISMS Comprehensive Q&A (All Unique Questions)

This document contains a consolidated, deduplicated list of all unique questions asked across the four ISMS exam papers (2024 Regular & Repeat, 2025 Regular & Repeat) alongside comprehensive answers.

---

## 1. Audits & IT Audit Processes

**Q1. Explain the IT Audit process in detail (including planning and conduct phases) and draw a neat sketch.**
**Answer:**
An IT audit checks whether IT systems, policies, and processes protect information properly. It gives assurance that controls are working and that risks are managed.
_Sketch/Flow:_ `Planning & Preparation` ➔ `Fieldwork (Conduct)` ➔ `Reporting` ➔ `Follow-Up`.

1. **Planning (Plan Phase):** Set the scope (what is included), objectives, and criteria (standards like ISO 27001). Collect documents such as policies, asset lists, and past audit reports. Build the audit plan, timeline, and interview list. Example: “We will audit access control, backups, and logging for the data center.”
2. **Fieldwork (Conduct Phase):** Collect evidence through interviews, observation, configuration checks, and sampling. Example: check whether user access reviews actually happened and if logs are retained for the required period.
3. **Reporting:** Write findings, classify them (non-conformity, observation), and share a clear summary with management.
4. **Follow-Up:** Verify that corrective actions were completed. Example: after 60 days, confirm that missing patching steps were added and are being followed.

**Q2. Explain the significance of AUDIT in an IT organization and multiple types of Audits.**
**Answer:**
_Significance:_ Audits give independent proof that security controls are working and laws or standards are being met. They help find gaps early, reduce risk, and build trust with customers, regulators, and management. Example: an audit may reveal that backups are not tested, which can be fixed before a real outage.
_Types of Audits:_

- **Internal Audit (First-Party):** Done by the organization to check its own compliance and readiness. Example: a quarterly internal check of access control.
- **Supplier Audit (Second-Party):** Done on vendors to ensure they protect your data. Example: auditing a cloud provider’s security controls.
- **External/Certification Audit (Third-Party):** Done by an independent body to certify a standard like ISO 27001.

**Q3. How is the IT Act supplementary to IT Audits (Why is it important)?**
**Answer:**
The Indian IT Act (2000) is the legal base for electronic transactions, digital signatures, and cybercrime definitions. For audits, it matters because it sets minimum legal requirements. Auditors must check if the organization meets those legal duties (like data protection, lawful processing, and security safeguards). Example: if the Act requires reasonable security practices, the audit checks whether policies, access controls, and incident response exist and are followed.

**Q4. Assume you are an auditor; a CEO asks you to convert a non-conformity into an observation. What do you do? Define non-conformity with an example.**
**Answer:**

- **Non-Conformity:** A clear failure to meet a required rule or policy. _Example:_ Policy says firewall reviews are quarterly, but no review happened in 12 months.
- **Observation:** A concern that is not a direct violation yet but could become one. Example: reviews are done but not consistently documented.
- **What to do:** Keep the finding as a non-conformity if evidence shows the requirement was not met. An auditor must stay independent and honest. It can only be changed if new objective evidence proves the requirement was actually met or the issue was a one-time exception without impact.

**Q5. Correlate Vulnerability Management with IT Audits. How do Nessus and Snort results help in Audits?**
**Answer:**
Vulnerability management finds, prioritizes, and fixes security weaknesses. Audits check if this is done regularly, documented, and effective.

- **Nessus:** Finds missing patches, weak settings, and known flaws. Audit use: scan reports show whether patching and hardening policies are being followed. Example: if policy says “critical patches within 15 days,” Nessus results show if that is true.
- **Snort (IDS):** Detects suspicious network traffic. Audit use: alert logs show if monitoring is active and if alerts are reviewed. Example: alerts for port scans should be reviewed and ticketed.

**Q6. Why is assurance important in IT Audits?**
**Answer:**
Assurance means an independent party confirms controls are working. It builds trust that systems are secure, available, and confidential. Example: a bank uses audit assurance to prove customer data is protected and that disaster recovery can restore systems within the promised time.

---

## 2. Risk Management (ISO 31000 & 27001)

**Q7. Explain Risk, Risk Assessment, and Risk Treatment per ISO 31000/ISO 27001.**
**Answer:**

- **Risk:** The chance that a threat will cause harm to an asset and impact a business goal. Often estimated as `Likelihood × Impact`. Example: a weak password policy increases the chance of account takeover.
- **Risk Assessment (ISO 27001):**
  1. **Identify:** List assets, threats, and vulnerabilities. Example: customer database, ransomware threat, weak backups.
  2. **Analyze:** Rate likelihood and impact (high/medium/low).
  3. **Evaluate:** Compare the risk level to what the organization can accept.
- **Risk Treatment:** Choose how to handle each risk:
  1. **Mitigation (Reduce):** Add controls (MFA, encryption).
  2. **Avoidance:** Stop the risky activity (do not store certain data).
  3. **Transfer (Share):** Use insurance or a trusted vendor.
  4. **Acceptance:** Keep the risk with formal approval if cost is too high.

**Q8. Difference between Inherent Risk and Residual Risk.**
**Answer:**

- **Inherent Risk:** Risk level before any controls are applied. Example: a public database with no firewall is high inherent risk.
- **Residual Risk:** Risk left after controls are in place. Example: after adding a firewall and MFA, the risk is lower but not zero. Management must decide if the residual risk is acceptable.

**Q9. Difference between Risk Appetite & Risk Tolerance.**
**Answer:**

- **Risk Appetite:** The general level of risk the organization is willing to take. Example: “We accept medium risk to release new features faster.”
- **Risk Tolerance:** The specific, measurable limit. Example: “Maximum 2 hours of downtime per year.”

**Q10. Importance of risk management and the role of a risk advisor per ISO 31000.**
**Answer:**
Risk management helps prioritize resources, reduce losses, and keep the business running. It turns security decisions into business decisions.
_Role of an Advisor:_ The advisor guides management to identify risks, run assessments, choose treatment options, and align controls with business goals. Example: advising whether to invest in DDoS protection or increase backup frequency based on business impact.

---

## 3. Business Continuity & Disaster Recovery (BCDR)

**Q11. Explain different types of backups, rotation schemes, and the BCDR backup process.**
**Answer:**

- **Full Backup:** Copies all data. Slowest to create, fastest to restore.
- **Incremental Backup:** Copies only changes since the last backup (full or incremental). Fast to run, restore needs full + all incrementals.
- **Differential Backup:** Copies changes since the last full backup. Faster restore than incremental (needs full + last differential).
- **Rotation Scheme (GFS):** Daily incrementals (Son), weekly fulls (Father), monthly offsite fulls (Grandfather).
- **BCDR Backup Process:**
  1. Decide what to back up (critical systems, databases).
  2. Set frequency based on RPO (how much data loss is acceptable).
  3. Store backups securely (offsite or air-gapped).
  4. Test restores regularly to prove they work.

**Q12. Explain RTO, RPO, MTD, and WRT.**
**Answer:**

- **RPO (Recovery Point Objective):** Maximum acceptable data loss in time. Example: RPO 4 hours means you can lose up to 4 hours of data.
- **RTO (Recovery Time Objective):** Target time to restore service after a failure. Example: RTO 6 hours.
- **WRT (Work Recovery Time):** Extra time to test and make the system usable after restore. Example: 2 hours to validate and reconfigure.
- **MTD (Maximum Tolerable Downtime):** Total time the business can survive without the system. `MTD = RTO + WRT`.

**Q13. Explain Disaster Recovery Plan Steps and Shared Sites.**
**Answer:**
_Disaster Recovery (DR):_ Technical steps to restore IT services after a major outage.
_DR Plan Steps:_

1. Declare the disaster and activate the DR plan.
2. Mobilize the DR team and communicate roles.
3. Assess damage and choose the recovery site.
4. Restore systems from backups or replication.
5. Test and validate services.
6. Return to the primary site after normal operations are stable.
   _Shared Sites:_

- **Hot Site:** Fully ready with live replication. Recovery in minutes or hours.
- **Warm Site:** Hardware ready, data must be restored. Recovery in days.
- **Cold Site:** Basic facility only. Hardware and data must be brought in. Recovery in weeks.

**Q14. Explain the method of calculating Business Impact Analysis (BIA) along with its utility.**
**Answer:**
_Utility:_ BIA shows which business functions are most critical and must be restored first.
_Calculation Method:_

1. List business processes (billing, payroll, customer support).
2. Estimate impact over time (1 hour, 1 day, 1 week) for financial loss, legal penalties, and reputation damage.
3. Rank processes by impact and set MTD, RTO, and RPO for each supporting system.
   Example: if online payments stop, revenue loss may be high, so that system gets a very short RTO.

---

## 4. Privacy Laws: DPDP, GDPR, HIPAA

**Q15. Detail the Digital Personal Data Protection (DPDP) Act (Major pointers, clauses, penalties) and define Data Principal & Data Processor.**
**Answer:**

- **DPDP Act (India):** Regulates digital personal data processing. Key points: lawful processing, consent, purpose limitation, data security safeguards, and breach reporting.
- **Data Principal:** The person whose data is collected (e.g., a customer).
- **Data Fiduciary:** The organization deciding why and how data is processed (e.g., an e-commerce company).
- **Data Processor:** A party processing data on behalf of the fiduciary (e.g., a cloud hosting provider).
- **Penalties:** Significant fines, up to ₹250 crores for serious failures (like not using reasonable security safeguards).

**Q16. What is GDPR, and difference between DPDA and GDPR?**
**Answer:**

- **GDPR:** The EU privacy law that protects personal data, grants rights like access and deletion, and allows fines up to 4% of global turnover.
- **DPDP vs GDPR:**
  - **Scope:** GDPR covers broader data, including some offline/manual records. DPDP focuses on digital personal data.
  - **Sensitive Data:** GDPR has special categories (health, biometrics). DPDP has fewer separate categories.
  - **Consent:** DPDP includes consent managers; GDPR has strict lawful bases and consent rules.

**Q17. Explain HIPAA in detail.**
**Answer:**
HIPAA is the U.S. law for protecting patient health information (PHI).

- **Privacy Rule:** Limits how PHI can be used and shared without patient permission.
- **Security Rule:** Requires safeguards such as access control, encryption, and audit logs.
- **Breach Rule:** Requires notifying patients and authorities after a data breach.
  Example: a hospital must restrict who can view patient records and log all access.

**Q18. Define DPO and PII.**
**Answer:**

- **DPO (Data Protection Officer):** A person responsible for monitoring privacy compliance and acting as the contact for regulators and data subjects.
- **PII (Personally Identifiable Information):** Data that identifies a person directly or indirectly. Examples: name, phone number, Aadhaar number, biometric data.

---

## 5. Security Frameworks (ISO 27001, NIST, COBIT, CIS, SANS)

**Q19. Explain NIST Cyber Security Framework (CSF) in detail and how to implement it (CSF 2.0).**
**Answer:**
NIST CSF is a best-practice framework for managing cybersecurity risk aligned with business goals.
_Core Functions (CSF 2.0):_

1. **Govern:** Set strategy, roles, and policies.
2. **Identify:** Know assets, systems, and risks.
3. **Protect:** Apply safeguards (MFA, training, backups).
4. **Detect:** Monitor and detect threats.
5. **Respond:** Contain incidents and communicate.
6. **Recover:** Restore services and improve.
   _Implementation:_ Build a Current Profile, define a Target Profile, find gaps, and create a roadmap. Example: if detection is weak, add log monitoring and alerting tools to close the gap.

**Q20. Key pointers of amendments in ISO 27001 standard (2013 to 2022) and map PDCA to its clauses.**
**Answer:**
_Amendments (2013 to 2022):_ Controls reduced from 114 to 93 and grouped into 4 themes: Organizational, People, Physical, Technological. New or expanded controls include cloud security, threat intelligence, and data masking.
_PDCA Mapping:_

- **Plan:** Clauses 4 (Context), 5 (Leadership), 6 (Planning and Risk Assessment).
- **Do:** Clauses 7 (Support), 8 (Operation and Risk Treatment).
- **Check:** Clause 9 (Performance Evaluation, audits, monitoring).
- **Act:** Clause 10 (Improvement and corrective actions).

**Q21. Explain the importance of Statement of Applicability (SoA) and difference between ISMS & Standard.**
**Answer:**

- **SoA:** A list of all Annex A controls that shows which controls are applied and why others are excluded. It is a key audit document and the security “blueprint.”
- **Standard vs ISMS:** ISO 27001 is the standard (the rulebook). ISMS is your actual system of policies, processes, and controls that follow the rulebook. Example: the standard says “use access control”; the ISMS shows how your company applies it.

**Q22. Explain COBIT and difference between SANS & CIS.**
**Answer:**

- **COBIT:** An IT governance framework from ISACA. It links IT goals to business goals and helps ensure value, risk control, and compliance.
- **SANS vs CIS:**
  - **SANS:** Focuses on training, certifications, and research.
  - **CIS:** Publishes practical security controls and benchmarks (CIS Controls, CIS Benchmarks).

---

## 6. InfoSec Definitions, Policies & Certification

**Q23. Define Asset, Information, Information Security, and ISMS.**
**Answer:**

- **Asset:** Anything valuable to the organization (hardware, data, software, people). Example: a customer database is an asset.
- **Information:** Data with meaning and context. Example: a sales report.
- **Information Security:** Protecting information for confidentiality, integrity, and availability.
- **ISMS:** A structured system of policies, controls, and processes to manage information security.

**Q24. Define Threat, Vulnerability, Information Security Event vs Incident.**
**Answer:**

- **Vulnerability:** A weakness that can be exploited. Example: an unpatched router.
- **Threat:** Something that can exploit a vulnerability. Example: a hacker or malware.
- **Event:** Any observable occurrence in a system. Example: a user login.
- **Incident:** An event that causes harm or breaks policy. Example: a stolen account leading to data theft.

**Q25. Define SoW. Write a SoW for an ideal organization. What IT security infrastructure management would you look into if you owned an IT org?**
**Answer:**

- **SoW (Statement of Work):** A document that defines tasks, deliverables, scope, and timelines.
  _Example SoW:_ “The vendor will run a grey-box penetration test for 2 weeks across the cloud perimeter and deliver a summary and detailed report by Dec 1.”
- **IT Security Infrastructure Management (as an owner):**
  - Identity and access management (MFA, least privilege).
  - Endpoint security (EDR/antivirus).
  - Continuous vulnerability scanning and patching.
  - Network segmentation and firewalls.
  - Reliable backups and disaster recovery.

**Q26. Importance of Policies in an organization. Make 5 policies of different domains.**
**Answer:**
Policies state management’s rules and expectations, reduce confusion, and lower legal and security risk.
_5 Policies:_

1. **Access Control Policy:** Who can access which systems (least privilege).
2. **Clear Desk & Clear Screen Policy:** Protects sensitive information in physical spaces.
3. **Acceptable Use Policy (AUP):** Proper use of company devices and internet.
4. **Data Backup Policy:** Backup frequency, retention, and storage rules.
5. **Incident Response Policy:** Steps for reporting and handling security incidents.

**Q27. Explain Certification process vs Accreditation. Step-by-step process a CISO uses to get certified.**
**Answer:**

- **Certification:** An independent audit confirms the organization meets a standard (like ISO 27001).
- **Accreditation:** The certification body itself is officially approved to issue certificates.
- **CISO Steps to get Certified:**
  1. Define scope and build the ISMS (policies, risk assessment).
  2. Select controls in the SoA and implement them.
  3. Run internal audits and management review.
  4. Stage 1 audit (document review).
  5. Stage 2 audit (evidence and interviews on-site).
  6. Fix non-conformities and receive certification.
