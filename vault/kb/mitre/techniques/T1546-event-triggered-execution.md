---
title: "Event Triggered Execution"
mitre_id: "T1546"
type: "technique"
stix_id: "attack-pattern--b6301b64-ef57-4cce-bb0b-77026f14a8db"
created: "2020-01-22T21:04:23.285Z"
modified: "2025-10-24T17:49:15.866Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1546"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1546"
    url: "https://attack.mitre.org/techniques/T1546"
  - source_name: "FireEye WMI 2015"
    url: "https://www.fireeye.com/content/dam/fireeye-www/global/en/current-threats/pdfs/wp-windows-management-instrumentation.pdf"
  - source_name: "Microsoft DART Case Report 001"
    url: "https://www.microsoft.com/security/blog/2020/03/09/real-life-cybercrime-stories-dart-microsoft-detection-and-response-team"
  - source_name: "amnesia malware"
    url: "https://researchcenter.paloaltonetworks.com/2017/04/unit42-new-iotlinux-malware-targets-dvrs-forms-botnet/"
  - source_name: "Backdooring an AWS account"
    url: "https://medium.com/daniel-grzelak/backdooring-an-aws-account-da007d36f8f9"
  - source_name: "Varonis Power Automate Data Exfiltration"
    url: "https://www.varonis.com/blog/power-automate-data-exfiltration"
  - source_name: "Malware Persistence on OS X"
    url: "https://www.virusbulletin.com/uploads/pdf/conference/vb2014/VB2014-Wardle.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/persistence"
  - "tactic/privilege-escalation"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
  - "TA0004"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
  - "SaaS"
  - "IaaS"
  - "Office Suite"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0001"
  - "DC0008"
  - "DC0029"
  - "DC0032"
  - "DC0059"
  - "DC0061"
  - "DC0063"
  - "DC0064"
  - "DC0069"
  - "DC0085"
tools:
  - "S0363"
  - "S0108"
  - "S1091"
  - "S1050"
  - "S0378"
  - "S0692"
---

Adversaries may establish persistence and/or elevate privileges using system mechanisms that trigger execution based on specific events. Various operating systems have means to monitor and subscribe to events such as logons or other user activity such as running specific applications/binaries. Cloud environments may also support various functions and services that monitor and can be invoked in response to specific cloud events.([Backdooring an AWS account](https://medium.com/daniel-grzelak/backdooring-an-aws-account-da007d36f8f9))([Varonis Power Automate Data Exfiltration](https://www.varonis.com/blog/power-automate-data-exfiltration))([Microsoft DART Case Report 001](https://www.microsoft.com/security/blog/2020/03/09/real-life-cybercrime-stories-dart-microsoft-detection-and-response-team))

Adversaries may abuse these mechanisms as a means of maintaining persistent access to a victim via repeatedly executing malicious code. After gaining access to a victim system, adversaries may create/modify event triggers to point to malicious content that will be executed whenever the event trigger is invoked.([FireEye WMI 2015](https://www.fireeye.com/content/dam/fireeye-www/global/en/current-threats/pdfs/wp-windows-management-instrumentation.pdf))([Malware Persistence on OS X](https://www.virusbulletin.com/uploads/pdf/conference/vb2014/VB2014-Wardle.pdf))([amnesia malware](https://researchcenter.paloaltonetworks.com/2017/04/unit42-new-iotlinux-malware-targets-dvrs-forms-botnet/))

Since the execution can be proxied by an account with higher permissions, such as SYSTEM or service accounts, an adversary may be able to abuse these triggered execution mechanisms to escalate their privileges. 

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]], [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]]  
**Technique:** [[kb/mitre/techniques/T1546-event-triggered-execution|T1546 Event Triggered Execution]]

- [[ws/mitre/techniques/T1546-event-triggered-execution-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/netsh_s0108|netsh (S0108)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0010 Behavioral Detection of Event Triggered Execution Across Platforms](https://attack.mitre.org/detectionstrategies/DET0010)

## Data Components

- [[kb/mitre/data-components/DC0001-scheduled-job-creation|DC0001 Scheduled Job Creation]]
- [[kb/mitre/data-components/DC0008-wmi-creation|DC0008 WMI Creation]]
- [[kb/mitre/data-components/DC0029-script-execution|DC0029 Script Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0059-file-metadata|DC0059 File Metadata]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0069-cloud-service-modification|DC0069 Cloud Service Modification]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [FireEye WMI 2015](https://www.fireeye.com/content/dam/fireeye-www/global/en/current-threats/pdfs/wp-windows-management-instrumentation.pdf)
- [Microsoft DART Case Report 001](https://www.microsoft.com/security/blog/2020/03/09/real-life-cybercrime-stories-dart-microsoft-detection-and-response-team)
- [amnesia malware](https://researchcenter.paloaltonetworks.com/2017/04/unit42-new-iotlinux-malware-targets-dvrs-forms-botnet/)
- [Backdooring an AWS account](https://medium.com/daniel-grzelak/backdooring-an-aws-account-da007d36f8f9)
- [Varonis Power Automate Data Exfiltration](https://www.varonis.com/blog/power-automate-data-exfiltration)
- [Malware Persistence on OS X](https://www.virusbulletin.com/uploads/pdf/conference/vb2014/VB2014-Wardle.pdf)
