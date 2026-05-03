---
title: "BITS Jobs"
mitre_id: "T1197"
type: "technique"
stix_id: "attack-pattern--c8e87b83-edbb-48d4-9295-4974897525b7"
created: "2018-04-18T17:59:24.739Z"
modified: "2026-04-15T19:57:02.003Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Brent Murphy, Elastic"
  - "David French, Elastic"
  - "Red Canary"
  - "Ricardo Dias"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1197"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1197"
    url: "https://attack.mitre.org/techniques/T1197"
  - source_name: "CTU BITS Malware June 2016"
    url: "https://www.secureworks.com/blog/malware-lingers-with-bits"
  - source_name: "Symantec BITS May 2007"
    url: "https://www.symantec.com/connect/blogs/malware-update-windows-update"
  - source_name: "PaloAlto UBoatRAT Nov 2017"
    url: "https://researchcenter.paloaltonetworks.com/2017/11/unit42-uboatrat-navigates-east-asia/"
  - source_name: "Microsoft BITS"
    url: "https://msdn.microsoft.com/library/windows/desktop/bb968799.aspx"
  - source_name: "Microsoft BITSAdmin"
    url: "https://msdn.microsoft.com/library/aa362813.aspx"
  - source_name: "Microsoft COM"
    url: "https://msdn.microsoft.com/library/windows/desktop/ms680573.aspx"
  - source_name: "Mondok Windows PiggyBack BITS May 2007"
    url: "https://arstechnica.com/information-technology/2007/05/malware-piggybacks-on-windows-background-intelligent-transfer-service/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/execution"
  - "tactic/persistence"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
  - "TA0003"
  - "TA0005"
platforms:
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0060"
  - "DC0064"
  - "DC0082"
tools:
  - "S0190"
---

Adversaries may abuse BITS jobs to persistently execute code and perform various background tasks. Windows Background Intelligent Transfer Service (BITS) is a low-bandwidth, asynchronous file transfer mechanism exposed through [[kb/mitre/techniques/T1559.001-component-object-model|Component Object Model]] (COM).([Microsoft COM](https://msdn.microsoft.com/library/windows/desktop/ms680573.aspx))([Microsoft BITS](https://msdn.microsoft.com/library/windows/desktop/bb968799.aspx)) BITS is commonly used by updaters, messengers, and other applications preferred to operate in the background (using available idle bandwidth) without interrupting other networked applications. File transfer tasks are implemented as BITS jobs, which contain a queue of one or more file operations.

The interface to create and manage BITS jobs is accessible through [[kb/mitre/techniques/T1059.001-powershell|PowerShell]] and the [[kb/mitre/tools/bitsadmin_s0190|BITSAdmin]] tool.([Microsoft BITS](https://msdn.microsoft.com/library/windows/desktop/bb968799.aspx))([Microsoft BITSAdmin](https://msdn.microsoft.com/library/aa362813.aspx))

Adversaries may abuse BITS to download (e.g. [[kb/mitre/techniques/T1105-ingress-tool-transfer|Ingress Tool Transfer]]), execute, and even clean up after running malicious code (e.g. [[kb/mitre/techniques/T1070-indicator-removal|Indicator Removal]]). BITS tasks are self-contained in the BITS job database, without new files or registry modifications, and often permitted by host firewalls.([CTU BITS Malware June 2016](https://www.secureworks.com/blog/malware-lingers-with-bits))([Mondok Windows PiggyBack BITS May 2007](https://arstechnica.com/information-technology/2007/05/malware-piggybacks-on-windows-background-intelligent-transfer-service/))([Symantec BITS May 2007](https://www.symantec.com/connect/blogs/malware-update-windows-update)) BITS enabled execution may also enable persistence by creating long-standing jobs (the default maximum lifetime is 90 days and extendable) or invoking an arbitrary program when a job completes or errors (including after system reboots).([PaloAlto UBoatRAT Nov 2017](https://researchcenter.paloaltonetworks.com/2017/11/unit42-uboatrat-navigates-east-asia/))([CTU BITS Malware June 2016](https://www.secureworks.com/blog/malware-lingers-with-bits))

BITS upload functionalities can also be used to perform [[kb/mitre/techniques/T1048-exfiltration-over-alternative-protocol|Exfiltration Over Alternative Protocol]].([CTU BITS Malware June 2016](https://www.secureworks.com/blog/malware-lingers-with-bits))

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]], [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]], [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1197-bits-jobs|T1197 BITS Jobs]]

- [[ws/mitre/techniques/T1197-bits-jobs-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/bitsadmin_s0190|BITSAdmin (S0190)]]

## Detection

- [DET0098 Detect abuse of Windows BITS Jobs for download, execution and persistence](https://attack.mitre.org/detectionstrategies/DET0098)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0060-service-creation|DC0060 Service Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [CTU BITS Malware June 2016](https://www.secureworks.com/blog/malware-lingers-with-bits)
- [Symantec BITS May 2007](https://www.symantec.com/connect/blogs/malware-update-windows-update)
- [PaloAlto UBoatRAT Nov 2017](https://researchcenter.paloaltonetworks.com/2017/11/unit42-uboatrat-navigates-east-asia/)
- [Microsoft BITS](https://msdn.microsoft.com/library/windows/desktop/bb968799.aspx)
- [Microsoft BITSAdmin](https://msdn.microsoft.com/library/aa362813.aspx)
- [Microsoft COM](https://msdn.microsoft.com/library/windows/desktop/ms680573.aspx)
- [Mondok Windows PiggyBack BITS May 2007](https://arstechnica.com/information-technology/2007/05/malware-piggybacks-on-windows-background-intelligent-transfer-service/)
