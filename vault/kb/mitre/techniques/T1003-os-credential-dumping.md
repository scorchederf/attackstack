---
title: "OS Credential Dumping"
mitre_id: "T1003"
type: "technique"
stix_id: "attack-pattern--0a3ead4e-6d47-4ccb-854c-a6a4f9d96b22"
created: "2017-05-31T21:30:19.735Z"
modified: "2025-10-24T17:48:22.201Z"
version: "2.2"
domains:
  - "enterprise-attack"
contributors:
  - "Vincent Le Toux"
  - "Ed Williams, Trustwave, SpiderLabs"
  - "Tim (Wadhwa-)Brown"
  - "Yves Yonan"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1003"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/credential-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0006"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
data_sources: []
data_components: []
tools: []
---

Adversaries may attempt to dump credentials to obtain account login and credential material, normally in the form of a hash or a clear text password. Credentials can be obtained from OS caches, memory, or structures.(Citation: Brining MimiKatz to Unix) Credentials can then be used to perform [Lateral Movement](https://attack.mitre.org/tactics/TA0008) and access restricted information.

Several of the tools mentioned in associated sub-techniques may be used by both adversaries and professional security testers. Additional custom tools likely exist as well.


**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]]  
**Technique:** [[kb/mitre/techniques/T1003-os-credential-dumping|T1003 OS Credential Dumping]]

- [[ws/mitre/techniques/T1003-os-credential-dumping-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1003](https://attack.mitre.org/techniques/T1003)
- [Medium Detecting Attempts to Steal Passwords from Memory](https://medium.com/threatpunter/detecting-attempts-to-steal-passwords-from-memory-558f16dce4ea)
- [AdSecurity DCSync Sept 2015](https://adsecurity.org/?p=1729)
- [Microsoft DRSR Dec 2017](https://msdn.microsoft.com/library/cc228086.aspx)
- [Microsoft NRPC Dec 2017](https://msdn.microsoft.com/library/cc237008.aspx)
- [Microsoft GetNCCChanges](https://msdn.microsoft.com/library/dd207691.aspx)
- [Microsoft SAMR](https://msdn.microsoft.com/library/cc245496.aspx)
- [Powersploit](https://github.com/mattifestation/PowerSploit)
- [Samba DRSUAPI](https://wiki.samba.org/index.php/DRSUAPI)
- [Harmj0y DCSync Sept 2015](http://www.harmj0y.net/blog/redteaming/mimikatz-and-dcsync-and-extrasids-oh-my/)
- [Brining MimiKatz to Unix](https://labs.portcullis.co.uk/download/eu-18-Wadhwa-Brown-Where-2-worlds-collide-Bringing-Mimikatz-et-al-to-UNIX.pdf)
