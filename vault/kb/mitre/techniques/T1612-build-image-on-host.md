---
title: "Build Image on Host"
mitre_id: "T1612"
type: "technique"
stix_id: "attack-pattern--800f9819-7007-4540-a520-40e655876800"
created: "2021-03-30T17:54:03.944Z"
modified: "2026-04-15T19:56:51.027Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Assaf Morag, @MoragAssaf, Team Nautilus Aqua Security"
  - "Roi Kol, @roykol1, Team Nautilus Aqua Security"
  - "Michael Katchinskiy, @michael64194968, Team Nautilus Aqua Security"
  - "Vishwas Manral, McAfee"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1612"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1612"
    url: "https://attack.mitre.org/techniques/T1612"
  - source_name: "Aqua Build Images on Hosts"
    url: "https://blog.aquasec.com/malicious-container-image-docker-container-host"
  - source_name: "Docker Build Image"
    url: "https://docs.docker.com/engine/api/v1.41/#operation/ImageBuild"
  - source_name: "Aqua Security Cloud Native Threat Report June 2021"
    url: "https://info.aquasec.com/hubfs/Threat%20reports/AquaSecurity_Cloud_Native_Threat_Report_2021.pdf?utm_campaign=WP%20-%20Jun2021%20Nautilus%202021%20Threat%20Research%20Report&utm_medium=email&_hsmi=132931006&_hsenc=p2ANqtz-_8oopT5Uhqab8B7kE0l3iFo1koirxtyfTehxF7N-EdGYrwk30gfiwp5SiNlW3G0TNKZxUcDkYOtwQ9S6nNVNyEO-Dgrw&utm_content=132931006&utm_source=hs_automation"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "Containers"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0015"
  - "DC0082"
tools: []
---

Adversaries may build a container image directly on a host to bypass defenses that monitor for the retrieval of malicious images from a public registry. A remote `build` request may be sent to the Docker API that includes a Dockerfile that pulls a vanilla base image, such as alpine, from a public or local registry and then builds a custom image upon it.([Docker Build Image](https://docs.docker.com/engine/api/v1.41/#operation/ImageBuild))

An adversary may take advantage of that `build` API to build a custom image on the host that includes malware downloaded from their C2 server, and then they may utilize [[kb/mitre/techniques/T1610-deploy-container|Deploy Container]] using that custom image.([Aqua Build Images on Hosts](https://blog.aquasec.com/malicious-container-image-docker-container-host))([Aqua Security Cloud Native Threat Report June 2021](https://info.aquasec.com/hubfs/Threat%20reports/AquaSecurity_Cloud_Native_Threat_Report_2021.pdf?utm_campaign=WP%20-%20Jun2021%20Nautilus%202021%20Threat%20Research%20Report&utm_medium=email&_hsmi=132931006&_hsenc=p2ANqtz-_8oopT5Uhqab8B7kE0l3iFo1koirxtyfTehxF7N-EdGYrwk30gfiwp5SiNlW3G0TNKZxUcDkYOtwQ9S6nNVNyEO-Dgrw&utm_content=132931006&utm_source=hs_automation)) If the base image is pulled from a public registry, defenses will likely not detect the image as malicious since it’s a vanilla image. If the base image already resides in a local registry, the pull may be considered even less suspicious since the image is already in the environment. 

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1612-build-image-on-host|T1612 Build Image on Host]]

- [[ws/mitre/techniques/T1612-build-image-on-host-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0459 Detection Strategy for Build Image on Host](https://attack.mitre.org/detectionstrategies/DET0459)

## Data Components

- [[kb/mitre/data-components/DC0015-image-creation|DC0015 Image Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [Aqua Build Images on Hosts](https://blog.aquasec.com/malicious-container-image-docker-container-host)
- [Docker Build Image](https://docs.docker.com/engine/api/v1.41/#operation/ImageBuild)
- [Aqua Security Cloud Native Threat Report June 2021](https://info.aquasec.com/hubfs/Threat%20reports/AquaSecurity_Cloud_Native_Threat_Report_2021.pdf?utm_campaign=WP%20-%20Jun2021%20Nautilus%202021%20Threat%20Research%20Report&utm_medium=email&_hsmi=132931006&_hsenc=p2ANqtz-_8oopT5Uhqab8B7kE0l3iFo1koirxtyfTehxF7N-EdGYrwk30gfiwp5SiNlW3G0TNKZxUcDkYOtwQ9S6nNVNyEO-Dgrw&utm_content=132931006&utm_source=hs_automation)
