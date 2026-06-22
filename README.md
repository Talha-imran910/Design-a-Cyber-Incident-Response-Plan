# Cyber Incident Response Plan Report

**Prepared for:** Internee.pk Cybersecurity Internship\
**Prepared by:** Talha Imran\
**Date:** June 23, 2026

## 1. Executive Summary

This report documents the design and simulation of a Cyber Incident
Response Plan (CIRP) tailored for Internee.pk. The objective was to
establish a structured, industry-compliant methodology for handling
ransomware incidents, utilizing the MITRE ATT&CK framework for threat
mapping.

## 2. MITRE ATT&CK Mapping

  Technique ID   Name                        Relevance
  -------------- --------------------------- -------------------------------
  T1566          Phishing                    Primary attack vector
  T1486          Data Encrypted for Impact   Ransomware payload
  T1490          Inhibit System Recovery     Disabling backups
  T1489          Service Stop                Terminating security services

## 3. Ransomware Simulation Results

-   Attack Vector: Phishing (T1566)
-   Detection: Immediate via automated SIEM alerts.
-   Containment: Network isolation within 5 minutes.
-   Outcome: 100% data recovery using established backup procedures.

## 4. Staff Training Protocols

-   Immediately disconnect from the network if a suspicious note
    (`README_DECRYPT.txt`) is observed.
-   Never pay the ransom.
-   Adhere to strict password policies (12+ characters, 2FA, 90-day
    rotation).

## 5. Conclusion

The simulated exercise confirms that our proposed IRP is robust and
effective. Regular testing and staff awareness training remain
cornerstones of our defense strategy.
