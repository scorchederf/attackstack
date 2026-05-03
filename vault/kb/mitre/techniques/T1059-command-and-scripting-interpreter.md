---
title: "Command and Scripting Interpreter"
mitre_id: "T1059"
type: "technique"
stix_id: "attack-pattern--7385dfaf-6886-4229-9ecd-6fd678040830"
created: "2017-05-31T21:30:49.546Z"
modified: "2026-01-27T20:03:38.098Z"
version: "2.7"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1059"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1059"
    url: "https://attack.mitre.org/techniques/T1059"
  - source_name: "Remote Shell Execution in Python"
    url: "https://www.thepythoncode.com/article/executing-bash-commands-remotely-in-python"
  - source_name: "Cisco IOS Software Integrity Assurance - Command History"
    url: "https://tools.cisco.com/security/center/resources/integrity_assurance.html#23"
  - source_name: "Powershell Remote Commands"
    url: "https://docs.microsoft.com/en-us/powershell/scripting/learn/remoting/running-remote-commands?view=powershell-7.1"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/esxi"
  - "os/iaas"
  - "os/identity-provider"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/execution"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
platforms:
  - "Containers"
  - "ESXi"
  - "IaaS"
  - "Identity Provider"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Office Suite"
  - "SaaS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0032"
  - "DC0064"
tools:
  - "S0677"
  - "S1087"
  - "S0521"
  - "S1063"
  - "S0106"
  - "S0591"
  - "S1155"
  - "S0488"
  - "S9002"
  - "S0695"
  - "S0363"
  - "S9003"
  - "S1144"
  - "S0434"
  - "S0581"
  - "S0250"
  - "S0500"
  - "S0594"
  - "S1091"
  - "S1050"
  - "S0194"
  - "S0192"
  - "S0262"
  - "S0332"
  - "S0692"
  - "S0633"
  - "S9009"
---

Adversaries may abuse command and script interpreters to execute commands, scripts, or binaries. These interfaces and languages provide ways of interacting with computer systems and are a common feature across many different platforms. Most systems come with some built-in command-line interface and scripting capabilities, for example, macOS and Linux distributions include some flavor of [[kb/mitre/techniques/T1059.004-unix-shell|Unix Shell]] while Windows installations include the [[kb/mitre/techniques/T1059.003-windows-command-shell|Windows Command Shell]] and [[kb/mitre/techniques/T1059.001-powershell|PowerShell]].

There are also cross-platform interpreters such as [[kb/mitre/techniques/T1059.006-python|Python]], as well as those commonly associated with client applications such as [[kb/mitre/techniques/T1059.007-javascript|JavaScript]] and [[kb/mitre/techniques/T1059.005-visual-basic|Visual Basic]].

Adversaries may abuse these technologies in various ways as a means of executing arbitrary commands. Commands and scripts can be embedded in [[kb/mitre/tactics/TA0001-initial-access|Initial Access]] payloads delivered to victims as lure documents or as secondary payloads downloaded from an existing C2. Adversaries may also execute commands through interactive terminals/shells, as well as utilize various [[kb/mitre/techniques/T1021-remote-services|Remote Services]] in order to achieve remote Execution.([Powershell Remote Commands](https://docs.microsoft.com/en-us/powershell/scripting/learn/remoting/running-remote-commands?view=powershell-7.1))([Cisco IOS Software Integrity Assurance - Command History](https://tools.cisco.com/security/center/resources/integrity_assurance.html#23))([Remote Shell Execution in Python](https://www.thepythoncode.com/article/executing-bash-commands-remotely-in-python))

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|T1059 Command and Scripting Interpreter]]

- [[ws/mitre/techniques/T1059-command-and-scripting-interpreter-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]
- [[kb/mitre/tools/bloodhound_s0521|BloodHound (S0521)]]
- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/cmd_s0106|cmd (S0106)]]
- [[kb/mitre/tools/connectwise_s0591|ConnectWise (S0591)]]
- [[kb/mitre/tools/covenant_s1155|Covenant (S1155)]]
- [[kb/mitre/tools/crackmapexec_s0488|CrackMapExec (S0488)]]
- [[kb/mitre/tools/diskpart_s9002|Diskpart (S9002)]]
- [[kb/mitre/tools/donut_s0695|Donut (S0695)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/evilginx2_s9003|evilginx2 (S9003)]]
- [[kb/mitre/tools/frp_s1144|FRP (S1144)]]
- [[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor (S0434)]]
- [[kb/mitre/tools/ironnetinjector_s0581|IronNetInjector (S0581)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/mcmd_s0500|MCMD (S0500)]]
- [[kb/mitre/tools/out1_s0594|Out1 (S0594)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]
- [[kb/mitre/tools/trufflehog_s9009|TruffleHog (S9009)]]

## Detection

- [DET0516 Behavioral Detection of Command and Scripting Interpreter Abuse](https://attack.mitre.org/detectionstrategies/DET0516)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Remote Shell Execution in Python](https://www.thepythoncode.com/article/executing-bash-commands-remotely-in-python)
- [Cisco IOS Software Integrity Assurance - Command History](https://tools.cisco.com/security/center/resources/integrity_assurance.html#23)
- [Powershell Remote Commands](https://docs.microsoft.com/en-us/powershell/scripting/learn/remoting/running-remote-commands?view=powershell-7.1)
