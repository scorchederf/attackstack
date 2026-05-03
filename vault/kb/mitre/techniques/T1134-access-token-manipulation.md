---
title: "Access Token Manipulation"
mitre_id: "T1134"
type: "technique"
stix_id: "attack-pattern--dcaa092b-7de9-4a21-977f-7fcb77e89c48"
created: "2017-12-14T16:46:06.044Z"
modified: "2026-04-15T19:53:44.334Z"
version: "3.0"
domains:
  - "enterprise-attack"
contributors:
  - "Tom Ueltschi @c_APT_ure"
  - "Travis Smith, Tripwire"
  - "Robby Winchester, @robwinchester3"
  - "Jared Atkinson, @jaredcatkinson"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1134"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1134"
    url: "https://attack.mitre.org/techniques/T1134"
  - source_name: "Pentestlab Token Manipulation"
    url: "https://pentestlab.blog/2017/04/03/token-manipulation/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/privilege-escalation"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0004"
  - "TA0005"
platforms:
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0021"
  - "DC0032"
  - "DC0035"
  - "DC0066"
  - "DC0088"
tools:
  - "S0363"
  - "S0002"
  - "S0378"
  - "S0194"
  - "S0192"
  - "S0692"
  - "S0633"
---

Adversaries may modify access tokens to operate under a different user or system security context to perform actions and bypass access controls. Windows uses access tokens to determine the ownership of a running process. A user can manipulate access tokens to make a running process appear as though it is the child of a different process or belongs to someone other than the user that started the process. When this occurs, the process also takes on the security context associated with the new token.

An adversary can use built-in Windows API functions to copy access tokens from existing processes; this is known as token stealing. These token can then be applied to an existing process (i.e. [[kb/mitre/techniques/T1134.001-token-impersonation-theft|Token Impersonation/Theft]]) or used to spawn a new process (i.e. [[kb/mitre/techniques/T1134.002-create-process-with-token|Create Process with Token]]). An adversary must already be in a privileged user context (i.e. administrator) to steal a token. However, adversaries commonly use token stealing to elevate their security context from the administrator level to the SYSTEM level. An adversary can then use a token to authenticate to a remote system as the account for that token if the account has appropriate permissions on the remote system.([Pentestlab Token Manipulation](https://pentestlab.blog/2017/04/03/token-manipulation/))

Any standard user can use the `runas` command, and the Windows API functions, to create impersonation tokens; it does not require access to an administrator account. There are also other mechanisms, such as Active Directory fields, that can be used to modify access tokens.

**Tactics:** [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]], [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1134-access-token-manipulation|T1134 Access Token Manipulation]]

- [[ws/mitre/techniques/T1134-access-token-manipulation-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/mimikatz_s0002|Mimikatz (S0002)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]

## Detection

- [DET0283 Behavior-chain detection for T1134 Access Token Manipulation on Windows](https://attack.mitre.org/detectionstrategies/DET0283)

## Data Components

- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0066-active-directory-object-modification|DC0066 Active Directory Object Modification]]
- [[kb/mitre/data-components/DC0088-logon-session-metadata|DC0088 Logon Session Metadata]]

## References

- [Pentestlab Token Manipulation](https://pentestlab.blog/2017/04/03/token-manipulation/)
