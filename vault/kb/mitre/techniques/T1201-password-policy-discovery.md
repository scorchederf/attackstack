---
title: "Password Policy Discovery"
mitre_id: "T1201"
type: "technique"
stix_id: "attack-pattern--b6075259-dba3-44e9-87c7-e954f37ec0d5"
created: "2018-04-18T17:59:24.739Z"
modified: "2025-10-24T17:49:15.781Z"
version: "1.7"
domains:
  - "enterprise-attack"
contributors:
  - "Regina Elwell"
  - "Sudhanshu Chauhan, @Sudhanshu_C"
  - "Isif Ibrahima, Mandiant"
  - "Austin Clark, @c2defense"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1201"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1201"
    url: "https://attack.mitre.org/techniques/T1201"
  - source_name: "AWS GetPasswordPolicy"
    url: "https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountPasswordPolicy.html"
  - source_name: "Jamf User Password Policies"
    url: "https://www.jamf.com/jamf-nation/discussions/18574/user-password-policies-on-non-ad-machines"
  - source_name: "Superuser Linux Password Policies"
    url: "https://superuser.com/questions/150675/how-to-display-password-policy-information-for-a-user-ubuntu"
  - source_name: "US-CERT-TA18-106A"
    url: "https://www.us-cert.gov/ncas/alerts/TA18-106A"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "os/identity-provider"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "Windows"
  - "Linux"
  - "macOS"
  - "IaaS"
  - "Network Devices"
  - "Identity Provider"
  - "SaaS"
  - "Office Suite"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0013"
  - "DC0032"
  - "DC0064"
  - "DC0071"
tools:
  - "S0488"
  - "S0039"
  - "S0378"
---

Adversaries may attempt to access detailed information about the password policy used within an enterprise network or cloud environment. Password policies are a way to enforce complex passwords that are difficult to guess or crack through [[kb/mitre/techniques/T1110-brute-force|Brute Force]]. This information may help the adversary to create a list of common passwords and launch dictionary and/or brute force attacks which adheres to the policy (e.g. if the minimum password length should be 8, then not trying passwords such as 'pass123'; not checking for more than 3-4 passwords per account if the lockout is set to 6 as to not lock out accounts).

Password policies can be set and discovered on Windows, Linux, and macOS systems via various command shell utilities such as `net accounts (/domain)`, `Get-ADDefaultDomainPasswordPolicy`, `chage -l <username>`, `cat /etc/pam.d/common-password`, and `pwpolicy getaccountpolicies` ([Superuser Linux Password Policies](https://superuser.com/questions/150675/how-to-display-password-policy-information-for-a-user-ubuntu)) ([Jamf User Password Policies](https://www.jamf.com/jamf-nation/discussions/18574/user-password-policies-on-non-ad-machines)). Adversaries may also leverage a [[kb/mitre/techniques/T1059.008-network-device-cli|Network Device CLI]] on network devices to discover password policy information (e.g. `show aaa`, `show aaa common-criteria policy all`).([US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A))

Password policies can be discovered in cloud environments using available APIs such as `GetAccountPasswordPolicy` in AWS ([AWS GetPasswordPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountPasswordPolicy.html)).

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1201-password-policy-discovery|T1201 Password Policy Discovery]]

- [[ws/mitre/techniques/T1201-password-policy-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/crackmapexec_s0488|CrackMapExec (S0488)]]
- [[kb/mitre/tools/net_s0039|Net (S0039)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]

## Detection

- [DET0161 Password Policy Discovery – cross-platform behavior-chain analytics](https://attack.mitre.org/detectionstrategies/DET0161)

## Data Components

- [[kb/mitre/data-components/DC0013-user-account-metadata|DC0013 User Account Metadata]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0071-active-directory-object-access|DC0071 Active Directory Object Access]]

## References

- [AWS GetPasswordPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountPasswordPolicy.html)
- [Jamf User Password Policies](https://www.jamf.com/jamf-nation/discussions/18574/user-password-policies-on-non-ad-machines)
- [Superuser Linux Password Policies](https://superuser.com/questions/150675/how-to-display-password-policy-information-for-a-user-ubuntu)
- [US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A)
