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
data_sources: []
data_components: []
tools: []
---

Adversaries may simulate keystrokes on a victim’s computer by various means to perform any type of action on behalf of the user, such as launching the command interpreter using keyboard shortcuts,  typing an inline script to be executed, or interacting directly with a GUI-based application.  These actions can be preprogrammed into adversary tooling or executed through physical devices such as Human Interface Devices (HIDs).

For example, adversaries have used tooling that monitors the Windows message loop to detect when a user visits bank-specific URLs. If detected, the tool then simulates keystrokes to open the developer console or select the address bar, pastes malicious JavaScript from the clipboard, and executes it - enabling manipulation of content within the browser, such as replacing bank account numbers during transactions.(Citation: BleepingComputer BackSwap)(Citation: welivesecurity BackSwap)

Adversaries have also used malicious USB devices to emulate keystrokes that launch PowerShell, leading to the download and execution of malware from adversary-controlled servers.(Citation: BleepingComputer USB)

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1674-input-injection|T1674 Input Injection]]

- [[ws/mitre/techniques/T1674-input-injection-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1674](https://attack.mitre.org/techniques/T1674)
- [BleepingComputer BackSwap](https://www.bleepingcomputer.com/news/security/backswap-banking-trojan-uses-never-before-seen-techniques/)
- [BleepingComputer USB](https://www.bleepingcomputer.com/news/security/fbi-hackers-sending-malicious-usb-drives-and-teddy-bears-via-usps/)
- [welivesecurity BackSwap](https://www.welivesecurity.com/2018/05/25/backswap-malware-empty-bank-accounts/)
