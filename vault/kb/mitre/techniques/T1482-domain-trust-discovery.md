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
data_sources: []
data_components: []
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

Adversaries may attempt to gather information on domain trust relationships that may be used to identify lateral movement opportunities in Windows multi-domain/forest environments. Domain trusts provide a mechanism for a domain to allow access to resources based on the authentication procedures of another domain.(Citation: Microsoft Trusts) Domain trusts allow the users of the trusted domain to access resources in the trusting domain. The information discovered may help the adversary conduct [SID-History Injection](https://attack.mitre.org/techniques/T1134/005), [Pass the Ticket](https://attack.mitre.org/techniques/T1550/003), and [Kerberoasting](https://attack.mitre.org/techniques/T1558/003).(Citation: AdSecurity Forging Trust Tickets)(Citation: Harmj0y Domain Trusts) Domain trusts can be enumerated using the `DSEnumerateDomainTrusts()` Win32 API call, .NET methods, and LDAP.(Citation: Harmj0y Domain Trusts) The Windows utility [Nltest](https://attack.mitre.org/software/S0359) is known to be used by adversaries to enumerate domain trusts.(Citation: Microsoft Operation Wilysupply)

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

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1482](https://attack.mitre.org/techniques/T1482)
- [Microsoft Operation Wilysupply](https://www.microsoft.com/security/blog/2017/05/04/windows-defender-atp-thwarts-operation-wilysupply-software-supply-chain-cyberattack/)
- [AdSecurity Forging Trust Tickets](https://adsecurity.org/?p=1588)
- [Microsoft Trusts](https://docs.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2003/cc759554(v=ws.10))
- [Microsoft GetAllTrustRelationships](https://docs.microsoft.com/en-us/dotnet/api/system.directoryservices.activedirectory.domain.getalltrustrelationships?redirectedfrom=MSDN&view=netframework-4.7.2#System_DirectoryServices_ActiveDirectory_Domain_GetAllTrustRelationships)
- [Harmj0y Domain Trusts](https://posts.specterops.io/a-guide-to-attacking-domain-trusts-971e52cb2944)
