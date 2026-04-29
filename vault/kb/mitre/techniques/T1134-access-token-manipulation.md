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
data_sources: []
data_components: []
tools:
  - "S0363"
  - "S0378"
  - "S0194"
  - "S0633"
---

Adversaries may modify access tokens to operate under a different user or system security context to perform actions and bypass access controls. Windows uses access tokens to determine the ownership of a running process. A user can manipulate access tokens to make a running process appear as though it is the child of a different process or belongs to someone other than the user that started the process. When this occurs, the process also takes on the security context associated with the new token.

An adversary can use built-in Windows API functions to copy access tokens from existing processes; this is known as token stealing. These token can then be applied to an existing process (i.e. [Token Impersonation/Theft](https://attack.mitre.org/techniques/T1134/001)) or used to spawn a new process (i.e. [Create Process with Token](https://attack.mitre.org/techniques/T1134/002)). An adversary must already be in a privileged user context (i.e. administrator) to steal a token. However, adversaries commonly use token stealing to elevate their security context from the administrator level to the SYSTEM level. An adversary can then use a token to authenticate to a remote system as the account for that token if the account has appropriate permissions on the remote system.(Citation: Pentestlab Token Manipulation)

Any standard user can use the <code>runas</code> command, and the Windows API functions, to create impersonation tokens; it does not require access to an administrator account. There are also other mechanisms, such as Active Directory fields, that can be used to modify access tokens.

**Tactics:** [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]], [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1134-access-token-manipulation|T1134 Access Token Manipulation]]

- [[ws/mitre/techniques/T1134-access-token-manipulation-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1134](https://attack.mitre.org/techniques/T1134)
- [Pentestlab Token Manipulation](https://pentestlab.blog/2017/04/03/token-manipulation/)
