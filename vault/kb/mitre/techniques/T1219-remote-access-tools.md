---
title: "Remote Access Tools"
mitre_id: "T1219"
type: "technique"
stix_id: "attack-pattern--4061e78c-1284-44b4-9116-73e4ac3912f7"
created: "2018-04-18T17:59:24.739Z"
modified: "2025-10-24T17:48:42.154Z"
version: "3.0"
domains:
  - "enterprise-attack"
contributors:
  - "Matt Kelly, @breakersall"
  - "Zachary Stanford, @svch0st"
  - "Dray Agha, @Purp1eW0lf, Huntress Labs"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1219"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1219"
    url: "https://attack.mitre.org/techniques/T1219"
  - source_name: "CrowdStrike 2015 Global Threat Report"
    url: "https://go.crowdstrike.com/rs/281-OBQ-266/images/15GlobalThreatReport.pdf"
  - source_name: "CrySyS Blog TeamSpy"
    url: "https://blog.crysys.hu/2013/03/teamspy/"
  - source_name: "Google Chrome Remote Desktop"
    url: "https://support.google.com/chrome/answer/1649523"
  - source_name: "Chrome Remote Desktop"
    url: "https://www.huntress.com/blog/slashandgrab-screen-connect-post-exploitation-in-the-wild-cve-2024-1709-cve-2024-1708"
  - source_name: "Symantec Living off the Land"
    url: "https://www.symantec.com/content/dam/symantec/docs/security-center/white-papers/istr-living-off-the-land-and-fileless-attack-techniques-en.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/command-and-control"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0011"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0039"
  - "DC0056"
  - "DC0060"
  - "DC0063"
  - "DC0082"
tools: []
---

An adversary may use legitimate remote access tools to establish an interactive command and control channel within a network. Remote access tools create a session between two trusted hosts through a graphical interface, a command line interaction, a protocol tunnel via development or management software, or hardware-level access such as KVM (Keyboard, Video, Mouse) over IP solutions. Desktop support software (usually graphical interface) and remote management software (typically command line interface) allow a user to control a computer remotely as if they are a local user inheriting the user or software permissions. This software is commonly used for troubleshooting, software installation, and system management.([Symantec Living off the Land](https://www.symantec.com/content/dam/symantec/docs/security-center/white-papers/istr-living-off-the-land-and-fileless-attack-techniques-en.pdf))([CrowdStrike 2015 Global Threat Report](https://go.crowdstrike.com/rs/281-OBQ-266/images/15GlobalThreatReport.pdf))([CrySyS Blog TeamSpy](https://blog.crysys.hu/2013/03/teamspy/)) Adversaries may similarly abuse response features included in EDR and other defensive tools that enable remote access.

Remote access tools may be installed and used post-compromise as an alternate communications channel for redundant access or to establish an interactive remote desktop session with the target system. It may also be used as a malware component to establish a reverse connection or back-connect to a service or adversary-controlled system.

Installation of many remote access tools may also include persistence (e.g., the software's installation routine creates a [[kb/mitre/techniques/T1543.003-windows-service|Windows Service]]). Remote access modules/features may also exist as part of otherwise existing software (e.g., Google Chrome’s Remote Desktop).([Google Chrome Remote Desktop](https://support.google.com/chrome/answer/1649523))([Chrome Remote Desktop](https://www.huntress.com/blog/slashandgrab-screen-connect-post-exploitation-in-the-wild-cve-2024-1709-cve-2024-1708))

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1219-remote-access-tools|T1219 Remote Access Tools]]

- [[ws/mitre/techniques/T1219-remote-access-tools-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0496 Behavior-Chain Detection for Remote Access Tools (Tool-Agnostic)](https://attack.mitre.org/detectionstrategies/DET0496)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0056-windows-registry-key-creation|DC0056 Windows Registry Key Creation]]
- [[kb/mitre/data-components/DC0060-service-creation|DC0060 Service Creation]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [CrowdStrike 2015 Global Threat Report](https://go.crowdstrike.com/rs/281-OBQ-266/images/15GlobalThreatReport.pdf)
- [CrySyS Blog TeamSpy](https://blog.crysys.hu/2013/03/teamspy/)
- [Google Chrome Remote Desktop](https://support.google.com/chrome/answer/1649523)
- [Chrome Remote Desktop](https://www.huntress.com/blog/slashandgrab-screen-connect-post-exploitation-in-the-wild-cve-2024-1709-cve-2024-1708)
- [Symantec Living off the Land](https://www.symantec.com/content/dam/symantec/docs/security-center/white-papers/istr-living-off-the-land-and-fileless-attack-techniques-en.pdf)
