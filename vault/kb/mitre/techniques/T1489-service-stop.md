---
title: "Service Stop"
mitre_id: "T1489"
type: "technique"
stix_id: "attack-pattern--20fb2507-d71c-455d-9b6d-6104461cf26b"
created: "2019-03-29T19:00:55.901Z"
modified: "2025-10-24T17:48:30.688Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors:
  - "Liran Ravich, CardinalOps"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1489"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1489"
    url: "https://attack.mitre.org/techniques/T1489"
  - source_name: "AWS DisableAWSServiceAccess"
    url: "https://docs.aws.amazon.com/organizations/latest/APIReference/API_DisableAWSServiceAccess.html"
  - source_name: "SecureWorks WannaCry Analysis"
    url: "https://www.secureworks.com/research/wcry-ransomware-analysis"
  - source_name: "Datadog Security Labs Cloud Persistence 2025"
    url: "https://securitylabs.datadoghq.com/articles/tales-from-the-cloud-trenches-the-attacker-doth-persist-too-much/"
  - source_name: "Talos Olympic Destroyer 2018"
    url: "https://blog.talosintelligence.com/2018/02/olympic-destroyer.html"
  - source_name: "Crowdstrike Hypervisor Jackpotting Pt 2 2021"
    url: "https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/"
  - source_name: "Novetta Blockbuster"
    url: "https://web.archive.org/web/20160226161828/https://www.operationblockbuster.com/wp-content/uploads/2016/02/Operation-Blockbuster-Report.pdf"
generated_by: "attackstack build.py"
tags:
  - "cia/availablity"
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/impact"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0040"
platforms:
  - "ESXi"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type:
  - "Availability"
data_sources: []
data_components:
  - "DC0032"
  - "DC0033"
  - "DC0040"
  - "DC0041"
  - "DC0060"
  - "DC0088"
tools: []
---

Adversaries may stop or disable services on a system to render those services unavailable to legitimate users. Stopping critical services or processes can inhibit or stop response to an incident or aid in the adversary's overall objectives to cause damage to the environment.([Talos Olympic Destroyer 2018](https://blog.talosintelligence.com/2018/02/olympic-destroyer.html))([Novetta Blockbuster](https://web.archive.org/web/20160226161828/https://www.operationblockbuster.com/wp-content/uploads/2016/02/Operation-Blockbuster-Report.pdf)) 

Adversaries may accomplish this by disabling individual services of high importance to an organization, such as `MSExchangeIS`, which will make Exchange content inaccessible.([Novetta Blockbuster](https://web.archive.org/web/20160226161828/https://www.operationblockbuster.com/wp-content/uploads/2016/02/Operation-Blockbuster-Report.pdf)) In some cases, adversaries may stop or disable many or all services to render systems unusable.([Talos Olympic Destroyer 2018](https://blog.talosintelligence.com/2018/02/olympic-destroyer.html)) Services or processes may not allow for modification of their data stores while running. Adversaries may stop services or processes in order to conduct [[kb/mitre/techniques/T1485-data-destruction|Data Destruction]] or [[kb/mitre/techniques/T1486-data-encrypted-for-impact|Data Encrypted for Impact]] on the data stores of services like Exchange and SQL Server, or on virtual machines hosted on ESXi infrastructure.([SecureWorks WannaCry Analysis](https://www.secureworks.com/research/wcry-ransomware-analysis))([Crowdstrike Hypervisor Jackpotting Pt 2 2021](https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/))

Threat actors may also disable or stop service in cloud environments. For example, by leveraging the `DisableAPIServiceAccess` API in AWS, a threat actor may prevent the service from creating service-linked roles on new accounts in the AWS Organization.([Datadog Security Labs Cloud Persistence 2025](https://securitylabs.datadoghq.com/articles/tales-from-the-cloud-trenches-the-attacker-doth-persist-too-much/))([AWS DisableAWSServiceAccess](https://docs.aws.amazon.com/organizations/latest/APIReference/API_DisableAWSServiceAccess.html))

**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1489-service-stop|T1489 Service Stop]]

- [[ws/mitre/techniques/T1489-service-stop-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0021 Behavioral Detection for Service Stop across Platforms](https://attack.mitre.org/detectionstrategies/DET0021)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0033-process-termination|DC0033 Process Termination]]
- [[kb/mitre/data-components/DC0040-file-deletion|DC0040 File Deletion]]
- [[kb/mitre/data-components/DC0041-service-metadata|DC0041 Service Metadata]]
- [[kb/mitre/data-components/DC0060-service-creation|DC0060 Service Creation]]
- [[kb/mitre/data-components/DC0088-logon-session-metadata|DC0088 Logon Session Metadata]]

## References

- [AWS DisableAWSServiceAccess](https://docs.aws.amazon.com/organizations/latest/APIReference/API_DisableAWSServiceAccess.html)
- [SecureWorks WannaCry Analysis](https://www.secureworks.com/research/wcry-ransomware-analysis)
- [Datadog Security Labs Cloud Persistence 2025](https://securitylabs.datadoghq.com/articles/tales-from-the-cloud-trenches-the-attacker-doth-persist-too-much/)
- [Talos Olympic Destroyer 2018](https://blog.talosintelligence.com/2018/02/olympic-destroyer.html)
- [Crowdstrike Hypervisor Jackpotting Pt 2 2021](https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/)
- [Novetta Blockbuster](https://web.archive.org/web/20160226161828/https://www.operationblockbuster.com/wp-content/uploads/2016/02/Operation-Blockbuster-Report.pdf)
