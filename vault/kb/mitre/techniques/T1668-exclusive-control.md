---
title: "Exclusive Control"
mitre_id: "T1668"
type: "technique"
stix_id: "attack-pattern--dff263cc-328e-42b4-afbc-1fee8b6a8913"
created: "2025-01-31T15:22:39.317Z"
modified: "2025-04-15T19:59:14.622Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Menachem Goldstein"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1668"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1668"
    url: "https://attack.mitre.org/techniques/T1668"
  - source_name: "aquasec-postgres-processes"
    url: "https://www.aquasec.com/blog/pg_mem-a-malware-hidden-in-the-postgres-processes/"
  - source_name: "CERT AT Fortinent Ransomware 2025"
    url: "https://www.cert.at/de/warnungen/2025/3/ransomware-gruppen-nutzen-weiterhin-kritische-fortinet-schwachstellen-warnung-vor-gepatchten-aber-bereits-kompromittierten-geraten"
  - source_name: "fsecure-netsky"
    url: "https://www.f-secure.com/v-descs/netsky-h.shtml"
  - source_name: "sophos-multiple-attackers"
    url: "https://news.sophos.com/en-us/2022/08/09/multiple-attackers-increase-pressure-on-victims-complicate-incident-response/#:~:text=While%20some%20threat%20actors%20are%20interdependent%20%28e.g.%2C%20IABs,vulnerabilities%20or%20disabling%20vulnerable%20services%20after%20gaining%20access"
  - source_name: "Mandiant-iab-control"
    url: "https://cloud.google.com/blog/topics/threat-intelligence/initial-access-brokers-exploit-f5-screenconnect"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/persistence"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0033"
  - "DC0064"
tools: []
---

Adversaries who successfully compromise a system may attempt to maintain persistence by “closing the door” behind them  – in other words, by preventing other threat actors from initially accessing or maintaining a foothold on the same system. 

For example, adversaries may patch a vulnerable, compromised system([Mandiant-iab-control](https://cloud.google.com/blog/topics/threat-intelligence/initial-access-brokers-exploit-f5-screenconnect))([CERT AT Fortinent Ransomware 2025](https://www.cert.at/de/warnungen/2025/3/ransomware-gruppen-nutzen-weiterhin-kritische-fortinet-schwachstellen-warnung-vor-gepatchten-aber-bereits-kompromittierten-geraten)) to prevent other threat actors from leveraging that vulnerability in the future. They may “close the door” in other ways, such as disabling vulnerable services([sophos-multiple-attackers](https://news.sophos.com/en-us/2022/08/09/multiple-attackers-increase-pressure-on-victims-complicate-incident-response/#:~:text=While%20some%20threat%20actors%20are%20interdependent%20%28e.g.%2C%20IABs,vulnerabilities%20or%20disabling%20vulnerable%20services%20after%20gaining%20access)), stripping privileges from accounts([aquasec-postgres-processes](https://www.aquasec.com/blog/pg_mem-a-malware-hidden-in-the-postgres-processes/)), or removing other malware already on the compromised device.([fsecure-netsky](https://www.f-secure.com/v-descs/netsky-h.shtml))

Hindering other threat actors may allow an adversary to maintain sole access to a compromised system or network. This prevents the threat actor from needing to compete with or even being removed themselves by other threat actors. It also reduces the “noise” in the environment, lowering the possibility of being caught and evicted by defenders. Finally, in the case of [[kb/mitre/techniques/T1496-resource-hijacking|Resource Hijacking]], leveraging a compromised device’s full power allows the threat actor to maximize profit.([sophos-multiple-attackers](https://news.sophos.com/en-us/2022/08/09/multiple-attackers-increase-pressure-on-victims-complicate-incident-response/#:~:text=While%20some%20threat%20actors%20are%20interdependent%20%28e.g.%2C%20IABs,vulnerabilities%20or%20disabling%20vulnerable%20services%20after%20gaining%20access))

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]]  
**Technique:** [[kb/mitre/techniques/T1668-exclusive-control|T1668 Exclusive Control]]

- [[ws/mitre/techniques/T1668-exclusive-control-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0015 Detection Strategy for Exclusive Control](https://attack.mitre.org/detectionstrategies/DET0015)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0033-process-termination|DC0033 Process Termination]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [aquasec-postgres-processes](https://www.aquasec.com/blog/pg_mem-a-malware-hidden-in-the-postgres-processes/)
- [CERT AT Fortinent Ransomware 2025](https://www.cert.at/de/warnungen/2025/3/ransomware-gruppen-nutzen-weiterhin-kritische-fortinet-schwachstellen-warnung-vor-gepatchten-aber-bereits-kompromittierten-geraten)
- [fsecure-netsky](https://www.f-secure.com/v-descs/netsky-h.shtml)
- [sophos-multiple-attackers](https://news.sophos.com/en-us/2022/08/09/multiple-attackers-increase-pressure-on-victims-complicate-incident-response/#:~:text=While%20some%20threat%20actors%20are%20interdependent%20%28e.g.%2C%20IABs,vulnerabilities%20or%20disabling%20vulnerable%20services%20after%20gaining%20access)
- [Mandiant-iab-control](https://cloud.google.com/blog/topics/threat-intelligence/initial-access-brokers-exploit-f5-screenconnect)
