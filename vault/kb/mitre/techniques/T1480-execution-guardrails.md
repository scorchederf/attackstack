---
title: "Execution Guardrails"
mitre_id: "T1480"
type: "technique"
stix_id: "attack-pattern--853c4192-4311-43e1-bfbb-b11b14911852"
created: "2019-01-31T02:10:08.261Z"
modified: "2026-04-15T20:03:40.312Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Nick Carr, Mandiant"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1480"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1480"
    url: "https://attack.mitre.org/techniques/T1480"
  - source_name: "FireEye Outlook Dec 2019"
    url: "https://www.fireeye.com/blog/threat-research/2019/12/breaking-the-rules-tough-outlook-for-home-page-attacks.html"
  - source_name: "Trellix-Qakbot"
    url: "https://www.trellix.com/blogs/research/qakbot-evolves-to-onenote-malware-distribution/"
  - source_name: "FireEye Kevin Mandia Guardrails"
    url: "https://www.cyberscoop.com/kevin-mandia-fireeye-u-s-malware-nice/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0008"
  - "DC0016"
  - "DC0020"
  - "DC0032"
  - "DC0039"
  - "DC0055"
  - "DC0063"
  - "DC0064"
  - "DC0067"
  - "DC0082"
tools:
  - "S9003"
---

Adversaries may use execution guardrails to constrain execution or actions based on adversary supplied and environment specific conditions that are expected to be present on the target. Guardrails ensure that a payload only executes against an intended target and reduces collateral damage from an adversary’s campaign.([FireEye Kevin Mandia Guardrails](https://www.cyberscoop.com/kevin-mandia-fireeye-u-s-malware-nice/)) Values an adversary can provide about a target system or environment to use as guardrails may include specific network share names, attached physical devices, files, joined Active Directory (AD) domains, and local/external IP addresses.([FireEye Outlook Dec 2019](https://www.fireeye.com/blog/threat-research/2019/12/breaking-the-rules-tough-outlook-for-home-page-attacks.html))

Guardrails can be used to prevent exposure of capabilities in environments that are not intended to be compromised or operated within. This use of guardrails is distinct from typical [[kb/mitre/techniques/T1497-virtualization-sandbox-evasion|Virtualization/Sandbox Evasion]]. While use of [[kb/mitre/techniques/T1497-virtualization-sandbox-evasion|Virtualization/Sandbox Evasion]] may involve checking for known sandbox values and continuing with execution only if there is no match, the use of guardrails will involve checking for an expected target-specific value and only continuing with execution if there is such a match.

Adversaries may identify and block certain user-agents to evade defenses and narrow the scope of their attack to victims and platforms on which it will be most effective. A user-agent self-identifies data such as a user's software application, operating system, vendor, and version. Adversaries may check user-agents for operating system identification and then only serve malware for the exploitable software while ignoring all other operating systems.([Trellix-Qakbot](https://www.trellix.com/blogs/research/qakbot-evolves-to-onenote-malware-distribution/))

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1480-execution-guardrails|T1480 Execution Guardrails]]

- [[ws/mitre/techniques/T1480-execution-guardrails-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/evilginx2_s9003|evilginx2 (S9003)]]

## Detection

- [DET0562 Multi-Platform Execution Guardrails Environmental Validation Detection Strategy](https://attack.mitre.org/detectionstrategies/DET0562)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0008-wmi-creation|DC0008 WMI Creation]]
- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0020-process-modification|DC0020 Process Modification]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [FireEye Outlook Dec 2019](https://www.fireeye.com/blog/threat-research/2019/12/breaking-the-rules-tough-outlook-for-home-page-attacks.html)
- [Trellix-Qakbot](https://www.trellix.com/blogs/research/qakbot-evolves-to-onenote-malware-distribution/)
- [FireEye Kevin Mandia Guardrails](https://www.cyberscoop.com/kevin-mandia-fireeye-u-s-malware-nice/)
