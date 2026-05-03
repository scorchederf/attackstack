---
title: "Hide Infrastructure"
mitre_id: "T1665"
type: "technique"
stix_id: "attack-pattern--eb897572-8979-4242-a089-56f294f4c91d"
created: "2024-02-13T17:00:00.175Z"
modified: "2025-10-22T03:57:22.646Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors:
  - "Diyar Saadi Ali"
  - "Eliav Livneh"
  - "Hen Porcilan"
  - "Matt Mullins"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1665"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1665"
    url: "https://attack.mitre.org/techniques/T1665"
  - source_name: "SocGholish-update"
    url: "https://www.proofpoint.com/us/blog/threat-insight/part-1-socgholish-very-real-threat-very-fake-update"
  - source_name: "TA571"
    url: "https://www.proofpoint.com/us/blog/threat-insight/security-brief-ta571-delivers-icedid-forked-loader"
  - source_name: "mod_rewrite"
    url: "https://bluescreenofjeff.com/2016-04-12-combatting-incident-responders-with-apache-mod_rewrite/"
  - source_name: "Browser-updates"
    url: "https://www.proofpoint.com/us/blog/threat-insight/are-you-sure-your-browser-date-current-landscape-fake-browser-updates"
  - source_name: "StarBlizzard"
    url: "https://www.microsoft.com/en-us/security/blog/2023/12/07/star-blizzard-increases-sophistication-and-evasion-in-ongoing-attacks/"
  - source_name: "QR-cofense"
    url: "https://cofense.com/blog/major-energy-company-targeted-in-large-qr-code-campaign/"
  - source_name: "Schema-abuse"
    url: "https://www.mandiant.com/resources/blog/url-obfuscation-schema-abuse"
  - source_name: "Orange Residential Proxies"
    url: "https://www.orangecyberdefense.com/global/blog/research/residential-proxies"
  - source_name: "Facad1ng"
    url: "https://github.com/spyboy-productions/Facad1ng"
  - source_name: "sysdig"
    url: "https://sysdig.com/content/c/pf-2023-global-cloud-threat-report?x=u_WFRi&xs=524303#page=1"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/command-and-control"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0011"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0082"
  - "DC0085"
  - "DC0101"
  - "DC0104"
  - "DC0106"
tools: []
---

Adversaries may manipulate network traffic in order to hide and evade detection of their C2 infrastructure. This can be accomplished by identifying and filtering traffic from defensive tools,([TA571](https://www.proofpoint.com/us/blog/threat-insight/security-brief-ta571-delivers-icedid-forked-loader)) masking malicious domains to obfuscate the true destination from both automated scanning tools and security researchers,([Schema-abuse](https://www.mandiant.com/resources/blog/url-obfuscation-schema-abuse))([Facad1ng](https://github.com/spyboy-productions/Facad1ng))([Browser-updates](https://www.proofpoint.com/us/blog/threat-insight/are-you-sure-your-browser-date-current-landscape-fake-browser-updates)) and otherwise hiding malicious artifacts to delay discovery and prolong the effectiveness of adversary infrastructure that could otherwise be identified, blocked, or taken down entirely.

C2 networks may include the use of [[kb/mitre/techniques/T1090-proxy|Proxy]] or VPNs to disguise IP addresses, which can allow adversaries to blend in with normal network traffic and bypass conditional access policies or anti-abuse protections. For example, an adversary may use a virtual private cloud to spoof their IP address to closer align with a victim's IP address ranges. This may also bypass security measures relying on geolocation of the source IP address.([sysdig](https://sysdig.com/content/c/pf-2023-global-cloud-threat-report?x=u_WFRi&xs=524303#page=1))([Orange Residential Proxies](https://www.orangecyberdefense.com/global/blog/research/residential-proxies))

Adversaries may also attempt to filter network traffic in order to evade defensive tools in numerous ways, including blocking/redirecting common incident responder or security appliance user agents.([mod_rewrite](https://bluescreenofjeff.com/2016-04-12-combatting-incident-responders-with-apache-mod_rewrite/))([SocGholish-update](https://www.proofpoint.com/us/blog/threat-insight/part-1-socgholish-very-real-threat-very-fake-update)) Filtering traffic based on IP and geo-fencing may also avoid automated sandboxing or researcher activity (i.e., [[kb/mitre/techniques/T1497-virtualization-sandbox-evasion|Virtualization/Sandbox Evasion]]).([TA571](https://www.proofpoint.com/us/blog/threat-insight/security-brief-ta571-delivers-icedid-forked-loader))([mod_rewrite](https://bluescreenofjeff.com/2016-04-12-combatting-incident-responders-with-apache-mod_rewrite/))

Hiding C2 infrastructure may also be supported by [[kb/mitre/tactics/TA0042-resource-development|Resource Development]] activities such as [[kb/mitre/techniques/T1583-acquire-infrastructure|Acquire Infrastructure]] and [[kb/mitre/techniques/T1584-compromise-infrastructure|Compromise Infrastructure]]. For example, using widely trusted hosting services or domains such as prominent URL shortening providers or marketing services for C2 networks may enable adversaries to present benign content that later redirects victims to malicious web pages or infrastructure once specific conditions are met.([StarBlizzard](https://www.microsoft.com/en-us/security/blog/2023/12/07/star-blizzard-increases-sophistication-and-evasion-in-ongoing-attacks/))([QR-cofense](https://cofense.com/blog/major-energy-company-targeted-in-large-qr-code-campaign/))

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1665-hide-infrastructure|T1665 Hide Infrastructure]]

- [[ws/mitre/techniques/T1665-hide-infrastructure-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0411 Detection Strategy for Hide Infrastructure](https://attack.mitre.org/detectionstrategies/DET0411)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]
- [[kb/mitre/data-components/DC0101-domain-registration|DC0101 Domain Registration]]
- [[kb/mitre/data-components/DC0104-response-content|DC0104 Response Content]]
- [[kb/mitre/data-components/DC0106-response-metadata|DC0106 Response Metadata]]

## References

- [SocGholish-update](https://www.proofpoint.com/us/blog/threat-insight/part-1-socgholish-very-real-threat-very-fake-update)
- [TA571](https://www.proofpoint.com/us/blog/threat-insight/security-brief-ta571-delivers-icedid-forked-loader)
- [mod_rewrite](https://bluescreenofjeff.com/2016-04-12-combatting-incident-responders-with-apache-mod_rewrite/)
- [Browser-updates](https://www.proofpoint.com/us/blog/threat-insight/are-you-sure-your-browser-date-current-landscape-fake-browser-updates)
- [StarBlizzard](https://www.microsoft.com/en-us/security/blog/2023/12/07/star-blizzard-increases-sophistication-and-evasion-in-ongoing-attacks/)
- [QR-cofense](https://cofense.com/blog/major-energy-company-targeted-in-large-qr-code-campaign/)
- [Schema-abuse](https://www.mandiant.com/resources/blog/url-obfuscation-schema-abuse)
- [Orange Residential Proxies](https://www.orangecyberdefense.com/global/blog/research/residential-proxies)
- [Facad1ng](https://github.com/spyboy-productions/Facad1ng)
- [sysdig](https://sysdig.com/content/c/pf-2023-global-cloud-threat-report?x=u_WFRi&xs=524303#page=1)
