---
title: "Ingress Tool Transfer"
mitre_id: "T1105"
type: "technique"
stix_id: "attack-pattern--e6919abc-99f9-4c6c-95a5-14761e7b2add"
created: "2017-05-31T21:31:16.408Z"
modified: "2025-10-24T17:49:32.714Z"
version: "2.6"
domains:
  - "enterprise-attack"
contributors:
  - "Alain Homewood"
  - "Jeremy Hedges"
  - "Joe Wise"
  - "John Page (aka hyp3rlinx), ApparitionSec"
  - "Mark Wee"
  - "Peter Oakes"
  - "Selena Larson, @selenalarson"
  - "Shailesh Tiwary (Indian Army)"
  - "The DFIR Report"
  - "Don Le, Stifel Financial"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1105"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1105"
    url: "https://attack.mitre.org/techniques/T1105"
  - source_name: "T1105: Trellix_search-ms"
    url: "https://www.trellix.com/blogs/research/beyond-file-search-a-novel-method/"
  - source_name: "Google Cloud Threat Intelligence COSCMICENERGY 2023"
    url: "https://cloud.google.com/blog/topics/threat-intelligence/cosmicenergy-ot-malware-russian-response/"
  - source_name: "Dropbox Malware Sync"
    url: "https://www.technologyreview.com/2013/08/21/83143/dropbox-and-similar-services-can-sync-malware/"
  - source_name: "University of Birmingham C2"
    url: "https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf"
  - source_name: "t1105_lolbas"
    url: "https://lolbas-project.github.io/#t1105"
  - source_name: "PTSecurity Cobalt Dec 2016"
    url: "https://www.ptsecurity.com/upload/corporate/ww-en/analytics/Cobalt-Snatch-eng.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/command-and-control"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0011"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0039"
  - "DC0064"
  - "DC0078"
  - "DC0082"
tools:
  - "S1087"
  - "S0190"
  - "S1063"
  - "S0465"
  - "S0160"
  - "S0106"
  - "S0527"
  - "S0695"
  - "S0363"
  - "S0404"
  - "S0095"
  - "S0250"
  - "S0500"
  - "S0192"
  - "S0262"
  - "S0332"
  - "S0592"
  - "S0445"
  - "S0692"
  - "S0633"
---

Adversaries may transfer tools or other files from an external system into a compromised environment. Tools or files may be copied from an external adversary-controlled system to the victim network through the command and control channel or through alternate protocols such as [[kb/mitre/tools/ftp_s0095|ftp]]. Once present, adversaries may also transfer/spread tools between victim devices within a compromised environment (i.e. [[kb/mitre/techniques/T1570-lateral-tool-transfer|Lateral Tool Transfer]]). 

On Windows, adversaries may use various utilities to download tools, such as `copy`, `finger`, [[kb/mitre/tools/certutil_s0160|certutil]], and [[kb/mitre/techniques/T1059.001-powershell|PowerShell]] commands such as `IEX(New-Object Net.WebClient).downloadString()` and `Invoke-WebRequest`. On Linux and macOS systems, a variety of utilities also exist, such as `curl`, `scp`, `sftp`, `tftp`, `rsync`, `finger`, and `wget`.([t1105_lolbas](https://lolbas-project.github.io/#t1105))  A number of these tools, such as `wget`, `curl`, and `scp`, also exist on ESXi. After downloading a file, a threat actor may attempt to verify its integrity by checking its hash value (e.g., via `certutil -hashfile`).([Google Cloud Threat Intelligence COSCMICENERGY 2023](https://cloud.google.com/blog/topics/threat-intelligence/cosmicenergy-ot-malware-russian-response/))

Adversaries may also abuse installers and package managers, such as `yum` or `winget`, to download tools to victim hosts. Adversaries have also abused file application features, such as the Windows `search-ms` protocol handler, to deliver malicious files to victims through remote file searches invoked by [[kb/mitre/techniques/T1204-user-execution|User Execution]] (typically after interacting with [[kb/mitre/techniques/T1566-phishing|Phishing]] lures).([T1105: Trellix_search-ms](https://www.trellix.com/blogs/research/beyond-file-search-a-novel-method/))

Files can also be transferred using various [[kb/mitre/techniques/T1102-web-service|Web Service]]s as well as native or otherwise present tools on the victim system.([PTSecurity Cobalt Dec 2016](https://www.ptsecurity.com/upload/corporate/ww-en/analytics/Cobalt-Snatch-eng.pdf)) In some cases, adversaries may be able to leverage services that sync between a web-based and an on-premises client, such as Dropbox or OneDrive, to transfer files onto victim systems. For example, by compromising a cloud account and logging into the service's web portal, an adversary may be able to trigger an automatic syncing process that transfers the file onto the victim's machine.([Dropbox Malware Sync](https://www.technologyreview.com/2013/08/21/83143/dropbox-and-similar-services-can-sync-malware/))

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]

- [[ws/mitre/techniques/T1105-ingress-tool-transfer-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]
- [[kb/mitre/tools/bitsadmin_s0190|BITSAdmin (S0190)]]
- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/carrotball_s0465|CARROTBALL (S0465)]]
- [[kb/mitre/tools/certutil_s0160|certutil (S0160)]]
- [[kb/mitre/tools/cmd_s0106|cmd (S0106)]]
- [[kb/mitre/tools/cspy_downloader_s0527|CSPY Downloader (S0527)]]
- [[kb/mitre/tools/donut_s0695|Donut (S0695)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/esentutl_s0404|esentutl (S0404)]]
- [[kb/mitre/tools/ftp_s0095|ftp (S0095)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/mcmd_s0500|MCMD (S0500)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/remoteutilities_s0592|RemoteUtilities (S0592)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]

## Detection

- [DET0060 Detect Ingress Tool Transfers via Behavioral Chain](https://attack.mitre.org/detectionstrategies/DET0060)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [T1105: Trellix_search-ms](https://www.trellix.com/blogs/research/beyond-file-search-a-novel-method/)
- [Google Cloud Threat Intelligence COSCMICENERGY 2023](https://cloud.google.com/blog/topics/threat-intelligence/cosmicenergy-ot-malware-russian-response/)
- [Dropbox Malware Sync](https://www.technologyreview.com/2013/08/21/83143/dropbox-and-similar-services-can-sync-malware/)
- [t1105_lolbas](https://lolbas-project.github.io/#t1105)
- [PTSecurity Cobalt Dec 2016](https://www.ptsecurity.com/upload/corporate/ww-en/analytics/Cobalt-Snatch-eng.pdf)
