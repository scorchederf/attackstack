---
title: "Query Public AI Services"
mitre_id: "T1682"
type: "technique"
stix_id: "attack-pattern--143122a8-fcda-4dd7-aded-5b9387d9c2d6"
created: "2026-03-25T14:21:30.680Z"
modified: "2026-04-20T20:59:00.096Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Menachem Goldstein"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1682"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/pre"
  - "tactic/reconnaissance"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0043"
platforms:
  - "PRE"
data_sources: []
data_components: []
tools: []
---

Adversaries may query publicly accessible artificial intelligence (AI) services, such as large language models (LLMs), to support targeting and operations. In addition to searching websites or databases directly (i.e., [Search Open Websites/Domains](https://attack.mitre.org/techniques/T1593)), adversaries may use AI services to synthesize, aggregate, and analyze publicly available information at scale. This may include identifying individuals or organizations to target, researching organizational structures and personnel, identifying technologies used by target organizations, researching business relationships to develop plausible pretexts for [Social Engineering](https://attack.mitre.org/techniques/T1684) approaches, identifying contact information for use in [Phishing](https://attack.mitre.org/techniques/T1566) or [Phishing for Information](https://attack.mitre.org/techniques/T1598), or gathering derogatory or sensitive information about individuals that may be used for extortion or coercion.(Citation: MSFT-AI)(Citation: GTIG AI Threat Tracker)

Information gathered through AI services may be leveraged for other behaviors, such as establishing operational resources (i.e., [Generate Content](https://attack.mitre.org/techniques/T1683) or [Establish Accounts](https://attack.mitre.org/techniques/T1585). For obtaining access to AI tools and services, see [Artificial Intelligence](https://attack.mitre.org/techniques/T1588/007).

**Tactics:** [[kb/mitre/tactics/TA0043-reconnaissance|TA0043 Reconnaissance]]  
**Technique:** [[kb/mitre/techniques/T1682-query-public-ai-services|T1682 Query Public AI Services]]

- [[ws/mitre/techniques/T1682-query-public-ai-services-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1682](https://attack.mitre.org/techniques/T1682)
- [GTIG AI Threat Tracker](https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use)
- [MSFT-AI](https://www.microsoft.com/en-us/security/blog/2024/02/14/staying-ahead-of-threat-actors-in-the-age-of-ai/)
