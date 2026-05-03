---
title: "Process Discovery"
mitre_id: "T1057"
type: "technique"
stix_id: "attack-pattern--8f4a33ec-8b1f-4b80-a2f6-642b2e479580"
created: "2017-05-31T21:30:48.728Z"
modified: "2025-10-24T17:49:05.839Z"
version: "1.6"
domains:
  - "enterprise-attack"
contributors:
  - "Austin Clark, @c2defense"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1057"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1057"
    url: "https://attack.mitre.org/techniques/T1057"
  - source_name: "show_processes_cisco_cmd"
    url: "https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/cf_command_ref/show_monitor_permit_list_through_show_process_memory.html#wp3599497760"
  - source_name: "Crowdstrike Hypervisor Jackpotting Pt 2 2021"
    url: "https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/"
  - source_name: "US-CERT-TA18-106A"
    url: "https://www.us-cert.gov/ncas/alerts/TA18-106A"
  - source_name: "Sygnia ESXi Ransomware 2025"
    url: "https://www.sygnia.co/blog/esxi-ransomware-ssh-tunneling-defense-strategies/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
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
  - "DC0034"
  - "DC0035"
  - "DC0055"
  - "DC0064"
tools:
  - "S1087"
  - "S1063"
  - "S0695"
  - "S0363"
  - "S0434"
  - "S0581"
  - "S1050"
  - "S0194"
  - "S0192"
  - "S0332"
  - "S0445"
  - "S0692"
  - "S0057"
---

Adversaries may attempt to get information about running processes on a system. Information obtained could be used to gain an understanding of common software/applications running on systems within the network. Administrator or otherwise elevated access may provide better process details. Adversaries may use the information from [[kb/mitre/techniques/T1057-process-discovery|Process Discovery]] during automated discovery to shape follow-on behaviors, including whether or not the adversary fully infects the target and/or attempts specific actions.

In Windows environments, adversaries could obtain details on running processes using the [[kb/mitre/tools/tasklist_s0057|Tasklist]] utility via [[kb/mitre/tools/cmd_s0106|cmd]] or `Get-Process` via [[kb/mitre/techniques/T1059.001-powershell|PowerShell]]. Information about processes can also be extracted from the output of [[kb/mitre/techniques/T1106-native-api|Native API]] calls such as `CreateToolhelp32Snapshot`. In Mac and Linux, this is accomplished with the `ps` command. Adversaries may also opt to enumerate processes via `/proc`. ESXi also supports use of the `ps` command, as well as `esxcli system process list`.([Sygnia ESXi Ransomware 2025](https://www.sygnia.co/blog/esxi-ransomware-ssh-tunneling-defense-strategies/))([Crowdstrike Hypervisor Jackpotting Pt 2 2021](https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/))

On network devices, [[kb/mitre/techniques/T1059.008-network-device-cli|Network Device CLI]] commands such as `show processes` can be used to display current running processes.([US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A))([show_processes_cisco_cmd](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/cf_command_ref/show_monitor_permit_list_through_show_process_memory.html#wp3599497760))

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]

- [[ws/mitre/techniques/T1057-process-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]
- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/donut_s0695|Donut (S0695)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor (S0434)]]
- [[kb/mitre/tools/ironnetinjector_s0581|IronNetInjector (S0581)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/tasklist_s0057|Tasklist (S0057)]]

## Detection

- [DET0034 Detection of Adversarial Process Discovery Behavior](https://attack.mitre.org/detectionstrategies/DET0034)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0034-process-metadata|DC0034 Process Metadata]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [show_processes_cisco_cmd](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/cf_command_ref/show_monitor_permit_list_through_show_process_memory.html#wp3599497760)
- [Crowdstrike Hypervisor Jackpotting Pt 2 2021](https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/)
- [US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A)
- [Sygnia ESXi Ransomware 2025](https://www.sygnia.co/blog/esxi-ransomware-ssh-tunneling-defense-strategies/)
