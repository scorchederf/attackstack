---
title: "PowerSploit"
mitre_id: "S0194"
type: "tool"
stix_id: "tool--13cd9151-83b7-410d-9f98-25d0f0d1d80d"
created: "2018-04-18T17:59:24.739Z"
modified: "2025-04-16T20:38:50.246Z"
version: "1.6"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0194"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0194"
    url: "https://attack.mitre.org/software/S0194"
  - source_name: "PowerShellMagazine PowerSploit July 2014"
    url: "http://www.powershellmagazine.com/2014/07/08/powersploit/"
  - source_name: "GitHub PowerSploit May 2012"
    url: "https://github.com/PowerShellMafia/PowerSploit"
  - source_name: "PowerSploit Documentation"
    url: "http://powersploit.readthedocs.io"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "PowerSploit"
platforms:
  - "Windows"
techniques:
  - "T1003.001"
  - "T1005"
  - "T1012"
  - "T1027.005"
  - "T1027.010"
  - "T1047"
  - "T1053.005"
  - "T1055.001"
  - "T1056.001"
  - "T1057"
  - "T1059.001"
  - "T1087.001"
  - "T1113"
  - "T1123"
  - "T1134"
  - "T1482"
  - "T1543.003"
  - "T1547.001"
  - "T1547.005"
  - "T1552.002"
  - "T1552.006"
  - "T1555.004"
  - "T1558.003"
  - "T1574.001"
  - "T1574.007"
  - "T1574.008"
  - "T1574.009"
  - "T1620"
---

[[kb/mitre/tools/powersploit_s0194|PowerSploit]] is an open source, offensive security framework comprised of [[kb/mitre/techniques/T1059.001-powershell|PowerShell]] modules and scripts that perform a wide range of tasks related to penetration testing such as code execution, persistence, bypassing anti-virus, recon, and exfiltration. ([GitHub PowerSploit May 2012](https://github.com/PowerShellMafia/PowerSploit)) ([PowerShellMagazine PowerSploit July 2014](http://www.powershellmagazine.com/2014/07/08/powersploit/)) ([PowerSploit Documentation](http://powersploit.readthedocs.io))

- [[ws/mitre/tools/powersploit_s0194-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.001-lsass-memory|T1003.001 LSASS Memory]]
- [[kb/mitre/techniques/T1005-data-from-local-system|T1005 Data from Local System]]
- [[kb/mitre/techniques/T1012-query-registry|T1012 Query Registry]]
- [[kb/mitre/techniques/T1027.005-indicator-removal-from-tools|T1027.005 Indicator Removal from Tools]]
- [[kb/mitre/techniques/T1027.010-command-obfuscation|T1027.010 Command Obfuscation]]
- [[kb/mitre/techniques/T1047-windows-management-instrumentation|T1047 Windows Management Instrumentation]]
- [[kb/mitre/techniques/T1053.005-scheduled-task|T1053.005 Scheduled Task]]
- [[kb/mitre/techniques/T1055.001-dynamic-link-library-injection|T1055.001 Dynamic-link Library Injection]]
- [[kb/mitre/techniques/T1056.001-keylogging|T1056.001 Keylogging]]
- [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]
- [[kb/mitre/techniques/T1059.001-powershell|T1059.001 PowerShell]]
- [[kb/mitre/techniques/T1087.001-local-account|T1087.001 Local Account]]
- [[kb/mitre/techniques/T1113-screen-capture|T1113 Screen Capture]]
- [[kb/mitre/techniques/T1123-audio-capture|T1123 Audio Capture]]
- [[kb/mitre/techniques/T1134-access-token-manipulation|T1134 Access Token Manipulation]]
- [[kb/mitre/techniques/T1482-domain-trust-discovery|T1482 Domain Trust Discovery]]
- [[kb/mitre/techniques/T1543.003-windows-service|T1543.003 Windows Service]]
- [[kb/mitre/techniques/T1547.001-registry-run-keys-startup-folder|T1547.001 Registry Run Keys / Startup Folder]]
- [[kb/mitre/techniques/T1547.005-security-support-provider|T1547.005 Security Support Provider]]
- [[kb/mitre/techniques/T1552.002-credentials-in-registry|T1552.002 Credentials in Registry]]
- [[kb/mitre/techniques/T1552.006-group-policy-preferences|T1552.006 Group Policy Preferences]]
- [[kb/mitre/techniques/T1555.004-windows-credential-manager|T1555.004 Windows Credential Manager]]
- [[kb/mitre/techniques/T1558.003-kerberoasting|T1558.003 Kerberoasting]]
- [[kb/mitre/techniques/T1574.001-dll|T1574.001 DLL]]
- [[kb/mitre/techniques/T1574.007-path-interception-by-path-environment-variable|T1574.007 Path Interception by PATH Environment Variable]]
- [[kb/mitre/techniques/T1574.008-path-interception-by-search-order-hijacking|T1574.008 Path Interception by Search Order Hijacking]]
- [[kb/mitre/techniques/T1574.009-path-interception-by-unquoted-path|T1574.009 Path Interception by Unquoted Path]]
- [[kb/mitre/techniques/T1620-reflective-code-loading|T1620 Reflective Code Loading]]

## References

- [PowerShellMagazine PowerSploit July 2014](http://www.powershellmagazine.com/2014/07/08/powersploit/)
- [GitHub PowerSploit May 2012](https://github.com/PowerShellMafia/PowerSploit)
- [PowerSploit Documentation](http://powersploit.readthedocs.io)
