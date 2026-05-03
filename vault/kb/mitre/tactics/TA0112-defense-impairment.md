---
title: "Defense Impairment"
mitre_id: "TA0112"
type: "tactic"
stix_id: "x-mitre-tactic--43c49635-f2fa-44f2-92b9-0ee980bbf4ef"
created: "2026-04-14T22:53:16.228Z"
modified: "2026-04-16T20:08:47.884Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/tactics/TA0112"
external_references:
  - source_name: "mitre-attack"
    external_id: "TA0112"
    url: "https://attack.mitre.org/tactics/TA0112"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tactic"
  - "tactic/defense-impairment"
shortname: "defense-impairment"
technique_count: 56
techniques:
  - "T1112"
  - "T1207"
  - "T1222"
  - "T1222.001"
  - "T1222.002"
  - "T1484"
  - "T1484.001"
  - "T1484.002"
  - "T1553"
  - "T1553.001"
  - "T1553.002"
  - "T1553.003"
  - "T1553.004"
  - "T1553.005"
  - "T1553.006"
  - "T1556"
  - "T1556.001"
  - "T1556.002"
  - "T1556.003"
  - "T1556.004"
  - "T1556.005"
  - "T1556.006"
  - "T1556.007"
  - "T1556.008"
  - "T1556.009"
  - "T1578"
  - "T1578.001"
  - "T1578.002"
  - "T1578.003"
  - "T1578.004"
  - "T1578.005"
  - "T1599"
  - "T1599.001"
  - "T1600"
  - "T1600.001"
  - "T1600.002"
  - "T1601"
  - "T1601.001"
  - "T1601.002"
  - "T1647"
  - "T1666"
  - "T1685"
  - "T1685.001"
  - "T1685.002"
  - "T1685.003"
  - "T1685.004"
  - "T1685.005"
  - "T1685.006"
  - "T1686"
  - "T1686.001"
  - "T1686.002"
  - "T1686.003"
  - "T1687"
  - "T1688"
  - "T1689"
  - "T1690"
---

The adversary is trying to break security mechanisms, pipelines, and tooling so defenders can’t see or trust what’s happening.

Defense Impairment consists of techniques that degrade, disable, or undermine the effectiveness and trustworthiness of security controls and monitoring mechanisms. These techniques are characterized by direct interference with defensive systems. The goal is to reduce defenders’ ability to detect, interpret, or respond to adversary activity.

- [[ws/mitre/tactics/TA0112-defense-impairment-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1112-modify-registry|T1112 Modify Registry]]
- [[kb/mitre/techniques/T1207-rogue-domain-controller|T1207 Rogue Domain Controller]]
- [[kb/mitre/techniques/T1222-file-and-directory-permissions-modification|T1222 File and Directory Permissions Modification]]
  - [[kb/mitre/techniques/T1222.001-windows-permissions|T1222.001 Windows Permissions]]
  - [[kb/mitre/techniques/T1222.002-linux-and-mac-permissions|T1222.002 Linux and Mac Permissions]]
- [[kb/mitre/techniques/T1484-domain-or-tenant-policy-modification|T1484 Domain or Tenant Policy Modification]]
  - [[kb/mitre/techniques/T1484.001-group-policy-modification|T1484.001 Group Policy Modification]]
  - [[kb/mitre/techniques/T1484.002-trust-modification|T1484.002 Trust Modification]]
- [[kb/mitre/techniques/T1553-subvert-trust-controls|T1553 Subvert Trust Controls]]
  - [[kb/mitre/techniques/T1553.001-gatekeeper-bypass|T1553.001 Gatekeeper Bypass]]
  - [[kb/mitre/techniques/T1553.002-code-signing|T1553.002 Code Signing]]
  - [[kb/mitre/techniques/T1553.003-sip-and-trust-provider-hijacking|T1553.003 SIP and Trust Provider Hijacking]]
  - [[kb/mitre/techniques/T1553.004-install-root-certificate|T1553.004 Install Root Certificate]]
  - [[kb/mitre/techniques/T1553.005-mark-of-the-web-bypass|T1553.005 Mark-of-the-Web Bypass]]
  - [[kb/mitre/techniques/T1553.006-code-signing-policy-modification|T1553.006 Code Signing Policy Modification]]
- [[kb/mitre/techniques/T1556-modify-authentication-process|T1556 Modify Authentication Process]]
  - [[kb/mitre/techniques/T1556.001-domain-controller-authentication|T1556.001 Domain Controller Authentication]]
  - [[kb/mitre/techniques/T1556.002-password-filter-dll|T1556.002 Password Filter DLL]]
  - [[kb/mitre/techniques/T1556.003-pluggable-authentication-modules|T1556.003 Pluggable Authentication Modules]]
  - [[kb/mitre/techniques/T1556.004-network-device-authentication|T1556.004 Network Device Authentication]]
  - [[kb/mitre/techniques/T1556.005-reversible-encryption|T1556.005 Reversible Encryption]]
  - [[kb/mitre/techniques/T1556.006-multi-factor-authentication|T1556.006 Multi-Factor Authentication]]
  - [[kb/mitre/techniques/T1556.007-hybrid-identity|T1556.007 Hybrid Identity]]
  - [[kb/mitre/techniques/T1556.008-network-provider-dll|T1556.008 Network Provider DLL]]
  - [[kb/mitre/techniques/T1556.009-conditional-access-policies|T1556.009 Conditional Access Policies]]
- [[kb/mitre/techniques/T1578-modify-cloud-compute-infrastructure|T1578 Modify Cloud Compute Infrastructure]]
  - [[kb/mitre/techniques/T1578.001-create-snapshot|T1578.001 Create Snapshot]]
  - [[kb/mitre/techniques/T1578.002-create-cloud-instance|T1578.002 Create Cloud Instance]]
  - [[kb/mitre/techniques/T1578.003-delete-cloud-instance|T1578.003 Delete Cloud Instance]]
  - [[kb/mitre/techniques/T1578.004-revert-cloud-instance|T1578.004 Revert Cloud Instance]]
  - [[kb/mitre/techniques/T1578.005-modify-cloud-compute-configurations|T1578.005 Modify Cloud Compute Configurations]]
- [[kb/mitre/techniques/T1599-network-boundary-bridging|T1599 Network Boundary Bridging]]
  - [[kb/mitre/techniques/T1599.001-network-address-translation-traversal|T1599.001 Network Address Translation Traversal]]
- [[kb/mitre/techniques/T1600-weaken-encryption|T1600 Weaken Encryption]]
  - [[kb/mitre/techniques/T1600.001-reduce-key-space|T1600.001 Reduce Key Space]]
  - [[kb/mitre/techniques/T1600.002-disable-crypto-hardware|T1600.002 Disable Crypto Hardware]]
- [[kb/mitre/techniques/T1601-modify-system-image|T1601 Modify System Image]]
  - [[kb/mitre/techniques/T1601.001-patch-system-image|T1601.001 Patch System Image]]
  - [[kb/mitre/techniques/T1601.002-downgrade-system-image|T1601.002 Downgrade System Image]]
- [[kb/mitre/techniques/T1647-plist-file-modification|T1647 Plist File Modification]]
- [[kb/mitre/techniques/T1666-modify-cloud-resource-hierarchy|T1666 Modify Cloud Resource Hierarchy]]
- [[kb/mitre/techniques/T1685-disable-or-modify-tools|T1685 Disable or Modify Tools]]
  - [[kb/mitre/techniques/T1685.001-disable-or-modify-windows-event-log|T1685.001 Disable or Modify Windows Event Log]]
  - [[kb/mitre/techniques/T1685.002-disable-or-modify-cloud-log|T1685.002 Disable or Modify Cloud Log]]
  - [[kb/mitre/techniques/T1685.003-modify-or-spoof-tool-ui|T1685.003 Modify or Spoof Tool UI]]
  - [[kb/mitre/techniques/T1685.004-disable-or-modify-linux-audit-system-log|T1685.004 Disable or Modify Linux Audit System Log]]
  - [[kb/mitre/techniques/T1685.005-clear-windows-event-logs|T1685.005 Clear Windows Event Logs]]
  - [[kb/mitre/techniques/T1685.006-clear-linux-or-mac-system-logs|T1685.006 Clear Linux or Mac System Logs]]
- [[kb/mitre/techniques/T1686-disable-or-modify-system-firewall|T1686 Disable or Modify System Firewall]]
  - [[kb/mitre/techniques/T1686.001-cloud-firewall|T1686.001 Cloud Firewall]]
  - [[kb/mitre/techniques/T1686.002-network-device-firewall|T1686.002 Network Device Firewall]]
  - [[kb/mitre/techniques/T1686.003-windows-host-firewall|T1686.003 Windows Host Firewall]]
- [[kb/mitre/techniques/T1687-exploitation-for-defense-impairment|T1687 Exploitation for Defense Impairment]]
- [[kb/mitre/techniques/T1688-safe-mode-boot|T1688 Safe Mode Boot]]
- [[kb/mitre/techniques/T1689-downgrade-attack|T1689 Downgrade Attack]]
- [[kb/mitre/techniques/T1690-prevent-command-history-logging|T1690 Prevent Command History Logging]]

## References

None.
