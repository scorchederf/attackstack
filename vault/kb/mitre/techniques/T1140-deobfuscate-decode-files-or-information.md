---
title: "Deobfuscate/Decode Files or Information"
mitre_id: "T1140"
type: "technique"
stix_id: "attack-pattern--3ccef7ae-cb5e-48f6-8302-897105fbf55c"
created: "2017-12-14T16:46:06.044Z"
modified: "2026-04-15T19:58:25.069Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Crist\u00f3bal Mart\u00ednez Mart\u00edn"
  - "Matthew Demaske, Adaptforward"
  - "Red Canary"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1140"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1140"
    url: "https://attack.mitre.org/techniques/T1140"
  - source_name: "Volexity PowerDuke November 2016"
    url: "https://www.volexity.com/blog/2016/11/09/powerduke-post-election-spear-phishing-campaigns-targeting-think-tanks-and-ngos/"
  - source_name: "Sentinel One Tainted Love 2023"
    url: "https://www.sentinelone.com/labs/operation-tainted-love-chinese-apts-target-telcos-in-new-attacks/"
  - source_name: "Malwarebytes Targeted Attack against Saudi Arabia"
    url: "https://blog.malwarebytes.com/cybercrime/social-engineering-cybercrime/2017/03/new-targeted-attack-saudi-arabia-government/"
  - source_name: "Carbon Black Obfuscation Sept 2016"
    url: "https://www.carbonblack.com/2016/09/23/security-advisory-variants-well-known-adware-families-discovered-include-sophisticated-obfuscation-techniques-previously-associated-nation-state-attacks/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0035"
  - "DC0039"
  - "DC0064"
tools:
  - "S1063"
  - "S0160"
  - "S0361"
  - "S0434"
  - "S0581"
  - "S1050"
---

Adversaries may use [[kb/mitre/techniques/T1027-obfuscated-files-or-information|Obfuscated Files or Information]] to hide artifacts of an intrusion from analysis. They may require separate mechanisms to decode or deobfuscate that information depending on how they intend to use it. Methods for doing that include built-in functionality of malware or by using utilities present on the system.

One such example is the use of [[kb/mitre/tools/certutil_s0160|certutil]] to decode a remote access tool portable executable file that has been hidden inside a certificate file.([Malwarebytes Targeted Attack against Saudi Arabia](https://blog.malwarebytes.com/cybercrime/social-engineering-cybercrime/2017/03/new-targeted-attack-saudi-arabia-government/)) Another example is using the Windows `copy /b` or `type` command to reassemble binary fragments into a malicious payload.([Carbon Black Obfuscation Sept 2016](https://www.carbonblack.com/2016/09/23/security-advisory-variants-well-known-adware-families-discovered-include-sophisticated-obfuscation-techniques-previously-associated-nation-state-attacks/))([Sentinel One Tainted Love 2023](https://www.sentinelone.com/labs/operation-tainted-love-chinese-apts-target-telcos-in-new-attacks/))

Sometimes a user's action may be required to open it for deobfuscation or decryption as part of [[kb/mitre/techniques/T1204-user-execution|User Execution]]. The user may also be required to input a password to open a password protected compressed/encrypted file that was provided by the adversary.([Volexity PowerDuke November 2016](https://www.volexity.com/blog/2016/11/09/powerduke-post-election-spear-phishing-campaigns-targeting-think-tanks-and-ngos/))

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1140-deobfuscate-decode-files-or-information|T1140 Deobfuscate/Decode Files or Information]]

- [[ws/mitre/techniques/T1140-deobfuscate-decode-files-or-information-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/certutil_s0160|certutil (S0160)]]
- [[kb/mitre/tools/expand_s0361|Expand (S0361)]]
- [[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor (S0434)]]
- [[kb/mitre/tools/ironnetinjector_s0581|IronNetInjector (S0581)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]

## Detection

- [DET0275 Detect Adversary Deobfuscation or Decoding of Files and Payloads](https://attack.mitre.org/detectionstrategies/DET0275)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Volexity PowerDuke November 2016](https://www.volexity.com/blog/2016/11/09/powerduke-post-election-spear-phishing-campaigns-targeting-think-tanks-and-ngos/)
- [Sentinel One Tainted Love 2023](https://www.sentinelone.com/labs/operation-tainted-love-chinese-apts-target-telcos-in-new-attacks/)
- [Malwarebytes Targeted Attack against Saudi Arabia](https://blog.malwarebytes.com/cybercrime/social-engineering-cybercrime/2017/03/new-targeted-attack-saudi-arabia-government/)
- [Carbon Black Obfuscation Sept 2016](https://www.carbonblack.com/2016/09/23/security-advisory-variants-well-known-adware-families-discovered-include-sophisticated-obfuscation-techniques-previously-associated-nation-state-attacks/)
