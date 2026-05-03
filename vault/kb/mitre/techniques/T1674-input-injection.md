---
title: "Input Injection"
mitre_id: "T1674"
type: "technique"
stix_id: "attack-pattern--63e3d25c-d57d-407d-8e6a-2cecd71f90be"
created: "2025-03-27T18:14:06.330Z"
modified: "2025-04-15T19:58:36.409Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Alexey Kleymenov"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1674"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1674"
    url: "https://attack.mitre.org/techniques/T1674"
  - source_name: "BleepingComputer BackSwap"
    url: "https://www.bleepingcomputer.com/news/security/backswap-banking-trojan-uses-never-before-seen-techniques/"
  - source_name: "BleepingComputer USB"
    url: "https://www.bleepingcomputer.com/news/security/fbi-hackers-sending-malicious-usb-drives-and-teddy-bears-via-usps/"
  - source_name: "welivesecurity BackSwap"
    url: "https://www.welivesecurity.com/2018/05/25/backswap-malware-empty-bank-accounts/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/execution"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
platforms:
  - "Windows"
  - "macOS"
  - "Linux"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0029"
  - "DC0032"
  - "DC0042"
  - "DC0064"
tools: []
---

Adversaries may simulate keystrokes on a victim’s computer by various means to perform any type of action on behalf of the user, such as launching the command interpreter using keyboard shortcuts,  typing an inline script to be executed, or interacting directly with a GUI-based application.  These actions can be preprogrammed into adversary tooling or executed through physical devices such as Human Interface Devices (HIDs).

For example, adversaries have used tooling that monitors the Windows message loop to detect when a user visits bank-specific URLs. If detected, the tool then simulates keystrokes to open the developer console or select the address bar, pastes malicious JavaScript from the clipboard, and executes it - enabling manipulation of content within the browser, such as replacing bank account numbers during transactions.([BleepingComputer BackSwap](https://www.bleepingcomputer.com/news/security/backswap-banking-trojan-uses-never-before-seen-techniques/))([welivesecurity BackSwap](https://www.welivesecurity.com/2018/05/25/backswap-malware-empty-bank-accounts/))

Adversaries have also used malicious USB devices to emulate keystrokes that launch PowerShell, leading to the download and execution of malware from adversary-controlled servers.([BleepingComputer USB](https://www.bleepingcomputer.com/news/security/fbi-hackers-sending-malicious-usb-drives-and-teddy-bears-via-usps/))

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1674-input-injection|T1674 Input Injection]]

- [[ws/mitre/techniques/T1674-input-injection-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0568 Detection Strategy for Input Injection](https://attack.mitre.org/detectionstrategies/DET0568)

## Data Components

- [[kb/mitre/data-components/DC0029-script-execution|DC0029 Script Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0042-drive-creation|DC0042 Drive Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [BleepingComputer BackSwap](https://www.bleepingcomputer.com/news/security/backswap-banking-trojan-uses-never-before-seen-techniques/)
- [BleepingComputer USB](https://www.bleepingcomputer.com/news/security/fbi-hackers-sending-malicious-usb-drives-and-teddy-bears-via-usps/)
- [welivesecurity BackSwap](https://www.welivesecurity.com/2018/05/25/backswap-malware-empty-bank-accounts/)
