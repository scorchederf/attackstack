---
title: "Content Injection"
mitre_id: "T1659"
type: "technique"
stix_id: "attack-pattern--43c9bc06-715b-42db-972f-52d25c09a20c"
created: "2023-09-01T21:03:13.406Z"
modified: "2025-04-15T22:10:29.343Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1659"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1659"
    url: "https://attack.mitre.org/techniques/T1659"
  - source_name: "EFF China GitHub Attack"
    url: "https://www.eff.org/deeplinks/2015/04/china-uses-unencrypted-websites-to-hijack-browsers-in-github-attack"
  - source_name: "ESET MoustachedBouncer"
    url: "https://www.welivesecurity.com/en/eset-research/moustachedbouncer-espionage-against-foreign-diplomats-in-belarus/"
  - source_name: "Kaspersky Encyclopedia MiTM"
    url: "https://encyclopedia.kaspersky.com/glossary/man-in-the-middle-attack/"
  - source_name: "Kaspersky ManOnTheSide"
    url: "https://usa.kaspersky.com/blog/man-on-the-side/27854/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/command-and-control"
  - "tactic/initial-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0001"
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
  - "DC0064"
  - "DC0085"
tools: []
---

Adversaries may gain access and continuously communicate with victims by injecting malicious content into systems through online network traffic. Rather than luring victims to malicious payloads hosted on a compromised website (i.e., [[kb/mitre/techniques/T1608.004-drive-by-target|Drive-by Target]] followed by [[kb/mitre/techniques/T1189-drive-by-compromise|Drive-by Compromise]]), adversaries may initially access victims through compromised data-transfer channels where they can manipulate traffic and/or inject their own content. These compromised online network channels may also be used to deliver additional payloads (i.e., [[kb/mitre/techniques/T1105-ingress-tool-transfer|Ingress Tool Transfer]]) and other data to already compromised systems.([ESET MoustachedBouncer](https://www.welivesecurity.com/en/eset-research/moustachedbouncer-espionage-against-foreign-diplomats-in-belarus/))

Adversaries may inject content to victim systems in various ways, including:

* From the middle, where the adversary is in-between legitimate online client-server communications (**Note:** this is similar but distinct from [[kb/mitre/techniques/T1557-adversary-in-the-middle|Adversary-in-the-Middle]], which describes AiTM activity solely within an enterprise environment) ([Kaspersky Encyclopedia MiTM](https://encyclopedia.kaspersky.com/glossary/man-in-the-middle-attack/))
* From the side, where malicious content is injected and races to the client as a fake response to requests of a legitimate online server ([Kaspersky ManOnTheSide](https://usa.kaspersky.com/blog/man-on-the-side/27854/))

Content injection is often the result of compromised upstream communication channels, for example at the level of an internet service provider (ISP) as is the case with "lawful interception."([Kaspersky ManOnTheSide](https://usa.kaspersky.com/blog/man-on-the-side/27854/))([ESET MoustachedBouncer](https://www.welivesecurity.com/en/eset-research/moustachedbouncer-espionage-against-foreign-diplomats-in-belarus/))([EFF China GitHub Attack](https://www.eff.org/deeplinks/2015/04/china-uses-unencrypted-websites-to-hijack-browsers-in-github-attack))

**Tactics:** [[kb/mitre/tactics/TA0001-initial-access|TA0001 Initial Access]], [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1659-content-injection|T1659 Content Injection]]

- [[ws/mitre/techniques/T1659-content-injection-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0349 Detection Strategy for Content Injection](https://attack.mitre.org/detectionstrategies/DET0349)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [EFF China GitHub Attack](https://www.eff.org/deeplinks/2015/04/china-uses-unencrypted-websites-to-hijack-browsers-in-github-attack)
- [ESET MoustachedBouncer](https://www.welivesecurity.com/en/eset-research/moustachedbouncer-espionage-against-foreign-diplomats-in-belarus/)
- [Kaspersky Encyclopedia MiTM](https://encyclopedia.kaspersky.com/glossary/man-in-the-middle-attack/)
- [Kaspersky ManOnTheSide](https://usa.kaspersky.com/blog/man-on-the-side/27854/)
