---
title: "Remote Services"
mitre_id: "T1021"
type: "technique"
stix_id: "attack-pattern--54a649ff-439a-41a4-9856-8d144a2551ba"
created: "2017-05-31T21:30:29.858Z"
modified: "2025-10-24T17:48:48.472Z"
version: "1.6"
domains:
  - "enterprise-attack"
contributors:
  - "Dan Borges, @1njection"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1021"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1021"
    url: "https://attack.mitre.org/techniques/T1021"
  - source_name: "Apple Remote Desktop Admin Guide 3.3"
    url: "https://images.apple.com/remotedesktop/pdf/ARD_Admin_Guide_v3.3.pdf"
  - source_name: "Remote Management MDM macOS"
    url: "https://support.apple.com/en-us/HT209161"
  - source_name: "Kickstart Apple Remote Desktop commands"
    url: "https://support.apple.com/en-us/HT201710"
  - source_name: "Lockboxx ARD 2019"
    url: "http://lockboxx.blogspot.com/2019/07/macos-red-teaming-206-ard-apple-remote.html"
  - source_name: "FireEye 2019 Apple Remote Desktop"
    url: "https://www.fireeye.com/blog/threat-research/2019/10/leveraging-apple-remote-desktop-for-good-and-evil.html"
  - source_name: "TechNet Remote Desktop Services"
    url: "https://technet.microsoft.com/en-us/windowsserver/ee236407.aspx"
  - source_name: "Apple Unified Log Analysis Remote Login and Screen Sharing"
    url: "https://sarah-edwards-xzkc.squarespace.com/blog/2020/4/30/analysis-of-apple-unified-logs-quarantine-edition-entry-6-working-from-home-remote-logins"
  - source_name: "SSH Secure Shell"
    url: "https://www.ssh.com/ssh"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/lateral-movement"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0008"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
  - "IaaS"
  - "ESXi"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0064"
  - "DC0067"
  - "DC0082"
tools:
  - "S1063"
  - "S0363"
  - "S0434"
  - "S0250"
  - "S0039"
  - "S0029"
  - "S0192"
  - "S0262"
  - "S0692"
---

Adversaries may use [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]] to log into a service that accepts remote connections, such as telnet, SSH, and VNC. The adversary may then perform actions as the logged-on user.

In an enterprise environment, servers and workstations can be organized into domains. Domains provide centralized identity management, allowing users to login using one set of credentials across the entire network. If an adversary is able to obtain a set of valid domain credentials, they could login to many different machines using remote access protocols such as secure shell (SSH) or remote desktop protocol (RDP).([SSH Secure Shell](https://www.ssh.com/ssh))([TechNet Remote Desktop Services](https://technet.microsoft.com/en-us/windowsserver/ee236407.aspx)) They could also login to accessible SaaS or IaaS services, such as those that federate their identities to the domain, or management platforms for internal virtualization environments such as VMware vCenter. 

Legitimate applications (such as [[kb/mitre/techniques/T1072-software-deployment-tools|Software Deployment Tools]] and other administrative programs) may utilize [[kb/mitre/techniques/T1021-remote-services|Remote Services]] to access remote hosts. For example, Apple Remote Desktop (ARD) on macOS is native software used for remote management. ARD leverages a blend of protocols, including [[kb/mitre/techniques/T1021.005-vnc|VNC]] to send the screen and control buffers and [[kb/mitre/techniques/T1021.004-ssh|SSH]] for secure file transfer.([Remote Management MDM macOS](https://support.apple.com/en-us/HT209161))([Kickstart Apple Remote Desktop commands](https://support.apple.com/en-us/HT201710))([Apple Remote Desktop Admin Guide 3.3](https://images.apple.com/remotedesktop/pdf/ARD_Admin_Guide_v3.3.pdf)) Adversaries can abuse applications such as ARD to gain remote code execution and perform lateral movement. In versions of macOS prior to 10.14, an adversary can escalate an SSH session to an ARD session which enables an adversary to accept TCC (Transparency, Consent, and Control) prompts without user interaction and gain access to data.([FireEye 2019 Apple Remote Desktop](https://www.fireeye.com/blog/threat-research/2019/10/leveraging-apple-remote-desktop-for-good-and-evil.html))([Lockboxx ARD 2019](http://lockboxx.blogspot.com/2019/07/macos-red-teaming-206-ard-apple-remote.html))([Kickstart Apple Remote Desktop commands](https://support.apple.com/en-us/HT201710))

**Tactics:** [[kb/mitre/tactics/TA0008-lateral-movement|TA0008 Lateral Movement]]  
**Technique:** [[kb/mitre/techniques/T1021-remote-services|T1021 Remote Services]]

- [[ws/mitre/techniques/T1021-remote-services-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor (S0434)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/net_s0039|Net (S0039)]]
- [[kb/mitre/tools/psexec_s0029|PsExec (S0029)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0269 Behavioral Detection Strategy for Remote Service Logins and Post-Access Activity](https://attack.mitre.org/detectionstrategies/DET0269)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [Apple Remote Desktop Admin Guide 3.3](https://images.apple.com/remotedesktop/pdf/ARD_Admin_Guide_v3.3.pdf)
- [Remote Management MDM macOS](https://support.apple.com/en-us/HT209161)
- [Kickstart Apple Remote Desktop commands](https://support.apple.com/en-us/HT201710)
- [Lockboxx ARD 2019](http://lockboxx.blogspot.com/2019/07/macos-red-teaming-206-ard-apple-remote.html)
- [FireEye 2019 Apple Remote Desktop](https://www.fireeye.com/blog/threat-research/2019/10/leveraging-apple-remote-desktop-for-good-and-evil.html)
- [TechNet Remote Desktop Services](https://technet.microsoft.com/en-us/windowsserver/ee236407.aspx)
- [SSH Secure Shell](https://www.ssh.com/ssh)
