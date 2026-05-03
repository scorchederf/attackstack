---
title: "Clipboard Data"
mitre_id: "T1115"
type: "technique"
stix_id: "attack-pattern--30973a08-aed9-4edf-8604-9084ce1b5c4f"
created: "2017-05-31T21:31:25.967Z"
modified: "2025-10-24T17:48:36.079Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1115"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1115"
    url: "https://attack.mitre.org/techniques/T1115"
  - source_name: "CISA_AA21_200B"
    url: "https://www.cisa.gov/uscert/ncas/alerts/aa21-200b"
  - source_name: "mining_ruby_reversinglabs"
    url: "https://blog.reversinglabs.com/blog/mining-for-malicious-ruby-gems"
  - source_name: "clip_win_server"
    url: "https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/clip"
  - source_name: "MSDN Clipboard"
    url: "https://msdn.microsoft.com/en-us/library/ms649012"
  - source_name: "Operating with EmPyre"
    url: "https://medium.com/rvrsh3ll/operating-with-empyre-ea764eda3363"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/collection"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0009"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0035"
tools:
  - "S0363"
  - "S0250"
  - "S0332"
  - "S0692"
---

Adversaries may collect data stored in the clipboard from users copying information within or between applications. 

For example, on Windows adversaries can access clipboard data by using `clip.exe` or `Get-Clipboard`.([MSDN Clipboard](https://msdn.microsoft.com/en-us/library/ms649012))([clip_win_server](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/clip))([CISA_AA21_200B](https://www.cisa.gov/uscert/ncas/alerts/aa21-200b)) Additionally, adversaries may monitor then replace users’ clipboard with their data (e.g., [[kb/mitre/techniques/T1565.002-transmitted-data-manipulation|Transmitted Data Manipulation]]).([mining_ruby_reversinglabs](https://blog.reversinglabs.com/blog/mining-for-malicious-ruby-gems))

macOS and Linux also have commands, such as `pbpaste`, to grab clipboard contents.([Operating with EmPyre](https://medium.com/rvrsh3ll/operating-with-empyre-ea764eda3363))

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1115-clipboard-data|T1115 Clipboard Data]]

- [[ws/mitre/techniques/T1115-clipboard-data-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0341 Clipboard Data Access with Anomalous Context](https://attack.mitre.org/detectionstrategies/DET0341)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]

## References

- [CISA_AA21_200B](https://www.cisa.gov/uscert/ncas/alerts/aa21-200b)
- [mining_ruby_reversinglabs](https://blog.reversinglabs.com/blog/mining-for-malicious-ruby-gems)
- [clip_win_server](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/clip)
- [MSDN Clipboard](https://msdn.microsoft.com/en-us/library/ms649012)
- [Operating with EmPyre](https://medium.com/rvrsh3ll/operating-with-empyre-ea764eda3363)
