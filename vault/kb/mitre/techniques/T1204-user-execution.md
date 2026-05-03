---
title: "User Execution"
mitre_id: "T1204"
type: "technique"
stix_id: "attack-pattern--8c32eb4d-805f-4fc5-bf60-c4d476c131b5"
created: "2018-04-18T17:59:24.739Z"
modified: "2025-10-24T17:49:04.940Z"
version: "1.8"
domains:
  - "enterprise-attack"
contributors:
  - "Oleg Skulkin, Group-IB"
  - "Menachem Goldstein"
  - "Harikrishnan Muthu, Cyble"
  - "ReliaQuest"
  - "Ale Houspanossian"
  - "Fernando Bacchin"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1204"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1204"
    url: "https://attack.mitre.org/techniques/T1204"
  - source_name: "Krebs Discord Bookmarks 2023"
    url: "https://krebsonsecurity.com/2023/05/discord-admins-hacked-by-malicious-bookmarks/"
  - source_name: "Reliaquest-execution"
    url: "https://www.reliaquest.com/blog/new-execution-technique-in-clearfake-campaign/"
  - source_name: "Telephone Attack Delivery"
    url: "https://www.proofpoint.com/us/blog/threat-insight/caught-beneath-landline-411-telephone-oriented-attack-delivery"
  - source_name: "Talos Roblox Scam 2023"
    url: "https://blog.talosintelligence.com/roblox-scam-overview/"
  - source_name: "proofpoint-selfpwn"
    url: "https://www.proofpoint.com/us/blog/threat-insight/clipboard-compromise-powershell-self-pwn"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/execution"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
platforms:
  - "Linux"
  - "Windows"
  - "macOS"
  - "IaaS"
  - "Containers"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0038"
  - "DC0039"
  - "DC0055"
  - "DC0061"
  - "DC0072"
  - "DC0076"
  - "DC0077"
  - "DC0080"
  - "DC0082"
  - "DC0085"
tools:
  - "S1087"
  - "S1063"
  - "S0465"
  - "S0527"
  - "S0332"
---

An adversary may rely upon specific actions by a user in order to gain execution. Users may be subjected to social engineering to get them to execute malicious code by, for example, opening a malicious document file or link. These user actions will typically be observed as follow-on behavior from forms of [[kb/mitre/techniques/T1566-phishing|Phishing]].

While [[kb/mitre/techniques/T1204-user-execution|User Execution]] frequently occurs shortly after Initial Access it may occur at other phases of an intrusion, such as when an adversary places a file in a shared directory or on a user's desktop hoping that a user will click on it. This activity may also be seen shortly after [[kb/mitre/techniques/T1534-internal-spearphishing|Internal Spearphishing]].

Adversaries may also deceive users into performing actions such as:

* Enabling [[kb/mitre/techniques/T1219-remote-access-tools|Remote Access Tools]], allowing direct control of the system to the adversary
* Running malicious JavaScript in their browser, allowing adversaries to [[kb/mitre/techniques/T1539-steal-web-session-cookie|Steal Web Session Cookie]]s([Talos Roblox Scam 2023](https://blog.talosintelligence.com/roblox-scam-overview/))([Krebs Discord Bookmarks 2023](https://krebsonsecurity.com/2023/05/discord-admins-hacked-by-malicious-bookmarks/))
* Downloading and executing malware for [[kb/mitre/techniques/T1204-user-execution|User Execution]]
* Coerceing users to copy, paste, and execute malicious code manually([Reliaquest-execution](https://www.reliaquest.com/blog/new-execution-technique-in-clearfake-campaign/))([proofpoint-selfpwn](https://www.proofpoint.com/us/blog/threat-insight/clipboard-compromise-powershell-self-pwn))

For example, tech support scams can be facilitated through [[kb/mitre/techniques/T1566-phishing|Phishing]], vishing, or various forms of user interaction. Adversaries can use a combination of these methods, such as spoofing and promoting toll-free numbers or call centers that are used to direct victims to malicious websites, to deliver and execute payloads containing malware or [[kb/mitre/techniques/T1219-remote-access-tools|Remote Access Tools]].([Telephone Attack Delivery](https://www.proofpoint.com/us/blog/threat-insight/caught-beneath-landline-411-telephone-oriented-attack-delivery))

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1204-user-execution|T1204 User Execution]]

- [[ws/mitre/techniques/T1204-user-execution-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]
- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/carrotball_s0465|CARROTBALL (S0465)]]
- [[kb/mitre/tools/cspy_downloader_s0527|CSPY Downloader (S0527)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]

## Detection

- [DET0478 User Execution – multi-surface behavior chain (documents/links → helper/unpacker → LOLBIN/child → egress)](https://attack.mitre.org/detectionstrategies/DET0478)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0072-container-creation|DC0072 Container Creation]]
- [[kb/mitre/data-components/DC0076-instance-creation|DC0076 Instance Creation]]
- [[kb/mitre/data-components/DC0077-container-start|DC0077 Container Start]]
- [[kb/mitre/data-components/DC0080-instance-start|DC0080 Instance Start]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Krebs Discord Bookmarks 2023](https://krebsonsecurity.com/2023/05/discord-admins-hacked-by-malicious-bookmarks/)
- [Reliaquest-execution](https://www.reliaquest.com/blog/new-execution-technique-in-clearfake-campaign/)
- [Telephone Attack Delivery](https://www.proofpoint.com/us/blog/threat-insight/caught-beneath-landline-411-telephone-oriented-attack-delivery)
- [Talos Roblox Scam 2023](https://blog.talosintelligence.com/roblox-scam-overview/)
- [proofpoint-selfpwn](https://www.proofpoint.com/us/blog/threat-insight/clipboard-compromise-powershell-self-pwn)
