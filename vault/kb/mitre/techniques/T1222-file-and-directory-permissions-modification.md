---
title: "File and Directory Permissions Modification"
mitre_id: "T1222"
type: "technique"
stix_id: "attack-pattern--65917ae0-b854-4139-83fe-bf2441cf0196"
created: "2018-10-17T00:14:20.652Z"
modified: "2026-04-16T20:07:53.078Z"
version: "3.0"
domains:
  - "enterprise-attack"
contributors:
  - "CrowdStrike Falcon OverWatch"
  - "Jan Miller, CrowdStrike"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1222"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1222"
    url: "https://attack.mitre.org/techniques/T1222"
  - source_name: "falconoverwatch_blackcat_attack"
    url: "https://www.crowdstrike.com/blog/falcon-overwatch-contributes-to-blackcat-protection/"
  - source_name: "Hybrid Analysis Icacls1 June 2018"
    url: "https://www.hybrid-analysis.com/sample/ef0d2628823e8e0a0de3b08b8eacaf41cf284c086a948bdfd67f4e4373c14e4d?environmentId=100"
  - source_name: "Hybrid Analysis Icacls2 May 2018"
    url: "https://www.hybrid-analysis.com/sample/22dab012c3e20e3d9291bce14a2bfc448036d3b966c6e78167f4626f5f9e38d6?environmentId=110"
  - source_name: "bad_luck_blackcat"
    url: "https://go.kaspersky.com/rs/802-IJN-240/images/TR_BlackCat_Report.pdf"
  - source_name: "fsutil_behavior"
    url: "https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/fsutil-behavior"
  - source_name: "blackmatter_blackcat"
    url: "https://blog.talosintelligence.com/2022/03/from-blackmatter-to-blackcat-analyzing.html"
  - source_name: "new_rust_based_ransomware"
    url: "https://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/noberus-blackcat-alphv-rust-ransomware"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/defense-impairment"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0112"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0039"
  - "DC0059"
  - "DC0064"
  - "DC0066"
tools:
  - "S9002"
---

Adversaries may modify file or directory permissions/attributes to evade access control lists (ACLs) and access protected files.([Hybrid Analysis Icacls1 June 2018](https://www.hybrid-analysis.com/sample/ef0d2628823e8e0a0de3b08b8eacaf41cf284c086a948bdfd67f4e4373c14e4d?environmentId=100))([Hybrid Analysis Icacls2 May 2018](https://www.hybrid-analysis.com/sample/22dab012c3e20e3d9291bce14a2bfc448036d3b966c6e78167f4626f5f9e38d6?environmentId=110)) File and directory permissions are commonly managed by ACLs configured by the file or directory owner, or users with the appropriate permissions. File and directory ACL implementations vary by platform, but generally explicitly designate which users or groups can perform which actions (read, write, execute, etc.).

Modifications may include changing specific access rights, which may require taking ownership of a file or directory and/or elevated permissions depending on the file or directory’s existing permissions. This may enable malicious activity such as modifying, replacing, or deleting specific files or directories. Specific file and directory modifications may be a required step for many techniques, such as establishing Persistence via [[kb/mitre/techniques/T1546.008-accessibility-features|Accessibility Features]], [[kb/mitre/techniques/T1037-boot-or-logon-initialization-scripts|Boot or Logon Initialization Scripts]], [[kb/mitre/techniques/T1546.004-unix-shell-configuration-modification|Unix Shell Configuration Modification]], or tainting/hijacking other instrumental binary/configuration files via [[kb/mitre/techniques/T1574-hijack-execution-flow|Hijack Execution Flow]].

Adversaries may also change permissions of symbolic links. For example, malware (particularly ransomware) may modify symbolic links and associated settings to enable access to files from local shortcuts with remote paths.([new_rust_based_ransomware](https://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/noberus-blackcat-alphv-rust-ransomware))([bad_luck_blackcat](https://go.kaspersky.com/rs/802-IJN-240/images/TR_BlackCat_Report.pdf))([falconoverwatch_blackcat_attack](https://www.crowdstrike.com/blog/falcon-overwatch-contributes-to-blackcat-protection/))([blackmatter_blackcat](https://blog.talosintelligence.com/2022/03/from-blackmatter-to-blackcat-analyzing.html))([fsutil_behavior](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/fsutil-behavior)) 

**Tactics:** [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1222-file-and-directory-permissions-modification|T1222 File and Directory Permissions Modification]]

- [[ws/mitre/techniques/T1222-file-and-directory-permissions-modification-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/diskpart_s9002|Diskpart (S9002)]]

## Detection

- [DET0299 Multi-Platform File and Directory Permissions Modification Detection Strategy](https://attack.mitre.org/detectionstrategies/DET0299)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0059-file-metadata|DC0059 File Metadata]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0066-active-directory-object-modification|DC0066 Active Directory Object Modification]]

## References

- [falconoverwatch_blackcat_attack](https://www.crowdstrike.com/blog/falcon-overwatch-contributes-to-blackcat-protection/)
- [Hybrid Analysis Icacls1 June 2018](https://www.hybrid-analysis.com/sample/ef0d2628823e8e0a0de3b08b8eacaf41cf284c086a948bdfd67f4e4373c14e4d?environmentId=100)
- [Hybrid Analysis Icacls2 May 2018](https://www.hybrid-analysis.com/sample/22dab012c3e20e3d9291bce14a2bfc448036d3b966c6e78167f4626f5f9e38d6?environmentId=110)
- [bad_luck_blackcat](https://go.kaspersky.com/rs/802-IJN-240/images/TR_BlackCat_Report.pdf)
- [fsutil_behavior](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/fsutil-behavior)
- [blackmatter_blackcat](https://blog.talosintelligence.com/2022/03/from-blackmatter-to-blackcat-analyzing.html)
- [new_rust_based_ransomware](https://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/noberus-blackcat-alphv-rust-ransomware)
