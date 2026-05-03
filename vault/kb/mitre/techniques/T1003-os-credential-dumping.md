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
external_references:
  - source_name: "mitre-attack"
    external_id: "T1003"
    url: "https://attack.mitre.org/techniques/T1003"
  - source_name: "Medium Detecting Attempts to Steal Passwords from Memory"
    url: "https://medium.com/threatpunter/detecting-attempts-to-steal-passwords-from-memory-558f16dce4ea"
  - source_name: "AdSecurity DCSync Sept 2015"
    url: "https://adsecurity.org/?p=1729"
  - source_name: "Microsoft DRSR Dec 2017"
    url: "https://msdn.microsoft.com/library/cc228086.aspx"
  - source_name: "Microsoft NRPC Dec 2017"
    url: "https://msdn.microsoft.com/library/cc237008.aspx"
  - source_name: "Microsoft GetNCCChanges"
    url: "https://msdn.microsoft.com/library/dd207691.aspx"
  - source_name: "Microsoft SAMR"
    url: "https://msdn.microsoft.com/library/cc245496.aspx"
  - source_name: "Powersploit"
    url: "https://github.com/mattifestation/PowerSploit"
  - source_name: "Samba DRSUAPI"
    url: "https://wiki.samba.org/index.php/DRSUAPI"
  - source_name: "Harmj0y DCSync Sept 2015"
    url: "http://www.harmj0y.net/blog/redteaming/mimikatz-and-dcsync-and-extrasids-oh-my/"
  - source_name: "Brining MimiKatz to Unix"
    url: "https://labs.portcullis.co.uk/download/eu-18-Wadhwa-Brown-Where-2-worlds-collide-Bringing-Mimikatz-et-al-to-UNIX.pdf"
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
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0034"
  - "DC0035"
  - "DC0055"
  - "DC0071"
tools:
  - "S0677"
  - "S0119"
  - "S0488"
  - "S0363"
  - "S0404"
  - "S0120"
  - "S0008"
  - "S0357"
  - "S0250"
  - "S0349"
  - "S0121"
  - "S0002"
  - "S0179"
  - "S0378"
  - "S0194"
  - "S0192"
  - "S0006"
  - "S0692"
  - "S0633"
  - "S0005"
---

Adversaries may attempt to dump credentials to obtain account login and credential material, normally in the form of a hash or a clear text password. Credentials can be obtained from OS caches, memory, or structures.([Brining MimiKatz to Unix](https://labs.portcullis.co.uk/download/eu-18-Wadhwa-Brown-Where-2-worlds-collide-Bringing-Mimikatz-et-al-to-UNIX.pdf)) Credentials can then be used to perform [[kb/mitre/tactics/TA0008-lateral-movement|Lateral Movement]] and access restricted information.

Several of the tools mentioned in associated sub-techniques may be used by both adversaries and professional security testers. Additional custom tools likely exist as well.


**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]]  
**Technique:** [[kb/mitre/techniques/T1003-os-credential-dumping|T1003 OS Credential Dumping]]

- [[ws/mitre/techniques/T1003-os-credential-dumping-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/cachedump_s0119|Cachedump (S0119)]]
- [[kb/mitre/tools/crackmapexec_s0488|CrackMapExec (S0488)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/esentutl_s0404|esentutl (S0404)]]
- [[kb/mitre/tools/fgdump_s0120|Fgdump (S0120)]]
- [[kb/mitre/tools/gsecdump_s0008|gsecdump (S0008)]]
- [[kb/mitre/tools/impacket_s0357|Impacket (S0357)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/lazagne_s0349|LaZagne (S0349)]]
- [[kb/mitre/tools/lslsass_s0121|Lslsass (S0121)]]
- [[kb/mitre/tools/mimikatz_s0002|Mimikatz (S0002)]]
- [[kb/mitre/tools/mimipenguin_s0179|MimiPenguin (S0179)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/pwdump_s0006|pwdump (S0006)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]
- [[kb/mitre/tools/windows_credential_editor_s0005|Windows Credential Editor (S0005)]]

## Detection

- [DET0234 Credential Dumping via Sensitive Memory and Registry Access Correlation](https://attack.mitre.org/detectionstrategies/DET0234)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0034-process-metadata|DC0034 Process Metadata]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0071-active-directory-object-access|DC0071 Active Directory Object Access]]

## References

- [Brining MimiKatz to Unix](https://labs.portcullis.co.uk/download/eu-18-Wadhwa-Brown-Where-2-worlds-collide-Bringing-Mimikatz-et-al-to-UNIX.pdf)
