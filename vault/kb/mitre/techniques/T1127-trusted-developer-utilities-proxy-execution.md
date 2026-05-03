---
title: "Trusted Developer Utilities Proxy Execution"
mitre_id: "T1127"
type: "technique"
stix_id: "attack-pattern--ff25900d-76d5-449b-a351-8824e62fc81b"
created: "2017-05-31T21:31:39.262Z"
modified: "2026-04-15T22:45:17.637Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Casey Smith"
  - "Matthew Demaske, Adaptforward"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1127"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1127"
    url: "https://attack.mitre.org/techniques/T1127"
  - source_name: "Exploit Monday WinDbg"
    url: "https://web.archive.org/web/20160816135945/http://www.exploit-monday.com/2016/08/windbg-cdb-shellcode-runner.html"
  - source_name: "Elastic Security Labs"
    url: "https://www.elastic.co/security-labs/dismantling-smart-app-control"
  - source_name: "LOLBAS Tracker"
    url: "https://lolbas-project.github.io/lolbas/OtherMSBinaries/Tracker/"
  - source_name: "Microsoft Smart App Control"
    url: "https://support.microsoft.com/en-us/windows/smart-app-control-frequently-asked-questions-285ea03d-fa88-4d56-882e-6698afdb7003"
  - source_name: "engima0x3 RCSI Bypass"
    url: "https://enigma0x3.net/2016/11/21/bypassing-application-whitelisting-by-using-rcsi-exe/"
  - source_name: "engima0x3 DNX Bypass"
    url: "https://enigma0x3.net/2016/11/17/bypassing-application-whitelisting-by-using-dnx-exe/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/execution"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
  - "TA0005"
platforms:
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0032"
  - "DC0034"
  - "DC0039"
  - "DC0082"
tools:
  - "S0363"
---

Adversaries may take advantage of trusted developer utilities to proxy execution of malicious payloads. There are many utilities used for software development related tasks that can be used to execute code in various forms to assist in development, debugging, and reverse engineering.([engima0x3 DNX Bypass](https://enigma0x3.net/2016/11/17/bypassing-application-whitelisting-by-using-dnx-exe/))([engima0x3 RCSI Bypass](https://enigma0x3.net/2016/11/21/bypassing-application-whitelisting-by-using-rcsi-exe/))([Exploit Monday WinDbg](https://web.archive.org/web/20160816135945/http://www.exploit-monday.com/2016/08/windbg-cdb-shellcode-runner.html))([LOLBAS Tracker](https://lolbas-project.github.io/lolbas/OtherMSBinaries/Tracker/)) These utilities may often be signed with legitimate certificates that allow them to execute on a system and proxy execution of malicious code through a trusted process that effectively bypasses application control solutions.

Smart App Control is a feature of Windows that blocks applications it considers potentially malicious from running by verifying unsigned applications against a known safe list from a Microsoft cloud service before executing them.([Microsoft Smart App Control](https://support.microsoft.com/en-us/windows/smart-app-control-frequently-asked-questions-285ea03d-fa88-4d56-882e-6698afdb7003)) However, adversaries may leverage "reputation hijacking" to abuse an operating system’s trust of safe, signed applications that support the execution of arbitrary code. By leveraging [[kb/mitre/techniques/T1127-trusted-developer-utilities-proxy-execution|Trusted Developer Utilities Proxy Execution]] to run their malicious code, adversaries may bypass Smart App Control protections.([Elastic Security Labs](https://www.elastic.co/security-labs/dismantling-smart-app-control))

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]], [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1127-trusted-developer-utilities-proxy-execution|T1127 Trusted Developer Utilities Proxy Execution]]

- [[ws/mitre/techniques/T1127-trusted-developer-utilities-proxy-execution-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]

## Detection

- [DET0172 Behavior-chain, platform-aware detection strategy for T1127 Trusted Developer Utilities Proxy Execution (Windows)](https://attack.mitre.org/detectionstrategies/DET0172)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0034-process-metadata|DC0034 Process Metadata]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [Exploit Monday WinDbg](https://web.archive.org/web/20160816135945/http://www.exploit-monday.com/2016/08/windbg-cdb-shellcode-runner.html)
- [Elastic Security Labs](https://www.elastic.co/security-labs/dismantling-smart-app-control)
- [LOLBAS Tracker](https://lolbas-project.github.io/lolbas/OtherMSBinaries/Tracker/)
- [Microsoft Smart App Control](https://support.microsoft.com/en-us/windows/smart-app-control-frequently-asked-questions-285ea03d-fa88-4d56-882e-6698afdb7003)
- [engima0x3 RCSI Bypass](https://enigma0x3.net/2016/11/21/bypassing-application-whitelisting-by-using-rcsi-exe/)
- [engima0x3 DNX Bypass](https://enigma0x3.net/2016/11/17/bypassing-application-whitelisting-by-using-dnx-exe/)
