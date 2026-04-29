---
title: "Remote Service Session Hijacking"
mitre_id: "T1563"
type: "technique"
stix_id: "attack-pattern--5b0ad6f8-6a16-4966-a4ef-d09ea6e2a9f5"
created: "2020-02-25T18:26:16.994Z"
modified: "2025-10-24T17:48:50.118Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1563"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/lateral-movement"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0008"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
data_sources: []
data_components: []
tools: []
---

Adversaries may take control of preexisting sessions with remote services to move laterally in an environment. Users may use valid credentials to log into a service specifically designed to accept remote connections, such as telnet, SSH, and RDP. When a user logs into a service, a session will be established that will allow them to maintain a continuous interaction with that service.

Adversaries may commandeer these sessions to carry out actions on remote systems. [Remote Service Session Hijacking](https://attack.mitre.org/techniques/T1563) differs from use of [Remote Services](https://attack.mitre.org/techniques/T1021) because it hijacks an existing session rather than creating a new session using [Valid Accounts](https://attack.mitre.org/techniques/T1078).(Citation: RDP Hijacking Medium)(Citation: Breach Post-mortem SSH Hijack)

**Tactics:** [[kb/mitre/tactics/TA0008-lateral-movement|TA0008 Lateral Movement]]  
**Technique:** [[kb/mitre/techniques/T1563-remote-service-session-hijacking|T1563 Remote Service Session Hijacking]]

- [[ws/mitre/techniques/T1563-remote-service-session-hijacking-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1563](https://attack.mitre.org/techniques/T1563)
- [RDP Hijacking Medium](https://medium.com/@networksecurity/rdp-hijacking-how-to-hijack-rds-and-remoteapp-sessions-transparently-to-move-through-an-da2a1e73a5f6)
- [Breach Post-mortem SSH Hijack](https://matrix.org/blog/2019/05/08/post-mortem-and-remediations-for-apr-11-security-incident/)
