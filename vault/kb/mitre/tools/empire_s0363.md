---
title: "Empire"
mitre_id: "S0363"
type: "tool"
stix_id: "tool--3433a9e8-1c47-4320-b9bf-ed449061d1c3"
created: "2019-03-11T14:13:40.648Z"
modified: "2025-10-24T03:33:19.777Z"
version: "1.8"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0363"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0363"
    url: "https://attack.mitre.org/software/S0363"
  - source_name: "EmPyre"
  - source_name: "PowerShell Empire"
  - source_name: "Github PowerShell Empire"
    url: "https://github.com/PowerShellEmpire/Empire"
  - source_name: "GitHub ATTACK Empire"
    url: "https://github.com/dstepanic/attck_empire"
  - source_name: "NCSC Joint Report Public Tools"
    url: "https://www.ncsc.gov.uk/report/joint-report-on-publicly-available-hacking-tools"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/linux"
  - "os/mac"
  - "os/windows"
aliases:
  - "Empire"
  - "EmPyre"
  - "PowerShell Empire"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
techniques:
  - "T1003.001"
  - "T1016"
  - "T1020"
  - "T1021.003"
  - "T1021.004"
  - "T1027.010"
  - "T1033"
  - "T1040"
  - "T1041"
  - "T1046"
  - "T1047"
  - "T1049"
  - "T1053.005"
  - "T1055"
  - "T1056.001"
  - "T1056.004"
  - "T1057"
  - "T1059"
  - "T1059.001"
  - "T1059.003"
  - "T1068"
  - "T1070.006"
  - "T1071.001"
  - "T1082"
  - "T1083"
  - "T1087.001"
  - "T1087.002"
  - "T1102.002"
  - "T1105"
  - "T1106"
  - "T1113"
  - "T1114.001"
  - "T1115"
  - "T1119"
  - "T1125"
  - "T1127.001"
  - "T1134"
  - "T1134.002"
  - "T1134.005"
  - "T1135"
  - "T1136.001"
  - "T1136.002"
  - "T1210"
  - "T1217"
  - "T1482"
  - "T1484.001"
  - "T1518.001"
  - "T1543.003"
  - "T1546.008"
  - "T1547.001"
  - "T1547.005"
  - "T1547.009"
  - "T1548.002"
  - "T1550.002"
  - "T1552.001"
  - "T1552.004"
  - "T1555.001"
  - "T1555.003"
  - "T1557.001"
  - "T1558.001"
  - "T1558.002"
  - "T1558.003"
  - "T1560"
  - "T1567.001"
  - "T1567.002"
  - "T1569.002"
  - "T1573.002"
  - "T1574.001"
  - "T1574.004"
  - "T1574.007"
  - "T1574.008"
  - "T1574.009"
  - "T1615"
---

[[kb/mitre/tools/empire_s0363|Empire]] is an open-source, cross-platform remote administration and post-exploitation framework that is publicly available on GitHub. While the tool itself is primarily written in Python, the post-exploitation agents are written in pure [[kb/mitre/techniques/T1059.001-powershell|PowerShell]] for Windows and Python for Linux/macOS. [[kb/mitre/tools/empire_s0363|Empire]] was one of five tools singled out by a joint report on public hacking tools being widely used by adversaries.([NCSC Joint Report Public Tools](https://www.ncsc.gov.uk/report/joint-report-on-publicly-available-hacking-tools))([Github PowerShell Empire](https://github.com/PowerShellEmpire/Empire))([GitHub ATTACK Empire](https://github.com/dstepanic/attck_empire))

- [[ws/mitre/tools/empire_s0363-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.001-lsass-memory|T1003.001 LSASS Memory]]
- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1020-automated-exfiltration|T1020 Automated Exfiltration]]
- [[kb/mitre/techniques/T1021.003-distributed-component-object-model|T1021.003 Distributed Component Object Model]]
- [[kb/mitre/techniques/T1021.004-ssh|T1021.004 SSH]]
- [[kb/mitre/techniques/T1027.010-command-obfuscation|T1027.010 Command Obfuscation]]
- [[kb/mitre/techniques/T1033-system-owner-user-discovery|T1033 System Owner/User Discovery]]
- [[kb/mitre/techniques/T1040-network-sniffing|T1040 Network Sniffing]]
- [[kb/mitre/techniques/T1041-exfiltration-over-c2-channel|T1041 Exfiltration Over C2 Channel]]
- [[kb/mitre/techniques/T1046-network-service-discovery|T1046 Network Service Discovery]]
- [[kb/mitre/techniques/T1047-windows-management-instrumentation|T1047 Windows Management Instrumentation]]
- [[kb/mitre/techniques/T1049-system-network-connections-discovery|T1049 System Network Connections Discovery]]
- [[kb/mitre/techniques/T1053.005-scheduled-task|T1053.005 Scheduled Task]]
- [[kb/mitre/techniques/T1055-process-injection|T1055 Process Injection]]
- [[kb/mitre/techniques/T1056.001-keylogging|T1056.001 Keylogging]]
- [[kb/mitre/techniques/T1056.004-credential-api-hooking|T1056.004 Credential API Hooking]]
- [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]
- [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|T1059 Command and Scripting Interpreter]]
  - [[kb/mitre/techniques/T1059.001-powershell|T1059.001 PowerShell]]
  - [[kb/mitre/techniques/T1059.003-windows-command-shell|T1059.003 Windows Command Shell]]
- [[kb/mitre/techniques/T1068-exploitation-for-privilege-escalation|T1068 Exploitation for Privilege Escalation]]
- [[kb/mitre/techniques/T1070.006-timestomp|T1070.006 Timestomp]]
- [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
- [[kb/mitre/techniques/T1082-system-information-discovery|T1082 System Information Discovery]]
- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1087.001-local-account|T1087.001 Local Account]]
- [[kb/mitre/techniques/T1087.002-domain-account|T1087.002 Domain Account]]
- [[kb/mitre/techniques/T1102.002-bidirectional-communication|T1102.002 Bidirectional Communication]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1106-native-api|T1106 Native API]]
- [[kb/mitre/techniques/T1113-screen-capture|T1113 Screen Capture]]
- [[kb/mitre/techniques/T1114.001-local-email-collection|T1114.001 Local Email Collection]]
- [[kb/mitre/techniques/T1115-clipboard-data|T1115 Clipboard Data]]
- [[kb/mitre/techniques/T1119-automated-collection|T1119 Automated Collection]]
- [[kb/mitre/techniques/T1125-video-capture|T1125 Video Capture]]
- [[kb/mitre/techniques/T1127.001-msbuild|T1127.001 MSBuild]]
- [[kb/mitre/techniques/T1134-access-token-manipulation|T1134 Access Token Manipulation]]
  - [[kb/mitre/techniques/T1134.002-create-process-with-token|T1134.002 Create Process with Token]]
  - [[kb/mitre/techniques/T1134.005-sid-history-injection|T1134.005 SID-History Injection]]
- [[kb/mitre/techniques/T1135-network-share-discovery|T1135 Network Share Discovery]]
- [[kb/mitre/techniques/T1136.001-local-account|T1136.001 Local Account]]
- [[kb/mitre/techniques/T1136.002-domain-account|T1136.002 Domain Account]]
- [[kb/mitre/techniques/T1210-exploitation-of-remote-services|T1210 Exploitation of Remote Services]]
- [[kb/mitre/techniques/T1217-browser-information-discovery|T1217 Browser Information Discovery]]
- [[kb/mitre/techniques/T1482-domain-trust-discovery|T1482 Domain Trust Discovery]]
- [[kb/mitre/techniques/T1484.001-group-policy-modification|T1484.001 Group Policy Modification]]
- [[kb/mitre/techniques/T1518.001-security-software-discovery|T1518.001 Security Software Discovery]]
- [[kb/mitre/techniques/T1543.003-windows-service|T1543.003 Windows Service]]
- [[kb/mitre/techniques/T1546.008-accessibility-features|T1546.008 Accessibility Features]]
- [[kb/mitre/techniques/T1547.001-registry-run-keys-startup-folder|T1547.001 Registry Run Keys / Startup Folder]]
- [[kb/mitre/techniques/T1547.005-security-support-provider|T1547.005 Security Support Provider]]
- [[kb/mitre/techniques/T1547.009-shortcut-modification|T1547.009 Shortcut Modification]]
- [[kb/mitre/techniques/T1548.002-bypass-user-account-control|T1548.002 Bypass User Account Control]]
- [[kb/mitre/techniques/T1550.002-pass-the-hash|T1550.002 Pass the Hash]]
- [[kb/mitre/techniques/T1552.001-credentials-in-files|T1552.001 Credentials In Files]]
- [[kb/mitre/techniques/T1552.004-private-keys|T1552.004 Private Keys]]
- [[kb/mitre/techniques/T1555.001-keychain|T1555.001 Keychain]]
- [[kb/mitre/techniques/T1555.003-credentials-from-web-browsers|T1555.003 Credentials from Web Browsers]]
- [[kb/mitre/techniques/T1557.001-name-resolution-poisoning-and-smb-relay|T1557.001 Name Resolution Poisoning and SMB Relay]]
- [[kb/mitre/techniques/T1558.001-golden-ticket|T1558.001 Golden Ticket]]
- [[kb/mitre/techniques/T1558.002-silver-ticket|T1558.002 Silver Ticket]]
- [[kb/mitre/techniques/T1558.003-kerberoasting|T1558.003 Kerberoasting]]
- [[kb/mitre/techniques/T1560-archive-collected-data|T1560 Archive Collected Data]]
- [[kb/mitre/techniques/T1567.001-exfiltration-to-code-repository|T1567.001 Exfiltration to Code Repository]]
- [[kb/mitre/techniques/T1567.002-exfiltration-to-cloud-storage|T1567.002 Exfiltration to Cloud Storage]]
- [[kb/mitre/techniques/T1569.002-service-execution|T1569.002 Service Execution]]
- [[kb/mitre/techniques/T1573.002-asymmetric-cryptography|T1573.002 Asymmetric Cryptography]]
- [[kb/mitre/techniques/T1574.001-dll|T1574.001 DLL]]
- [[kb/mitre/techniques/T1574.004-dylib-hijacking|T1574.004 Dylib Hijacking]]
- [[kb/mitre/techniques/T1574.007-path-interception-by-path-environment-variable|T1574.007 Path Interception by PATH Environment Variable]]
- [[kb/mitre/techniques/T1574.008-path-interception-by-search-order-hijacking|T1574.008 Path Interception by Search Order Hijacking]]
- [[kb/mitre/techniques/T1574.009-path-interception-by-unquoted-path|T1574.009 Path Interception by Unquoted Path]]
- [[kb/mitre/techniques/T1615-group-policy-discovery|T1615 Group Policy Discovery]]

## References

- [Github PowerShell Empire](https://github.com/PowerShellEmpire/Empire)
- [GitHub ATTACK Empire](https://github.com/dstepanic/attck_empire)
- [NCSC Joint Report Public Tools](https://www.ncsc.gov.uk/report/joint-report-on-publicly-available-hacking-tools)
