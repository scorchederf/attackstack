---
title: "Group Policy Discovery"
mitre_id: "T1615"
type: "technique"
stix_id: "attack-pattern--1b20efbf-8063-4fc3-a07d-b575318a301b"
created: "2021-08-06T13:10:12.916Z"
modified: "2025-10-24T17:48:28.148Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors:
  - "Ted Samuels, Rapid7"
  - "Jonhnathan Ribeiro, 3CORESec, @_w0rk3r"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1615"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1615"
    url: "https://attack.mitre.org/techniques/T1615"
  - source_name: "ADSecurity GPO Persistence 2016"
    url: "https://adsecurity.org/?p=2716"
  - source_name: "Microsoft gpresult"
    url: "https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult"
  - source_name: "Github PowerShell Empire"
    url: "https://github.com/PowerShellEmpire/Empire"
  - source_name: "TechNet Group Policy Basics"
    url: "https://blogs.technet.microsoft.com/musings_of_a_technical_tam/2012/02/13/group-policy-basics-part-1-understanding-the-structure-of-a-group-policy-object/"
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
  - "DC0032"
  - "DC0064"
  - "DC0071"
  - "DC0085"
tools:
  - "S0521"
  - "S0363"
---

Adversaries may gather information on Group Policy settings to identify paths for privilege escalation, security measures applied within a domain, and to discover patterns in domain objects that can be manipulated or used to blend in the environment. Group Policy allows for centralized management of user and computer settings in Active Directory (AD). Group policy objects (GPOs) are containers for group policy settings made up of files stored within a predictable network path `\<DOMAIN>\SYSVOL\<DOMAIN>\Policies\`.([TechNet Group Policy Basics](https://blogs.technet.microsoft.com/musings_of_a_technical_tam/2012/02/13/group-policy-basics-part-1-understanding-the-structure-of-a-group-policy-object/))([ADSecurity GPO Persistence 2016](https://adsecurity.org/?p=2716))

Adversaries may use commands such as `gpresult` or various publicly available PowerShell functions, such as `Get-DomainGPO` and `Get-DomainGPOLocalGroup`, to gather information on Group Policy settings.([Microsoft gpresult](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult))([Github PowerShell Empire](https://github.com/PowerShellEmpire/Empire)) Adversaries may use this information to shape follow-on behaviors, including determining potential attack paths within the target network as well as opportunities to manipulate Group Policy settings (i.e. [[kb/mitre/techniques/T1484-domain-or-tenant-policy-modification|Domain or Tenant Policy Modification]]) for their benefit.

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1615-group-policy-discovery|T1615 Group Policy Discovery]]

- [[ws/mitre/techniques/T1615-group-policy-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/bloodhound_s0521|BloodHound (S0521)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]

## Detection

- [DET0055 Detection strategy for Group Policy Discovery on Windows](https://attack.mitre.org/detectionstrategies/DET0055)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0071-active-directory-object-access|DC0071 Active Directory Object Access]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [ADSecurity GPO Persistence 2016](https://adsecurity.org/?p=2716)
- [Microsoft gpresult](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult)
- [Github PowerShell Empire](https://github.com/PowerShellEmpire/Empire)
- [TechNet Group Policy Basics](https://blogs.technet.microsoft.com/musings_of_a_technical_tam/2012/02/13/group-policy-basics-part-1-understanding-the-structure-of-a-group-policy-object/)
