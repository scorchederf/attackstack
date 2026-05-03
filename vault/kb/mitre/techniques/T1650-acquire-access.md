---
title: "Acquire Access"
mitre_id: "T1650"
type: "technique"
stix_id: "attack-pattern--d21bb61f-08ad-4dc1-b001-81ca6cb79954"
created: "2023-03-10T15:37:21.782Z"
modified: "2025-10-24T17:49:25.997Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Jeremy Kennelly"
  - "Jeffrey Barto"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1650"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1650"
    url: "https://attack.mitre.org/techniques/T1650"
  - source_name: "Krebs Access Brokers Fortune 500"
    url: "https://krebsonsecurity.com/2012/10/service-sells-access-to-fortune-500-firms/"
  - source_name: "CrowdStrike Access Brokers"
    url: "https://www.crowdstrike.com/blog/access-brokers-targets-and-worth/"
  - source_name: "CISA Karakurt 2022"
    url: "https://www.cisa.gov/news-events/cybersecurity-advisories/aa22-152a"
  - source_name: "Microsoft Ransomware as a Service"
    url: "https://www.microsoft.com/en-us/security/blog/2022/05/09/ransomware-as-a-service-understanding-the-cybercrime-gig-economy-and-how-to-protect-yourself/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/pre"
  - "tactic/resource-development"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0042"
platforms:
  - "PRE"
x_mitre_impact_type: []
data_sources: []
data_components: []
tools: []
---

Adversaries may purchase or otherwise acquire an existing access to a target system or network. A variety of online services and initial access broker networks are available to sell access to previously compromised systems.([Microsoft Ransomware as a Service](https://www.microsoft.com/en-us/security/blog/2022/05/09/ransomware-as-a-service-understanding-the-cybercrime-gig-economy-and-how-to-protect-yourself/))([CrowdStrike Access Brokers](https://www.crowdstrike.com/blog/access-brokers-targets-and-worth/))([Krebs Access Brokers Fortune 500](https://krebsonsecurity.com/2012/10/service-sells-access-to-fortune-500-firms/)) In some cases, adversary groups may form partnerships to share compromised systems with each other.([CISA Karakurt 2022](https://www.cisa.gov/news-events/cybersecurity-advisories/aa22-152a))

Footholds to compromised systems may take a variety of forms, such as access to planted backdoors (e.g., [[kb/mitre/techniques/T1505.003-web-shell|Web Shell]]) or established access via [[kb/mitre/techniques/T1133-external-remote-services|External Remote Services]]. In some cases, access brokers will implant compromised systems with a “load” that can be used to install additional malware for paying customers.([Microsoft Ransomware as a Service](https://www.microsoft.com/en-us/security/blog/2022/05/09/ransomware-as-a-service-understanding-the-cybercrime-gig-economy-and-how-to-protect-yourself/))

By leveraging existing access broker networks rather than developing or obtaining their own initial access capabilities, an adversary can potentially reduce the resources required to gain a foothold on a target network and focus their efforts on later stages of compromise. Adversaries may prioritize acquiring access to systems that have been determined to lack security monitoring or that have high privileges, or systems that belong to organizations in a particular sector.([Microsoft Ransomware as a Service](https://www.microsoft.com/en-us/security/blog/2022/05/09/ransomware-as-a-service-understanding-the-cybercrime-gig-economy-and-how-to-protect-yourself/))([CrowdStrike Access Brokers](https://www.crowdstrike.com/blog/access-brokers-targets-and-worth/))

In some cases, purchasing access to an organization in sectors such as IT contracting, software development, or telecommunications may allow an adversary to compromise additional victims via a [[kb/mitre/techniques/T1199-trusted-relationship|Trusted Relationship]], [[kb/mitre/techniques/T1111-multi-factor-authentication-interception|Multi-Factor Authentication Interception]], or even [[kb/mitre/techniques/T1195-supply-chain-compromise|Supply Chain Compromise]].

**Note:** while this technique is distinct from other behaviors such as [[kb/mitre/techniques/T1597.002-purchase-technical-data|Purchase Technical Data]] and [[kb/mitre/techniques/T1589.001-credentials|Credentials]], they may often be used in conjunction (especially where the acquired foothold requires [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]]).

**Tactics:** [[kb/mitre/tactics/TA0042-resource-development|TA0042 Resource Development]]  
**Technique:** [[kb/mitre/techniques/T1650-acquire-access|T1650 Acquire Access]]

- [[ws/mitre/techniques/T1650-acquire-access-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0884 Detection of Acquire Access](https://attack.mitre.org/detectionstrategies/DET0884)



## References

- [Krebs Access Brokers Fortune 500](https://krebsonsecurity.com/2012/10/service-sells-access-to-fortune-500-firms/)
- [CrowdStrike Access Brokers](https://www.crowdstrike.com/blog/access-brokers-targets-and-worth/)
- [CISA Karakurt 2022](https://www.cisa.gov/news-events/cybersecurity-advisories/aa22-152a)
- [Microsoft Ransomware as a Service](https://www.microsoft.com/en-us/security/blog/2022/05/09/ransomware-as-a-service-understanding-the-cybercrime-gig-economy-and-how-to-protect-yourself/)
