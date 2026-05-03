---
title: "Plist File Modification"
mitre_id: "T1647"
type: "technique"
stix_id: "attack-pattern--7d20fff9-8751-404e-badd-ccd71bda0236"
created: "2022-04-09T15:06:32.458Z"
modified: "2026-04-16T20:07:52.947Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1647"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1647"
    url: "https://attack.mitre.org/techniques/T1647"
  - source_name: "eset_osx_flashback"
    url: "https://www.welivesecurity.com/wp-content/uploads/200x/white-papers/osx_flashback.pdf"
  - source_name: "fileinfo plist file description"
    url: "https://fileinfo.com/extension/plist"
  - source_name: "wardle chp2 persistence"
    url: "https://taomm.org/PDFs/vol1/CH%200x02%20Persistence.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/mac"
  - "tactic/defense-impairment"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0112"
platforms:
  - "macOS"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0061"
  - "DC0064"
tools: []
---

Adversaries may modify property list files (plist files) to enable other malicious activity, while also potentially evading and bypassing system defenses. macOS applications use plist files, such as the `info.plist` file, to store properties and configuration settings that inform the operating system how to handle the application at runtime. Plist files are structured metadata in key-value pairs formatted in XML based on Apple's Core Foundation DTD. Plist files can be saved in text or binary format.([fileinfo plist file description](https://fileinfo.com/extension/plist)) 

Adversaries can modify key-value pairs in plist files to influence system behaviors, such as hiding the execution of an application (i.e. [[kb/mitre/techniques/T1564.003-hidden-window|Hidden Window]]) or running additional commands for persistence (ex: [[kb/mitre/techniques/T1543.001-launch-agent|Launch Agent]]/[[kb/mitre/techniques/T1543.004-launch-daemon|Launch Daemon]] or [[kb/mitre/techniques/T1547.007-re-opened-applications|Re-opened Applications]]).

For example, adversaries can add a malicious application path to the `~/Library/Preferences/com.apple.dock.plist` file, which controls apps that appear in the Dock. Adversaries can also modify the `LSUIElement` key in an application’s `info.plist` file  to run the app in the background. Adversaries can also insert key-value pairs to insert environment variables, such as `LSEnvironment`, to enable persistence via [[kb/mitre/techniques/T1574.006-dynamic-linker-hijacking|Dynamic Linker Hijacking]].([wardle chp2 persistence](https://taomm.org/PDFs/vol1/CH%200x02%20Persistence.pdf))([eset_osx_flashback](https://www.welivesecurity.com/wp-content/uploads/200x/white-papers/osx_flashback.pdf))

**Tactics:** [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1647-plist-file-modification|T1647 Plist File Modification]]

- [[ws/mitre/techniques/T1647-plist-file-modification-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0109 Detection Strategy for Plist File Modification (T1647)](https://attack.mitre.org/detectionstrategies/DET0109)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [eset_osx_flashback](https://www.welivesecurity.com/wp-content/uploads/200x/white-papers/osx_flashback.pdf)
- [fileinfo plist file description](https://fileinfo.com/extension/plist)
- [wardle chp2 persistence](https://taomm.org/PDFs/vol1/CH%200x02%20Persistence.pdf)
