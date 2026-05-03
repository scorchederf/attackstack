---
title: "External Remote Services"
mitre_id: "T1133"
type: "technique"
stix_id: "attack-pattern--10d51417-ee35-4589-b1ff-b6df1c334e8d"
created: "2017-05-31T21:31:44.421Z"
modified: "2025-10-24T17:48:24.982Z"
version: "2.5"
domains:
  - "enterprise-attack"
contributors:
  - "ExtraHop"
  - "David Fiser, @anu4is, Trend Micro"
  - "Alfredo Oliveira, Trend Micro"
  - "Idan Frimark, Cisco"
  - "Rory McCune, Aqua Security"
  - "Yuval Avrahami, Palo Alto Networks"
  - "Jay Chen, Palo Alto Networks"
  - "Brad Geesaman, @bradgeesaman"
  - "Magno Logan, @magnologan, Trend Micro"
  - "Ariel Shuper, Cisco"
  - "Yossi Weizman, Azure Defender Research Team"
  - "Vishwas Manral, McAfee"
  - "Daniel Oakley"
  - "Travis Smith, Tripwire"
  - "David Tayouri"
  - "Liran Ravich, CardinalOps"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1133"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1133"
    url: "https://attack.mitre.org/techniques/T1133"
  - source_name: "Volexity Virtual Private Keylogging"
    url: "https://www.volexity.com/blog/2015/10/07/virtual-private-keylogging-cisco-web-vpns-leveraged-for-access-and-persistence/"
  - source_name: "MacOS VNC software for Remote Desktop"
    url: "https://support.apple.com/guide/remote-desktop/set-up-a-computer-running-vnc-software-apdbed09830/mac"
  - source_name: "Unit 42 Hildegard Malware"
    url: "https://unit42.paloaltonetworks.com/hildegard-malware-teamtnt/"
  - source_name: "Russian threat actors dig in, prepare to seize on war fatigue"
    url: "https://www.microsoft.com/en-us/security/security-insider/intelligence-reports/russian-threat-actors-dig-in-prepare-to-seize-on-war-fatigue"
  - source_name: "The BadPilot campaign"
    url: "https://www.microsoft.com/en-us/security/blog/2025/02/12/the-badpilot-campaign-seashell-blizzard-subgroup-conducts-multiyear-global-access-operation/?ref=thestack.technology"
  - source_name: "Trend Micro Exposed Docker Server"
    url: "https://www.trendmicro.com/en_us/research/20/f/xorddos-kaiji-botnet-malware-variants-target-exposed-docker-servers.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/initial-access"
  - "tactic/persistence"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0001"
  - "TA0003"
platforms:
  - "Containers"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0038"
  - "DC0078"
  - "DC0082"
  - "DC0088"
tools: []
---

Adversaries may leverage external-facing remote services to initially access and/or persist within a network. Remote services such as VPNs, Citrix, and other access mechanisms allow users to connect to internal enterprise network resources from external locations. There are often remote service gateways that manage connections and credential authentication for these services. Services such as [[kb/mitre/techniques/T1021.006-windows-remote-management|Windows Remote Management]] and [[kb/mitre/techniques/T1021.005-vnc|VNC]] can also be used externally.([MacOS VNC software for Remote Desktop](https://support.apple.com/guide/remote-desktop/set-up-a-computer-running-vnc-software-apdbed09830/mac))

Access to [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]] to use the service is often a requirement, which could be obtained through credential pharming or by obtaining the credentials from users after compromising the enterprise network.([Volexity Virtual Private Keylogging](https://www.volexity.com/blog/2015/10/07/virtual-private-keylogging-cisco-web-vpns-leveraged-for-access-and-persistence/)) Access to remote services may be used as a redundant or persistent access mechanism during an operation.

Access may also be gained through an exposed service that doesn’t require authentication. In containerized environments, this may include an exposed Docker API, Kubernetes API server, kubelet, or web application such as the Kubernetes dashboard.([Trend Micro Exposed Docker Server](https://www.trendmicro.com/en_us/research/20/f/xorddos-kaiji-botnet-malware-variants-target-exposed-docker-servers.html))([Unit 42 Hildegard Malware](https://unit42.paloaltonetworks.com/hildegard-malware-teamtnt/))

Adversaries may also establish persistence on network by configuring a Tor hidden service on a compromised system. Adversaries may utilize the tool `ShadowLink` to facilitate the installation and configuration of the Tor hidden service. Tor hidden service is then accessible via the Tor network because `ShadowLink` sets up a .onion address on the compromised system. `ShadowLink` may be used to forward any inbound connections to RDP, allowing the adversaries to have remote access.([The BadPilot campaign](https://www.microsoft.com/en-us/security/blog/2025/02/12/the-badpilot-campaign-seashell-blizzard-subgroup-conducts-multiyear-global-access-operation/?ref=thestack.technology)) Adversaries may get `ShadowLink` to persist on a system by masquerading it as an MS Defender application.([Russian threat actors dig in, prepare to seize on war fatigue](https://www.microsoft.com/en-us/security/security-insider/intelligence-reports/russian-threat-actors-dig-in-prepare-to-seize-on-war-fatigue))

**Tactics:** [[kb/mitre/tactics/TA0001-initial-access|TA0001 Initial Access]], [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]]  
**Technique:** [[kb/mitre/techniques/T1133-external-remote-services|T1133 External Remote Services]]

- [[ws/mitre/techniques/T1133-external-remote-services-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0354 Behavior-chain detection for T1133 External Remote Services across Windows, Linux, macOS, Containers](https://attack.mitre.org/detectionstrategies/DET0354)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0088-logon-session-metadata|DC0088 Logon Session Metadata]]

## References

- [Volexity Virtual Private Keylogging](https://www.volexity.com/blog/2015/10/07/virtual-private-keylogging-cisco-web-vpns-leveraged-for-access-and-persistence/)
- [MacOS VNC software for Remote Desktop](https://support.apple.com/guide/remote-desktop/set-up-a-computer-running-vnc-software-apdbed09830/mac)
- [Unit 42 Hildegard Malware](https://unit42.paloaltonetworks.com/hildegard-malware-teamtnt/)
- [Russian threat actors dig in, prepare to seize on war fatigue](https://www.microsoft.com/en-us/security/security-insider/intelligence-reports/russian-threat-actors-dig-in-prepare-to-seize-on-war-fatigue)
- [The BadPilot campaign](https://www.microsoft.com/en-us/security/blog/2025/02/12/the-badpilot-campaign-seashell-blizzard-subgroup-conducts-multiyear-global-access-operation/?ref=thestack.technology)
- [Trend Micro Exposed Docker Server](https://www.trendmicro.com/en_us/research/20/f/xorddos-kaiji-botnet-malware-variants-target-exposed-docker-servers.html)
