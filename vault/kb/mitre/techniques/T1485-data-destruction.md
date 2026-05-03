---
title: "Data Destruction"
mitre_id: "T1485"
type: "technique"
stix_id: "attack-pattern--d45a3d09-b3cf-48f4-9f0f-f521ee5cb05c"
created: "2019-03-14T18:47:17.701Z"
modified: "2025-10-24T17:49:27.149Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors:
  - "Brent Murphy, Elastic"
  - "David French, Elastic"
  - "Syed Ummar Farooqh, McAfee"
  - "Prasad Somasamudram, McAfee"
  - "Sekhar Sarukkai, McAfee"
  - "Varonis Threat Labs"
  - "Joey Lei"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1485"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1485"
    url: "https://attack.mitre.org/techniques/T1485"
  - source_name: "DOJ  - Cisco Insider"
    url: "https://www.justice.gov/usao-ndca/pr/san-jose-man-pleads-guilty-damaging-cisco-s-network"
  - source_name: "Unit 42 Shamoon3 2018"
    url: "https://unit42.paloaltonetworks.com/shamoon-3-targets-oil-gas-organization/"
  - source_name: "Palo Alto Shamoon Nov 2016"
    url: "http://researchcenter.paloaltonetworks.com/2016/11/unit42-shamoon-2-return-disttrack-wiper/"
  - source_name: "FireEye Shamoon Nov 2016"
    url: "https://web.archive.org/web/20210126065851/https://www.fireeye.com/blog/threat-research/2016/11/fireeye_respondsto.html"
  - source_name: "Kaspersky StoneDrill 2017"
    url: "https://media.kasperskycontenthub.com/wp-content/uploads/sites/43/2018/03/07180722/Report_Shamoon_StoneDrill_final.pdf"
  - source_name: "Talos Olympic Destroyer 2018"
    url: "https://blog.talosintelligence.com/2018/02/olympic-destroyer.html"
  - source_name: "Data Destruction - Threat Post"
    url: "https://threatpost.com/hacker-puts-hosting-service-code-spaces-out-of-business/106761/"
  - source_name: "Symantec Shamoon 2012"
    url: "https://www.symantec.com/connect/blogs/shamoon-attacks"
generated_by: "attackstack build.py"
tags:
  - "cia/availablity"
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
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
  - "Containers"
  - "ESXi"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type:
  - "Availability"
data_sources: []
data_components:
  - "DC0022"
  - "DC0032"
  - "DC0033"
  - "DC0039"
  - "DC0040"
  - "DC0064"
  - "DC0098"
tools:
  - "S0364"
  - "S0195"
---

Adversaries may destroy data and files on specific systems or in large numbers on a network to interrupt availability to systems, services, and network resources. Data destruction is likely to render stored data irrecoverable by forensic techniques through overwriting files or data on local and remote drives.([Symantec Shamoon 2012](https://www.symantec.com/connect/blogs/shamoon-attacks))([FireEye Shamoon Nov 2016](https://web.archive.org/web/20210126065851/https://www.fireeye.com/blog/threat-research/2016/11/fireeye_respondsto.html))([Palo Alto Shamoon Nov 2016](http://researchcenter.paloaltonetworks.com/2016/11/unit42-shamoon-2-return-disttrack-wiper/))([Kaspersky StoneDrill 2017](https://media.kasperskycontenthub.com/wp-content/uploads/sites/43/2018/03/07180722/Report_Shamoon_StoneDrill_final.pdf))([Unit 42 Shamoon3 2018](https://unit42.paloaltonetworks.com/shamoon-3-targets-oil-gas-organization/))([Talos Olympic Destroyer 2018](https://blog.talosintelligence.com/2018/02/olympic-destroyer.html)) Common operating system file deletion commands such as `del` and `rm` often only remove pointers to files without wiping the contents of the files themselves, making the files recoverable by proper forensic methodology. This behavior is distinct from [[kb/mitre/techniques/T1561.001-disk-content-wipe|Disk Content Wipe]] and [[kb/mitre/techniques/T1561.002-disk-structure-wipe|Disk Structure Wipe]] because individual files are destroyed rather than sections of a storage disk or the disk's logical structure.

Adversaries may attempt to overwrite files and directories with randomly generated data to make it irrecoverable.([Kaspersky StoneDrill 2017](https://media.kasperskycontenthub.com/wp-content/uploads/sites/43/2018/03/07180722/Report_Shamoon_StoneDrill_final.pdf))([Unit 42 Shamoon3 2018](https://unit42.paloaltonetworks.com/shamoon-3-targets-oil-gas-organization/)) In some cases politically oriented image files have been used to overwrite data.([FireEye Shamoon Nov 2016](https://web.archive.org/web/20210126065851/https://www.fireeye.com/blog/threat-research/2016/11/fireeye_respondsto.html))([Palo Alto Shamoon Nov 2016](http://researchcenter.paloaltonetworks.com/2016/11/unit42-shamoon-2-return-disttrack-wiper/))([Kaspersky StoneDrill 2017](https://media.kasperskycontenthub.com/wp-content/uploads/sites/43/2018/03/07180722/Report_Shamoon_StoneDrill_final.pdf))

To maximize impact on the target organization in operations where network-wide availability interruption is the goal, malware designed for destroying data may have worm-like features to propagate across a network by leveraging additional techniques like [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]], [[kb/mitre/techniques/T1003-os-credential-dumping|OS Credential Dumping]], and [[kb/mitre/techniques/T1021.002-smb-windows-admin-shares|SMB/Windows Admin Shares]].([Symantec Shamoon 2012](https://www.symantec.com/connect/blogs/shamoon-attacks))([FireEye Shamoon Nov 2016](https://web.archive.org/web/20210126065851/https://www.fireeye.com/blog/threat-research/2016/11/fireeye_respondsto.html))([Palo Alto Shamoon Nov 2016](http://researchcenter.paloaltonetworks.com/2016/11/unit42-shamoon-2-return-disttrack-wiper/))([Kaspersky StoneDrill 2017](https://media.kasperskycontenthub.com/wp-content/uploads/sites/43/2018/03/07180722/Report_Shamoon_StoneDrill_final.pdf))([Talos Olympic Destroyer 2018](https://blog.talosintelligence.com/2018/02/olympic-destroyer.html)).

In cloud environments, adversaries may leverage access to delete cloud storage objects, machine images, database instances, and other infrastructure crucial to operations to damage an organization or their customers.([Data Destruction - Threat Post](https://threatpost.com/hacker-puts-hosting-service-code-spaces-out-of-business/106761/))([DOJ  - Cisco Insider](https://www.justice.gov/usao-ndca/pr/san-jose-man-pleads-guilty-damaging-cisco-s-network)) Similarly, they may delete virtual machines from on-prem virtualized environments.

**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1485-data-destruction|T1485 Data Destruction]]

- [[ws/mitre/techniques/T1485-data-destruction-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/rawdisk_s0364|RawDisk (S0364)]]
- [[kb/mitre/tools/sdelete_s0195|SDelete (S0195)]]

## Detection

- [DET0146 Detection of Data Destruction Across Platforms via Mass Overwrite and Deletion Patterns](https://attack.mitre.org/detectionstrategies/DET0146)

## Data Components

- [[kb/mitre/data-components/DC0022-cloud-storage-deletion|DC0022 Cloud Storage Deletion]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0033-process-termination|DC0033 Process Termination]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0040-file-deletion|DC0040 File Deletion]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0098-volume-deletion|DC0098 Volume Deletion]]

## References

- [DOJ  - Cisco Insider](https://www.justice.gov/usao-ndca/pr/san-jose-man-pleads-guilty-damaging-cisco-s-network)
- [Unit 42 Shamoon3 2018](https://unit42.paloaltonetworks.com/shamoon-3-targets-oil-gas-organization/)
- [Palo Alto Shamoon Nov 2016](http://researchcenter.paloaltonetworks.com/2016/11/unit42-shamoon-2-return-disttrack-wiper/)
- [FireEye Shamoon Nov 2016](https://web.archive.org/web/20210126065851/https://www.fireeye.com/blog/threat-research/2016/11/fireeye_respondsto.html)
- [Kaspersky StoneDrill 2017](https://media.kasperskycontenthub.com/wp-content/uploads/sites/43/2018/03/07180722/Report_Shamoon_StoneDrill_final.pdf)
- [Talos Olympic Destroyer 2018](https://blog.talosintelligence.com/2018/02/olympic-destroyer.html)
- [Data Destruction - Threat Post](https://threatpost.com/hacker-puts-hosting-service-code-spaces-out-of-business/106761/)
- [Symantec Shamoon 2012](https://www.symantec.com/connect/blogs/shamoon-attacks)
