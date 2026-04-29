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
data_sources: []
data_components: []
tools:
  - "S0363"
  - "S0250"
  - "S0332"
  - "S0692"
---

Adversaries may collect data stored in the clipboard from users copying information within or between applications. 

For example, on Windows adversaries can access clipboard data by using <code>clip.exe</code> or <code>Get-Clipboard</code>.(Citation: MSDN Clipboard)(Citation: clip_win_server)(Citation: CISA_AA21_200B) Additionally, adversaries may monitor then replace users’ clipboard with their data (e.g., [Transmitted Data Manipulation](https://attack.mitre.org/techniques/T1565/002)).(Citation: mining_ruby_reversinglabs)

macOS and Linux also have commands, such as <code>pbpaste</code>, to grab clipboard contents.(Citation: Operating with EmPyre)

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1115-clipboard-data|T1115 Clipboard Data]]

- [[ws/mitre/techniques/T1115-clipboard-data-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1115](https://attack.mitre.org/techniques/T1115)
- [CISA_AA21_200B](https://www.cisa.gov/uscert/ncas/alerts/aa21-200b)
- [mining_ruby_reversinglabs](https://blog.reversinglabs.com/blog/mining-for-malicious-ruby-gems)
- [clip_win_server](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/clip)
- [MSDN Clipboard](https://msdn.microsoft.com/en-us/library/ms649012)
- [Operating with EmPyre](https://medium.com/rvrsh3ll/operating-with-empyre-ea764eda3363)
