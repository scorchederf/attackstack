---
title: "Disable or Modify Tools"
mitre_id: "T1685"
type: "technique"
stix_id: "attack-pattern--bbde9781-60aa-4b8a-a911-895b0c1b3872"
created: "2026-04-14T22:53:26.949Z"
modified: "2026-04-22T15:39:46.202Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Alex Soler, AttackIQ"
  - "Cian Heasley"
  - "Daniel Feichter, @VirtualAllocEx, Infosec Tirol"
  - "Gal Singer, @galsinger29, Team Nautilus Aqua Security"
  - "Gordon Long, LegioX/Zoom, asaurusrex"
  - "Lucas Heiligenstein"
  - "Menachem Goldstein"
  - "Nathaniel Quist, Palo Alto Networks"
  - "Nay Myo Hlaing (Ethan), DBS Bank"
  - "Rob Smith"
  - "Sarathkumar Rajendran, Microsoft Defender365"
  - "Ziv Karliner, @ziv_kr, Team Nautilus Aqua Security"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1685"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1685"
    url: "https://attack.mitre.org/techniques/T1685"
  - source_name: "Cocomazzi FIN7 Reboot"
    url: "https://www.sentinelone.com/labs/fin7-reboot-cybercrime-gang-enhances-ops-with-new-edr-bypasses-and-automated-attacks/"
  - source_name: "Microsoft Lamin Sept 2017"
    url: "https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?name=Backdoor:Win32/Lamin.A"
  - source_name: "ETW Palantir"
    url: "https://blog.palantir.com/tampering-with-windows-event-tracing-background-offense-and-defense-4be7ac62ac63"
  - source_name: "SCADAfence_ransomware"
    url: "https://cdn.logic-control.com/docs/scadafence/Anatomy-Of-A-Targeted-Ransomware-Attack-WP.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/esxi"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/defense-impairment"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0112"
platforms:
  - "Containers"
  - "ESXi"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0018"
  - "DC0032"
  - "DC0033"
  - "DC0041"
  - "DC0060"
  - "DC0063"
  - "DC0064"
  - "DC0065"
  - "DC0069"
tools:
  - "S1063"
  - "S9017"
  - "S0695"
  - "S0434"
  - "S1091"
  - "S0192"
  - "S0692"
  - "S0645"
---

Adversaries may disable, degrade, or tamper with security tools or applications (e.g., endpoint detection and response (EDR) tools, intrusion detection systems (IDS), antivirus, logging agents, sensors, etc.) to impair or reduce visibility of defensive capabilities. This may include stopping specific services, killing processes, modifying or deleting tool configuration files and Registry keys, or preventing tools from updating. This may also include impairing defenses more broadly by disrupting preventative, detection, and response mechanisms across host, network, and cloud environments.([SCADAfence_ransomware](https://cdn.logic-control.com/docs/scadafence/Anatomy-Of-A-Targeted-Ransomware-Attack-WP.pdf)) 

In addition to directly targeting tools, adversaries may block or manipulate indicators and telemetry used for detection. This includes maliciously disabling or redirecting sensors such as Event Tracing for Windows (ETW), modifying event log configurations (e.g., redirecting Security logs), or interfering with logging pipelines and forwarding mechanisms (e.g., SIEM ingestion).([Microsoft Lamin Sept 2017](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?name=Backdoor:Win32/Lamin.A))([ETW Palantir](https://blog.palantir.com/tampering-with-windows-event-tracing-background-offense-and-defense-4be7ac62ac63))

More advanced techniques include leveraging legitimate drivers or debugging mechanisms to render tools non-functional, bypassing anti-tampering protections, and targeting specific defenses such as Sysmon or cloud monitoring agents. Adversaries may also disrupt broader defensive operations, including update mechanisms, logging infrastructure (e.g., syslog), or event aggregation, further degrading an organization’s ability to detect and respond to malicious activity.([Cocomazzi FIN7 Reboot](https://www.sentinelone.com/labs/fin7-reboot-cybercrime-gang-enhances-ops-with-new-edr-bypasses-and-automated-attacks/))

**Tactics:** [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1685-disable-or-modify-tools|T1685 Disable or Modify Tools]]

- [[ws/mitre/techniques/T1685-disable-or-modify-tools-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/dcrat_s9017|DCRAT (S9017)]]
- [[kb/mitre/tools/donut_s0695|Donut (S0695)]]
- [[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor (S0434)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/wevtutil_s0645|Wevtutil (S0645)]]

## Detection

- [DET0497 Detection of Defense Impairment through Disabled or Modified Tools across OS Platforms.](https://attack.mitre.org/detectionstrategies/DET0497)

## Data Components

- [[kb/mitre/data-components/DC0018-host-status|DC0018 Host Status]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0033-process-termination|DC0033 Process Termination]]
- [[kb/mitre/data-components/DC0041-service-metadata|DC0041 Service Metadata]]
- [[kb/mitre/data-components/DC0060-service-creation|DC0060 Service Creation]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0065-service-modification|DC0065 Service Modification]]
- [[kb/mitre/data-components/DC0069-cloud-service-modification|DC0069 Cloud Service Modification]]

## References

- [Cocomazzi FIN7 Reboot](https://www.sentinelone.com/labs/fin7-reboot-cybercrime-gang-enhances-ops-with-new-edr-bypasses-and-automated-attacks/)
- [Microsoft Lamin Sept 2017](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?name=Backdoor:Win32/Lamin.A)
- [ETW Palantir](https://blog.palantir.com/tampering-with-windows-event-tracing-background-offense-and-defense-4be7ac62ac63)
- [SCADAfence_ransomware](https://cdn.logic-control.com/docs/scadafence/Anatomy-Of-A-Targeted-Ransomware-Attack-WP.pdf)
