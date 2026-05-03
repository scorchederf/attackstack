---
title: "SILENTTRINITY"
mitre_id: "S0692"
type: "tool"
stix_id: "tool--1244e058-fa10-48cb-b484-0bcf671107ae"
created: "2022-03-23T19:34:30.486Z"
modified: "2025-04-30T13:26:45.728Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors:
  - "Daniel Acevedo, ARMADO"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0692"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0692"
    url: "https://attack.mitre.org/software/S0692"
  - source_name: "SILENTTRINITY"
  - source_name: "Security Affairs SILENTTRINITY July 2019"
    url: "https://securityaffairs.co/wordpress/88021/apt/croatia-government-silenttrinity-malware.html"
  - source_name: "GitHub SILENTTRINITY March 2022"
    url: "https://github.com/byt3bl33d3r/SILENTTRINITY"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "SILENTTRINITY"
platforms:
  - "Windows"
techniques:
  - "T1003.001"
  - "T1007"
  - "T1010"
  - "T1012"
  - "T1018"
  - "T1021.003"
  - "T1021.006"
  - "T1033"
  - "T1041"
  - "T1046"
  - "T1047"
  - "T1055"
  - "T1056.001"
  - "T1056.002"
  - "T1057"
  - "T1059.001"
  - "T1059.003"
  - "T1059.006"
  - "T1069.001"
  - "T1069.002"
  - "T1070"
  - "T1070.004"
  - "T1082"
  - "T1083"
  - "T1087.002"
  - "T1105"
  - "T1106"
  - "T1112"
  - "T1113"
  - "T1115"
  - "T1124"
  - "T1134.001"
  - "T1134.003"
  - "T1135"
  - "T1518.001"
  - "T1543.003"
  - "T1546.001"
  - "T1546.003"
  - "T1546.015"
  - "T1547.001"
  - "T1548.002"
  - "T1552.006"
  - "T1555.003"
  - "T1555.004"
  - "T1556"
  - "T1558.003"
  - "T1559.001"
  - "T1564.003"
  - "T1620"
  - "T1680"
  - "T1685"
  - "T1689"
  - "T1690"
---

[[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY]] is an open source remote administration and post-exploitation framework primarily written in Python that includes stagers written in Powershell, C, and Boo. [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY]] was used in a 2019 campaign against Croatian government agencies by unidentified cyber actors.([GitHub SILENTTRINITY March 2022](https://github.com/byt3bl33d3r/SILENTTRINITY))([Security Affairs SILENTTRINITY July 2019](https://securityaffairs.co/wordpress/88021/apt/croatia-government-silenttrinity-malware.html))

- [[ws/mitre/tools/silenttrinity_s0692-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.001-lsass-memory|T1003.001 LSASS Memory]]
- [[kb/mitre/techniques/T1007-system-service-discovery|T1007 System Service Discovery]]
- [[kb/mitre/techniques/T1010-application-window-discovery|T1010 Application Window Discovery]]
- [[kb/mitre/techniques/T1012-query-registry|T1012 Query Registry]]
- [[kb/mitre/techniques/T1018-remote-system-discovery|T1018 Remote System Discovery]]
- [[kb/mitre/techniques/T1021.003-distributed-component-object-model|T1021.003 Distributed Component Object Model]]
- [[kb/mitre/techniques/T1021.006-windows-remote-management|T1021.006 Windows Remote Management]]
- [[kb/mitre/techniques/T1033-system-owner-user-discovery|T1033 System Owner/User Discovery]]
- [[kb/mitre/techniques/T1041-exfiltration-over-c2-channel|T1041 Exfiltration Over C2 Channel]]
- [[kb/mitre/techniques/T1046-network-service-discovery|T1046 Network Service Discovery]]
- [[kb/mitre/techniques/T1047-windows-management-instrumentation|T1047 Windows Management Instrumentation]]
- [[kb/mitre/techniques/T1055-process-injection|T1055 Process Injection]]
- [[kb/mitre/techniques/T1056.001-keylogging|T1056.001 Keylogging]]
- [[kb/mitre/techniques/T1056.002-gui-input-capture|T1056.002 GUI Input Capture]]
- [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]
- [[kb/mitre/techniques/T1059.001-powershell|T1059.001 PowerShell]]
- [[kb/mitre/techniques/T1059.003-windows-command-shell|T1059.003 Windows Command Shell]]
- [[kb/mitre/techniques/T1059.006-python|T1059.006 Python]]
- [[kb/mitre/techniques/T1069.001-local-groups|T1069.001 Local Groups]]
- [[kb/mitre/techniques/T1069.002-domain-groups|T1069.002 Domain Groups]]
- [[kb/mitre/techniques/T1070-indicator-removal|T1070 Indicator Removal]]
  - [[kb/mitre/techniques/T1070.004-file-deletion|T1070.004 File Deletion]]
- [[kb/mitre/techniques/T1082-system-information-discovery|T1082 System Information Discovery]]
- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1087.002-domain-account|T1087.002 Domain Account]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1106-native-api|T1106 Native API]]
- [[kb/mitre/techniques/T1112-modify-registry|T1112 Modify Registry]]
- [[kb/mitre/techniques/T1113-screen-capture|T1113 Screen Capture]]
- [[kb/mitre/techniques/T1115-clipboard-data|T1115 Clipboard Data]]
- [[kb/mitre/techniques/T1124-system-time-discovery|T1124 System Time Discovery]]
- [[kb/mitre/techniques/T1134.001-token-impersonation-theft|T1134.001 Token Impersonation/Theft]]
- [[kb/mitre/techniques/T1134.003-make-and-impersonate-token|T1134.003 Make and Impersonate Token]]
- [[kb/mitre/techniques/T1135-network-share-discovery|T1135 Network Share Discovery]]
- [[kb/mitre/techniques/T1518.001-security-software-discovery|T1518.001 Security Software Discovery]]
- [[kb/mitre/techniques/T1543.003-windows-service|T1543.003 Windows Service]]
- [[kb/mitre/techniques/T1546.001-change-default-file-association|T1546.001 Change Default File Association]]
- [[kb/mitre/techniques/T1546.003-windows-management-instrumentation-event-subscription|T1546.003 Windows Management Instrumentation Event Subscription]]
- [[kb/mitre/techniques/T1546.015-component-object-model-hijacking|T1546.015 Component Object Model Hijacking]]
- [[kb/mitre/techniques/T1547.001-registry-run-keys-startup-folder|T1547.001 Registry Run Keys / Startup Folder]]
- [[kb/mitre/techniques/T1548.002-bypass-user-account-control|T1548.002 Bypass User Account Control]]
- [[kb/mitre/techniques/T1552.006-group-policy-preferences|T1552.006 Group Policy Preferences]]
- [[kb/mitre/techniques/T1555.003-credentials-from-web-browsers|T1555.003 Credentials from Web Browsers]]
- [[kb/mitre/techniques/T1555.004-windows-credential-manager|T1555.004 Windows Credential Manager]]
- [[kb/mitre/techniques/T1556-modify-authentication-process|T1556 Modify Authentication Process]]
- [[kb/mitre/techniques/T1558.003-kerberoasting|T1558.003 Kerberoasting]]
- [[kb/mitre/techniques/T1559.001-component-object-model|T1559.001 Component Object Model]]
- [[kb/mitre/techniques/T1564.003-hidden-window|T1564.003 Hidden Window]]
- [[kb/mitre/techniques/T1620-reflective-code-loading|T1620 Reflective Code Loading]]
- [[kb/mitre/techniques/T1680-local-storage-discovery|T1680 Local Storage Discovery]]
- [[kb/mitre/techniques/T1685-disable-or-modify-tools|T1685 Disable or Modify Tools]]
- [[kb/mitre/techniques/T1689-downgrade-attack|T1689 Downgrade Attack]]
- [[kb/mitre/techniques/T1690-prevent-command-history-logging|T1690 Prevent Command History Logging]]

## References

- [Security Affairs SILENTTRINITY July 2019](https://securityaffairs.co/wordpress/88021/apt/croatia-government-silenttrinity-malware.html)
- [GitHub SILENTTRINITY March 2022](https://github.com/byt3bl33d3r/SILENTTRINITY)
