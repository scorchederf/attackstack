---
title: "Generate Content"
mitre_id: "T1683"
type: "technique"
stix_id: "attack-pattern--b512fb8a-18dd-4bfc-bbad-acbaaeb7dde3"
created: "2026-03-25T14:24:06.194Z"
modified: "2026-04-23T23:36:34.476Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1683"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1683"
    url: "https://attack.mitre.org/techniques/T1683"
  - source_name: "IBM AI-Generated Content"
    url: "https://www.ibm.com/think/insights/ai-generated-content"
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

Adversaries may create or generate content to support targeting and operations. This content may be used to establish personas, impersonate known individuals or organizations, and support [[kb/mitre/techniques/T1684-social-engineering|Social Engineering]], fraud, or influence activities. Written materials, audio, images, video, or other media may be developed and tailored to the target and objective.([IBM AI-Generated Content](https://www.ibm.com/think/insights/ai-generated-content))

Content development may occur prior to or during an operation. Adversaries may develop or generate content in-house, source it through third parties, or produce it using AI-assisted tools. Adversaries may use AI to research targets, develop pretexts, and better understand the organizations and individuals they intend to target or deceive prior to generating content (i.e., [[kb/mitre/techniques/T1682-query-public-ai-services|Query Public AI Services]]); for obtaining access to AI tools used in content generation, see [[kb/mitre/techniques/T1588.007-artificial-intelligence|Artificial Intelligence]]. 

Content may be leveraged in support of techniques such as [[kb/mitre/techniques/T1566-phishing|Phishing]], [[kb/mitre/techniques/T1598-phishing-for-information|Phishing for Information]], [[kb/mitre/techniques/T1684-social-engineering|Social Engineering]], [[kb/mitre/techniques/T1657-financial-theft|Financial Theft]], or [[kb/mitre/techniques/T1585-establish-accounts|Establish Accounts]]. Generated or developed content does not include malicious code or scripts (i.e., [[kb/mitre/techniques/T1587-develop-capabilities|Develop Capabilities]] and [[kb/mitre/techniques/T1588.007-artificial-intelligence|Artificial Intelligence]]).

**Tactics:** [[kb/mitre/tactics/TA0042-resource-development|TA0042 Resource Development]]  
**Technique:** [[kb/mitre/techniques/T1683-generate-content|T1683 Generate Content]]

- [[ws/mitre/techniques/T1683-generate-content-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0916 Detection of Generate Content](https://attack.mitre.org/detectionstrategies/DET0916)



## References

- [IBM AI-Generated Content](https://www.ibm.com/think/insights/ai-generated-content)
