---
title: "Lateral Movement"
mitre_id: "TA0008"
type: "tactic"
stix_id: "x-mitre-tactic--7141578b-e50b-4dcc-bfa4-08a8dd689e9e"
created: "2018-10-17T00:14:20.652Z"
modified: "2025-08-11T19:25:08.016Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/tactics/TA0008"
external_references:
  - source_name: "mitre-attack"
    external_id: "TA0008"
    url: "https://attack.mitre.org/tactics/TA0008"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tactic"
  - "tactic/lateral-movement"
shortname: "lateral-movement"
technique_count: 23
techniques:
  - "T1021"
  - "T1021.001"
  - "T1021.002"
  - "T1021.003"
  - "T1021.004"
  - "T1021.005"
  - "T1021.006"
  - "T1021.007"
  - "T1021.008"
  - "T1072"
  - "T1080"
  - "T1091"
  - "T1210"
  - "T1534"
  - "T1550"
  - "T1550.001"
  - "T1550.002"
  - "T1550.003"
  - "T1550.004"
  - "T1563"
  - "T1563.001"
  - "T1563.002"
  - "T1570"
---

The adversary is trying to move through your environment.

Lateral Movement consists of techniques that adversaries use to enter and control remote systems on a network. Following through on their primary objective often requires exploring the network to find their target, then pivoting through multiple systems and accounts to gain access to it. Adversaries might install their own remote access tools to accomplish Lateral Movement or use legitimate credentials with native network and operating system tools, which may be stealthier. 

- [[ws/mitre/tactics/TA0008-lateral-movement-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1021-remote-services|T1021 Remote Services]]
  - [[kb/mitre/techniques/T1021.001-remote-desktop-protocol|T1021.001 Remote Desktop Protocol]]
  - [[kb/mitre/techniques/T1021.002-smb-windows-admin-shares|T1021.002 SMB/Windows Admin Shares]]
  - [[kb/mitre/techniques/T1021.003-distributed-component-object-model|T1021.003 Distributed Component Object Model]]
  - [[kb/mitre/techniques/T1021.004-ssh|T1021.004 SSH]]
  - [[kb/mitre/techniques/T1021.005-vnc|T1021.005 VNC]]
  - [[kb/mitre/techniques/T1021.006-windows-remote-management|T1021.006 Windows Remote Management]]
  - [[kb/mitre/techniques/T1021.007-cloud-services|T1021.007 Cloud Services]]
  - [[kb/mitre/techniques/T1021.008-direct-cloud-vm-connections|T1021.008 Direct Cloud VM Connections]]
- [[kb/mitre/techniques/T1072-software-deployment-tools|T1072 Software Deployment Tools]]
- [[kb/mitre/techniques/T1080-taint-shared-content|T1080 Taint Shared Content]]
- [[kb/mitre/techniques/T1091-replication-through-removable-media|T1091 Replication Through Removable Media]]
- [[kb/mitre/techniques/T1210-exploitation-of-remote-services|T1210 Exploitation of Remote Services]]
- [[kb/mitre/techniques/T1534-internal-spearphishing|T1534 Internal Spearphishing]]
- [[kb/mitre/techniques/T1550-use-alternate-authentication-material|T1550 Use Alternate Authentication Material]]
  - [[kb/mitre/techniques/T1550.001-application-access-token|T1550.001 Application Access Token]]
  - [[kb/mitre/techniques/T1550.002-pass-the-hash|T1550.002 Pass the Hash]]
  - [[kb/mitre/techniques/T1550.003-pass-the-ticket|T1550.003 Pass the Ticket]]
  - [[kb/mitre/techniques/T1550.004-web-session-cookie|T1550.004 Web Session Cookie]]
- [[kb/mitre/techniques/T1563-remote-service-session-hijacking|T1563 Remote Service Session Hijacking]]
  - [[kb/mitre/techniques/T1563.001-ssh-hijacking|T1563.001 SSH Hijacking]]
  - [[kb/mitre/techniques/T1563.002-rdp-hijacking|T1563.002 RDP Hijacking]]
- [[kb/mitre/techniques/T1570-lateral-tool-transfer|T1570 Lateral Tool Transfer]]

## References

None.
