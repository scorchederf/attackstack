---
title: "Domain Trust Discovery"
mitre_id: "T1482"
type: "technique"
stix_id: "attack-pattern--767dbf9e-df3f-45cb-8998-4903ab5f80c0"
created: "2019-02-14T16:15:05.974Z"
modified: "2025-10-24T17:48:58.061Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors:
  - "Dave Westgard"
  - "Elia Florio, Microsoft"
  - "Mnemonic"
  - "RedHuntLabs, @redhuntlabs"
  - "ExtraHop"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1482"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1482"
    url: "https://attack.mitre.org/techniques/T1482"
  - source_name: "Microsoft Operation Wilysupply"
    url: "https://www.microsoft.com/security/blog/2017/05/04/windows-defender-atp-thwarts-operation-wilysupply-software-supply-chain-cyberattack/"
  - source_name: "AdSecurity Forging Trust Tickets"
    url: "https://adsecurity.org/?p=1588"
  - source_name: "Microsoft Trusts"
    url: "https://docs.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2003/cc759554(v=ws.10)"
  - source_name: "Microsoft GetAllTrustRelationships"
    url: "https://docs.microsoft.com/en-us/dotnet/api/system.directoryservices.activedirectory.domain.getalltrustrelationships?redirectedfrom=MSDN&view=netframework-4.7.2#System_DirectoryServices_ActiveDirectory_Domain_GetAllTrustRelationships"
  - source_name: "Harmj0y Domain Trusts"
    url: "https://posts.specterops.io/a-guide-to-attacking-domain-trusts-971e52cb2944"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0032"
  - "DC0035"
  - "DC0064"
  - "DC0071"
tools:
  - "S0552"
  - "S0521"
  - "S1063"
  - "S0105"
  - "S0363"
  - "S0359"
  - "S0378"
  - "S0194"
  - "S1071"
---

Adversaries may attempt to gather information on domain trust relationships that may be used to identify lateral movement opportunities in Windows multi-domain/forest environments. Domain trusts provide a mechanism for a domain to allow access to resources based on the authentication procedures of another domain.([Microsoft Trusts](https://docs.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2003/cc759554(v=ws.10))) Domain trusts allow the users of the trusted domain to access resources in the trusting domain. The information discovered may help the adversary conduct [[kb/mitre/techniques/T1134.005-sid-history-injection|SID-History Injection]], [[kb/mitre/techniques/T1550.003-pass-the-ticket|Pass the Ticket]], and [[kb/mitre/techniques/T1558.003-kerberoasting|Kerberoasting]].([AdSecurity Forging Trust Tickets](https://adsecurity.org/?p=1588))([Harmj0y Domain Trusts](https://posts.specterops.io/a-guide-to-attacking-domain-trusts-971e52cb2944)) Domain trusts can be enumerated using the `DSEnumerateDomainTrusts()` Win32 API call, .NET methods, and LDAP.([Harmj0y Domain Trusts](https://posts.specterops.io/a-guide-to-attacking-domain-trusts-971e52cb2944)) The Windows utility [[kb/mitre/tools/nltest_s0359|Nltest]] is known to be used by adversaries to enumerate domain trusts.([Microsoft Operation Wilysupply](https://www.microsoft.com/security/blog/2017/05/04/windows-defender-atp-thwarts-operation-wilysupply-software-supply-chain-cyberattack/))

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1482-domain-trust-discovery|T1482 Domain Trust Discovery]]

- [[ws/mitre/techniques/T1482-domain-trust-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/adfind_s0552|AdFind (S0552)]]
- [[kb/mitre/tools/bloodhound_s0521|BloodHound (S0521)]]
- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/dsquery_s0105|dsquery (S0105)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/nltest_s0359|Nltest (S0359)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/rubeus_s1071|Rubeus (S1071)]]

## Detection

- [DET0007 Detection of Domain Trust Discovery via API, Script, and CLI Enumeration](https://attack.mitre.org/detectionstrategies/DET0007)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0071-active-directory-object-access|DC0071 Active Directory Object Access]]

## References

- [Microsoft Operation Wilysupply](https://www.microsoft.com/security/blog/2017/05/04/windows-defender-atp-thwarts-operation-wilysupply-software-supply-chain-cyberattack/)
- [AdSecurity Forging Trust Tickets](https://adsecurity.org/?p=1588)
- [Microsoft Trusts](https://docs.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2003/cc759554(v=ws.10))
- [Harmj0y Domain Trusts](https://posts.specterops.io/a-guide-to-attacking-domain-trusts-971e52cb2944)
