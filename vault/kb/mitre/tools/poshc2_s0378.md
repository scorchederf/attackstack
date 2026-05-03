---
title: "PoshC2"
mitre_id: "S0378"
type: "tool"
stix_id: "tool--4b57c098-f043-4da2-83ef-7588a6d426bc"
created: "2019-04-23T12:31:58.125Z"
modified: "2025-04-16T20:38:51.558Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0378"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0378"
    url: "https://attack.mitre.org/software/S0378"
  - source_name: "GitHub PoshC2"
    url: "https://github.com/nettitude/PoshC2_Python"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/linux"
  - "os/mac"
  - "os/windows"
aliases:
  - "PoshC2"
platforms:
  - "Windows"
  - "Linux"
  - "macOS"
techniques:
  - "T1003.001"
  - "T1007"
  - "T1016"
  - "T1040"
  - "T1046"
  - "T1047"
  - "T1049"
  - "T1055"
  - "T1056.001"
  - "T1068"
  - "T1069.001"
  - "T1071.001"
  - "T1082"
  - "T1083"
  - "T1087.001"
  - "T1087.002"
  - "T1090"
  - "T1110"
  - "T1119"
  - "T1134"
  - "T1134.002"
  - "T1201"
  - "T1210"
  - "T1482"
  - "T1546.003"
  - "T1548.002"
  - "T1550.002"
  - "T1552.001"
  - "T1555"
  - "T1557.001"
  - "T1560.001"
  - "T1569.002"
---

[[kb/mitre/tools/poshc2_s0378|PoshC2]] is an open source remote administration and post-exploitation framework that is publicly available on GitHub. The server-side components of the tool are primarily written in Python, while the implants are written in [[kb/mitre/techniques/T1059.001-powershell|PowerShell]]. Although [[kb/mitre/tools/poshc2_s0378|PoshC2]] is primarily focused on Windows implantation, it does contain a basic Python dropper for Linux/macOS.([GitHub PoshC2](https://github.com/nettitude/PoshC2_Python))

- [[ws/mitre/tools/poshc2_s0378-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.001-lsass-memory|T1003.001 LSASS Memory]]
- [[kb/mitre/techniques/T1007-system-service-discovery|T1007 System Service Discovery]]
- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1040-network-sniffing|T1040 Network Sniffing]]
- [[kb/mitre/techniques/T1046-network-service-discovery|T1046 Network Service Discovery]]
- [[kb/mitre/techniques/T1047-windows-management-instrumentation|T1047 Windows Management Instrumentation]]
- [[kb/mitre/techniques/T1049-system-network-connections-discovery|T1049 System Network Connections Discovery]]
- [[kb/mitre/techniques/T1055-process-injection|T1055 Process Injection]]
- [[kb/mitre/techniques/T1056.001-keylogging|T1056.001 Keylogging]]
- [[kb/mitre/techniques/T1068-exploitation-for-privilege-escalation|T1068 Exploitation for Privilege Escalation]]
- [[kb/mitre/techniques/T1069.001-local-groups|T1069.001 Local Groups]]
- [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
- [[kb/mitre/techniques/T1082-system-information-discovery|T1082 System Information Discovery]]
- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1087.001-local-account|T1087.001 Local Account]]
- [[kb/mitre/techniques/T1087.002-domain-account|T1087.002 Domain Account]]
- [[kb/mitre/techniques/T1090-proxy|T1090 Proxy]]
- [[kb/mitre/techniques/T1110-brute-force|T1110 Brute Force]]
- [[kb/mitre/techniques/T1119-automated-collection|T1119 Automated Collection]]
- [[kb/mitre/techniques/T1134-access-token-manipulation|T1134 Access Token Manipulation]]
  - [[kb/mitre/techniques/T1134.002-create-process-with-token|T1134.002 Create Process with Token]]
- [[kb/mitre/techniques/T1201-password-policy-discovery|T1201 Password Policy Discovery]]
- [[kb/mitre/techniques/T1210-exploitation-of-remote-services|T1210 Exploitation of Remote Services]]
- [[kb/mitre/techniques/T1482-domain-trust-discovery|T1482 Domain Trust Discovery]]
- [[kb/mitre/techniques/T1546.003-windows-management-instrumentation-event-subscription|T1546.003 Windows Management Instrumentation Event Subscription]]
- [[kb/mitre/techniques/T1548.002-bypass-user-account-control|T1548.002 Bypass User Account Control]]
- [[kb/mitre/techniques/T1550.002-pass-the-hash|T1550.002 Pass the Hash]]
- [[kb/mitre/techniques/T1552.001-credentials-in-files|T1552.001 Credentials In Files]]
- [[kb/mitre/techniques/T1555-credentials-from-password-stores|T1555 Credentials from Password Stores]]
- [[kb/mitre/techniques/T1557.001-name-resolution-poisoning-and-smb-relay|T1557.001 Name Resolution Poisoning and SMB Relay]]
- [[kb/mitre/techniques/T1560.001-archive-via-utility|T1560.001 Archive via Utility]]
- [[kb/mitre/techniques/T1569.002-service-execution|T1569.002 Service Execution]]

## References

- [GitHub PoshC2](https://github.com/nettitude/PoshC2_Python)
