---
title: "Rclone"
mitre_id: "S1040"
type: "tool"
stix_id: "tool--59096109-a1dd-463b-87e7-a8d110fe3a79"
created: "2022-08-30T13:02:36.422Z"
modified: "2026-04-20T13:39:30.460Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors:
  - "Edward Millington"
  - "Ian McKay"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S1040"
external_references:
  - source_name: "mitre-attack"
    external_id: "S1040"
    url: "https://attack.mitre.org/software/S1040"
  - source_name: "Detecting Rclone"
    url: "https://research.nccgroup.com/2021/05/27/detecting-rclone-an-effective-tool-for-exfiltration/"
  - source_name: "DFIR Conti Bazar Nov 2021"
    url: "https://thedfirreport.com/2021/11/29/continuing-the-bazar-ransomware-story/"
  - source_name: "Rclone Wars"
    url: "https://redcanary.com/blog/rclone-mega-extortion/"
  - source_name: "Rclone"
    url: "https://rclone.org"
  - source_name: "DarkSide Ransomware Gang"
    url: "https://unit42.paloaltonetworks.com/darkside-ransomware/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/linux"
  - "os/mac"
  - "os/windows"
aliases:
  - "Rclone"
platforms:
  - "Linux"
  - "Windows"
  - "macOS"
techniques:
  - "T1030"
  - "T1048.002"
  - "T1048.003"
  - "T1083"
  - "T1560.001"
  - "T1567.002"
---

[[kb/mitre/tools/rclone_s1040|Rclone]] is a command line program for syncing files with cloud storage services such as Dropbox, Google Drive, Amazon S3, and MEGA. [[kb/mitre/tools/rclone_s1040|Rclone]] has been used in a number of ransomware campaigns, including those associated with the [Conti](https://attack.mitre.org/software/S0575) and DarkSide Ransomware-as-a-Service operations.([Rclone](https://rclone.org))([Rclone Wars](https://redcanary.com/blog/rclone-mega-extortion/))([Detecting Rclone](https://research.nccgroup.com/2021/05/27/detecting-rclone-an-effective-tool-for-exfiltration/))([DarkSide Ransomware Gang](https://unit42.paloaltonetworks.com/darkside-ransomware/))([DFIR Conti Bazar Nov 2021](https://thedfirreport.com/2021/11/29/continuing-the-bazar-ransomware-story/))

- [[ws/mitre/tools/rclone_s1040-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1030-data-transfer-size-limits|T1030 Data Transfer Size Limits]]
- [[kb/mitre/techniques/T1048.002-exfiltration-over-asymmetric-encrypted-non-c2-protocol|T1048.002 Exfiltration Over Asymmetric Encrypted Non-C2 Protocol]]
- [[kb/mitre/techniques/T1048.003-exfiltration-over-unencrypted-non-c2-protocol|T1048.003 Exfiltration Over Unencrypted Non-C2 Protocol]]
- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1560.001-archive-via-utility|T1560.001 Archive via Utility]]
- [[kb/mitre/techniques/T1567.002-exfiltration-to-cloud-storage|T1567.002 Exfiltration to Cloud Storage]]

## References

- [Detecting Rclone](https://research.nccgroup.com/2021/05/27/detecting-rclone-an-effective-tool-for-exfiltration/)
- [DFIR Conti Bazar Nov 2021](https://thedfirreport.com/2021/11/29/continuing-the-bazar-ransomware-story/)
- [Rclone Wars](https://redcanary.com/blog/rclone-mega-extortion/)
- [Rclone](https://rclone.org)
- [DarkSide Ransomware Gang](https://unit42.paloaltonetworks.com/darkside-ransomware/)
