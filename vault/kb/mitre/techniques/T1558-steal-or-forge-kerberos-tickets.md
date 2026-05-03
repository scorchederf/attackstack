---
title: "Steal or Forge Kerberos Tickets"
mitre_id: "T1558"
type: "technique"
stix_id: "attack-pattern--3fc01293-ef5e-41c6-86ce-61f10706b64a"
created: "2020-02-11T19:12:46.830Z"
modified: "2025-10-24T17:48:41.885Z"
version: "1.7"
domains:
  - "enterprise-attack"
contributors:
  - "Tim (Wadhwa-)Brown"
  - "Cody Thomas, SpecterOps"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1558"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1558"
    url: "https://attack.mitre.org/techniques/T1558"
  - source_name: "CERT-EU Golden Ticket Protection"
    url: "https://cert.europa.eu/static/WhitePapers/UPDATED%20-%20CERT-EU_Security_Whitepaper_2014-007_Kerberos_Golden_Ticket_Protection_v1_4.pdf"
  - source_name: "Microsoft Detecting Kerberoasting Feb 2018"
    url: "https://blogs.technet.microsoft.com/motiba/2018/02/23/detecting-kerberoasting-activity-using-azure-security-center/"
  - source_name: "Medium Detecting Attempts to Steal Passwords from Memory"
    url: "https://medium.com/threatpunter/detecting-attempts-to-steal-passwords-from-memory-558f16dce4ea"
  - source_name: "Stealthbits Detect PtT 2019"
    url: "https://blog.stealthbits.com/detect-pass-the-ticket-attacks"
  - source_name: "AdSecurity Cracking Kerberos Dec 2015"
    url: "https://adsecurity.org/?p=2293"
  - source_name: "ADSecurity Detecting Forged Tickets"
    url: "https://adsecurity.org/?p=1515"
  - source_name: "Microsoft Kerberos Golden Ticket"
    url: "https://gallery.technet.microsoft.com/scriptcenter/Kerberos-Golden-Ticket-b4814285"
  - source_name: "Microsoft Klist"
    url: "https://docs.microsoft.com/windows-server/administration/windows-commands/klist"
  - source_name: "ADSecurity Kerberos Ring Decoder"
    url: "https://adsecurity.org/?p=227"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/credential-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0006"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0035"
  - "DC0055"
  - "DC0084"
  - "DC0088"
tools:
  - "S0677"
  - "S1063"
  - "S0363"
  - "S0357"
  - "S0002"
  - "S0194"
  - "S1071"
  - "S0692"
  - "S0633"
---

Adversaries may attempt to subvert Kerberos authentication by stealing or forging Kerberos tickets to enable [[kb/mitre/techniques/T1550.003-pass-the-ticket|Pass the Ticket]]. Kerberos is an authentication protocol widely used in modern Windows domain environments. In Kerberos environments, referred to as “realms”, there are three basic participants: client, service, and Key Distribution Center (KDC).([ADSecurity Kerberos Ring Decoder](https://adsecurity.org/?p=227)) Clients request access to a service and through the exchange of Kerberos tickets, originating from KDC, they are granted access after having successfully authenticated. The KDC is responsible for both authentication and ticket granting.  Adversaries may attempt to abuse Kerberos by stealing tickets or forging tickets to enable unauthorized access.

On Windows, the built-in `klist` utility can be used to list and analyze cached Kerberos tickets.([Microsoft Klist](https://docs.microsoft.com/windows-server/administration/windows-commands/klist))


**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]]  
**Technique:** [[kb/mitre/techniques/T1558-steal-or-forge-kerberos-tickets|T1558 Steal or Forge Kerberos Tickets]]

- [[ws/mitre/techniques/T1558-steal-or-forge-kerberos-tickets-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/impacket_s0357|Impacket (S0357)]]
- [[kb/mitre/tools/mimikatz_s0002|Mimikatz (S0002)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/rubeus_s1071|Rubeus (S1071)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]

## Detection

- [DET0522 Detect Kerberos Ticket Theft or Forgery (T1558)](https://attack.mitre.org/detectionstrategies/DET0522)

## Data Components

- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0084-active-directory-credential-request|DC0084 Active Directory Credential Request]]
- [[kb/mitre/data-components/DC0088-logon-session-metadata|DC0088 Logon Session Metadata]]

## References

- [Microsoft Klist](https://docs.microsoft.com/windows-server/administration/windows-commands/klist)
- [ADSecurity Kerberos Ring Decoder](https://adsecurity.org/?p=227)
