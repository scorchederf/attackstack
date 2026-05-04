---
aliases:
  - "DC0034"
  - "Process Metadata"
canonical_id: "mitre:data_component:DC0034"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0034"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0034"
generated: true
generated_at: "2026-05-04T11:23:39.013318+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0034-process-metadata.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.272Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0034"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "None"
    name: "Process"
  -
    channel: "subsystem=com.apple.process"
    name: "macos:unifiedlog"
  -
    channel: "CodeIntegrity/WDAC events indicating unsigned/invalid DLL loads"
    name: "WinEventLog:Microsoft-Windows-CodeIntegrity/Operational"
  -
    channel: "sudo or service accounts invoking loaders with suspicious env vars"
    name: "linux:syslog"
  -
    channel: "Process Context"
    name: "macos:osquery"
  -
    channel: "user session"
    name: "esxi:auth"
  -
    channel: "Admin activity"
    name: "networkdevice:syslog"
  -
    channel: "execve call for sudo where euid != uid"
    name: "auditd:SYSCALL"
  -
    channel: "subsystem=com.apple.TCC"
    name: "macos:unifiedlog"
  -
    channel: "exec of binary with setuid/setgid and EUID != UID"
    name: "macos:unifiedlog"
  -
    channel: "process"
    name: "macos:unifiedlog"
  -
    channel: "Use of fork/exec with DISPLAY unset or redirected"
    name: "auditd:SYSCALL"
  -
    channel: "Process lineage and API usage enrichment (GetSystemTime, GetTimeZoneInformation, NtQuerySystemTime)"
    name: "EDR:Telemetry"
  -
    channel: "/var/log/hostd.log API calls reading/altering time/ntp settings"
    name: "esxi:hostd"
  -
    channel: "execve, prctl, or ptrace activity affecting process memory or command-line arguments"
    name: "auditd:SYSCALL"
  -
    channel: "Cross-reference argv[0] with actual executable path and parent process metadata"
    name: "linux:osquery"
  -
    channel: "AppLocker audit/blocks showing developer utilities executing scripts/binaries outside policy"
    name: "WinEventLog:AppLocker"
  -
    channel: "Correlation of signer info, parent-child lineage, rare invocation context (user host role), and API surfaces (CreateProcess*, LoadLibrary*)"
    name: "EDR:hunting"
  -
    channel: "ETW telemetry indicating ClickOnce deployment (dfsvc.exe) launching payloads"
    name: "WinEventLog:Microsoft-Windows-Security-Mitigations/KernelMode"
  -
    channel: "provider: Event Tracing for Windows (ETW) events associated with ClickOnce deployment (dfsvc.exe activity)"
    name: "etw:Microsoft-Windows-ClickOnce"
  -
    channel: "Process session start/stop events for camera pipeline by unexpected executables"
    name: "WinEventLog:Microsoft-Windows-Windows Camera Frame Server/Operational"
  -
    channel: "select: path LIKE '/dev/video%'"
    name: "linux:osquery"
  -
    channel: "state=attached/debugged"
    name: "linux:osquery"
  -
    channel: "Code Execution & Entitlement Access"
    name: "macos:unifiedlog"
  -
    channel: "Process opening SSH_AUTH_SOCK or /tmp/ssh-* socket not owned by same UID"
    name: "macos:unifiedlog"
  -
    channel: "code signature/memory protection"
    name: "macos:unifiedlog"
  -
    channel: "execve with UID ≠ EUID"
    name: "auditd:SYSCALL"
  -
    channel: "execve with escalated privileges"
    name: "auditd:SYSCALL"
  -
    channel: "cross-account or unexpected assume role"
    name: "AWS:CloudTrail"
  -
    channel: "log collect from launchd and process start"
    name: "macos:unifiedlog"
  -
    channel: "Docker or containerd image pulls and process executions"
    name: "containerd:events"
  -
    channel: "Kernel or daemon warnings of downgraded TLS or cryptographic settings"
    name: "linux:syslog"
  -
    channel: "Modifications or writes to EFI system partition for downgraded bootloaders"
    name: "macos:unifiedlog"
  -
    channel: "non-shell process tree accessing bash history"
    name: "macos:unifiedlog"
  -
    channel: "process metadata mismatch between /proc and runtime attributes"
    name: "linux:osquery"
  -
    channel: "process environment variables containing LD_PRELOAD"
    name: "linux:osquery"
  -
    channel: "EventCode=400, 403"
    name: "WinEventLog:PowerShell"
  -
    channel: "Process Execution + Hash"
    name: "macos:osquery"
  -
    channel: "process_start: EventHeader.ProcessId true parent vs reported PPID mismatch"
    name: "etw:Microsoft-Windows-Kernel-Process"
  -
    channel: "ES_EVENT_TYPE_NOTIFY_EXEC, ES_EVENT_TYPE_NOTIFY_MMAP"
    name: "macos:endpointsecurity"
  -
    channel: "Unsigned/invalid signature modules or images loaded by msbuild.exe or its children"
    name: "WinEventLog:Microsoft-Windows-CodeIntegrity/Operational"
  -
    channel: "WDAC policy audit/block affecting msbuild.exe spawned payloads"
    name: "WinEventLog:Microsoft-Windows-DeviceGuard/Operational"
  -
    channel: "Smart App Control decisions (audit/block) for msbuild.exe-launched executables"
    name: "WinEventLog:Microsoft-Windows-SmartAppControl/Operational"
  -
    channel: "Unsigned or untrusted modules loaded during JamPlus.exe runtime"
    name: "WinEventLog:Microsoft-Windows-CodeIntegrity/Operational"
  -
    channel: "Crash or abnormal termination of security agent or system extension host"
    name: "macos:unifiedlog"
mitre_mitigations: []
mitre_modified: "2026-04-16T17:01:33.771Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--ee575f4a-2d4f-48f6-b18b-89067760adc1"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0034"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0013"
  - "mitre:analytic:AN0052"
  - "mitre:analytic:AN0053"
  - "mitre:analytic:AN0097"
  - "mitre:analytic:AN0098"
  - "mitre:analytic:AN0099"
  - "mitre:analytic:AN0142"
  - "mitre:analytic:AN0245"
  - "mitre:analytic:AN0284"
  - "mitre:analytic:AN0308"
  - "mitre:analytic:AN0357"
  - "mitre:analytic:AN0361"
  - "mitre:analytic:AN0430"
  - "mitre:analytic:AN0433"
  - "mitre:analytic:AN0466"
  - "mitre:analytic:AN0488"
  - "mitre:analytic:AN0550"
  - "mitre:analytic:AN0568"
  - "mitre:analytic:AN0569"
  - "mitre:analytic:AN0579"
  - "mitre:analytic:AN0650"
  - "mitre:analytic:AN0711"
  - "mitre:analytic:AN0921"
  - "mitre:analytic:AN0976"
  - "mitre:analytic:AN0977"
  - "mitre:analytic:AN0979"
  - "mitre:analytic:AN0985"
  - "mitre:analytic:AN0986"
  - "mitre:analytic:AN0996"
  - "mitre:analytic:AN0997"
  - "mitre:analytic:AN1086"
  - "mitre:analytic:AN1196"
  - "mitre:analytic:AN1209"
  - "mitre:analytic:AN1252"
  - "mitre:analytic:AN1296"
  - "mitre:analytic:AN1351"
  - "mitre:analytic:AN1401"
  - "mitre:analytic:AN1535"
  - "mitre:analytic:AN1610"
  - "mitre:analytic:AN2040"
  - "mitre:data_component:DC0034"
related_mitre_ids:
  - "DC0034"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T11:23:30.103481+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0034"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Process Metadata"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.1"
ws_path: "ws/mitre/data-components/DC0034-process-metadata.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Contextual data about a running process, which may include information such as environment variables, image name, user/owner, etc.

![[ws/mitre/data-components/DC0034-process-metadata]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0013-analytic-0013|AN0013 - Execution of renamed or relocated native macOS utilities with uncommon names or non-default paths (e.g., renamed `osascript`, `bash`, or `curl`).]]
>     - Log Sources
>       - macos:unifiedlog - subsystem=com.apple.process
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>       - fs:fileevents - /var/log/quarantine.log
>     - Mutable Elements
>       - PathDeviation - Path deviation from expected directory (e.g., /usr/bin/ vs /tmp/)
>       - BinaryHashReputation - Enable tuning based on hash matching known signed versions vs suspicious clones
>       - UserRole - Scope detections based on non-admin users using admin-level tools
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0052-analytic-0052|AN0052 - A process (often LOLBin or user-launched program) loads a DLL from a user-writable/UNC/Temp path or unsigned/invalid signer. Within a short window the DLL is (a) newly written t...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Microsoft-Windows-CodeIntegrity/Operational - CodeIntegrity/WDAC events indicating unsigned/invalid DLL loads
>     - Mutable Elements
>       - TimeWindow - Correlation window between file write → module load → network (e.g., 0–20 minutes).
>       - SuspiciousPathRegex - Regex for user-writable/UNC/temp paths to flag (e.g., %TEMP%, %APPDATA%, \\*\share\).
>       - UnsignedOnly - Alert only when SignatureStatus != Valid to reduce noise.
>       - RareSignerThreshold - Frequency threshold for unseen/rare signers in last N days.
>       - MinFileSizeKB - Ignore tiny DLL stubs to cut noise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0053-analytic-0053|AN0053 - A process loads a shared object (.so) via dlopen/LD_PRELOAD/open from non-standard or temporary locations (e.g., /tmp, /dev/shm), especially shortly after that .so is written or...]]
>     - Log Sources
>       - auditd:SYSCALL - openat/read/mmap: Open/mmap .so files from non-standard paths
>       - auditd:EXECVE - execve: Processes launched with LD_PRELOAD/LD_LIBRARY_PATH pointing to non-system dirs
>       - linux:syslog - sudo or service accounts invoking loaders with suspicious env vars
>       - NSM:Flow - http/file-xfer: Inbound/outbound transfer of ELF shared objects
>     - Mutable Elements
>       - SuspiciousDirs - (/tmp, /dev/shm, /var/tmp, user home dirs) – adjust to your environment.
>       - TimeWindow - Correlate write/fetch of .so to its load (e.g., 0–30 minutes).
>       - EnvVarWatchlist - LD_PRELOAD, LD_LIBRARY_PATH, LD_AUDIT.
>       - AllowedSigning/HashList - Known-good signed or hashed shared objects.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0097-analytic-0097|AN0097 - Monitors execution of ps, top, or launchctl with unusual parent processes or from terminal scripts. Also detects AppleScript-based process listing or `system_profiler SPApplicat...]]
>     - Log Sources
>       - macos:unifiedlog - process launch
>       - macos:osquery - Process Context
>     - Mutable Elements
>       - ParentApp - Tunable to detect discovery from non-UI tools or script-based execution (osascript, zsh, cron)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>   - [[kb/mitre/analytics/AN0098-analytic-0098|AN0098 - Detects process enumeration using `esxcli system process list` or `ps` on ESXi shell or via unauthorized SSH sessions. Correlates with interactive sessions and abnormal user roles.]]
>     - Log Sources
>       - esxi:shell - interactive shell
>       - esxi:auth - user session
>     - Mutable Elements
>       - User - Admins are expected to run these commands—flag if non-admin or unknown users do
>     - Data Components
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0099-analytic-0099|AN0099 - Monitors CLI-based execution of `show process` or equivalent on routers/switches. Correlates unusual device access, unauthorized roles, or config mode changes.]]
>     - Log Sources
>       - networkdevice:cli - CLI command
>       - networkdevice:syslog - Admin activity
>     - Mutable Elements
>       - Username - Tunable based on authorized operators for network infrastructure
>       - CommandString - Pattern match or regex scope for discovery commands
>     - Data Components
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0142-analytic-0142|AN0142 - Correlate command executions involving 'sudo' with elevated effective user ID (euid=0), especially when tty_tickets is disabled or timestamp_timeout is actively abused.]]
>     - Log Sources
>       - auditd:SYSCALL - execve call for sudo where euid != uid
>       - auditd:SYSCALL - execve call for modification of /etc/sudoers or writing to /var/db/sudo
>     - Mutable Elements
>       - timestamp_timeout_threshold - Tune the valid sudo session duration to reduce false positives
>       - command_allowlist - Filter benign sudo usage (e.g., approved admin scripts)
>     - Data Components
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0245-analytic-0245|AN0245 - Detects unauthorized TCC access or use of Quartz Event Services (CGEventTapCreate) or IOHID for event tap installation within unexpected processes.]]
>     - Log Sources
>       - macos:unifiedlog - subsystem=com.apple.TCC
>       - macos:osquery - process_events OR launchd
>     - Mutable Elements
>       - Service - com.apple.inputmonitoring, com.apple.accessibility, etc.
>       - ExecutablePath - Tunable to exclude trusted endpoint monitoring tools
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>   - [[kb/mitre/analytics/AN0284-analytic-0284|AN0284 - Monitors for TCC-bypassing or unauthorized access to input services like IOHIDSystem or Quartz Event Services used in keylogging or screen monitoring.]]
>     - Log Sources
>       - macos:unifiedlog - subsystem=com.apple.TCC
>       - macos:osquery - launchd or process_events
>     - Mutable Elements
>       - Service - com.apple.accessibility, com.apple.quartz, etc. depending on the API path used
>       - ParentProcess - Unusual parent/child pairings can indicate malicious injection
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>   - [[kb/mitre/analytics/AN0308-analytic-0308|AN0308 - Observation of chmod commands setting setuid/setgid bits, paired with launch of binaries under elevated execution context (e.g., root-owned binaries launched by unprivileged use...]]
>     - Log Sources
>       - macos:unifiedlog - chmod command with arguments including '+s', 'u+s', or numeric values 4000–6777
>       - macos:unifiedlog - exec of binary with setuid/setgid and EUID != UID
>     - Mutable Elements
>       - UserContext - Monitor execution chains where UID != EUID or child process inherits root without known sudo context
>       - ExecutionPath - Focus on binaries in user-writable locations or abnormal directories
>       - ChmodPattern - Tailor detection to chmod commands that imply privilege elevation via numeric mode or symbolic mode
>     - Data Components
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0357-analytic-0357|AN0357 - Adversary creates disguised launch daemons or apps with misleading names and bundle metadata (e.g., Info.plist values inconsistent with binary path or icon). Launch is correlate...]]
>     - Log Sources
>       - macos:unifiedlog - process
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>       - fs:fileevents - /var/log/install.log
>     - Mutable Elements
>       - InfoPlistDiscrepancy - Mismatch between bundle metadata and file system path/name
>       - LaunchAgentPath - Unusual LaunchDaemon/LaunchAgent paths can be tuned per org
>       - ExecutionTrigger - Window between install and first execution (e.g., at user login)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0361-analytic-0361|AN0361 - Suspicious invocation of GUI utilities or scripts with suppressed or redirected windowing options. Defender view: detection of X11 or Wayland calls to spawn windows that do not...]]
>     - Log Sources
>       - auditd:EXECVE - Execution of GUI-related binaries with suppressed window/display flags
>       - auditd:SYSCALL - Use of fork/exec with DISPLAY unset or redirected
>     - Mutable Elements
>       - DisplayScope - Restrict monitoring to interactive GUI contexts rather than server/headless processes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0433-analytic-0433|AN0433 - Interactive or remote shell/API invocation of esxcli system clock get or querying time parameters via hostd/vpxa shortly followed by time/ntp configuration checks or scheduled t...]]
>     - Log Sources
>       - esxi:shell - /var/log/shell.log entries containing "esxcli system clock get"
>       - esxi:hostd - /var/log/hostd.log API calls reading/altering time/ntp settings
>       - esxi:syslog - /var/log/vpxa.log task invocations tied to time configuration
>     - Mutable Elements
>       - MaintenanceWindow - Only alert if outside approved ops windows.
>       - PrivilegedAccountsAllowList - Suppress alerts for known service accounts.
>       - RemoteIPAllowList - Whitelist management station IPs.
>       - TimeWindow - Correlation between esxcli time query and subsequent hostd/vpxa config calls.
>     - Data Components
>       - [[kb/mitre/data-components/DC0005-scheduled-job-metadata|Scheduled Job Metadata]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0466-analytic-0466|AN0466 - Detects adversary behavior where the command-line arguments of a running process are overwritten in memory to spoof the process name, typically replacing it with a benign or mis...]]
>     - Log Sources
>       - auditd:SYSCALL - execve, prctl, or ptrace activity affecting process memory or command-line arguments
>       - ebpf:tracepoints - Runtime memory overwrite of argv[] memory region
>     - Mutable Elements
>       - TimeWindow - Time threshold after process creation during which argv memory manipulation is expected to be rare; anomalies occurring outside this window may be more suspicious.
>       - AllowedArgvMismatchPatterns - List of known legitimate processes where argv[0] mismatch is expected due to application logic or packaging quirks.
>       - ParentExecutableTrustList - Trusted parent binaries allowed to spawn processes with altered command-line names.
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>   - [[kb/mitre/analytics/AN0488-analytic-0488|AN0488 - A trusted/signed developer utility (parent) is executed in a non-developer context and (a) spawns suspicious children (e.g., powershell.exe, cmd.exe, rundll32.exe, regsvr32.exe,...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:AppLocker - AppLocker audit/blocks showing developer utilities executing scripts/binaries outside policy
>     - Mutable Elements
>       - TimeWindow - Correlation window between developer utility execution, payload write, and network egress (e.g., 0–30 minutes).
>       - AllowedUtilitiesList - Org-specific list of dev utilities legitimately used on build/dev hosts to suppress noise.
>       - DeveloperHosts - List of known developer/build systems where these tools are expected; raise severity off-host.
>       - SuspiciousChildList - Child processes considered high-risk when spawned by dev utilities (powershell.exe, rundll32.exe, regsvr32.exe, cmd.exe, wscript.exe, mshta.exe).
>       - RarePathRegex - Regex of user-writable or atypical paths (e.g., %TEMP%, %APPDATA%, recycle bin, public profile) for payload drops.
>       - UnsignedOrInvalidSignatureOnly - Toggle to alert only when child/payload is unsigned or signature invalid to reduce noise.
>       - ParentProcessAllowList - Known orchestrators (e.g., CI/CD agents) that often run these utilities legitimately.
>       - NetworkReputationThreshold - Heuristic for rare/unknown destination (no DNS reputation, new domain, geo outside region).
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0550-analytic-0550|AN0550 - Abuse of ClickOnce applications where rundll32.exe invokes dfshim.dll with ShOpenVerbApplication or dfsvc.exe spawns unexpected child processes or loads unsigned modules.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Microsoft-Windows-Security-Mitigations/KernelMode - ETW telemetry indicating ClickOnce deployment (dfsvc.exe) launching payloads
>     - Mutable Elements
>       - TimeWindow - The correlation window for dfsvc.exe/rundll32.exe execution and subsequent module loads or child processes (e.g., 0–10 minutes).
>       - KnownClickOnceApps - Whitelist of legitimate ClickOnce applications and paths.
>       - SuspiciousChildList - Child processes considered abnormal when launched by dfsvc.exe or rundll32.exe.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>   - [[kb/mitre/analytics/AN0568-analytic-0568|AN0568 - A non-standard process (or script-hosted process) loads camera/video-capture libraries (e.g., avicap32.dll, mf.dll, ksproxy.ax), opens the Camera Frame Server/device, writes vid...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Microsoft-Windows-Windows Camera Frame Server/Operational - Process session start/stop events for camera pipeline by unexpected executables
>     - Mutable Elements
>       - TimeWindow - Correlation window (e.g., 0–20 minutes) between device access, file creation, and egress.
>       - AllowedProcesses - Known legitimate camera consumers (e.g., Teams.exe, zoom.exe, obs64.exe) to suppress.
>       - VideoExtensions - List of extensions to flag (.mp4, .avi, .mov, .yuv, .mkv, .h264) – tune for your estate.
>       - RarePathRegex - Regex for unusual storage locations (e.g., %TEMP%\*, C:\Windows\Tasks\*, user profile hidden dirs).
>       - MinFileSizeMB - Minimum size to reduce FP from thumbnails/snapshots.
>       - ParentProcessAllowList - Service/agent parents permitted to broker camera access.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0569-analytic-0569|AN0569 - A process opens/reads /dev/video* (V4L2), performs ioctl/read loops, writes large/continuous video artifacts to disk, and/or quickly establishes outbound connections for exfiltr...]]
>     - Log Sources
>       - auditd:SYSCALL - openat/read/ioctl: openat/read/ioctl on /dev/video* by uncommon user/process
>       - auditd:SYSCALL - PATH records referencing /dev/video*
>       - linux:osquery - select: path LIKE '/dev/video%'
>       - linux:syslog - sudo execution of ffmpeg/gst-launch/v4l2-ctl by non-standard user
>       - NSM:Flow - http/file-xfer: Outbound transfer of large video-like MIME types soon after capture
>     - Mutable Elements
>       - SyscallSet - Which syscalls to audit (openat, read, ioctl) – performance sensitive.
>       - AllowedCallers - Legitimate processes (e.g., motion, Zoom, Chrome) that access /dev/video*.
>       - VideoExtensions - List of file extensions to flag (.mp4/.avi/.mov/.mkv/.yuv/.h264).
>       - MinContinuousReadCount - Minimum read/ioctl count to infer continuous capture.
>       - TimeWindow - Correlate device open → file write → network exfil (e.g., 30m).
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0579-analytic-0579|AN0579 - Detects ptrace-based process injection by correlating audit logs of ptrace syscalls, memory modifications (e.g., poketext, pokedata), and suspicious register manipulation on a t...]]
>     - Log Sources
>       - auditd:SYSCALL - mmap, ptrace, process_vm_writev or direct memory ops
>       - auditd:SYSCALL - execve
>       - linux:osquery - state=attached/debugged
>     - Mutable Elements
>       - TargetProcessNameFilter - List of sensitive or rarely-debugged processes (e.g., sshd, systemd, container daemons) to alert on if ptraced
>       - TimeWindowBetweenPtraceAndMemoryWrite - Threshold time (e.g., <10 seconds) between ptrace attach and pokedata syscall
>       - UserContextMismatch - Flag when UID of tracer differs from UID of target process (e.g., privilege escalation or container breakout)
>       - ProcessRelationshipConstraint - Allowlist relationships (e.g., parent-child) under which ptrace is considered benign
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>   - [[kb/mitre/analytics/AN0650-analytic-0650|AN0650 - Unsigned processes accessing system memory or launching known credential scraping tools (e.g., osascript, dylib injections) to access the Keychain or sensitive memory regions.]]
>     - Log Sources
>       - macos:unifiedlog - Code Execution & Entitlement Access
>       - macos:keychain - Access to Keychain DB or system.keychain
>       - macos:osquery - Invocation of osascript or dylib injection
>     - Mutable Elements
>       - KeychainAccessPath - Path to watch for abnormal access, e.g., /Library/Keychains/
>       - SignedBinaryStatus - Filter out signed/trusted binaries.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0711-analytic-0711|AN0711 - Unusual access to SSH agent sockets in /tmp/ or /private/tmp, process access to another user’s $SSH_AUTH_SOCK, and lateral SSH activity without corresponding login events. Defen...]]
>     - Log Sources
>       - macos:unifiedlog - Process opening SSH_AUTH_SOCK or /tmp/ssh-* socket not owned by same UID
>       - macos:unifiedlog - Execution of ssh or sftp without corresponding login event
>       - macos:unifiedlog - Session reuse without new auth event
>     - Mutable Elements
>       - SocketPathScope - Limit detection to monitored SSH agent socket directories.
>       - BaselineUsers - Establish normal SSH agent ownership and expected usage for tuning.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0921-analytic-0921|AN0921 - Tracks modification of executables or interpreter payloads (e.g., Mach-O, dylib) that mutate across runs—using scripting engines, JIT compilers, or side-loaded plugins.]]
>     - Log Sources
>       - macos:unifiedlog - code signature/memory protection
>       - fs:fsusage - file open/write
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_MMAP
>     - Mutable Elements
>       - ScriptEnginePatterns - Detection may vary based on whether Python/Swift/AppleScript is used to mutate payloads.
>       - MachOEntropyThreshold - Entropy tuning based on expected baseline for system vs user binaries.
>       - SignedBinaryChangeRate - Helps flag apps that change but maintain signed status across invocations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0976-analytic-0976|AN0976 - Monitor audit logs for setuid/setgid bit changes, executions where UID ≠ EUID (indicative of sudo or privilege escalation), and high-integrity binaries launched by unprivileged...]]
>     - Log Sources
>       - auditd:SYSCALL - setuid or setgid bit changes
>       - auditd:SYSCALL - execve with UID ≠ EUID
>       - auditd:SYSCALL - sudo or pkexec invocation
>     - Mutable Elements
>       - WatchedDirectories - Paths where unauthorized setuid binaries may be dropped
>       - UserContext - Which users are allowed to run sudo/pkexec or modify binaries
>       - TimeWindow - Duration between file permission change and elevated command execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0977-analytic-0977|AN0977 - Detect execution of `/usr/libexec/security_authtrampoline` or use of AuthorizationExecuteWithPrivileges API, and monitor process lineage for unusual launches of GUI apps with es...]]
>     - Log Sources
>       - macos:unifiedlog - authorization execute privilege requests
>       - auditd:SYSCALL - execve with escalated privileges
>       - fs:fsusage - binary execution of security_authtrampoline
>     - Mutable Elements
>       - WatchedBinaries - Specify binaries frequently targeted for privilege escalation
>       - ExecutionParent - Which applications should never be allowed to spawn elevated processes
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>   - [[kb/mitre/analytics/AN0979-analytic-0979|AN0979 - Detect sudden privilege escalations such as IAM role changes, user-assigned privilege boundaries, or elevation via assumed roles beyond normal behavior.]]
>     - Log Sources
>       - AWS:CloudTrail - role privilege expansion detected
>       - AWS:CloudTrail - cross-account or unexpected assume role
>     - Mutable Elements
>       - PermittedRoleTransitions - Define valid transitions between IAM roles
>       - CrossAccountBoundary - Should flag if assumption crosses trust boundary
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>   - [[kb/mitre/analytics/AN0985-analytic-0985|AN0985 - Detects binaries or launch daemons in /System/Library or /Applications with mismatched bundle names, unexpected metadata, or improper installation origin.]]
>     - Log Sources
>       - macos:unifiedlog - log collect from launchd and process start
>       - fs:fsusage - filesystem monitoring of exec/open
>     - Mutable Elements
>       - expected_bundle_names - List of known application names and paths to validate against
>       - signed_by_apple_check - Toggle to enforce checks for Apple-signed binaries in trusted directories
>     - Data Components
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0986-analytic-0986|AN0986 - Detects malicious containers or pods using names, labels, or namespaces that mimic legitimate workloads; also checks for image layer mismatches and unauthorized resource deploym...]]
>     - Log Sources
>       - kubernetes:apiserver - Resource creation and update logs
>       - containerd:events - Docker or containerd image pulls and process executions
>     - Mutable Elements
>       - trusted_namespace_list - List of namespaces that should not be used by unprivileged users or workloads
>       - image_baseline_hashes - Reference hashes of approved container images
>     - Data Components
>       - [[kb/mitre/data-components/DC0028-image-metadata|Image Metadata]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>   - [[kb/mitre/analytics/AN0996-analytic-0996|AN0996 - Monitors execution of older or legacy interpreters (e.g., python2, bash with restricted history logging), downgrade of TLS/SSL configurations, or forced fallback to unencrypted...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of downgraded interpreters such as python2 or forced fallback commands
>       - linux:syslog - Kernel or daemon warnings of downgraded TLS or cryptographic settings
>     - Mutable Elements
>       - AllowedCryptoProtocols - List of TLS/SSL versions approved for use; alerts triggered if older protocols (e.g., TLS 1.0) are used.
>     - Data Components
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0997-analytic-0997|AN0997 - Detection of execution of legacy scripting runtimes (e.g., older versions of Python, Bash, or PowerShell Core) lacking auditing. Monitoring for changes to EFI or system boot fil...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of older or non-standard interpreters
>       - macos:unifiedlog - Modifications or writes to EFI system partition for downgraded bootloaders
>     - Mutable Elements
>       - ApprovedInterpreterVersions - Defines the minimal version of interpreters expected; older versions flagged as downgrade attempts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>   - [[kb/mitre/analytics/AN1086-analytic-1086|AN1086 - A process or terminal command outside of standard shell utilities reads the user's .bash_history file. On macOS, unified logs or telemetry tools like EndpointSecurity (ESF) may...]]
>     - Log Sources
>       - macos:endpointsecurity - open or read syscall to ~/.bash_history
>       - macos:unifiedlog - non-shell process tree accessing bash history
>     - Mutable Elements
>       - ParentProcessCheck - Scope access to .bash_history only if parent is not Terminal.app or bash/zsh
>       - AccessFrequency - Raise priority if .bash_history is accessed multiple times in short window
>     - Data Components
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1196-analytic-1196|AN1196 - Abuse of bind mounts to obscure process directories. Defender perspective: detecting anomalous mount operations where a process’s /proc entry is remapped to another directory, o...]]
>     - Log Sources
>       - auditd:SYSCALL - mount system call with bind or remap flags
>       - auditd:PATH - mount target path within /proc/*
>       - linux:osquery - process metadata mismatch between /proc and runtime attributes
>     - Mutable Elements
>       - BindMountFlags - Flags or options used in mount commands (e.g., -o bind, -B). Can vary across distributions and kernels.
>       - WatchedProcPaths - List of /proc paths to monitor. Tunable to reduce noise from benign bind mounts used in containers or chroot environments.
>       - CorrelationWindow - Timeframe to correlate bind mount creation with anomalous process or file activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1209-analytic-1209|AN1209 - Detection focuses on identifying abuse of LD_PRELOAD and related linker variables. Defender perspective: monitor unexpected setting or modification of LD_PRELOAD in shell initia...]]
>     - Log Sources
>       - auditd:SYSCALL - execve with LD_PRELOAD or linker-related environment variables set
>       - auditd:PATH - creation of .so files in non-standard directories (e.g., /tmp, /home/*)
>       - linux:osquery - process environment variables containing LD_PRELOAD
>     - Mutable Elements
>       - WatchedEnvVars - Environment variables like LD_PRELOAD, LD_LIBRARY_PATH. Defenders can tune based on development vs. production systems.
>       - MonitoredDirectories - Non-standard library paths (e.g., /tmp, user home dirs). May be tuned to reduce false positives from benign development activity.
>       - CorrelationWindow - Timeframe to correlate suspicious library creation with process execution that loads it.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1252-analytic-1252|AN1252 - Detects behavioral chains where PowerShell is launched with encoded commands, unusual parent processes, or suspicious modules loaded, potentially followed by network connections...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:PowerShell - EventCode=400, 403
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - CommandLinePattern - Regex pattern for encoded, obfuscated, or hidden PowerShell arguments (e.g., '-enc', '-nop').
>       - ParentProcessName - Filter based on abnormal parents like Excel, WinWord, or mshta spawning PowerShell.
>       - TimeWindow - Scope detection to off-hours, lateral movement timeframes, or non-maintenance windows.
>       - LoadedModuleList - Tuneable to monitor rare or never-before-seen .NET assemblies tied to PowerShell abuse.
>       - ScriptBlockLengthThreshold - Adjustable threshold for length of script blocks logged by Event ID 4104 (useful for filtering noise).
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1296-analytic-1296|AN1296 - Unsigned or suspicious applications initiating network traffic claiming to be browser, mail, or cloud clients. Detects impersonation via TLS fingerprint and User-Agent string de...]]
>     - Log Sources
>       - macos:unifiedlog - Outbound Traffic
>       - macos:osquery - Process Execution + Hash
>       - NSM:Content - HTTP Header Metadata
>     - Mutable Elements
>       - ParentProcessFilter - Limit detections to children of suspicious binaries.
>       - HeaderAnomalyScore - Threshold for deviation from expected headers (User-Agent, Host).
>     - Data Components
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1351-analytic-1351|AN1351 - A process explicitly forges its parent using EXTENDED_STARTUPINFO + PROC_THREAD_ATTRIBUTE_PARENT_PROCESS (UpdateProcThreadAttribute → CreateProcess[A/W]/CreateProcessAsUserW) or...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - etw:Microsoft-Windows-Kernel-Process - api_call: UpdateProcThreadAttribute (PROC_THREAD_ATTRIBUTE_PARENT_PROCESS) and CreateProcess* with EXTENDED_STARTUPINFO_PRESENT / StartupInfoEx
>       - etw:Microsoft-Windows-Kernel-Process - process_start: EventHeader.ProcessId true parent vs reported PPID mismatch
>     - Mutable Elements
>       - TimeWindow - Correlation window between UpdateProcThreadAttribute/CreateProcess* and the resulting process (default 5–10 minutes).
>       - AllowedSpoofers - Legitimate binaries that commonly use StartupInfoEx/PPID assignment (e.g., consent.exe, svchost.exe during UAC).
>       - ParentPrivilegeDeltaThreshold - Minimum privilege/integrity gap between chosen parent and real caller to raise severity.
>       - LineageMismatchTolerance - Number of mismatched sources (0–3) before alerting to reduce noise.
>       - SensitiveParents - List of SYSTEM parents that, if spoofed, auto‑escalate severity (e.g., lsass.exe, services.exe, wininit.exe).
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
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
>   - [[kb/mitre/analytics/AN1610-analytic-1610|AN1610 - Abuse of JamPlus.exe to launch malicious payloads via crafted .jam files, resulting in abnormal process creation, command execution, or artifact generation outside of standard d...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Microsoft-Windows-CodeIntegrity/Operational - Unsigned or untrusted modules loaded during JamPlus.exe runtime
>     - Mutable Elements
>       - TimeWindow - Correlation time window (e.g., 0–30 minutes) for JamPlus.exe execution, child processes, and file/network events.
>       - AllowedBuildHosts - Known developer systems where JamPlus.exe usage is expected; alerts are raised if executed elsewhere.
>       - SuspiciousChildList - Child processes considered anomalous (e.g., PowerShell, cmd, wscript) when spawned by JamPlus.exe.
>       - RarePathRegex - Regex patterns for non-standard or user-writable paths where JamPlus.exe drops artifacts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN2040-analytic-2040|AN2040 - Detects crafted activity resulting in crashes or impairment of endpoint security extensions, network filters, launch daemons, or telemetry agents. Correlates process activity, s...]]
>     - Log Sources
>       - macos:unifiedlog - Crash or abnormal termination of security agent or system extension host
>       - macos:unifiedlog - Extension disabled, unloaded, failed to start
>       - NSM:Flow - Traffic spike preceding control crash
>     - Mutable Elements
>       - ExtensionList - Protected security system extensions
>       - CrashBurstThreshold - Multiple failures in short interval
>     - Data Components
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0074-driver-metadata|Driver Metadata]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - Process - None
> - macos:unifiedlog - subsystem=com.apple.process
> - WinEventLog:Microsoft-Windows-CodeIntegrity/Operational - CodeIntegrity/WDAC events indicating unsigned/invalid DLL loads
> - linux:syslog - sudo or service accounts invoking loaders with suspicious env vars
> - macos:osquery - Process Context
> - esxi:auth - user session
> - networkdevice:syslog - Admin activity
> - auditd:SYSCALL - execve call for sudo where euid != uid
> - macos:unifiedlog - subsystem=com.apple.TCC
> - macos:unifiedlog - exec of binary with setuid/setgid and EUID != UID
> - macos:unifiedlog - process
> - auditd:SYSCALL - Use of fork/exec with DISPLAY unset or redirected
> - EDR:Telemetry - Process lineage and API usage enrichment (GetSystemTime, GetTimeZoneInformation, NtQuerySystemTime)
> - esxi:hostd - /var/log/hostd.log API calls reading/altering time/ntp settings
> - auditd:SYSCALL - execve, prctl, or ptrace activity affecting process memory or command-line arguments
> - linux:osquery - Cross-reference argv[0] with actual executable path and parent process metadata
> - WinEventLog:AppLocker - AppLocker audit/blocks showing developer utilities executing scripts/binaries outside policy
> - EDR:hunting - Correlation of signer info, parent-child lineage, rare invocation context (user host role), and API surfaces (CreateProcess*, LoadLibrary*)
> - WinEventLog:Microsoft-Windows-Security-Mitigations/KernelMode - ETW telemetry indicating ClickOnce deployment (dfsvc.exe) launching payloads
> - etw:Microsoft-Windows-ClickOnce - provider: Event Tracing for Windows (ETW) events associated with ClickOnce deployment (dfsvc.exe activity)
> - WinEventLog:Microsoft-Windows-Windows Camera Frame Server/Operational - Process session start/stop events for camera pipeline by unexpected executables
> - linux:osquery - select: path LIKE '/dev/video%'
> - linux:osquery - state=attached/debugged
> - macos:unifiedlog - Code Execution & Entitlement Access
> - macos:unifiedlog - Process opening SSH_AUTH_SOCK or /tmp/ssh-* socket not owned by same UID
> - macos:unifiedlog - code signature/memory protection
> - auditd:SYSCALL - execve with UID ≠ EUID
> - auditd:SYSCALL - execve with escalated privileges
> - AWS:CloudTrail - cross-account or unexpected assume role
> - macos:unifiedlog - log collect from launchd and process start
> - containerd:events - Docker or containerd image pulls and process executions
> - linux:syslog - Kernel or daemon warnings of downgraded TLS or cryptographic settings
> - macos:unifiedlog - Modifications or writes to EFI system partition for downgraded bootloaders
> - macos:unifiedlog - non-shell process tree accessing bash history
> - linux:osquery - process metadata mismatch between /proc and runtime attributes
> - linux:osquery - process environment variables containing LD_PRELOAD
> - WinEventLog:PowerShell - EventCode=400, 403
> - macos:osquery - Process Execution + Hash
> - etw:Microsoft-Windows-Kernel-Process - process_start: EventHeader.ProcessId true parent vs reported PPID mismatch
> - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC, ES_EVENT_TYPE_NOTIFY_MMAP
> - WinEventLog:Microsoft-Windows-CodeIntegrity/Operational - Unsigned/invalid signature modules or images loaded by msbuild.exe or its children
> - WinEventLog:Microsoft-Windows-DeviceGuard/Operational - WDAC policy audit/block affecting msbuild.exe spawned payloads
> - WinEventLog:Microsoft-Windows-SmartAppControl/Operational - Smart App Control decisions (audit/block) for msbuild.exe-launched executables
> - WinEventLog:Microsoft-Windows-CodeIntegrity/Operational - Unsigned or untrusted modules loaded during JamPlus.exe runtime
> - macos:unifiedlog - Crash or abnormal termination of security agent or system extension host
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0034
