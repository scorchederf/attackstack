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
data_sources: []
data_components: []
tools:
  - "S1063"
  - "S9017"
  - "S0695"
  - "S0434"
  - "S0692"
---

Adversaries may disable, degrade, or tamper with security tools or applications (e.g., endpoint detection and response (EDR) tools, intrusion detection systems (IDS), antivirus, logging agents, sensors, etc.) to impair or reduce visibility of defensive capabilities. This may include stopping specific services, killing processes, modifying or deleting tool configuration files and Registry keys, or preventing tools from updating. This may also include impairing defenses more broadly by disrupting preventative, detection, and response mechanisms across host, network, and cloud environments.(Citation: SCADAfence_ransomware) 

In addition to directly targeting tools, adversaries may block or manipulate indicators and telemetry used for detection. This includes maliciously disabling or redirecting sensors such as Event Tracing for Windows (ETW), modifying event log configurations (e.g., redirecting Security logs), or interfering with logging pipelines and forwarding mechanisms (e.g., SIEM ingestion).(Citation: Microsoft Lamin Sept 2017)(Citation: ETW Palantir)

More advanced techniques include leveraging legitimate drivers or debugging mechanisms to render tools non-functional, bypassing anti-tampering protections, and targeting specific defenses such as Sysmon or cloud monitoring agents. Adversaries may also disrupt broader defensive operations, including update mechanisms, logging infrastructure (e.g., syslog), or event aggregation, further degrading an organization’s ability to detect and respond to malicious activity.(Citation: Cocomazzi FIN7 Reboot)

**Tactics:** [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1685-disable-or-modify-tools|T1685 Disable or Modify Tools]]

- [[ws/mitre/techniques/T1685-disable-or-modify-tools-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/dcrat_s9017|DCRAT (S9017)]]
- [[kb/mitre/tools/donut_s0695|Donut (S0695)]]
- [[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor (S0434)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1685](https://attack.mitre.org/techniques/T1685)
- [Cocomazzi FIN7 Reboot](https://www.sentinelone.com/labs/fin7-reboot-cybercrime-gang-enhances-ops-with-new-edr-bypasses-and-automated-attacks/)
- [Microsoft Lamin Sept 2017](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?name=Backdoor:Win32/Lamin.A)
- [ETW Palantir](https://blog.palantir.com/tampering-with-windows-event-tracing-background-offense-and-defense-4be7ac62ac63)
- [SCADAfence_ransomware](https://cdn.logic-control.com/docs/scadafence/Anatomy-Of-A-Targeted-Ransomware-Attack-WP.pdf)
