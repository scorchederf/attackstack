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
data_sources: []
data_components: []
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

Adversaries may interact with the native OS application programming interface (API) to execute behaviors. Native APIs provide a controlled means of calling low-level OS services within the kernel, such as those involving hardware/devices, memory, and processes.(Citation: NT API Windows)(Citation: Linux Kernel API) These native APIs are leveraged by the OS during system boot (when other system components are not yet initialized) as well as carrying out tasks and requests during routine operations.

Adversaries may abuse these OS API functions as a means of executing behaviors. Similar to [Command and Scripting Interpreter](https://attack.mitre.org/techniques/T1059), the native API and its hierarchy of interfaces provide mechanisms to interact with and utilize various components of a victimized system.

Native API functions (such as <code>NtCreateProcess</code>) may be directed invoked via system calls / syscalls, but these features are also often exposed to user-mode applications via interfaces and libraries.(Citation: OutFlank System Calls)(Citation: CyberBit System Calls)(Citation: MDSec System Calls) For example, functions such as the Windows API <code>CreateProcess()</code> or GNU <code>fork()</code> will allow programs and scripts to start other processes.(Citation: Microsoft CreateProcess)(Citation: GNU Fork) This may allow API callers to execute a binary, run a CLI command, load modules, etc. as thousands of similar API functions exist for various system operations.(Citation: Microsoft Win32)(Citation: LIBC)(Citation: GLIBC)

Higher level software frameworks, such as Microsoft .NET and macOS Cocoa, are also available to interact with native APIs. These frameworks typically provide language wrappers/abstractions to API functionalities and are designed for ease-of-use/portability of code.(Citation: Microsoft NET)(Citation: Apple Core Services)(Citation: MACOS Cocoa)(Citation: macOS Foundation)

Adversaries may use assembly to directly or in-directly invoke syscalls in an attempt to subvert defensive sensors and detection signatures such as user mode API-hooks.(Citation: Redops Syscalls) Adversaries may also attempt to tamper with sensors and defensive tools associated with API monitoring, such as unhooking monitored functions via [Disable or Modify Tools](https://attack.mitre.org/techniques/T1685).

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

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1106](https://attack.mitre.org/techniques/T1106)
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
