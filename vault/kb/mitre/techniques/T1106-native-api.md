---
title: "Native API"
mitre_id: "T1106"
type: "technique"
stix_id: "attack-pattern--391d824f-0ef1-47a0-b0ee-c59a75e27670"
created: "2017-05-31T21:31:17.472Z"
modified: "2026-04-16T19:16:22.540Z"
version: "2.3"
domains:
  - "enterprise-attack"
contributors:
  - "Gordon Long, LegioX/Zoom, asaurusrex"
  - "Stefan Kanthak"
  - "Tristan Madani (Cybereason)"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1106"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1106"
    url: "https://attack.mitre.org/techniques/T1106"
  - source_name: "MACOS Cocoa"
    url: "https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/OSX_Technology_Overview/CocoaApplicationLayer/CocoaApplicationLayer.html#//apple_ref/doc/uid/TP40001067-CH274-SW1"
  - source_name: "Apple Core Services"
    url: "https://developer.apple.com/documentation/coreservices"
  - source_name: "macOS Foundation"
    url: "https://developer.apple.com/documentation/foundation"
  - source_name: "OutFlank System Calls"
    url: "https://outflank.nl/blog/2019/06/19/red-team-tactics-combining-direct-system-calls-and-srdi-to-bypass-av-edr/"
  - source_name: "Redops Syscalls"
    url: "https://redops.at/en/blog/direct-syscalls-vs-indirect-syscalls"
  - source_name: "GNU Fork"
    url: "https://www.gnu.org/software/libc/manual/html_node/Creating-a-Process.html"
  - source_name: "CyberBit System Calls"
    url: "https://www.cyberbit.com/blog/endpoint-security/malware-mitigation-when-direct-system-calls-are-used/"
  - source_name: "GLIBC"
    url: "https://www.gnu.org/software/libc/"
  - source_name: "LIBC"
    url: "https://man7.org/linux/man-pages//man7/libc.7.html"
  - source_name: "Linux Kernel API"
    url: "https://www.kernel.org/doc/html/v4.12/core-api/kernel-api.html"
  - source_name: "MDSec System Calls"
    url: "https://www.mdsec.co.uk/2020/12/bypassing-user-mode-hooks-and-direct-invocation-of-system-calls-for-red-teams/"
  - source_name: "Microsoft CreateProcess"
    url: "https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-createprocessa"
  - source_name: "Microsoft Win32"
    url: "https://docs.microsoft.com/en-us/windows/win32/api/"
  - source_name: "Microsoft NET"
    url: "https://dotnet.microsoft.com/learn/dotnet/what-is-dotnet-framework"
  - source_name: "NT API Windows"
    url: "https://undocumented.ntinternals.net/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/execution"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0032"
  - "DC0035"
tools:
  - "S1087"
  - "S0521"
  - "S1063"
  - "S0695"
  - "S0363"
  - "S0434"
  - "S1050"
  - "S0445"
  - "S0692"
---

Adversaries may interact with the native OS application programming interface (API) to execute behaviors. Native APIs provide a controlled means of calling low-level OS services within the kernel, such as those involving hardware/devices, memory, and processes.([NT API Windows](https://undocumented.ntinternals.net/))([Linux Kernel API](https://www.kernel.org/doc/html/v4.12/core-api/kernel-api.html)) These native APIs are leveraged by the OS during system boot (when other system components are not yet initialized) as well as carrying out tasks and requests during routine operations.

Adversaries may abuse these OS API functions as a means of executing behaviors. Similar to [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|Command and Scripting Interpreter]], the native API and its hierarchy of interfaces provide mechanisms to interact with and utilize various components of a victimized system.

Native API functions (such as `NtCreateProcess`) may be directed invoked via system calls / syscalls, but these features are also often exposed to user-mode applications via interfaces and libraries.([OutFlank System Calls](https://outflank.nl/blog/2019/06/19/red-team-tactics-combining-direct-system-calls-and-srdi-to-bypass-av-edr/))([CyberBit System Calls](https://www.cyberbit.com/blog/endpoint-security/malware-mitigation-when-direct-system-calls-are-used/))([MDSec System Calls](https://www.mdsec.co.uk/2020/12/bypassing-user-mode-hooks-and-direct-invocation-of-system-calls-for-red-teams/)) For example, functions such as the Windows API `CreateProcess()` or GNU `fork()` will allow programs and scripts to start other processes.([Microsoft CreateProcess](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-createprocessa))([GNU Fork](https://www.gnu.org/software/libc/manual/html_node/Creating-a-Process.html)) This may allow API callers to execute a binary, run a CLI command, load modules, etc. as thousands of similar API functions exist for various system operations.([Microsoft Win32](https://docs.microsoft.com/en-us/windows/win32/api/))([LIBC](https://man7.org/linux/man-pages//man7/libc.7.html))([GLIBC](https://www.gnu.org/software/libc/))

Higher level software frameworks, such as Microsoft .NET and macOS Cocoa, are also available to interact with native APIs. These frameworks typically provide language wrappers/abstractions to API functionalities and are designed for ease-of-use/portability of code.([Microsoft NET](https://dotnet.microsoft.com/learn/dotnet/what-is-dotnet-framework))([Apple Core Services](https://developer.apple.com/documentation/coreservices))([MACOS Cocoa](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/OSX_Technology_Overview/CocoaApplicationLayer/CocoaApplicationLayer.html#//apple_ref/doc/uid/TP40001067-CH274-SW1))([macOS Foundation](https://developer.apple.com/documentation/foundation))

Adversaries may use assembly to directly or in-directly invoke syscalls in an attempt to subvert defensive sensors and detection signatures such as user mode API-hooks.([Redops Syscalls](https://redops.at/en/blog/direct-syscalls-vs-indirect-syscalls)) Adversaries may also attempt to tamper with sensors and defensive tools associated with API monitoring, such as unhooking monitored functions via [[kb/mitre/techniques/T1685-disable-or-modify-tools|Disable or Modify Tools]].

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1106-native-api|T1106 Native API]]

- [[ws/mitre/techniques/T1106-native-api-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]
- [[kb/mitre/tools/bloodhound_s0521|BloodHound (S0521)]]
- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/donut_s0695|Donut (S0695)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor (S0434)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0529 Behavioral Detection of Native API Invocation via Unusual DLL Loads and Direct Syscalls](https://attack.mitre.org/detectionstrategies/DET0529)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]

## References

- [MACOS Cocoa](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/OSX_Technology_Overview/CocoaApplicationLayer/CocoaApplicationLayer.html#//apple_ref/doc/uid/TP40001067-CH274-SW1)
- [Apple Core Services](https://developer.apple.com/documentation/coreservices)
- [macOS Foundation](https://developer.apple.com/documentation/foundation)
- [OutFlank System Calls](https://outflank.nl/blog/2019/06/19/red-team-tactics-combining-direct-system-calls-and-srdi-to-bypass-av-edr/)
- [Redops Syscalls](https://redops.at/en/blog/direct-syscalls-vs-indirect-syscalls)
- [GNU Fork](https://www.gnu.org/software/libc/manual/html_node/Creating-a-Process.html)
- [CyberBit System Calls](https://www.cyberbit.com/blog/endpoint-security/malware-mitigation-when-direct-system-calls-are-used/)
- [GLIBC](https://www.gnu.org/software/libc/)
- [LIBC](https://man7.org/linux/man-pages//man7/libc.7.html)
- [Linux Kernel API](https://www.kernel.org/doc/html/v4.12/core-api/kernel-api.html)
- [MDSec System Calls](https://www.mdsec.co.uk/2020/12/bypassing-user-mode-hooks-and-direct-invocation-of-system-calls-for-red-teams/)
- [Microsoft CreateProcess](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-createprocessa)
- [Microsoft Win32](https://docs.microsoft.com/en-us/windows/win32/api/)
- [Microsoft NET](https://dotnet.microsoft.com/learn/dotnet/what-is-dotnet-framework)
- [NT API Windows](https://undocumented.ntinternals.net/)
