---
title: "Account Discovery"
mitre_id: "T1087"
type: "technique"
stix_id: "attack-pattern--72b74d71-8169-42aa-92e0-e7b04b9f5a08"
created: "2017-05-31T21:31:06.988Z"
modified: "2025-10-24T17:48:57.239Z"
version: "2.6"
domains:
  - "enterprise-attack"
contributors:
  - "Daniel Stepanic, Elastic"
  - "Microsoft Threat Intelligence Center (MSTIC)"
  - "Travis Smith, Tripwire"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1087"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1087"
    url: "https://attack.mitre.org/techniques/T1087"
  - source_name: "AWS List Users"
    url: "https://docs.aws.amazon.com/cli/latest/reference/iam/list-users.html"
  - source_name: "Google Cloud - IAM Servie Accounts List API"
    url: "https://cloud.google.com/sdk/gcloud/reference/iam/service-accounts/list"
  - source_name: "Elastic - Koadiac Detection with EQL"
    url: "https://www.elastic.co/security-labs/embracing-offensive-tooling-building-detections-against-koadic-using-eql"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/iaas"
  - "os/identity-provider"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "ESXi"
  - "IaaS"
  - "Identity Provider"
  - "Linux"
  - "macOS"
  - "Office Suite"
  - "SaaS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0013"
  - "DC0029"
  - "DC0032"
  - "DC0055"
  - "DC0064"
  - "DC0083"
  - "DC0099"
tools:
  - "S0677"
  - "S0552"
  - "S0521"
  - "S1063"
  - "S0488"
  - "S0105"
  - "S0363"
  - "S0413"
  - "S0039"
  - "S1091"
  - "S0378"
  - "S0194"
  - "S0192"
  - "S0684"
  - "S0358"
  - "S0445"
  - "S0692"
---

Adversaries may attempt to get a listing of valid accounts, usernames, or email addresses on a system or within a compromised environment. This information can help adversaries determine which accounts exist, which can aid in follow-on behavior such as brute-forcing, spear-phishing attacks, or account takeovers (e.g., [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]]).

Adversaries may use several methods to enumerate accounts, including abuse of existing tools, built-in commands, and potential misconfigurations that leak account names and roles or permissions in the targeted environment.

For examples, cloud environments typically provide easily accessible interfaces to obtain user lists.([AWS List Users](https://docs.aws.amazon.com/cli/latest/reference/iam/list-users.html))([Google Cloud - IAM Servie Accounts List API](https://cloud.google.com/sdk/gcloud/reference/iam/service-accounts/list)) On hosts, adversaries can use default [[kb/mitre/techniques/T1059.001-powershell|PowerShell]] and other command line functionality to identify accounts. Information about email addresses and accounts may also be extracted by searching an infected system’s files.

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1087-account-discovery|T1087 Account Discovery]]

- [[ws/mitre/techniques/T1087-account-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/adfind_s0552|AdFind (S0552)]]
- [[kb/mitre/tools/bloodhound_s0521|BloodHound (S0521)]]
- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/crackmapexec_s0488|CrackMapExec (S0488)]]
- [[kb/mitre/tools/dsquery_s0105|dsquery (S0105)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/mailsniper_s0413|MailSniper (S0413)]]
- [[kb/mitre/tools/net_s0039|Net (S0039)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/roadtools_s0684|ROADTools (S0684)]]
- [[kb/mitre/tools/ruler_s0358|Ruler (S0358)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0587 Enumeration of User or Account Information Across Platforms](https://attack.mitre.org/detectionstrategies/DET0587)

## Data Components

- [[kb/mitre/data-components/DC0013-user-account-metadata|DC0013 User Account Metadata]]
- [[kb/mitre/data-components/DC0029-script-execution|DC0029 Script Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0083-cloud-service-enumeration|DC0083 Cloud Service Enumeration]]
- [[kb/mitre/data-components/DC0099-group-enumeration|DC0099 Group Enumeration]]

## References

- [AWS List Users](https://docs.aws.amazon.com/cli/latest/reference/iam/list-users.html)
- [Google Cloud - IAM Servie Accounts List API](https://cloud.google.com/sdk/gcloud/reference/iam/service-accounts/list)
