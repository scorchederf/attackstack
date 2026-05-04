---
aliases:
  - "DC0035"
  - "Process Access"
canonical_id: "mitre:data_component:DC0035"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0035"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/data-components/DC0035"
generated: true
generated_at: "2026-05-04T08:12:46.337127+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0035-process-access.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.272Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0035"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "EventCode=10"
    name: "WinEventLog:Sysmon"
  -
    channel: "Process State"
    name: "linux:osquery"
  -
    channel: "ptrace attach"
    name: "auditd:SYSCALL"
  -
    channel: "ptrace or task_for_pid"
    name: "macos:unifiedlog"
  -
    channel: "process_open"
    name: "macos:osquery"
  -
    channel: "High frequency of accept(), read(), or SSL_read() syscalls tied to nginx/apache processes"
    name: "auditd:SYSCALL"
  -
    channel: "Microphone Access Events"
    name: "Apple TCC Logs"
  -
    channel: "ptrace"
    name: "auditd:SYSCALL"
  -
    channel: "syscalls (open, read, ioctl) on /dev/input or /proc/*/fd/*"
    name: "linux:syslog"
  -
    channel: "EventCode=25"
    name: "WinEventLog:Sysmon"
  -
    channel: "ES_EVENT_TYPE_NOTIFY_OPEN"
    name: "macos:endpointsecurity"
  -
    channel: "Unexpected NSXPCConnection calls by non-Apple-signed or abnormal binaries"
    name: "macos:unifiedlog"
  -
    channel: "EventCode=4663, 4670, 4656"
    name: "WinEventLog:Security"
  -
    channel: "Unusual Mach port registration or access attempts between unrelated processes"
    name: "macos:unifiedlog"
  -
    channel: "subsystem=com.apple.security, library=libsystem_kernel.dylib"
    name: "macos:unifiedlog"
  -
    channel: "ptrace syscall or access to /proc/*/mem"
    name: "auditd:SYSCALL"
  -
    channel: "vm_read, task_for_pid, or file open to cookie databases"
    name: "macos:unifiedlog"
  -
    channel: "process_events"
    name: "linux:osquery"
  -
    channel: "ACCESS"
    name: "auditd:SYSCALL"
  -
    channel: "execve, fork, mmap, ptrace"
    name: "auditd:SYSCALL"
  -
    channel: "ptrace or process_vm_readv"
    name: "auditd:SYSCALL"
  -
    channel: "unexpected memory inspection"
    name: "macos:osquery"
  -
    channel: "Code signing validation events referencing newly written local Mach-O/bundle prior to exec or dlopen"
    name: "iOS:unifiedlog"
  -
    channel: "Runtime grant or manifest presence for MANAGE_EXTERNAL_STORAGE/READ_EXTERNAL_STORAGE/READ_MEDIA_*; legacy external storage mode detection"
    name: "android:logcat"
  -
    channel: "Privacy (TCC) prompts/grants for Photos/Files or access changes indicating new visibility into user/app data"
    name: "iOS:unifiedlog"
  -
    channel: "Activity/Process state change (mFocusedApp, onResume/onPause) identifying <pkg> as foreground"
    name: "android:logcat"
  -
    channel: "Foreground/background transition for <bundle_id> to contextualize access timing"
    name: "iOS:unifiedlog"
  -
    channel: "Grant/activation of BIND_ACCESSIBILITY_SERVICE, BIND_INPUT_METHOD, SYSTEM_ALERT_WINDOW, POST_NOTIFICATIONS for <pkg>"
    name: "android:logcat"
  -
    channel: "Keyboard extension Full Access change; privacy grant touching input/keyboard categories for <bundle_id>"
    name: "iOS:unifiedlog"
  -
    channel: "Grant/enablement for BIND_ACCESSIBILITY_SERVICE or BIND_INPUT_METHOD for <pkg>"
    name: "android:logcat"
  -
    channel: "Keyboard extension Full Access change or related privacy grant for <bundle_id>"
    name: "iOS:unifiedlog"
  -
    channel: "Grant/enablement of SYSTEM_ALERT_WINDOW, BIND_ACCESSIBILITY_SERVICE, POST_NOTIFICATIONS for <pkg>"
    name: "android:logcat"
  -
    channel: "Scene/foreground transitions for <bundle_id> to contextualize timing"
    name: "iOS:unifiedlog"
  -
    channel: "Reads/queries ops for PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, BIND_DEVICE_ADMIN, BIND_VPN_SERVICE"
    name: "android:logcat"
  -
    channel: "Sustained or high-frequency location sensor access, including background location usage"
    name: "EDR:telemetry"
mitre_mitigations: []
mitre_modified: "2026-02-23T18:45:08.713Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--1887a270-576a-4049-84de-ef746b2572d6"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/data-components/DC0035"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0016"
  - "mitre:analytic:AN0030"
  - "mitre:analytic:AN0066"
  - "mitre:analytic:AN0074"
  - "mitre:analytic:AN0095"
  - "mitre:analytic:AN0096"
  - "mitre:analytic:AN0105"
  - "mitre:analytic:AN0106"
  - "mitre:analytic:AN0126"
  - "mitre:analytic:AN0156"
  - "mitre:analytic:AN0157"
  - "mitre:analytic:AN0237"
  - "mitre:analytic:AN0243"
  - "mitre:analytic:AN0271"
  - "mitre:analytic:AN0277"
  - "mitre:analytic:AN0282"
  - "mitre:analytic:AN0287"
  - "mitre:analytic:AN0289"
  - "mitre:analytic:AN0292"
  - "mitre:analytic:AN0297"
  - "mitre:analytic:AN0327"
  - "mitre:analytic:AN0378"
  - "mitre:analytic:AN0389"
  - "mitre:analytic:AN0405"
  - "mitre:analytic:AN0430"
  - "mitre:analytic:AN0444"
  - "mitre:analytic:AN0478"
  - "mitre:analytic:AN0490"
  - "mitre:analytic:AN0493"
  - "mitre:analytic:AN0608"
  - "mitre:analytic:AN0619"
  - "mitre:analytic:AN0621"
  - "mitre:analytic:AN0648"
  - "mitre:analytic:AN0649"
  - "mitre:analytic:AN0675"
  - "mitre:analytic:AN0687"
  - "mitre:analytic:AN0688"
  - "mitre:analytic:AN0719"
  - "mitre:analytic:AN0757"
  - "mitre:analytic:AN0767"
  - "mitre:analytic:AN0786"
  - "mitre:analytic:AN0822"
  - "mitre:analytic:AN0838"
  - "mitre:analytic:AN0913"
  - "mitre:analytic:AN0915"
  - "mitre:analytic:AN0919"
  - "mitre:analytic:AN0932"
  - "mitre:analytic:AN0941"
  - "mitre:analytic:AN0942"
  - "mitre:analytic:AN0948"
  - "mitre:analytic:AN0965"
  - "mitre:analytic:AN1000"
  - "mitre:analytic:AN1030"
  - "mitre:analytic:AN1035"
  - "mitre:analytic:AN1076"
  - "mitre:analytic:AN1094"
  - "mitre:analytic:AN1095"
  - "mitre:analytic:AN1182"
  - "mitre:analytic:AN1186"
  - "mitre:analytic:AN1193"
  - "mitre:analytic:AN1198"
  - "mitre:analytic:AN1207"
  - "mitre:analytic:AN1212"
  - "mitre:analytic:AN1213"
  - "mitre:analytic:AN1220"
  - "mitre:analytic:AN1253"
  - "mitre:analytic:AN1288"
  - "mitre:analytic:AN1289"
  - "mitre:analytic:AN1305"
  - "mitre:analytic:AN1324"
  - "mitre:analytic:AN1353"
  - "mitre:analytic:AN1357"
  - "mitre:analytic:AN1359"
  - "mitre:analytic:AN1398"
  - "mitre:analytic:AN1399"
  - "mitre:analytic:AN1401"
  - "mitre:analytic:AN1402"
  - "mitre:analytic:AN1403"
  - "mitre:analytic:AN1404"
  - "mitre:analytic:AN1417"
  - "mitre:analytic:AN1418"
  - "mitre:analytic:AN1420"
  - "mitre:analytic:AN1443"
  - "mitre:analytic:AN1465"
  - "mitre:analytic:AN1466"
  - "mitre:analytic:AN1501"
  - "mitre:analytic:AN1535"
  - "mitre:analytic:AN1593"
  - "mitre:analytic:AN1598"
  - "mitre:analytic:AN1631"
  - "mitre:analytic:AN1641"
  - "mitre:analytic:AN1642"
  - "mitre:analytic:AN1643"
  - "mitre:data_component:DC0035"
related_mitre_ids:
  - "DC0035"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T08:12:44.163959+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/data-components/DC0035"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Process Access"
unsafe_content_notes: []
unsafe_content_removed: false
version: "3.0"
ws_path: "ws/mitre/data-components/DC0035-process-access.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Refers to an event where one process attempts to open another process, typically to inspect or manipulate its memory, access handles, or modify execution flow. Monitoring these access attempts can provide valuable insight into both benign and malicious behaviors, such as debugging, inter-process communication (IPC), or process injection.
>
> *Data Collection Measures:*
>
> - Endpoint Detection and Response (EDR) Tools:
>     -  EDR solutions that provide telemetry on inter-process access and memory manipulation.
> - Sysmon (Windows):
>     - Event ID 10: Captures process access attempts, including:
>         - Source process (initiator)
>         - Target process (victim)
>         - Access rights requested
>         - Process ID correlation
> - Windows Event Logs:
>     - Event ID 4656 (Audit Handle to an Object): Logs access attempts to system objects.
>     - Event ID 4690 (Attempted Process Modification): Can help identify unauthorized process changes.
> - Linux/macOS Monitoring:
>     - AuditD: Monitors process access through syscall tracing (e.g., `ptrace`, `open`, `read`, `write`).
>     - eBPF/XDP: Used for low-level monitoring of kernel process access.
>     - OSQuery: Query process access behavior via structured SQL-like logging.
> - Procmon (Process Monitor) and Debugging Tools:
>     - Windows Procmon: Captures real-time process interactions.
>     - Linux strace / ptrace: Useful for tracking process behavior at the system call level.

![[ws/mitre/data-components/DC0035-process-access]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0016-analytic-0016|AN0016 - Adversary uses nltest, PowerShell, or Win32/.NET API to enumerate domain trust relationships (via DSEnumerateDomainTrusts, GetAllTrustRelationships, or LDAP queries), followed b...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:PowerShell - Get-ADTrust|GetAllTrustRelationships
>       - WinEventLog:Security - EventCode=4662
>     - Mutable Elements
>       - ParentImage - Tune based on expected script hosts or authorized administrators invoking trust enumeration.
>       - TimeWindow - Correlate enumeration + subsequent Kerberos activity or DC interaction within a bounded window.
>       - UserContext - Prioritize detection for non-admin or unexpected user accounts performing enumeration.
>       - API_Name - Flag uncommon or low-prevalence API calls like DSEnumerateDomainTrusts for inspection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0071-active-directory-object-access|Active Directory Object Access]]
>   - [[kb/mitre/analytics/AN0030-analytic-0030|AN0030 - Processes generating large outbound connections with disproportionate send/receive ratios, often to uncommon ports or hosts, potentially inserting meaningless data into protocol...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=10
>       - NSM:Flow - TCP/UDP
>     - Mutable Elements
>       - PayloadEntropyThreshold - Tunable threshold for Shannon entropy of network payloads.
>       - TimeWindow - Duration of outbound data transfer to evaluate disproportionate upload size.
>       - UserContext - Filter based on user accounts allowed to generate outbound traffic.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0066-analytic-0066|AN0066 - Detection of unpacking behavior through abnormal memory allocation, followed by executable code injection and execution from non-image sections.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - ParentProcessName - To scope detections to suspicious parent-child process relationships typical of loaders or droppers.
>       - AllocationSizeThreshold - To tune for unusually large virtual memory allocations that might indicate unpacked payloads.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0074-analytic-0074|AN0074 - Correlated registry modifications under Print Processors path, followed by DLL file creation within the system print processor directory, and DLL load by spoolsv.exe. Malicious...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - TimeWindow - Correlate Registry + DLL Write + Module Load within a short boot or spooler restart window (e.g., 5 minutes).
>       - PrintProcessorDirectory - System-specific path derived from GetPrintProcessorDirectory API call; may differ across Windows versions or configurations.
>       - DLLNamePattern - Some environments may use custom or non-standard DLL naming conventions for print processors. Allowlist known values.
>       - SignedImageValidation - Check Authenticode signature and issuer chain for loaded DLLs to reduce false positives.
>       - ServiceRestartTrigger - Monitor for spoolsv.exe restart events that trigger malicious print processor loading.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0095-analytic-0095|AN0095 - Identifies adversary behavior that launches commands or invokes APIs to enumerate active processes (e.g., tasklist.exe, Get-Process, or CreateToolhelp32Snapshot). Detects execut...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - ParentProcessName - Used to scope suspicious discovery from non-interactive or non-standard parent processes like Office macros, WMI, or script engines
>       - CommandLinePattern - Adversaries may obfuscate or vary process discovery commands (e.g., aliases, PowerShell variants)
>       - TimeWindow - Helps detect bursty discovery behavior within a short timeframe
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0096-analytic-0096|AN0096 - Detects execution of common process enumeration utilities (e.g., ps, top, htop) or access to /proc with suspicious ancestry. Correlates command usage with interactive shell cont...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - openat
>       - linux:osquery - Process State
>     - Mutable Elements
>       - AccessedPath - Filter based on suspicious /proc directory enumeration or high-volume ls/readlink usage
>       - UserContext - Helps tune for root vs. low-priv users during interactive vs. scripted activity
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0105-analytic-0105|AN0105 - Detects unauthorized access to web browser credential stores (e.g., Chrome Login Data, Edge Credential Locker) by processes other than the browser itself. Correlates file reads...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - MonitoredPaths - Browser-specific credential storage paths such as Chrome Login Data, IE Credential Locker
>       - TimeWindow - Correlation window between file read and process memory/API access
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0106-analytic-0106|AN0106 - Detects attempts to access browser credential stores (e.g., Firefox `logins.json`, Chrome SQLite DB) or processes (e.g., gnome-keyring-daemon). Observes unauthorized file reads...]]
>     - Log Sources
>       - auditd:FILE - /home/*/.mozilla/firefox/*/logins.json OR /home/*/.config/google-chrome/*/Login Data
>       - auditd:SYSCALL - ptrace attach
>     - Mutable Elements
>       - BrowserCredentialFiles - Paths of web browser credential databases to monitor
>       - AllowedDebuggers - List of expected debugging tools for dev/test environments
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0126-analytic-0126|AN0126 - Inconsistencies between process command-line arguments logged at creation time and subsequent process behavior. Defender perspective: monitoring for processes launched in a susp...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - SuspendedProcessWindow - Time window in which a process remains in suspended state before being modified. Tunable based on baseline activity in the environment.
>       - SensitiveProcesses - List of critical processes (e.g., explorer.exe, lsass.exe) where argument spoofing is highly suspicious. Can be customized per organization.
>       - BehavioralCorrelationWindow - Time span in which to correlate command-line inconsistencies with anomalous behavior such as network activity or registry modification.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0156-analytic-0156|AN0156 - Detects suspicious memory access attempts targeting the `securityd` process. Observes tools invoking process memory read operations (e.g., ptrace, task_for_pid) against `securit...]]
>     - Log Sources
>       - macos:unifiedlog - ptrace or task_for_pid
>       - macos:unifiedlog - execution of memory inspection tools (lldb, gdb, osqueryi)
>     - Mutable Elements
>       - AllowedDebuggers - List of authorized debugging tools permitted in dev/test environments
>       - TimeWindow - Correlation period between memory inspection and Keychain API access
>       - PrivilegedUsers - Expected set of admin accounts with legitimate debugging permissions
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0157-analytic-0157|AN0157 - Detects adversaries attempting to attach debuggers or memory dump utilities to credential storage daemons analogous to macOS `securityd`. Observes ptrace syscalls, /proc/<pid>/m...]]
>     - Log Sources
>       - auditd:SYSCALL - ptrace attach
>       - auditd:FILE - /proc/*/mem read attempt
>       - auditd:EXECVE - gcore, gdb, strings, hexdump execution
>     - Mutable Elements
>       - MonitoredProcesses - List of credential storage daemons (e.g., securityd, gnome-keyring, kwallet) monitored for memory access attempts
>       - CorrelationDepth - Defines how many chained events (process execution + syscall + file read) to correlate before raising an alert
>       - PrivilegeContext - Expected user/group context for processes allowed to access protected memory
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0237-analytic-0237|AN0237 - Detection of processes that load or decode encrypted/encoded files in memory and subsequently execute or inject them, indicating payload unpacking or memory-resident malware.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - Image - Path of decoder utilities (e.g., certutil.exe, powershell.exe) can vary across environments.
>       - CommandLine - Base64/hex strings used may change per encoded payload.
>       - TimeWindow - The duration between file decode and execution may differ across implementations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0243-analytic-0243|AN0243 - Monitors suspicious usage of Windows API calls like SetWindowsHookEx, GetKeyState, or polling functions within non-UI service processes, combined with Registry or driver modific...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:System - EventCode=7045
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - TargetImage - Scope to sensitive GUI/session processes like winlogon.exe or osk.exe
>       - AccessMask - Can be tuned to 0x1fffff for full-access injection detection
>       - TimeWindow - Tunable for sustained polling or multiple registry edits in short succession
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0271-analytic-0271|AN0271 - Processes using Win32 API calls (e.g., EnumWindows, GetForegroundWindow) or scripting tools (e.g., PowerShell, VBScript) to enumerate open windows. These often appear with recon...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - AccessedFunction - Tune to focus on suspicious function calls (e.g., user32.dll!EnumWindows).
>       - UserContext - Detect behavior from non-interactive or low-privileged users where enumeration is uncommon.
>       - TimeWindow - Shorten detection scope to rapid successive window enumeration attempts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0277-analytic-0277|AN0277 - Detects malicious injection behavior involving memory allocation, remote thread queuing via APC (e.g., QueueUserAPC), and altered thread context within another live process to e...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=8
>       - etw:Microsoft-Windows-Kernel-Process - APCQueueOperations
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - APCTargetProcessList - Processes that are rarely or never valid targets for legitimate APC queuing (e.g., lsass.exe, winlogon.exe)
>       - ThreadQueueDepthThreshold - The number of APCs queued within a short time window that could signal abuse
>       - TimeWindow - Expected latency between memory allocation and thread execution through APC
>       - UserContextSensitivity - Used to filter based on expected vs unexpected user to target process pairings
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0282-analytic-0282|AN0282 - Monitors for abnormal process behavior and API calls like SetWindowsHookEx, GetAsyncKeyState, or device input polling commonly used for keystroke logging.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>     - Mutable Elements
>       - TargetImage - Can be scoped to sensitive GUI processes like explorer.exe or winlogon.exe
>       - TimeWindow - Time threshold for detecting multiple suspicious accesses
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0287-analytic-0287|AN0287 - Detects modification of LSASS and authentication DLLs, suspicious registry changes to password filter packages, and abnormal process access to lsass.exe. Correlates registry mod...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - MonitoredRegistryKeys - Specific LSASS and password filter registry paths monitored for modification.
>       - TimeWindow - Correlation window between registry change, DLL load, and lsass.exe access.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0289-analytic-0289|AN0289 - Detects unauthorized additions or changes to /Library/Security/SecurityAgentPlugins and suspicious process activity attempting to hook authentication APIs. Correlates file modif...]]
>     - Log Sources
>       - macos:unifiedlog - SecurityAgentPlugins modification
>       - macos:osquery - process_open
>     - Mutable Elements
>       - PluginPaths - List of approved authentication plugin directories to baseline.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0292-analytic-0292|AN0292 - Use of hash-cracking tools (e.g., John the Ripper, Hashcat) after credential dumping, combined with high CPU usage or GPU invocation via unsigned binaries accessing password has...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - HashToolName - Match execution against known cracking toolnames like hashcat.exe, john.exe, etc.
>       - FilePathIndicators - Watch for access to common hash dump locations (e.g., SAM, SYSTEM, NTDS.dit)
>       - ExecutionContext - Run context: local interactive user vs. scheduled task or remote session
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0297-analytic-0297|AN0297 - Detects PE injection through a behavioral sequence where one process opens (OpenProcess) a handle to another, allocates remote memory (VirtualAllocEx), writes a PE header (MZ) o...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=8
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - PayloadEntropyThreshold - Controls for detecting high-entropy memory writes indicating shellcode or encrypted PE
>       - TargetProcessList - High-value or sensitive processes that should never have remote threads injected
>       - TimeWindow - Max allowed delay between memory write and thread execution
>       - ParentProcessAnomalyThreshold - Used to filter legitimate process hierarchies vs anomalous injection sources
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0327-analytic-0327|AN0327 - Correlates inbound network access to remote service ports (e.g., SMB/RPC 445/135, RDP 3389, WinRM 5985/5986) with near-time instability in the target service (crash, abnormal re...]]
>     - Log Sources
>       - WinEventLog:System - EventCode=1000
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=11
>       - NSM:Flow - Inbound connections to 445, 3389, 5985-5986 with high error/connection-reset rate, followed by new outbound sessions from the same host to internal assets within short interval.
>     - Mutable Elements
>       - ServicePortSet - List of monitored service ports (default: 445,135,3389,5985,5986,1433,3306).
>       - TimeWindow - Correlation window between inbound access and crash/child-process (default: 10 minutes).
>       - AllowedAdminCIDRs - Known management networks to suppress benign admin traffic.
>       - MinConnErrorRate - Percent of failed/aborted connections to treat as anomalous (default: 30%).
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0378-analytic-0378|AN0378 - Detects unauthorized access to Windows Credential Manager through anomalous process execution (vaultcmd.exe, rundll32.exe keymgr.dll), suspicious API calls (CredEnumerateA), or...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=15
>     - Mutable Elements
>       - MonitoredPaths - Credential Locker paths such as %Systemdrive%\Users\*\AppData\Local\Microsoft\Credentials and %Systemdrive%\Users\*\AppData\Local\Microsoft\Vault
>       - TimeWindow - Correlation window between process execution, file access, and API calls
>       - PrivilegedUsers - Baseline of expected administrative/service accounts with legitimate Credential Manager access
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0389-analytic-0389|AN0389 - Detects credential harvesting via userland API hooking (e.g., SetWindowsHookEx, IAT, or inline patching) by correlating memory modifications with hook installation functions and...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=8
>     - Mutable Elements
>       - TargetProcess - Credential-sensitive targets (e.g., explorer.exe, winlogon.exe) may vary by environment
>       - AccessMask - Tuning for access rights like 0x1FFFFF for full access vs. thread injection
>       - TimeWindow - Correlate memory access and hook setup in short windows (5–10 seconds)
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0405-analytic-0405|AN0405 - Detects forged Kerberos Golden Tickets by correlating anomalous Kerberos ticket lifetimes, unexpected encryption types (e.g., RC4 in modern domains), malformed fields in logon/l...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4672, 4634
>       - WinEventLog:Security - EventCode=4769
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - TicketLifetimeThreshold - Kerberos TGT ticket lifetime exceeding default domain duration; tunable to environment-specific policies.
>       - AllowedEncryptionTypes - Valid encryption algorithms for Kerberos tickets; anomalies (e.g., RC4) may indicate forgery.
>       - PrivilegedAccountPatterns - Baseline of privileged accounts expected to perform Kerberos operations; deviations indicate suspicious activity.
>       - ProcessAllowlist - Expected processes interacting with lsass.exe; deviations may indicate credential dumping.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0084-active-directory-credential-request|Active Directory Credential Request]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0430-analytic-0430|AN0430 - Untrusted or unusual process/script (cmd.exe, powershell.exe, w32tm.exe, net.exe, custom binaries) queries system time/timezone (e.g., w32tm /tz, net time \\host, Get-TimeZone,...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - etw:Microsoft-Windows-Kernel-Process - High-frequency or suspicious sequence of QueryPerformanceCounter/GetTickCount API calls from a non-standard process lineage
>       - WinEventLog:TaskScheduler - EventCode=106
>       - WinEventLog:TaskScheduler - Task registration/execution shortly after a time discovery event
>       - EDR:Telemetry - Process lineage and API usage enrichment (GetSystemTime, GetTimeZoneInformation, NtQuerySystemTime)
>     - Mutable Elements
>       - TimeWindow - Correlation window (e.g., 5–15 minutes) between time discovery and follow-on scheduling/conditional actions.
>       - AllowedParents - Legitimate parent processes (e.g., corporate scripts, management agents) that frequently call time APIs.
>       - CommandlineKeywordList - Extend/restrict keyword list for time queries (e.g., custom PS functions, .NET calls).
>       - UserContextScope - Restrict to non-service, non-administrative, or newly created/rare users.
>       - ProcessPrevalenceThreshold - Frequency threshold to exclude common estate-wide benign usage.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0005-scheduled-job-metadata|Scheduled Job Metadata]]
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0444-analytic-0444|AN0444 - Detects Kerberoasting attempts by monitoring for anomalous Kerberos TGS requests (Event ID 4769) with RC4 encryption (etype 0x17), accounts requesting an unusual number of servi...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4769
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Security - EventCode=4672
>     - Mutable Elements
>       - TGSRequestThreshold - Number of TGS requests per account within a defined window; higher than baseline may indicate Kerberoasting.
>       - AllowedEncryptionTypes - Permitted Kerberos encryption algorithms; RC4 (etype 0x17) usage in modern environments is suspicious.
>       - ServiceAccountBaselines - Expected SPNs requested by specific accounts; anomalies may indicate adversarial targeting.
>       - TimeWindow - Correlation window for bursts of TGS requests; adjustable to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0084-active-directory-credential-request|Active Directory Credential Request]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0478-analytic-0478|AN0478 - Script or binary performs a rapid sequence of system discovery checks (e.g., CPU count, RAM size, registry keys, running processes) indicative of VM detection]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - TimeWindow - Sequence of system enumeration events within X seconds
>       - ProcessAncestry - Parent-child lineage to identify potentially suspicious launch sources (e.g., Office, browser, WMI, PowerShell)
>       - UserContext - Limit to non-admin or interactive sessions if desired
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0490-analytic-0490|AN0490 - Excessive inbound HTTP or TLS connections to services such as Apache or Nginx, causing worker thread exhaustion or segmentation faults.]]
>     - Log Sources
>       - auditd:SYSCALL - High frequency of accept(), read(), or SSL_read() syscalls tied to nginx/apache processes
>       - NSM:Flow - Sudden spike in incoming flows to web service ports from single/multiple IPs
>       - linux:syslog - Repetitive HTTP 408, 500, or 503 errors logged within short timeframe
>     - Mutable Elements
>       - ErrorCodeWindow - Tunable count of specific HTTP error codes in timeframe
>       - ConnectionRateThreshold - Defines number of connections per second considered anomalous
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0493-analytic-0493|AN0493 - Detects adversary exploitation of authentication mechanisms or credential validation processes. Defender perspective includes forged Kerberos tickets (e.g., MS14-068), abnormal...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4768, 4769, 4770
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - MonitoredAccounts - High-value accounts (e.g., Domain Admins) for anomalous ticket issuance or replay activity.
>       - ReplayDetectionWindow - Time window for correlating duplicate or replayed Kerberos authentications.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0608-analytic-0608|AN0608 - Detects adversary manipulation of Extra Window Memory (EWM) in a GUI process, where the attacker uses SetWindowLong or SetClassLong to redirect function pointers to injected she...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - etw:Microsoft-Windows-Win32k - SetWindowLong, SetClassLong, NtUserMessageCall, SendNotifyMessage, PostMessage
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - TargetWindowClassRegex - Regex to scope suspicious or uncommon GUI class names registered by user-created processes
>       - ExecutionTriggerWindowMessage - API calls like SendNotifyMessage or PostMessage that deliver execution to the shellcode location
>       - SharedSectionWriteThreshold - Set byte count thresholds on suspicious memory writes to known shared sections
>       - TimeWindowSetWindowLongToMessageTrigger - Define max time (e.g., <10s) between API call to set window memory and the message call to trigger it
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0619-analytic-0619|AN0619 - Unusual or unauthorized processes accessing microphone APIs (e.g., winmm.dll, avrt.dll) followed by audio file writes to user-accessible or temp directories.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - TimeWindow - Time span in which the process accesses audio APIs and writes files, to reduce false positives.
>       - TargetProcess - Set of approved processes known to legitimately use microphone (e.g., Zoom, Teams).
>       - WriteDirectory - Allowlist of paths where legitimate apps store audio (e.g., user media folders).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0621-analytic-0621|AN0621 - Processes invoking AVFoundation or CoreAudio frameworks, accessing input devices via TCC logs or Unified Logs, followed by writing AIFF/WAV/MP3 files to disk.]]
>     - Log Sources
>       - macos:unifiedlog - audio APIs
>       - Apple TCC Logs - Microphone Access Events
>       - fs:fsusage - File IO
>     - Mutable Elements
>       - FrameworkCall - CoreAudio vs. AVFoundation vs. lower-level device access APIs.
>       - TargetDirectory - Suspicious file drops (e.g., ~/Library/Caches/, /tmp/, nonstandard user folders).
>       - AnomalousParent - Unexpected parent-child relationship between non-media apps and AV capture.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0648-analytic-0648|AN0648 - Processes accessing LSASS memory or SAM registry hives outside of trusted security tools, often followed by file creation or lateral movement. Detects unauthorized access to sen...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Security - EventCode=4662
>     - Mutable Elements
>       - AccessMask - Set to detect full access rights (0x1F0FFF) or modify based on tool behavior.
>       - TimeWindow - Define how soon access to LSASS is followed by suspicious file or registry activity.
>       - ParentProcessFilter - Allowlist known security tools or system processes accessing LSASS.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0071-active-directory-object-access|Active Directory Object Access]]
>   - [[kb/mitre/analytics/AN0649-analytic-0649|AN0649 - Processes opening /proc/*/mem or /proc/*/maps targeting credential-storing services like sshd or login. Behavior often includes high privilege escalation and memory inspection t...]]
>     - Log Sources
>       - auditd:SYSCALL - open
>       - auditd:SYSCALL - ptrace
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - TargetProcessName - Define sensitive targets (e.g., sshd, login) being memory-read.
>       - ToolProcessName - Flag use of memory dump tools like gcore, gdb, pmap.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0675-analytic-0675|AN0675 - Detects forged Kerberos Silver Tickets by identifying anomalous Kerberos service ticket activity such as malformed fields in logon events, TGS requests without interaction with...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4672, 4634
>       - WinEventLog:Kerberos - Kerberos TGS-REQ anomalies without KDC validation (Silver Ticket behavior)
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - ServiceAccountScope - Expected mapping of service accounts to specific resources; deviations may indicate Silver Ticket use.
>       - TicketValidationBaseline - Expected TGS issuance patterns including KDC validation; anomalies may signal forged tickets.
>       - ProcessAllowlist - Known processes that legitimately interact with LSASS; others may indicate dumping attempts.
>       - TimeWindow - Correlate Kerberos requests within a tunable timeframe to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0084-active-directory-credential-request|Active Directory Credential Request]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0687-analytic-0687|AN0687 - Behavior chain involving unexpected API calls to capture keyboard input, driver loads for keyloggers, or remote use of smart card authentication via logon sessions not initiated...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - AccessMask - Tunable based on what memory-level access the keylogger uses (e.g., 0x10 for read)
>       - ProcessNameExclusions - Legitimate accessibility tools may use similar API calls (e.g., Magnifier.exe)
>       - TimeWindow - Define how quickly access + registry mod + smart card use must co-occur
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0688-analytic-0688|AN0688 - Detection of unauthorized keylogger behavior through access to `/dev/input`, loading kernel modules (e.g., via insmod), or polling user input devices from non-user shells]]
>     - Log Sources
>       - linux:syslog - syscalls (open, read, ioctl) on /dev/input or /proc/*/fd/*
>       - linux:syslog - dmesg or syslog for module loads
>     - Mutable Elements
>       - PathTarget - Can tune based on device paths accessed for keyboard input (e.g., /dev/input/event0)
>       - UserContext - Exclude root or admin-auth shell sessions if needed
>       - ModuleWhitelist - Set a known list of allowed kernel modules
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0079-driver-load|Driver Load]]
>   - [[kb/mitre/analytics/AN0719-analytic-0719|AN0719 - Forged web credentials on Windows endpoints may be detected by anomalous browser cookie files, local token cache manipulations, or tools injecting tokens into sessions. Defender...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Security - EventCode=4624, 4648
>     - Mutable Elements
>       - ProcessWhitelist - Define expected processes that access LSASS or browser credential files.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0757-analytic-0757|AN0757 - Detects anomalous process access to LSASS on domain controllers, suspicious module loads of authentication DLLs, and registry or file modifications indicative of Skeleton Key–st...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:System - Unexpected modification to lsass.exe or cryptdll.dll
>     - Mutable Elements
>       - MonitoredDLLs - Specific authentication DLLs such as cryptdll.dll and samsrv.dll monitored for tampering.
>       - TimeWindow - Correlation window between LSASS memory access, module load, and suspicious logons.
>       - UserContext - Baseline expected accounts performing domain controller logon operations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0767-analytic-0767|AN0767 - An adversary leverages built-in tools such as certutil.exe, powershell.exe, or copy.exe to decode, reassemble, or extract hidden malicious content from obfuscated containers or...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - ToolName - May vary across environments (e.g., certutil, powershell, copy, expand, 7zip)
>       - FileExtensionFilter - Targets may use .txt, .cer, .enc, .b64, .zip, etc. to disguise payloads
>       - CommandLineRegex - Command syntax varies between base64 decoding, copy /b, and expand switches
>       - TimeWindow - Deobfuscation typically follows staging/download within a short timeframe
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0786-analytic-0786|AN0786 - Detection of suspicious token manipulation chains: use of token-related APIs (e.g., LogonUser, DuplicateTokenEx) or commands (runas) → spawning of a new process under a differen...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4672, 4634
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=10
>       - ETW:Token - token_analysis: API calls such as DuplicateTokenEx or ImpersonateLoggedOnUser
>       - WinEventLog:Security - EventCode=5136
>     - Mutable Elements
>       - TimeWindow - Correlation time between suspicious API usage, runas, and process creation (e.g., 5–10m).
>       - AllowedServiceAccounts - Whitelist of service accounts permitted to spawn SYSTEM-level processes.
>       - KnownAdminTools - Legitimate administrative utilities that trigger token changes.
>       - ParentProcessAnomalyThreshold - Deviation threshold for PPID mismatches detected via ETW.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0822-analytic-0822|AN0822 - Detects hijacking of an existing thread (OpenThread) through a behavioral chain involving thread suspension (SuspendThread), memory modification (VirtualAllocEx + WriteProcessMe...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=8
>       - etw:Microsoft-Windows-Kernel-Process - API Calls
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TargetProcessList - Sensitive processes that should never be targeted for thread hijack attempts
>       - TimeWindow - Expected delay between SuspendThread and ResumeThread events; tight thresholds reduce evasion
>       - SuspiciousThreadContextRegions - Memory regions or offsets that should not be targeted for SetThreadContext
>       - ParentProcessAnomalyThreshold - Score deviation of the parent/child relationship in a thread injection chain
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0838-analytic-0838|AN0838 - Detect anomalous chains of memory allocation and execution inside the same process (e.g., VirtualAlloc → memcpy → VirtualProtect → CreateThread). Unlike process injection, refle...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - etw:Microsoft-Windows-DotNETRuntime - AssemblyLoad/ModuleLoad (Loader keyword) from Microsoft-Windows-DotNETRuntime
>       - etw:Microsoft-Antimalware-Scan-Interface - Amsi/Script content + API verdicts during in-memory staging
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - ParentProcessWhitelist - Certain processes may legitimately use Assembly.Load(); defenders may whitelist known developer/admin tools.
>       - MemoryRegionPermissions - Detection logic can tune for RWX memory allocations; some legitimate tools may allocate with RW permissions only.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0913-analytic-0913|AN0913 - Detects the presence of executables with high NOP padding, unusually large binary size for their function, and follow-on execution or memory injection from such files, especiall...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - NOPThreshold - High proportion of 0x90 opcodes indicating junk code – tune to suppress noise from some packing tools
>       - ExecutableSizeThreshold - Size range for abnormally large binaries relative to their runtime behavior
>       - TimeWindow - Window between file creation and execution – short intervals may indicate staged payload execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0915-analytic-0915|AN0915 - Identifies Mach-O binaries dropped into temporary directories with abnormally high binary size or padding patterns, followed by privilege escalation, `exec`, or memory mapping o...]]
>     - Log Sources
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_MMAP
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_OPEN
>     - Mutable Elements
>       - TempFilePaths - Track dropped executables in ~/Library/, /tmp/, or /private/tmp/
>       - MachOPaddingThreshold - Define padding size or section entropy anomalies in Mach-O file format
>       - FollowOnPrivilegeEscalation - Detects whether the binary attempts privilege escalation within short execution window
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0919-analytic-0919|AN0919 - Identifies self-modifying executables that exhibit changes in binary hash, entropy, or memory sections during or between executions—often tied to dynamic unpacking or decryption...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - EntropyThreshold - Tune based on expected baseline entropy for executables; higher values may indicate polymorphic packing.
>       - TimeWindow - Correlate rapid process spawn + image load activity suggesting mutation engine usage.
>       - ParentProcessPatterns - Define expected or suspicious parent-child chains (e.g., script runner -> encoded PE)
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0932-analytic-0932|AN0932 - Execution of CMSTP.exe with arguments pointing to suspicious or remote INF/SCT/DLL payloads, optionally followed by outbound network connections to untrusted IPs, process inject...]]
>     - Log Sources
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=12
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - INFPathRegex - Regex for identifying suspicious INF files; adjust to suppress known safe profiles
>       - ExternalIPAllowlist - Domains or IP ranges allowed for CMSTP network connections
>       - COMInterfaceGUIDs - Set of auto-elevated COM interface GUIDs to flag (e.g., CMSTPLUA, CMLUAUTIL)
>       - RegistryKeyAllowlist - Known good registry entries for CMSTP profile registration
>       - TimeWindow - Correlate CMSTP execution with subsequent network activity or process creation within N seconds
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0056-windows-registry-key-creation|Windows Registry Key Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0941-analytic-0941|AN0941 - Detects the use of message-based injection by monitoring for sequences involving FindWindow (EnumWindows or EnumChildWindows), VirtualAllocEx or related API calls, combined with...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=8
>       - WinEventLog:Sysmon - EventCode=1
>       - etw:Microsoft-Windows-Win32k - SendMessage, PostMessage, LVM_*
>     - Mutable Elements
>       - TimeWindow_PostMessage_to_LVM_SORTITEMS - Defines temporal distance between payload copy and execution trigger
>       - TargetWindowClassName - Restrict detection to SysListView32 or similar GUI elements
>       - UserContextAnomalyThreshold - Adjusts detection sensitivity to users sending window messages across session boundaries
>       - InterprocessWindowMessagingFrequency - Raise alert when rate of message-passing to foreign GUI processes exceeds baseline
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0942-analytic-0942|AN0942 - Detects execution of AutoHotKey or AutoIT interpreters or compiled scripts used for unauthorized automation, command execution, or payload delivery, correlated with anomalous pr...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - TimeWindow - Tuning this helps identify automation behavior outside expected user work hours.
>       - ParentProcessName - Used to isolate cases where AHK or AutoIT scripts are spawned by suspicious or unusual processes.
>       - ScriptExtension - Extensions such as .ahk, .au3, or unknown .exe names compiled from these.
>       - ChildProcessCount - Threshold for number of spawned children to detect automation or modular malware behavior.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0948-analytic-0948|AN0948 - Detects anomalous use of macOS XPC services for code execution. Monitors for processes invoking privileged XPC daemons with abnormal parameters, unexpected binaries communicatin...]]
>     - Log Sources
>       - macos:unifiedlog - Unexpected NSXPCConnection calls by non-Apple-signed or abnormal binaries
>       - macos:unifiedlog - execve: Helper tools invoked through XPC executing unexpected binaries
>       - macos:unifiedlog - XPC messages requesting privileged actions from untrusted or unsigned clients
>     - Mutable Elements
>       - AllowedXPCClients - Maintain allowlist of binaries permitted to invoke specific XPC services to minimize false positives.
>       - TimeWindow - Threshold for correlating abnormal XPC requests with subsequent privilege escalation or process creation.
>       - UnsignedBinaryAlertLevel - Adjust sensitivity of alerts for unsigned or non-Apple-signed clients initiating XPC communication.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0048-named-pipe-metadata|Named Pipe Metadata]]
>   - [[kb/mitre/analytics/AN0965-analytic-0965|AN0965 - Detection of clipboard access via OS utilities (e.g., clip.exe, Get-Clipboard) by non-interactive or abnormal parent processes, potentially chained with staging or exfiltration...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - TimeWindow - Defines how far back to look for parent-child relationships and follow-on network activity.
>       - UserContext - Filters based on service vs interactive users to reduce noise.
>       - ParentProcessName - Tunable list of expected/benign clipboard accessors.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1000-analytic-1000|AN1000 - Detects unauthorized Kerberos ticket injection by correlating service ticket (TGS - 4769) requests with absent corresponding account logons (4624) and prior Ticket Granting Tick...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4769
>       - WinEventLog:Security - EventCode=4768
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - TimeWindow - Defines the correlation window between TGT request (4768) and TGS request (4769)
>       - HostContextScope - Adjusts the host scoping for correlation of authentication chains and ticket injection
>       - LSASSAccessAnomalyThreshold - Allows tuning of alerts for ticket injection attempts via LSASS memory access
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0084-active-directory-credential-request|Active Directory Credential Request]]
>   - [[kb/mitre/analytics/AN1030-analytic-1030|AN1030 - A non-privileged or abnormal process attempts to open a handle with full access (0x1F0FFF) to lsass.exe and subsequently invokes memory dump, file creation, or registry modifica...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4673
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - AccessMask - Set to 0x1F0FFF to detect full memory access attempts; can be scoped down to reduce noise.
>       - TimeWindow - Defines time between LSASS access and dump file creation or registry modification (e.g., 5 minutes).
>       - ParentProcessName - Allowlist known legitimate tools (e.g., AV/EDR) accessing lsass.exe.
>       - DumpFilePath - Paths where memory dumps are written, e.g., %TEMP%, C:\Windows\Temp.
>       - CommandLinePattern - Common dumping syntax like rundll32, procdump, comsvcs.dll, Invoke-Mimikatz.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1035-analytic-1035|AN1035 - Detects tampered hardware or firmware via anomalous host status telemetry. Behavioral chain: (1) Pre-OS or firmware components exhibit unexpected version changes, signature fail...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=1166, 7045
>       - WinEventLog:Microsoft-Windows-CodeIntegrity/Operational - Code integrity violations in boot-start drivers or firmware
>       - WinEventLog:Sysmon - EventCode=6
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - BaselineFirmwareVersion - Expected firmware/BIOS version for each hardware model.
>       - BaselineDriverList - Approved boot-start drivers.
>       - IntegrityCheckInterval - Frequency of integrity checks (e.g., daily, weekly).
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0079-driver-load|Driver Load]]
>   - [[kb/mitre/analytics/AN1076-analytic-1076|AN1076 - Detects adversary use of suspended process creation, using the CREATE_SUSPENDED flag via CreateProcess, followed by unmapping the memory of the child process (NtUnmapViewOfSecti...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=8
>       - etw:Microsoft-Windows-Kernel-Process - NtUnmapViewOfSection, VirtualAllocEx, WriteProcessMemory, SetThreadContext, ResumeThread
>     - Mutable Elements
>       - HollowedImageNamePattern - Regex to match common decoy executables used for hollowing (e.g., 'svchost.exe', 'notepad.exe')
>       - TimeWindow_ProcessCreateToResume - Temporal threshold for unmap/write/execute sequence (e.g., within 5–10 seconds)
>       - SuspendedProcessStartFlag - CreateProcess flag used to identify suspended thread creation
>       - MemoryWriteSizeThreshold - Minimum byte size to flag suspicious memory overwrite in hollowed process
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1094-analytic-1094|AN1094 - Detects a multi-event behavior chain involving UAC bypass attempts via known auto-elevated binaries (e.g., eventvwr.exe, sdclt.exe), unauthorized Registry changes to UAC-related...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Security - EventCode=4672
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - TimeWindow - Correlate registry tampering and elevation within a tunable time window (e.g., 30 seconds) to reduce noise from benign admin activity.
>       - ElevatedProcessNameList - Tunable list of suspicious elevated binaries (e.g., sdclt.exe, eventvwr.exe, computerdefaults.exe) known to support UAC bypass.
>       - ParentProcessAnomalyThreshold - Define logic for parent-child mismatch (e.g., non-elevated process spawning auto-elevated one) to flag uncommon elevation paths.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1095-analytic-1095|AN1095 - Detects DLL injection through correlation of memory allocation and writing to remote process memory (e.g., VirtualAllocEx, WriteProcessMemory), followed by remote thread creatio...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=17
>     - Mutable Elements
>       - InjectedDLLSignatureStatus - Whether the DLL is unsigned, untrusted, or loaded from a non-standard path
>       - TimeWindow - Temporal correlation threshold between memory operations and thread creation
>       - TargetProcessList - List of sensitive or high-value processes targeted for injection (e.g., explorer.exe, winlogon.exe)
>       - ParentProcessAnomalyThreshold - Degree of deviation from expected parent-child lineage
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0048-named-pipe-metadata|Named Pipe Metadata]]
>   - [[kb/mitre/analytics/AN1182-analytic-1182|AN1182 - Process execution that probes user activity artifacts (e.g., desktop files, registry history) following recent user login/unlock events.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Security - EventCode=4800, 4801
>     - Mutable Elements
>       - TimeWindow - Window between user unlock and access to user history
>       - UserContext - Focus on non-system accounts doing user activity probing
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1186-analytic-1186|AN1186 - Registry key modifications under IFEO paths (e.g., Debugger value set under Image File Execution Options), especially for security-related or accessibility binaries, followed by...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=12
>     - Mutable Elements
>       - TimeWindow - Time delta for correlating registry modification and debugger-triggered execution
>       - TargetBinary - Specific executables that trigger defenders’ alerts when IFEO values are set
>       - ParentProcessAnomaly - Tunable logic for detecting parent-child anomalies (e.g., non-standard parent processes)
>       - TokenElevationContext - May require tuning based on normal SYSTEM or admin process elevation patterns
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0056-windows-registry-key-creation|Windows Registry Key Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1193-analytic-1193|AN1193 - Processes accessing raw logical drives (e.g., \.\C:) to bypass file system protections or directly manipulate data structures.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - TargetObjectPattern - Regex pattern to detect access to raw disk volumes like `\Device\HarddiskVolume` or `\.\PhysicalDrive*`.
>       - ParentProcess - Tune for known tools/scripts (e.g., powershell.exe, cmd.exe) often used in misuse scenarios.
>       - TimeWindow - Correlate file access and creation across a short time window to avoid false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1198-analytic-1198|AN1198 - Monitors suspicious access to password stores such as LSASS, DPAPI, Windows Credential Manager, or browser credential databases. Detects anomalous process-to-process access (e.g...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TargetProcesses - List of sensitive processes to monitor (e.g., lsass.exe, svchost.exe)
>       - KeywordPatterns - Regex for suspicious command-line arguments such as 'dpapi', 'credman', 'mimikatz'
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1207-analytic-1207|AN1207 - Abuse of mavinject.exe to inject DLLs or import descriptors into another running process. Chain: (1) mavinject.exe starts with /INJECTRUNNING or /HMODULE → (2) mavinject obtains...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TimeWindow - Correlation interval (e.g., 5–10 minutes) linking mavinject start → ProcessAccess → module load/network from the target process.
>       - DLLPathRegex - Patterns for suspicious DLL locations (e.g., %TEMP%, Downloads, UNC shares) to reduce noise from legitimate injections.
>       - TargetProcessAllowList - Common legitimate targets for App-V (if used) to suppress; flag unusual targets like browsers, LSASS, Winlogon, EDR processes.
>       - MinGrantedAccessSet - Set of access rights that imply injection (VM_WRITE, VM_OPERATION, CREATE_THREAD). Tune for your EDR/sysmon formatting.
>       - ParentProcessFilter - Legitimate parents starting mavinject (e.g., App-V services) vs. suspicious parents (Office, script hosts, browsers).
>       - ExternalIPAllowlist - Known enterprise update/CDN ranges to exclude when correlating post-injection network activity.
>       - SignedToUnsignedTransition - Alerting when Microsoft-signed mavinject leads to loading unsigned DLLs in a target process.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1212-analytic-1212|AN1212 - Detects adversary activity aimed at accessing LSA Secrets, including registry key export of HKEY_LOCAL_MACHINE\SECURITY\Policy\Secrets or memory scraping via tools such as Mimik...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - TargetObject - Target registry paths like HKLM\SECURITY\Policy\Secrets or variants can be tuned depending on OS version or registry redirection settings.
>       - ImageLoaded - Module names such as `lsasrv.dll`, `sechost.dll`, or suspicious DLLs loaded by user processes may require tuning for known-good service operations.
>       - AccessMask - Tuning based on whether processes are using specific sensitive access rights (e.g., 0x2 or 0x4).
>       - TimeWindow - Temporal window between registry access and command-line tool execution.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1213-analytic-1213|AN1213 - Detects suspicious custom compression/encryption routines through anomalous script or binary execution that produces high-entropy files without standard archiving utilities. Cor...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - EntropyThreshold - Minimum entropy level that flags suspicious custom archives.
>       - AllowedProcesses - Known business processes performing encryption or compression.
>       - TimeWindow - Correlation timeframe between script execution and file creation.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1220-analytic-1220|AN1220 - Execution of SyncAppvPublishingServer.vbs through wscript.exe with a command-line containing embedded PowerShell, proxying malicious PowerShell execution through a Microsoft-sig...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - CommandLineRegex - Detects embedded PowerShell commands in SyncAppvPublishingServer.vbs invocation, e.g., `{powershell -nop -enc ...}`
>       - ScriptInterpreter - May vary between `wscript.exe`, `cscript.exe`, or called via `cmd.exe`
>       - PowerShellObfuscationScore - Used to detect encoding, obfuscation, or entropy level in embedded PowerShell payloads
>       - TimeWindow - Time delta between VBScript proxy invocation and PowerShell payload execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1253-analytic-1253|AN1253 - A process (often after stealing/creating a token) calls CreateProcessWithTokenW/CreateProcessAsUserW or uses runas to spawn a **new** process whose security context (SID/LogonId...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=10
>       - ETW:ProcThread - api_call: CreateProcessWithTokenW, CreateProcessAsUserW
>       - WinEventLog:Security - EventCode=4672, 4634
>       - WinEventLog:Security - EventCode=5136
>     - Mutable Elements
>       - TimeWindow - Correlation window between API/handle access and the spawned process (default 5–10 minutes).
>       - AllowedImpersonators - Service accounts/binaries legitimately using CreateProcessWithTokenW (e.g., PsExec service, SCCM, backup agents).
>       - IntegrityEscalationDelta - Minimum jump in integrity level (e.g., Medium→System) to flag.
>       - ParentChildUserMismatch - Treat any parent/child SID or LogonId mismatch as suspicious unless on allow-list.
>       - SensitiveTargets - List of processes (e.g., lsass.exe, winlogon.exe, services.exe) whose token access prior to the spawn raises score.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1288-analytic-1288|AN1288 - Execution of Microsoft-signed scripts (e.g., pubprn.vbs, installutil.exe, wscript.exe, cscript.exe) used to proxy execution of untrusted or external binaries. Behavior is detect...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - ParentProcessName - Environment-specific paths to script interpreters like wscript.exe, cscript.exe, pubprn.vbs, or installutil.exe.
>       - TimeWindow - Time delta between signed script execution and suspicious child process creation.
>       - ChildCommandLineRegex - Regex pattern used to detect malicious payload execution (e.g., download cradle, PowerShell decode).
>       - SignedToUnsignedTransition - Indicates whether the parent is signed by Microsoft but child is unsigned or unknown.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1289-analytic-1289|AN1289 - Detects thread local storage (TLS) callback injection by monitoring memory modifications to PE headers and TLS directory structures during or after process hollowing events, fol...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=8
>       - EDR:memory - MemoryWriteToExecutable
>     - Mutable Elements
>       - TargetProcessFilter - Subset of processes whose TLS callbacks should not change post-load (e.g., explorer.exe, lsass.exe)
>       - TimeWindowBetweenLoadAndTLSModification - Acceptable delay between image load and memory tampering in .tls or .data sections
>       - AnomalousThreadStartThreshold - Number of threads executing prior to main entry point that is considered suspicious
>       - PayloadEntropyThreshold - Optional threshold to distinguish injected shellcode from benign memory writes
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1305-analytic-1305|AN1305 - Windows-specific environmental keying behavioral chain: (1) Rapid system information discovery through multiple techniques (WMI queries, registry enumeration, network share disc...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=25
>       - WinEventLog:WMI - EventCode=5857, 5858, 5860, 5861
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - DiscoveryTimeWindow - Time window for correlating multiple discovery activities as part of environmental assessment - adjust based on observed attack patterns and system performance (default: 300 seconds)
>       - CriticalDiscoveryThreshold - Minimum number of distinct discovery techniques within time window to trigger detection - tune based on environment's normal administrative activity levels
>       - TargetSpecificArtifacts - Organization-specific environmental elements that adversaries might target (domain names, network shares, specific hostnames, software versions)
>       - CryptographicIndicatorPatterns - Process names, command lines, and API calls indicating potential decryption operations - customize based on observed cryptographic tool usage in environment
>       - LegitimateAdminAccounts - User accounts authorized to perform extensive system discovery - maintain current list to reduce false positives from legitimate administrative activities
>       - BusinessHoursBaseline - Normal business hours for risk scoring adjustment - discovery activities outside these hours receive higher risk scores
>       - WMIQueryComplexityThreshold - Complexity metric for WMI queries to identify sophisticated environmental assessment versus simple system checks
>     - Data Components
>       - [[kb/mitre/data-components/DC0008-wmi-creation|WMI Creation]]
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1324-analytic-1324|AN1324 - Detection of token duplication and impersonation attempts by correlating suspicious command-line executions (e.g., runas) with API calls to DuplicateToken, DuplicateTokenEx, Imp...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=10
>       - ETW:Token - api_call: DuplicateTokenEx, ImpersonateLoggedOnUser, SetThreadToken
>     - Mutable Elements
>       - AllowedSystemProcesses - Whitelist of known processes that legitimately duplicate tokens (e.g., services.exe).
>       - TimeWindow - Time interval between API call and subsequent impersonated process (e.g., 5m).
>       - UserContextFilter - Filter for service accounts or known administrative accounts that perform legitimate impersonation.
>       - ParentProcessAnomalyThreshold - Threshold for parent-child process lineage anomalies indicating token theft.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1353-analytic-1353|AN1353 - Suspicious enumeration of attached peripherals via WMI, PowerShell, or low-level API calls potentially chained with removable device interactions.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - CommandLineRegex - Regex patterns for device enumeration utilities (e.g., 'Get-PnpDevice', 'wmic path Win32_USBController')
>       - TimeWindow - Time threshold for grouping device discovery with follow-on access or manipulation
>       - UserContext - Filter privileged or service accounts known to legitimately execute enumeration scripts
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1357-analytic-1357|AN1357 - Detects anomalous use of COM, DDE, or named pipes for execution. Correlates creation or access of IPC mechanisms (e.g., named pipes, COM objects) with unusual parent-child proce...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=17
>     - Mutable Elements
>       - PipeNamePattern - Environment-specific pipe names used legitimately vs anomalous (e.g., \\.\pipe\svcctl).
>       - AllowedParentChildPairs - Expected parent-child process lineage to minimize false positives (e.g., explorer.exe spawning outlook.exe).
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0048-named-pipe-metadata|Named Pipe Metadata]]
>   - [[kb/mitre/analytics/AN1359-analytic-1359|AN1359 - Detects anomalous use of Mach ports, Apple Events, or XPC services for inter-process execution or code injection. Focuses on unexpected processes attempting to send privileged A...]]
>     - Log Sources
>       - macos:unifiedlog - Unusual Mach port registration or access attempts between unrelated processes
>       - macos:osquery - exec: Unexpected execution of osascript or AppleScript targeting sensitive apps
>     - Mutable Elements
>       - AllowedAppleEventTargets - Whitelisted app-to-app Apple Event communications (e.g., Finder automation).
>       - MachPortBaseline - Baseline of Mach ports and XPC services normally used in the environment.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1398-analytic-1398|AN1398 - Adversary gains high integrity or special privileges (e.g., SeDebugPrivilege), locates a running browser process, opens it with write/inject rights, and modifies it (e.g., Creat...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4672
>       - WinEventLog:Security - EventCode=4673
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=8
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - BrowserList - Set of monitored browsers (chrome.exe, msedge.exe, firefox.exe, iexplore.exe). Adjust per fleet.
>       - AccessMaskSet - Access rights implying injection (e.g., 0x1FFFFF, 0x1F3FF, VM_WRITE, VM_OPERATION, CREATE_THREAD). Tune by EDR mapping.
>       - SignerAllowList - Allowed module signers within browser processes (e.g., Microsoft, Google). Helps flag unsigned/unknown ImageLoad into browsers.
>       - InternalCIDR - Enterprise internal ranges or DNS suffixes to identify intranet pivoting via the browser.
>       - TimeWindow - Correlation interval (e.g., 10–20 minutes) linking privilege gain → access → modification → network usage.
>       - ParentAllowList - Legitimate tools that may automate browsers (e.g., Selenium drivers). Reduce FPs by allowlisting.
>       - UserContext - Scope analytics to high-value users, admin workstations, or servers where browsers shouldn’t be automated.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1399-analytic-1399|AN1399 - Detects process injection by correlating memory manipulation API calls (e.g., VirtualAllocEx, WriteProcessMemory), suspicious thread creation (e.g., CreateRemoteThread), and unu...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - etw:Microsoft-Windows-Kernel-Process - API calls
>     - Mutable Elements
>       - AccessMask - Specific access rights used during process handle acquisition, e.g., PROCESS_VM_WRITE
>       - TimeWindow - Time correlation window between API calls and thread creation events
>       - InjectedProcessList - Known high-value targets often abused for injection (e.g., lsass.exe, explorer.exe)
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1401-analytic-1401|AN1401 - Detects memory-based injection by monitoring `task_for_pid`, `mach_vm_write`, and dylib injection patterns through `DYLD_INSERT_LIBRARIES` or manual memory mapping.]]
>     - Log Sources
>       - macos:unifiedlog - subsystem=com.apple.security, library=libsystem_kernel.dylib
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC, ES_EVENT_TYPE_NOTIFY_MMAP
>       - macos:syslog - DYLD_INSERT_LIBRARIES anomalies
>     - Mutable Elements
>       - TargetProcessSignature - Expected signing identity or origin of process being injected
>       - MachSyscallContext - Observed syscall combinations (e.g., task_for_pid followed by vm_write)
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1402-analytic-1402|AN1402 - Detects suspicious access to browser session cookie storage (e.g., Chrome’s `Cookies` SQLite DB) or memory reads of browser processes. Anomalous injection or memory dump utiliti...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=2
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - TargetProcessList - Monitored browsers (e.g., chrome.exe, firefox.exe)
>       - AccessToolList - Suspicious tools used for injection or memory access (e.g., mimikatz, procdump)
>       - TargetCookiePaths - Locations of cookie stores like `AppData\Local\Google\Chrome\User Data\Default\Cookies`
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1403-analytic-1403|AN1403 - Detects access to known browser cookie files (e.g., `~/.mozilla/firefox/*.default/cookies.sqlite`, `~/.config/google-chrome/`) and suspicious reads of browser memory via `/proc/...]]
>     - Log Sources
>       - auditd:SYSCALL - open or read to browser cookie storage
>       - auditd:SYSCALL - ptrace syscall or access to /proc/*/mem
>     - Mutable Elements
>       - CookieFilePatterns - Regex paths to known browser cookie locations
>       - TimeWindow - Correlated time range between cookie read and web upload or process injection
>       - BrowserProcPatterns - Expected names for browser processes being accessed
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1404-analytic-1404|AN1404 - Detects unauthorized access to browser cookie paths (e.g., `~/Library/Application Support/Google/Chrome/Default/Cookies`) or `task_for_pid`/`vm_read` calls to Safari/Chrome memo...]]
>     - Log Sources
>       - macos:unifiedlog - vm_read, task_for_pid, or file open to cookie databases
>       - fs:fsusage - file open for known browser cookie paths
>     - Mutable Elements
>       - TargetBrowserList - List of processes considered web browsers on macOS
>       - BrowserCookiePathList - Cookie database paths specific to each browser
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1417-analytic-1417|AN1417 - Detects adversary behavior accessing Windows cached domain credential files using tools like Mimikatz, reg.exe, or PowerShell, often combined with registry exports or LSASS memo...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - TargetFilename - Location of cached credential files may vary with OS version or custom registry hive exports.
>       - CommandLine - Patterns for reg save, secretsdump, or PowerShell dumping tools may be tuned to org-specific tooling.
>       - TimeWindow - Temporal correlation window between process execution and registry/file access.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1418-analytic-1418|AN1418 - Detects access to SSSD or Quest VAS cached credential databases using tdbdump or other file access patterns, requiring sudo/root access.]]
>     - Log Sources
>       - auditd:SYSCALL - file
>       - auditd:EXECVE - EXECVE
>       - linux:osquery - process_events
>     - Mutable Elements
>       - filepath - SSSD and Quest cache paths differ by deployment and OS variant.
>       - CommandLine - Tunable to capture specific tools (e.g., tdbdump, cat) or scripts accessing cache files.
>       - TimeWindow - Time between elevation and file access can be adjusted to account for legitimate system behavior.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1420-analytic-1420|AN1420 - Detects escalation via vulnerable setuid binaries or kernel modules, often chained with unusual access to /proc/kallsyms or /dev/kmem.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - ACCESS
>       - auditd:SYSCALL - dmesg
>     - Mutable Elements
>       - SetUIDBinaryList - Legitimate SUID binaries vary across distributions; false positives may arise.
>       - TimeWindow - Allows chaining kernel module load with privilege spike or privilege-sensitive process activity.
>       - EffectiveUIDThreshold - Default is uid=0, but environments may vary with containerized root-like accounts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1443-analytic-1443|AN1443 - Detects anomalous Kerberos activity such as forged or stolen tickets by correlating malformed fields in logon events, RC4-encrypted TGTs, or TGS requests without corresponding T...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4672, 4634
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - TicketLifetimeThreshold - Threshold for Kerberos TGT lifetimes deviating from domain defaults.
>       - EncryptionTypes - Monitor for downgraded encryption types (e.g., RC4) in Kerberos tickets.
>       - ProcessAllowlist - List of expected processes accessing LSASS; deviations may be suspicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1465-analytic-1465|AN1465 - Unusual or suspicious processes loading critical native API DLLs (e.g., ntdll.dll, kernel32.dll) followed by direct syscall behavior, memory manipulation, or hollowing.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - DllName - May tune DLL filters to focus on low-level API providers (e.g., ntdll.dll)
>       - Image - Tune for expected parent processes (e.g., explorer.exe, winlogon.exe)
>       - TargetProcess - Scope to suspicious targets like LSASS, csrss, etc.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1466-analytic-1466|AN1466 - Userland processes invoking syscall-heavy libraries (libc, glibc) followed by fork, mmap, or ptrace behavior commonly associated with code injection or memory manipulation.]]
>     - Log Sources
>       - auditd:SYSCALL - execve, fork, mmap, ptrace
>       - auditd:SYSCALL - module load or memory map path
>     - Mutable Elements
>       - SyscallType - Filter for fork, mmap, ptrace based on context
>       - ProcessName - Whitelist known daemon and scheduled task patterns
>       - MAPS Path - Tune suspicious memory map regions (e.g., /tmp/.evilshmem)
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1501-analytic-1501|AN1501 - Detects adversary abuse of Transactional NTFS (TxF) and undocumented process loading mechanisms (e.g., NtCreateProcessEx) to create a hollowed process from an uncommitted, malic...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=11
>       - etw:Microsoft-Windows-Kernel-Process - CreateTransaction, CreateFileTransacted, RollbackTransaction, NtCreateProcessEx, NtCreateThreadEx
>     - Mutable Elements
>       - TransactionExecutableNamePattern - Pattern of legitimate executables often used as doppelgänging targets (e.g., svchost.exe, calc.exe)
>       - TimeWindow_TransactionToExecution - Time delta between TxF rollback and thread creation in hollowed process
>       - ThreadStartEntropyThreshold - Entropy level of thread start address in memory used to detect obfuscated shellcode
>       - TxF API Call Frequency Threshold - Limit on CreateTransaction + RollbackTransaction sequences per process
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1535-analytic-1535|AN1535 - MSBuild.exe is invoked outside expected developer/build contexts or with anomalous arguments (e.g., non-canonical paths, remote shares, Base64/obfuscated property values). Withi...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=8
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Microsoft-Windows-CodeIntegrity/Operational - Unsigned/invalid signature modules or images loaded by msbuild.exe or its children
>       - EDR:AMSI - Malicious inline C#/script blobs embedded in MSBuild projects if intercepted by AMSI-aware loaders (rare but possible via chained LOLBins)
>     - Mutable Elements
>       - TimeWindow - Correlation window between msbuild.exe start, payload write, suspicious child spawn, and network (e.g., 0–30 minutes).
>       - DeveloperHosts - Tag/allowlist known developer or CI/CD hosts to reduce noise.
>       - SuspiciousChildList - High-risk children (powershell.exe, rundll32.exe, regsvr32.exe, cmd.exe, wscript.exe, mshta.exe) spawned by msbuild.exe.
>       - RarePathRegex - Regex of user-writable or atypical paths (e.g., %TEMP%, %APPDATA%, OneDrive sync dirs) used to drop payloads.
>       - UnsignedOrInvalidSignatureOnly - Tighten alerting to cases with invalid or missing signatures on modules/children.
>       - NetworkReputationThreshold - Minimum rarity/risk score for external destinations to alert.
>       - BehaviorRiskScoreThreshold - Numeric threshold for fused, scored correlation (e.g., ≥70/100 triggers an alert).
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1593-analytic-1593|AN1593 - Unexpected modification of the KernelCallbackTable in a process’s PEB followed by invocation of modified callback functions (e.g., fnCOPYDATA) through Windows messages. Defender...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=1
>       - etw:Microsoft-Windows-Kernel-Process - WriteProcessMemory: WriteProcessMemory targeting regions containing KernelCallbackTable addresses
>     - Mutable Elements
>       - MonitoredProcesses - GUI applications (e.g., explorer.exe, notepad.exe) where KernelCallbackTable abuse is more likely.
>       - CallbackFunctions - Specific callback functions (e.g., fnCOPYDATA, fnDWORD) expected to remain stable.
>       - TimeWindow - Correlation interval between WriteProcessMemory calls and execution of modified callback functions.
>       - AccessMaskThresholds - Access rights values that should be flagged when targeting GUI processes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1598-analytic-1598|AN1598 - Detects registration of new or modified network provider DLLs via registry changes, anomalous file creation of DLLs in system directories, and suspicious process activity (mpnot...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - MonitoredRegistryKeys - Specific registry keys to monitor for DLL registration (e.g., NetworkProvider Order).
>       - SuspiciousDLLPaths - Directories or file name patterns outside of normal system DLL locations.
>       - TimeWindow - Window correlating registry modification, DLL creation, and subsequent logon activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1631-analytic-1631|AN1631 - Monitoring adversary access to sensitive process memory via the /proc filesystem to extract credential material, often involving multi-step access to /proc/[pid]/mem or /proc/[p...]]
>     - Log Sources
>       - auditd:SYSCALL - open, read
>       - auditd:SYSCALL - write
>       - auditd:SYSCALL - ptrace or process_vm_readv
>       - linux:Sysmon - EventCode=1
>     - Mutable Elements
>       - AccessedFilePath - Monitored paths such as /proc/[pid]/mem or /proc/[pid]/maps may need to be scoped based on environment
>       - ProcessName - Command-line or binary names associated with credential scraping tools may vary
>       - UserContext - Elevated user or unexpected user context accessing other process memory may indicate malicious activity
>       - TimeWindow - Correlating memory access with process creation or ptrace activity within a specific time range
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1641-analytic-1641|AN1641 - Detection of suspicious access to password manager processes (KeePass, 1Password, LastPass, Bitwarden) through abnormal process injection, memory reads, or command-line usage of...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=15
>     - Mutable Elements
>       - PasswordManagerBinaries - List of monitored binaries and file formats for password managers in use (e.g., KeePass, 1Password, Bitwarden, LastPass).
>       - TimeWindow - Window to correlate process creation, API access, and file reads indicative of credential extraction.
>       - UserContext - Filter for administrative accounts vs. expected users of password managers.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN1642-analytic-1642|AN1642 - Suspicious access to password manager vaults (KeePassXC, gnome-keyring, pass) via memory scraping or unauthorized file reads. Detects unusual command execution involving gdb/str...]]
>     - Log Sources
>       - auditd:SYSCALL - open/read on ~/.local/share/keepassxc/* OR ~/.password-store/*
>       - auditd:SYSCALL - ptrace
>     - Mutable Elements
>       - VaultFilePaths - Linux paths to monitor for vault database files (KeePassXC, pass, gnome-keyring).
>       - TimeWindow - Correlation interval to detect multiple suspicious access events.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1643-analytic-1643|AN1643 - Detection of password manager database access (1Password .opvault, LastPass caches, KeePass .kdbx) outside expected parent processes. Identifies memory scraping attempts via sus...]]
>     - Log Sources
>       - macos:unifiedlog - security OR injection attempts into 1Password OR LastPass
>       - macos:unifiedlog - *.opvault OR *.ldb OR *.kdbx
>       - macos:osquery - unexpected memory inspection
>     - Mutable Elements
>       - VaultFileExtensions - Password manager file extensions (.opvault, .kdbx, .ldb) to monitor for anomalous access.
>       - ParentProcessWhitelist - Expected parent processes that normally access password manager files, for filtering false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - WinEventLog:Sysmon - EventCode=10
> - linux:osquery - Process State
> - auditd:SYSCALL - ptrace attach
> - macos:unifiedlog - ptrace or task_for_pid
> - macos:osquery - process_open
> - auditd:SYSCALL - High frequency of accept(), read(), or SSL_read() syscalls tied to nginx/apache processes
> - Apple TCC Logs - Microphone Access Events
> - auditd:SYSCALL - ptrace
> - linux:syslog - syscalls (open, read, ioctl) on /dev/input or /proc/*/fd/*
> - WinEventLog:Sysmon - EventCode=25
> - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_OPEN
> - macos:unifiedlog - Unexpected NSXPCConnection calls by non-Apple-signed or abnormal binaries
> - WinEventLog:Security - EventCode=4663, 4670, 4656
> - macos:unifiedlog - Unusual Mach port registration or access attempts between unrelated processes
> - macos:unifiedlog - subsystem=com.apple.security, library=libsystem_kernel.dylib
> - auditd:SYSCALL - ptrace syscall or access to /proc/*/mem
> - macos:unifiedlog - vm_read, task_for_pid, or file open to cookie databases
> - linux:osquery - process_events
> - auditd:SYSCALL - ACCESS
> - auditd:SYSCALL - execve, fork, mmap, ptrace
> - auditd:SYSCALL - ptrace or process_vm_readv
> - macos:osquery - unexpected memory inspection
> - iOS:unifiedlog - Code signing validation events referencing newly written local Mach-O/bundle prior to exec or dlopen
> - android:logcat - Runtime grant or manifest presence for MANAGE_EXTERNAL_STORAGE/READ_EXTERNAL_STORAGE/READ_MEDIA_*; legacy external storage mode detection
> - iOS:unifiedlog - Privacy (TCC) prompts/grants for Photos/Files or access changes indicating new visibility into user/app data
> - android:logcat - Activity/Process state change (mFocusedApp, onResume/onPause) identifying <pkg> as foreground
> - iOS:unifiedlog - Foreground/background transition for <bundle_id> to contextualize access timing
> - android:logcat - Grant/activation of BIND_ACCESSIBILITY_SERVICE, BIND_INPUT_METHOD, SYSTEM_ALERT_WINDOW, POST_NOTIFICATIONS for <pkg>
> - iOS:unifiedlog - Keyboard extension Full Access change; privacy grant touching input/keyboard categories for <bundle_id>
> - android:logcat - Grant/enablement for BIND_ACCESSIBILITY_SERVICE or BIND_INPUT_METHOD for <pkg>
> - iOS:unifiedlog - Keyboard extension Full Access change or related privacy grant for <bundle_id>
> - android:logcat - Grant/enablement of SYSTEM_ALERT_WINDOW, BIND_ACCESSIBILITY_SERVICE, POST_NOTIFICATIONS for <pkg>
> - iOS:unifiedlog - Scene/foreground transitions for <bundle_id> to contextualize timing
> - android:logcat - Reads/queries ops for PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, BIND_DEVICE_ADMIN, BIND_VPN_SERVICE
> - EDR:telemetry - Sustained or high-frequency location sensor access, including background location usage
>
> **References:**
> - https://attack.mitre.org/data-components/DC0035
