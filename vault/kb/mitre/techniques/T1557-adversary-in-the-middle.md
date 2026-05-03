---
title: "Adversary-in-the-Middle"
mitre_id: "T1557"
type: "technique"
stix_id: "attack-pattern--035bb001-ab69-4a0b-9f6c-2de8b09e1b9d"
created: "2020-02-11T19:07:12.114Z"
modified: "2026-04-17T14:18:32.903Z"
version: "2.5"
domains:
  - "enterprise-attack"
contributors:
  - "Mayuresh Dani, Qualys"
  - "Daniil Yugoslavskiy, @yugoslavskiy, Atomic Threat Coverage project"
  - "NEC"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1557"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1557"
    url: "https://attack.mitre.org/techniques/T1557"
  - source_name: "dns_changer_trojans"
    url: "https://www.trendmicro.com/vinfo/us/threat-encyclopedia/web-attack/125/how-dns-changer-trojans-direct-users-to-threats"
  - source_name: "volexity_0day_sophos_FW"
    url: "https://www.volexity.com/blog/2022/06/15/driftingcloud-zero-day-sophos-firewall-exploitation-and-an-insidious-breach/"
  - source_name: "taxonomy_downgrade_att_tls"
    url: "https://arxiv.org/abs/1809.05681"
  - source_name: "ad_blocker_with_miner"
    url: "https://securelist.com/ad-blocker-with-miner-included/101105/"
  - source_name: "Token tactics"
    url: "https://www.microsoft.com/en-us/security/blog/2022/11/16/token-tactics-how-to-prevent-detect-and-respond-to-cloud-token-theft/"
  - source_name: "mitm_tls_downgrade_att"
    url: "https://www.praetorian.com/blog/man-in-the-middle-tls-ssl-protocol-downgrade-attack/"
  - source_name: "Rapid7 MiTM Basics"
    url: "https://www.rapid7.com/fundamentals/man-in-the-middle-attacks/"
  - source_name: "tlseminar_downgrade_att"
    url: "https://tlseminar.github.io/downgrade-attacks/"
  - source_name: "ttint_rat"
    url: "https://blog.netlab.360.com/ttint-an-iot-remote-control-trojan-spread-through-2-0-day-vulnerabilities/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/collection"
  - "tactic/credential-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0006"
  - "TA0009"
platforms:
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0038"
  - "DC0061"
  - "DC0063"
  - "DC0078"
  - "DC0082"
  - "DC0085"
tools:
  - "S0363"
  - "S9003"
  - "S0357"
  - "S1131"
  - "S0378"
  - "S0192"
  - "S0174"
---

Adversaries may attempt to position themselves between two or more networked devices using an adversary-in-the-middle (AiTM) technique to support follow-on behaviors such as [[kb/mitre/techniques/T1040-network-sniffing|Network Sniffing]], [[kb/mitre/techniques/T1565.002-transmitted-data-manipulation|Transmitted Data Manipulation]], or replay attacks ([[kb/mitre/techniques/T1212-exploitation-for-credential-access|Exploitation for Credential Access]]). By abusing features of common networking protocols that can determine the flow of network traffic (e.g. ARP, DNS, LLMNR, etc.), adversaries may force a device to communicate through an adversary controlled system so they can collect information or perform additional actions.([Rapid7 MiTM Basics](https://www.rapid7.com/fundamentals/man-in-the-middle-attacks/))

For example, adversaries may manipulate victim DNS settings to enable other malicious activities such as preventing/redirecting users from accessing legitimate sites and/or pushing additional malware.([ttint_rat](https://blog.netlab.360.com/ttint-an-iot-remote-control-trojan-spread-through-2-0-day-vulnerabilities/))([dns_changer_trojans](https://www.trendmicro.com/vinfo/us/threat-encyclopedia/web-attack/125/how-dns-changer-trojans-direct-users-to-threats))([ad_blocker_with_miner](https://securelist.com/ad-blocker-with-miner-included/101105/)) Adversaries may also manipulate DNS and leverage their position in order to intercept user credentials, including access tokens ([[kb/mitre/techniques/T1528-steal-application-access-token|Steal Application Access Token]]) and session cookies ([[kb/mitre/techniques/T1539-steal-web-session-cookie|Steal Web Session Cookie]]).([volexity_0day_sophos_FW](https://www.volexity.com/blog/2022/06/15/driftingcloud-zero-day-sophos-firewall-exploitation-and-an-insidious-breach/))([Token tactics](https://www.microsoft.com/en-us/security/blog/2022/11/16/token-tactics-how-to-prevent-detect-and-respond-to-cloud-token-theft/)) [[kb/mitre/techniques/T1689-downgrade-attack|Downgrade Attack]]s can also be used to establish an AiTM position, such as by negotiating a less secure, deprecated, or weaker version of communication protocol (SSL/TLS) or encryption algorithm.([mitm_tls_downgrade_att](https://www.praetorian.com/blog/man-in-the-middle-tls-ssl-protocol-downgrade-attack/))([taxonomy_downgrade_att_tls](https://arxiv.org/abs/1809.05681))([tlseminar_downgrade_att](https://tlseminar.github.io/downgrade-attacks/))

Adversaries may also leverage the AiTM position to attempt to monitor and/or modify traffic, such as in [[kb/mitre/techniques/T1565.002-transmitted-data-manipulation|Transmitted Data Manipulation]]. Adversaries can setup a position similar to AiTM to prevent traffic from flowing to the appropriate destination, potentially to impair defenses and/or in support of a [[kb/mitre/techniques/T1498-network-denial-of-service|Network Denial of Service]].

**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]], [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1557-adversary-in-the-middle|T1557 Adversary-in-the-Middle]]

- [[ws/mitre/techniques/T1557-adversary-in-the-middle-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/evilginx2_s9003|evilginx2 (S9003)]]
- [[kb/mitre/tools/impacket_s0357|Impacket (S0357)]]
- [[kb/mitre/tools/nppspy_s1131|NPPSPY (S1131)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/responder_s0174|Responder (S0174)]]

## Detection

- [DET0296 Detect Adversary-in-the-Middle via Network and Configuration Anomalies](https://attack.mitre.org/detectionstrategies/DET0296)

## Data Components

- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [dns_changer_trojans](https://www.trendmicro.com/vinfo/us/threat-encyclopedia/web-attack/125/how-dns-changer-trojans-direct-users-to-threats)
- [volexity_0day_sophos_FW](https://www.volexity.com/blog/2022/06/15/driftingcloud-zero-day-sophos-firewall-exploitation-and-an-insidious-breach/)
- [taxonomy_downgrade_att_tls](https://arxiv.org/abs/1809.05681)
- [ad_blocker_with_miner](https://securelist.com/ad-blocker-with-miner-included/101105/)
- [Token tactics](https://www.microsoft.com/en-us/security/blog/2022/11/16/token-tactics-how-to-prevent-detect-and-respond-to-cloud-token-theft/)
- [mitm_tls_downgrade_att](https://www.praetorian.com/blog/man-in-the-middle-tls-ssl-protocol-downgrade-attack/)
- [Rapid7 MiTM Basics](https://www.rapid7.com/fundamentals/man-in-the-middle-attacks/)
- [tlseminar_downgrade_att](https://tlseminar.github.io/downgrade-attacks/)
- [ttint_rat](https://blog.netlab.360.com/ttint-an-iot-remote-control-trojan-spread-through-2-0-day-vulnerabilities/)
