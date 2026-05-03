---
title: "Poisoned Pipeline Execution"
mitre_id: "T1677"
type: "technique"
stix_id: "attack-pattern--7655ac3b-dfde-49c5-a967-242856174434"
created: "2025-05-22T20:01:16.611Z"
modified: "2025-10-21T02:38:29.636Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Arun Seelagan, CISA"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1677"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1677"
    url: "https://attack.mitre.org/techniques/T1677"
  - source_name: "Synactiv Hijacking GitHub Runners"
    url: "https://www.synacktiv.com/en/publications/hijacking-github-runners-to-compromise-the-organization"
  - source_name: "GitHub Security Lab GitHub Actions Security 2021"
    url: "https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/"
  - source_name: "GitHub Security Labs GitHub Actions Security Part 2 2021"
    url: "https://securitylab.github.com/resources/github-actions-untrusted-input/"
  - source_name: "John Stawinski PyTorch Supply Chain Attack 2024"
    url: "https://johnstawinski.com/2024/01/11/playing-with-fire-how-we-executed-a-critical-supply-chain-attack-on-pytorch/"
  - source_name: "Unit 42 Palo Alto GitHub Actions Supply Chain Attack 2025"
    url: "https://unit42.paloaltonetworks.com/github-actions-supply-chain-attack"
  - source_name: "OWASP CICD-SEC-4"
    url: "https://owasp.org/www-project-top-10-ci-cd-security-risks/CICD-SEC-04-Poisoned-Pipeline-Execution"
  - source_name: "Wiz Ultralytics AI Library Hijack 2024"
    url: "https://www.wiz.io/blog/ultralytics-ai-library-hacked-via-github-for-cryptomining"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/saas"
  - "tactic/execution"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
platforms:
  - "SaaS"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0025"
  - "DC0059"
  - "DC0064"
  - "DC0069"
  - "DC0070"
tools: []
---

Adversaries may manipulate continuous integration / continuous development (CI/CD) processes by injecting malicious code into the build process. There are several mechanisms for poisoning pipelines: 

* In a <b>Direct Pipeline Execution</b> scenario, the threat actor directly modifies the CI configuration file (e.g., `gitlab-ci.yml` in GitLab). They may include a command to exfiltrate credentials leveraged in the build process to a remote server, or to export them as a workflow artifact.([Unit 42 Palo Alto GitHub Actions Supply Chain Attack 2025](https://unit42.paloaltonetworks.com/github-actions-supply-chain-attack))([OWASP CICD-SEC-4](https://owasp.org/www-project-top-10-ci-cd-security-risks/CICD-SEC-04-Poisoned-Pipeline-Execution))
* In an <b>Indirect Pipeline Execution</b> scenario, the threat actor injects malicious code into files referenced by the CI configuration file. These may include makefiles, scripts, unit tests, and linters.([OWASP CICD-SEC-4](https://owasp.org/www-project-top-10-ci-cd-security-risks/CICD-SEC-04-Poisoned-Pipeline-Execution))
* In a <b>Public Pipeline Execution</b> scenario, the threat actor does not have direct access to the repository but instead creates a malicious pull request from a fork that triggers a part of the CI/CD pipeline. For example, in GitHub Actions, the `pull_request_target` trigger allows workflows running from forked repositories to access secrets.  If this trigger is combined with an explicit pull request checkout and a location for a threat actor to insert malicious code (e.g., an `npm build` command), a threat actor may be able to leak pipeline credentials.([Unit 42 Palo Alto GitHub Actions Supply Chain Attack 2025](https://unit42.paloaltonetworks.com/github-actions-supply-chain-attack))([GitHub Security Lab GitHub Actions Security 2021](https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/)) Similarly, threat actors may craft pull requests with malicious inputs (such as branch names) if the build pipeline treats those inputs as trusted.([Wiz Ultralytics AI Library Hijack 2024](https://www.wiz.io/blog/ultralytics-ai-library-hacked-via-github-for-cryptomining))([Synactiv Hijacking GitHub Runners](https://www.synacktiv.com/en/publications/hijacking-github-runners-to-compromise-the-organization))([GitHub Security Labs GitHub Actions Security Part 2 2021](https://securitylab.github.com/resources/github-actions-untrusted-input/)) Finally, if a pipeline leverages a self-hosted runner, a threat actor may be able to execute arbitrary code on a host inside the organization’s network.([John Stawinski PyTorch Supply Chain Attack 2024](https://johnstawinski.com/2024/01/11/playing-with-fire-how-we-executed-a-critical-supply-chain-attack-on-pytorch/))

By poisoning CI/CD pipelines, threat actors may be able to gain access to credentials, laterally move to additional hosts, or input malicious components to be shipped further down the pipeline (i.e., [[kb/mitre/techniques/T1195-supply-chain-compromise|Supply Chain Compromise]]). 

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1677-poisoned-pipeline-execution|T1677 Poisoned Pipeline Execution]]

- [[ws/mitre/techniques/T1677-poisoned-pipeline-execution-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0533 Detection Strategy for Poisoned Pipeline Execution via SaaS CI/CD Workflows](https://attack.mitre.org/detectionstrategies/DET0533)

## Data Components

- [[kb/mitre/data-components/DC0025-cloud-storage-access|DC0025 Cloud Storage Access]]
- [[kb/mitre/data-components/DC0059-file-metadata|DC0059 File Metadata]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0069-cloud-service-modification|DC0069 Cloud Service Modification]]
- [[kb/mitre/data-components/DC0070-cloud-service-metadata|DC0070 Cloud Service Metadata]]

## References

- [Synactiv Hijacking GitHub Runners](https://www.synacktiv.com/en/publications/hijacking-github-runners-to-compromise-the-organization)
- [GitHub Security Lab GitHub Actions Security 2021](https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/)
- [GitHub Security Labs GitHub Actions Security Part 2 2021](https://securitylab.github.com/resources/github-actions-untrusted-input/)
- [John Stawinski PyTorch Supply Chain Attack 2024](https://johnstawinski.com/2024/01/11/playing-with-fire-how-we-executed-a-critical-supply-chain-attack-on-pytorch/)
- [Unit 42 Palo Alto GitHub Actions Supply Chain Attack 2025](https://unit42.paloaltonetworks.com/github-actions-supply-chain-attack)
- [OWASP CICD-SEC-4](https://owasp.org/www-project-top-10-ci-cd-security-risks/CICD-SEC-04-Poisoned-Pipeline-Execution)
- [Wiz Ultralytics AI Library Hijack 2024](https://www.wiz.io/blog/ultralytics-ai-library-hacked-via-github-for-cryptomining)
