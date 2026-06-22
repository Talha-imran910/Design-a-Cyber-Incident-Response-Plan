# Cyber Incident Response Plan
## Internee.pk — Confidential
### Version 1.0 | June 2026

---

## 1. PURPOSE
This Incident Response Plan (IRP) defines procedures for 
detecting, containing, eradicating, and recovering from 
cybersecurity incidents at Internee.pk.

---

## 2. INCIDENT RESPONSE TEAM

| Role | Responsibility |
|------|---------------|
| IR Lead | Overall coordination |
| Security Analyst | Detection & Analysis |
| System Admin | Containment & Recovery |
| Management | Communication & Decisions |
| Legal/HR | Compliance & Reporting |

---

## 3. INCIDENT SEVERITY LEVELS

| Level | Description | Response Time |
|-------|-------------|---------------|
| P1 CRITICAL | Ransomware, Data Breach | Immediate (< 1 hour) |
| P2 HIGH | Unauthorized Access | 4 hours |
| P3 MEDIUM | Malware Detection | 24 hours |
| P4 LOW | Policy Violation | 72 hours |

---

## 4. INCIDENT RESPONSE PHASES

### Phase 1 — PREPARATION
- Maintain updated asset inventory
- Deploy Wazuh EDR on all endpoints
- Configure automated alerts
- Regular staff training on phishing
- Maintain offline backups

### Phase 2 — IDENTIFICATION
Detection Sources:
- Wazuh SIEM alerts
- Unusual network traffic
- User reports
- File integrity alerts

Indicators of Compromise (IOC):
- Files with .locked/.encrypted extension
- Ransom note files (README_DECRYPT.txt)
- Unusual CPU/disk activity
- Failed backup jobs

### Phase 3 — CONTAINMENT
Immediate Actions:
1. Isolate affected systems from network
2. Disable compromised user accounts
3. Preserve system state for forensics
4. Notify IR team immediately

### Phase 4 — ERADICATION
1. Identify attack vector (MITRE ATT&CK mapping)
2. Remove malicious files/processes
3. Apply security patches
4. Reset compromised credentials
5. Scan all systems for persistence

### Phase 5 — RECOVERY
1. Restore from clean backups
2. Verify system integrity
3. Monitor for re-infection
4. Gradually restore services
5. Confirm normal operations

### Phase 6 — LESSONS LEARNED
1. Document full incident timeline
2. Identify what failed
3. Update security controls
4. Conduct staff training
5. Update IRP document

---

## 5. RANSOMWARE SPECIFIC PROCEDURES

### Detection Indicators:
- Wazuh FIM alerts for mass file changes
- .locked/.encrypted file extensions
- README_DECRYPT.txt creation
- Shadow copy deletion attempts

### Response Steps:
1. IMMEDIATELY disconnect from network
2. Do NOT pay ransom
3. Contact IR team
4. Preserve encrypted files
5. Restore from last clean backup
6. Report to authorities

### MITRE ATT&CK Mapping:
- T1566 — Phishing (Initial Access)
- T1059 — Scripting (Execution)
- T1486 — Data Encrypted for Impact
- T1490 — Inhibit System Recovery
- T1489 — Service Stop

---

## 6. COMMUNICATION PLAN

### Internal:
- Notify management within 1 hour
- Update staff via secure channel
- Daily status updates during incident

### External:
- Notify affected customers if data breached
- Report to regulators if required
- Coordinate with law enforcement for major incidents

---

## 7. RECOVERY TIME OBJECTIVES

| System | RTO | RPO |
|--------|-----|-----|
| Core Website | 4 hours | 24 hours |
| User Database | 2 hours | 1 hour |
| Email Systems | 8 hours | 24 hours |
| File Servers | 6 hours | 4 hours |

---

## 8. CONTACT LIST

| Contact | Role | Action |
|---------|------|--------|
| Security Team | First responders | Call immediately |
| System Admin | Infrastructure | Isolate systems |
| Management | Decisions | Notify within 1hr |
| Legal | Compliance | If data breached |

---

## 9. SIMULATION RESULTS

Ransomware simulation was conducted on June 2025:
- Attack Vector: Phishing email (T1566)
- Files Affected: 4 test files
- Detection Time: Immediate (Wazuh alert)
- Containment Time: < 5 minutes
- Recovery Time: < 10 minutes
- Outcome: All files successfully recovered
