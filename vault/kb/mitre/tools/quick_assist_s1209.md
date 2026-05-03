---
title: "Quick Assist"
mitre_id: "S1209"
type: "tool"
stix_id: "tool--fcdb30de-5449-4777-a4f4-922e71f65932"
created: "2025-03-14T19:13:01.957Z"
modified: "2025-03-14T19:17:27.658Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Liran Ravich, CardinalOps"
  - "Joe Gumke, U.S. Bank"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S1209"
external_references:
  - source_name: "mitre-attack"
    external_id: "S1209"
    url: "https://attack.mitre.org/software/S1209"
  - source_name: "Microsoft Storm-1811 2024"
    url: "https://www.microsoft.com/en-us/security/blog/2024/05/15/threat-actors-misusing-quick-assist-in-social-engineering-attacks-leading-to-ransomware/"
  - source_name: "Microsoft Quick Assist 2024"
    url: "https://learn.microsoft.com/en-us/windows/client-management/client-tools/quick-assist"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/mac"
  - "os/windows"
aliases:
  - "Quick Assist"
platforms:
  - "Windows"
  - "macOS"
techniques:
  - "T1071.001"
  - "T1113"
  - "T1125"
---

[[kb/mitre/tools/quick_assist_s1209|Quick Assist]] is a remote assistance tool primarily for Microsoft Windows, although a macOS version also exists. [[kb/mitre/tools/quick_assist_s1209|Quick Assist]] allows for remote screen sharing and, with end user approval, remote control and command execution on the enabling device.([Microsoft Storm-1811 2024](https://www.microsoft.com/en-us/security/blog/2024/05/15/threat-actors-misusing-quick-assist-in-social-engineering-attacks-leading-to-ransomware/))([Microsoft Quick Assist 2024](https://learn.microsoft.com/en-us/windows/client-management/client-tools/quick-assist))

- [[ws/mitre/tools/quick_assist_s1209-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
- [[kb/mitre/techniques/T1113-screen-capture|T1113 Screen Capture]]
- [[kb/mitre/techniques/T1125-video-capture|T1125 Video Capture]]

## References

- [Microsoft Storm-1811 2024](https://www.microsoft.com/en-us/security/blog/2024/05/15/threat-actors-misusing-quick-assist-in-social-engineering-attacks-leading-to-ransomware/)
- [Microsoft Quick Assist 2024](https://learn.microsoft.com/en-us/windows/client-management/client-tools/quick-assist)
