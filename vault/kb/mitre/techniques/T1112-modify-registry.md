---
title: "Modify Registry"
mitre_id: "T1112"
type: "technique"
stix_id: "attack-pattern--57340c81-c025-4189-8fa0-fc7ede51bae4"
created: "2017-05-31T21:31:23.587Z"
modified: "2026-04-16T20:07:53.021Z"
version: "3.0"
domains:
  - "enterprise-attack"
contributors:
  - "Bartosz Jerzman"
  - "David Lu, Tripwire"
  - "Gerardo Santos"
  - "Travis Smith, Tripwire"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1112"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1112"
    url: "https://attack.mitre.org/techniques/T1112"
  - source_name: "CISA Russian Gov Critical Infra 2018"
    url: "https://www.cisa.gov/news-events/alerts/2018/03/15/russian-government-cyber-activity-targeting-energy-and-other-critical-infrastructure-sectors"
  - source_name: "CISA LockBit 2023"
    url: "https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-075a"
  - source_name: "Avaddon Ransomware 2021"
    url: "https://arxiv.org/pdf/2102.04796"
  - source_name: "Microsoft BlackCat Jun 2022"
    url: "https://www.microsoft.com/en-us/security/blog/2022/06/13/the-many-lives-of-blackcat-ransomware/"
  - source_name: "Microsoft Reg"
    url: "https://technet.microsoft.com/en-us/library/cc732643.aspx"
  - source_name: "Microsoft Remote"
    url: "https://technet.microsoft.com/en-us/library/cc754820.aspx"
  - source_name: "SpectorOps Hiding Reg Jul 2017"
    url: "https://posts.specterops.io/hiding-registry-keys-with-psreflect-b18ec5ac8353"
  - source_name: "Microsoft Reghide NOV 2006"
    url: "https://docs.microsoft.com/sysinternals/downloads/reghide"
  - source_name: "TrendMicro POWELIKS AUG 2014"
    url: "https://blog.trendmicro.com/trendlabs-security-intelligence/poweliks-malware-hides-in-windows-registry/"
  - source_name: "Unit42 BabyShark Feb 2019"
    url: "https://unit42.paloaltonetworks.com/new-babyshark-malware-targets-u-s-national-security-think-tanks/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/defense-impairment"
  - "tactic/persistence"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
  - "TA0112"
platforms:
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0063"
tools:
  - "S0677"
  - "S0488"
  - "S0527"
  - "S1131"
  - "S1050"
  - "S0262"
  - "S0075"
  - "S0332"
  - "S0692"
---

Adversaries may interact with the Windows Registry as part of a variety of other techniques to aid in defense evasion, persistence, and execution.

Access to specific areas of the Registry depends on account permissions, with some keys requiring administrator-level access. The built-in Windows command-line utility [[kb/mitre/tools/reg_s0075|Reg]] may be used for local or remote Registry modification.([Microsoft Reg](https://technet.microsoft.com/en-us/library/cc732643.aspx)) Other tools, such as remote access tools, may also contain functionality to interact with the Registry through the Windows API.

The Registry may be modified in order to hide configuration information or malicious payloads via [[kb/mitre/techniques/T1027-obfuscated-files-or-information|Obfuscated Files or Information]].([Unit42 BabyShark Feb 2019](https://unit42.paloaltonetworks.com/new-babyshark-malware-targets-u-s-national-security-think-tanks/))([Avaddon Ransomware 2021](https://arxiv.org/pdf/2102.04796))([Microsoft BlackCat Jun 2022](https://www.microsoft.com/en-us/security/blog/2022/06/13/the-many-lives-of-blackcat-ransomware/))([CISA Russian Gov Critical Infra 2018](https://www.cisa.gov/news-events/alerts/2018/03/15/russian-government-cyber-activity-targeting-energy-and-other-critical-infrastructure-sectors)) The Registry may also be modified to impair defenses, such as by enabling macros for all Microsoft Office products, allowing privilege escalation without alerting the user, increasing the maximum number of allowed outbound requests, and/or modifying systems to store plaintext credentials in memory.([CISA LockBit 2023](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-075a))([Unit42 BabyShark Feb 2019](https://unit42.paloaltonetworks.com/new-babyshark-malware-targets-u-s-national-security-think-tanks/))

The Registry of a remote system may be modified to aid in execution of files as part of lateral movement. It requires the remote Registry service to be running on the target system.([Microsoft Remote](https://technet.microsoft.com/en-us/library/cc754820.aspx)) Often [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]] are required, along with access to the remote system's [[kb/mitre/techniques/T1021.002-smb-windows-admin-shares|SMB/Windows Admin Shares]] for RPC communication.

Finally, Registry modifications may also include actions to hide keys, such as prepending key names with a null character, which will cause an error and/or be ignored when read via [[kb/mitre/tools/reg_s0075|Reg]] or other utilities using the Win32 API.([Microsoft Reghide NOV 2006](https://docs.microsoft.com/sysinternals/downloads/reghide)) Adversaries may abuse these pseudo-hidden keys to conceal payloads/commands used to maintain persistence.([TrendMicro POWELIKS AUG 2014](https://blog.trendmicro.com/trendlabs-security-intelligence/poweliks-malware-hides-in-windows-registry/))([SpectorOps Hiding Reg Jul 2017](https://posts.specterops.io/hiding-registry-keys-with-psreflect-b18ec5ac8353))

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]], [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1112-modify-registry|T1112 Modify Registry]]

- [[ws/mitre/techniques/T1112-modify-registry-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/crackmapexec_s0488|CrackMapExec (S0488)]]
- [[kb/mitre/tools/cspy_downloader_s0527|CSPY Downloader (S0527)]]
- [[kb/mitre/tools/nppspy_s1131|NPPSPY (S1131)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/reg_s0075|Reg (S0075)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0280 Behavior-Based Registry Modification Detection on Windows](https://attack.mitre.org/detectionstrategies/DET0280)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]

## References

- [CISA Russian Gov Critical Infra 2018](https://www.cisa.gov/news-events/alerts/2018/03/15/russian-government-cyber-activity-targeting-energy-and-other-critical-infrastructure-sectors)
- [CISA LockBit 2023](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-075a)
- [Avaddon Ransomware 2021](https://arxiv.org/pdf/2102.04796)
- [Microsoft BlackCat Jun 2022](https://www.microsoft.com/en-us/security/blog/2022/06/13/the-many-lives-of-blackcat-ransomware/)
- [Microsoft Reg](https://technet.microsoft.com/en-us/library/cc732643.aspx)
- [Microsoft Remote](https://technet.microsoft.com/en-us/library/cc754820.aspx)
- [SpectorOps Hiding Reg Jul 2017](https://posts.specterops.io/hiding-registry-keys-with-psreflect-b18ec5ac8353)
- [Microsoft Reghide NOV 2006](https://docs.microsoft.com/sysinternals/downloads/reghide)
- [TrendMicro POWELIKS AUG 2014](https://blog.trendmicro.com/trendlabs-security-intelligence/poweliks-malware-hides-in-windows-registry/)
- [Unit42 BabyShark Feb 2019](https://unit42.paloaltonetworks.com/new-babyshark-malware-targets-u-s-national-security-think-tanks/)
