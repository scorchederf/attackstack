---
title: "Debugger Evasion"
mitre_id: "T1622"
type: "technique"
stix_id: "attack-pattern--e4dc8c01-417f-458d-9ee0-bb0617c1b391"
created: "2022-04-01T17:59:46.156Z"
modified: "2026-04-15T19:57:49.208Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Joas Antonio dos Santos, @C0d3Cr4zy"
  - "TruKno"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1622"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1622"
    url: "https://attack.mitre.org/techniques/T1622"
  - source_name: "Apriorit"
    url: "https://www.apriorit.com/dev-blog/367-anti-reverse-engineering-protection-techniques-to-use-before-releasing-software"
  - source_name: "Checkpoint Dridex Jan 2021"
    url: "https://research.checkpoint.com/2021/stopping-serial-killer-catching-the-next-strike/"
  - source_name: "hasherezade debug"
    url: "https://github.com/hasherezade/malware_training_vol1/blob/main/slides/module3/Module3_2_fingerprinting.pdf"
  - source_name: "Cado Security P2PInfect 2023"
    url: "https://www.cadosecurity.com/blog/p2pinfect-new-variant-targets-mips-devices"
  - source_name: "AlKhaser Debug"
    url: "https://github.com/LordNoteworthy/al-khaser/tree/master/al-khaser/AntiDebug"
  - source_name: "wardle evilquest partii"
    url: "https://objective-see.com/blog/blog_0x60.html"
  - source_name: "ProcessHacker Github"
    url: "https://github.com/processhacker/processhacker"
  - source_name: "Positive Technologies Hellhounds 2023"
    url: "https://global.ptsecurity.com/analytics/pt-esc-threat-intelligence/hellhounds-operation-lahat"
  - source_name: "vxunderground debug"
    url: "https://web.archive.org/web/20250904153443/https://github.com/vxunderground/VX-API/tree/main#anti-debug"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/discovery"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
  - "TA0007"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0021"
  - "DC0032"
  - "DC0055"
tools:
  - "S1087"
---

Adversaries may employ various means to detect and avoid debuggers. Debuggers are typically used by defenders to trace and/or analyze the execution of potential malware payloads.([ProcessHacker Github](https://github.com/processhacker/processhacker))

Debugger evasion may include changing behaviors based on the results of the checks for the presence of artifacts indicative of a debugged environment. Similar to [[kb/mitre/techniques/T1497-virtualization-sandbox-evasion|Virtualization/Sandbox Evasion]], if the adversary detects a debugger, they may alter their malware to disengage from the victim or conceal the core functions of the implant. They may also search for debugger artifacts before dropping secondary or additional payloads.

Specific checks will vary based on the target and/or adversary. On Windows, this may involve [[kb/mitre/techniques/T1106-native-api|Native API]] function calls such as `IsDebuggerPresent()` and ` NtQueryInformationProcess()`, or manually checking the `BeingDebugged` flag of the Process Environment Block (PEB). On Linux, this may involve querying `/proc/self/status` for the `TracerPID` field, which indicates whether or not the process is being traced by dynamic analysis tools.([Cado Security P2PInfect 2023](https://www.cadosecurity.com/blog/p2pinfect-new-variant-targets-mips-devices))([Positive Technologies Hellhounds 2023](https://global.ptsecurity.com/analytics/pt-esc-threat-intelligence/hellhounds-operation-lahat)) Other checks for debugging artifacts may also seek to enumerate hardware breakpoints, interrupt assembly opcodes, time checks, or measurements if exceptions are raised in the current process (assuming a present debugger would “swallow” or handle the potential error).([hasherezade debug](https://github.com/hasherezade/malware_training_vol1/blob/main/slides/module3/Module3_2_fingerprinting.pdf))([AlKhaser Debug](https://github.com/LordNoteworthy/al-khaser/tree/master/al-khaser/AntiDebug))([vxunderground debug](https://web.archive.org/web/20250904153443/https://github.com/vxunderground/VX-API/tree/main#anti-debug))

Malware may also leverage Structured Exception Handling (SEH) to detect debuggers by throwing an exception and detecting whether the process is suspended. SEH handles both hardware and software expectations, providing control over the exceptions including support for debugging. If a debugger is present, the program’s control will be transferred to the debugger, and the execution of the code will be suspended. If the debugger is not present, control will be transferred to the SEH handler, which will automatically handle the exception and allow the program’s execution to continue.([Apriorit](https://www.apriorit.com/dev-blog/367-anti-reverse-engineering-protection-techniques-to-use-before-releasing-software))

Adversaries may use the information learned from these debugger checks during automated discovery to shape follow-on behaviors. Debuggers can also be evaded by detaching the process or flooding debug logs with meaningless data via messages produced by looping [[kb/mitre/techniques/T1106-native-api|Native API]] function calls such as `OutputDebugStringW()`.([wardle evilquest partii](https://objective-see.com/blog/blog_0x60.html))([Checkpoint Dridex Jan 2021](https://research.checkpoint.com/2021/stopping-serial-killer-catching-the-next-strike/))

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]], [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1622-debugger-evasion|T1622 Debugger Evasion]]

- [[ws/mitre/techniques/T1622-debugger-evasion-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]

## Detection

- [DET0371 Detection Strategy for Debugger Evasion (T1622)](https://attack.mitre.org/detectionstrategies/DET0371)

## Data Components

- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]

## References

- [Apriorit](https://www.apriorit.com/dev-blog/367-anti-reverse-engineering-protection-techniques-to-use-before-releasing-software)
- [Checkpoint Dridex Jan 2021](https://research.checkpoint.com/2021/stopping-serial-killer-catching-the-next-strike/)
- [hasherezade debug](https://github.com/hasherezade/malware_training_vol1/blob/main/slides/module3/Module3_2_fingerprinting.pdf)
- [Cado Security P2PInfect 2023](https://www.cadosecurity.com/blog/p2pinfect-new-variant-targets-mips-devices)
- [AlKhaser Debug](https://github.com/LordNoteworthy/al-khaser/tree/master/al-khaser/AntiDebug)
- [wardle evilquest partii](https://objective-see.com/blog/blog_0x60.html)
- [ProcessHacker Github](https://github.com/processhacker/processhacker)
- [Positive Technologies Hellhounds 2023](https://global.ptsecurity.com/analytics/pt-esc-threat-intelligence/hellhounds-operation-lahat)
- [vxunderground debug](https://web.archive.org/web/20250904153443/https://github.com/vxunderground/VX-API/tree/main#anti-debug)
