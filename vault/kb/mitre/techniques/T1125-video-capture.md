---
title: "Video Capture"
mitre_id: "T1125"
type: "technique"
stix_id: "attack-pattern--6faf650d-bf31-4eb4-802d-1000cf38efaf"
created: "2017-05-31T21:31:37.917Z"
modified: "2025-10-24T17:48:56.077Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors:
  - "Praetorian"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1125"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1125"
    url: "https://attack.mitre.org/techniques/T1125"
  - source_name: "objective-see 2017 review"
    url: "https://objective-see.com/blog/blog_0x25.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/collection"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0009"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0021"
  - "DC0032"
  - "DC0034"
  - "DC0039"
  - "DC0055"
  - "DC0064"
  - "DC0082"
  - "DC0085"
tools:
  - "S1087"
  - "S0591"
  - "S0363"
  - "S0434"
  - "S1050"
  - "S0192"
  - "S0262"
  - "S1209"
  - "S0332"
---

An adversary can leverage a computer's peripheral devices (e.g., integrated cameras or webcams) or applications (e.g., video call services) to capture video recordings for the purpose of gathering information. Images may also be captured from devices or applications, potentially in specified intervals, in lieu of video files.

Malware or scripts may be used to interact with the devices through an available API provided by the operating system or an application to capture video or images. Video or image files may be written to disk and exfiltrated later. This technique differs from [[kb/mitre/techniques/T1113-screen-capture|Screen Capture]] due to use of specific devices or applications for video recording rather than capturing the victim's screen.

In macOS, there are a few different malware samples that record the user's webcam such as FruitFly and Proton. ([objective-see 2017 review](https://objective-see.com/blog/blog_0x25.html))

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1125-video-capture|T1125 Video Capture]]

- [[ws/mitre/techniques/T1125-video-capture-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]
- [[kb/mitre/tools/connectwise_s0591|ConnectWise (S0591)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor (S0434)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/quick_assist_s1209|Quick Assist (S1209)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]

## Detection

- [DET0197 Behavior-chain, platform-aware detection strategy for T1125 Video Capture](https://attack.mitre.org/detectionstrategies/DET0197)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0034-process-metadata|DC0034 Process Metadata]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [objective-see 2017 review](https://objective-see.com/blog/blog_0x25.html)
