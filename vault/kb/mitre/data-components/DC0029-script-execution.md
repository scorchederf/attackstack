---
aliases:
  - "DC0029"
  - "Script Execution"
canonical_id: "mitre:data_component:DC0029"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0029"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0029"
generated: true
generated_at: "2026-05-04T08:12:46.337127+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0029-script-execution.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.272Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0029"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "None"
    name: "Script"
  -
    channel: "VBA auto_open, auto_close, or document_open events"
    name: "m365:office"
  -
    channel: "log stream --predicate 'eventMessage contains \"python\"'"
    name: "macos:unifiedlog"
  -
    channel: "/var/log/syslog"
    name: "linux:syslog"
  -
    channel: "EventCode=1502, 1503"
    name: "WinEventLog:System"
  -
    channel: "log stream --predicate 'eventMessage contains \"wscript\" OR \"vbs\"'"
    name: "macos:unifiedlog"
  -
    channel: "osascript or AppleScript invocation modifying UI"
    name: "macos:unifiedlog"
  -
    channel: "runtime"
    name: "networkdevice:runtime"
  -
    channel: "log"
    name: "macos:unifiedlog"
  -
    channel: "boot"
    name: "esxi:vmkernel"
  -
    channel: "AppleScript creating login item via 'System Events' dictionary"
    name: "macos:unifiedlog"
  -
    channel: "EventCode=4103, 4104, 4105, 4106"
    name: "WinEventLog:PowerShell"
  -
    channel: "Stored procedure creation, modification, or xp_cmdshell invocation via SQL logs or SQL Server auditing"
    name: "WinEventLog:Application"
  -
    channel: "Stored procedure creation or modification with shell invocation (e.g., system(), exec())"
    name: "ApplicationLogs:SQL"
  -
    channel: "subsystem=launchservices"
    name: "macos:unifiedlog"
  -
    channel: "Set-ADUser or Set-ADAuthenticationPolicy with MFA attributes disabled"
    name: "WinEventLog:PowerShell"
  -
    channel: "Process Tree + Script Block Logging"
    name: "EDR:scriptblock"
  -
    channel: "boot logs"
    name: "linux:syslog"
  -
    channel: "ScriptBlockLogging + AMSI"
    name: "m365:defender"
  -
    channel: "log stream with predicate 'eventMessage CONTAINS \"osascript\"'"
    name: "macos:unifiedlog"
  -
    channel: "Amsi/Script content + API verdicts during in-memory staging"
    name: "etw:Microsoft-Antimalware-Scan-Interface"
  -
    channel: "None"
    name: "esxi:shell"
  -
    channel: "EventCode=4016, 5312"
    name: "WinEventLog:System"
  -
    channel: "scripting loop invoking sleep/ping"
    name: "auditd:PROCTITLE"
  -
    channel: "Scripts with references to XML parsing, AES decryption, or gpprefdecrypt logic"
    name: "WinEventLog:PowerShell"
  -
    channel: "system.log, asl.log"
    name: "macos:syslog"
  -
    channel: "exec: Unexpected execution of osascript or AppleScript targeting sensitive apps"
    name: "macos:osquery"
  -
    channel: "subsystem=com.apple.Security or com.apple.applescript"
    name: "macos:unifiedlog"
  -
    channel: "Microsoft.Compute/virtualMachines/runCommand/action: Abnormal initiation of Azure RunCommand jobs or PowerShell/Bash payloads"
    name: "azure:activity"
  -
    channel: "Malicious inline C#/script blobs embedded in MSBuild projects if intercepted by AMSI-aware loaders (rare but possible via chained LOLBins)"
    name: "EDR:AMSI"
  -
    channel: "osascript, AppleScript, or Python execution triggered immediately after HID connection"
    name: "macos:unifiedlog"
  -
    channel: "Scripted Activity"
    name: "m365:unified"
mitre_mitigations: []
mitre_modified: "2025-11-12T22:03:39.105Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--9f387817-df83-432a-b56b-a8fb7f71eedd"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0029"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0029"
  - "mitre:analytic:AN0173"
  - "mitre:analytic:AN0174"
  - "mitre:analytic:AN0199"
  - "mitre:analytic:AN0210"
  - "mitre:analytic:AN0211"
  - "mitre:analytic:AN0231"
  - "mitre:analytic:AN0281"
  - "mitre:analytic:AN0313"
  - "mitre:analytic:AN0314"
  - "mitre:analytic:AN0340"
  - "mitre:analytic:AN0345"
  - "mitre:analytic:AN0511"
  - "mitre:analytic:AN0512"
  - "mitre:analytic:AN0533"
  - "mitre:analytic:AN0543"
  - "mitre:analytic:AN0578"
  - "mitre:analytic:AN0658"
  - "mitre:analytic:AN0733"
  - "mitre:analytic:AN0734"
  - "mitre:analytic:AN0735"
  - "mitre:analytic:AN0838"
  - "mitre:analytic:AN0927"
  - "mitre:analytic:AN1018"
  - "mitre:analytic:AN1034"
  - "mitre:analytic:AN1049"
  - "mitre:analytic:AN1075"
  - "mitre:analytic:AN1082"
  - "mitre:analytic:AN1359"
  - "mitre:analytic:AN1442"
  - "mitre:analytic:AN1502"
  - "mitre:analytic:AN1535"
  - "mitre:analytic:AN1569"
  - "mitre:analytic:AN1619"
  - "mitre:analytic:AN2063"
  - "mitre:data_component:DC0029"
related_mitre_ids:
  - "DC0029"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T08:12:44.163959+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0029"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Script Execution"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.0"
ws_path: "ws/mitre/data-components/DC0029-script-execution.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> The execution of a text file that contains code via the interpreter.

![[ws/mitre/data-components/DC0029-script-execution]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0029-analytic-0029|AN0029 - Detects macros or VBA triggers set to execute on document open or close events, often correlating with embedded payloads or C2 traffic shortly after execution.]]
>     - Log Sources
>       - m365:office - VBA auto_open, auto_close, or document_open events
>       - m365:office - External HTTP/DNS connection from Office binary shortly after macro trigger
>     - Mutable Elements
>       - MacroFunctionNames - Names of event-bound functions like Auto_Open that initiate execution
>       - TimeDeltaMacroToC2 - Time threshold to correlate macro execution with outbound connections
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0173-analytic-0173|AN0173 - Detects native Python or framework-based execution from Terminal, embedded apps, or launchd jobs. Flags network calls, persistence writes, or system enumeration after Python lau...]]
>     - Log Sources
>       - macos:unifiedlog - log stream --predicate 'eventMessage contains "python"'
>       - macos:osquery - process_events
>       - macos:syslog - system.log
>     - Mutable Elements
>       - ExecutionPath - Detects python scripts from ~/Downloads/, /Volumes/, or /tmp/.
>       - ScriptName - Obfuscated or high entropy script names.
>       - SpawnChain - Chained behavior: Python → bash → curl or Python → osascript.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0174-analytic-0174|AN0174 - Detects Python execution from non-standard user contexts or cron jobs that invoke outbound traffic, access sensitive files, or perform process injection (e.g., ptrace or /proc m...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:syslog - /var/log/syslog
>     - Mutable Elements
>       - ScriptDir - Script invoked from /tmp, /var/tmp, or .hidden/ folders.
>       - ScheduledContext - Execution from user cron or systemd timers outside of approved scripts.
>       - NetworkActivity - Python performing HTTP/HTTPS without package updates.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0199-analytic-0199|AN0199 - Detects adversary use of logon script configuration via Group Policy or user object attributes, followed by script execution post-authentication. Behavior includes modification...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:System - EventCode=1502, 1503
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - script_path_keywords - Defenders may tune for known script locations such as NETLOGON, SYSVOL, or \domain\sysvol\*.bat/.ps1
>       - execution_time_window - May be scoped to user logon hours or first X minutes post-authentication
>       - user_context - Organizations may focus on specific users/groups with high privilege or remote access
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0210-analytic-0210|AN0210 - Detects embedded or emulated VBScript/VBA execution via Wine-based apps, Office for Mac abusing cross-platform .NET features, or macros dropped and invoked via AppleScript or th...]]
>     - Log Sources
>       - macos:unifiedlog - log stream --predicate 'eventMessage contains "wscript" OR "vbs"'
>       - macos:osquery - process_events
>       - macos:syslog - system.log
>     - Mutable Elements
>       - ScriptLocation - Script run from ~/Downloads, ~/Library, or /tmp/
>       - EmulationContext - Wine or CrossOver launching legacy Windows scripting engines.
>       - UserContext - VB execution from non-standard or shared users on endpoint.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0211-analytic-0211|AN0211 - Detects abuse of Mono/.NET Core environments to execute VB-like scripts, often in environments with Office emulation or WINE. Focus is on rare invocations of scripting hosts lik...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:syslog - /var/log/syslog
>     - Mutable Elements
>       - InterpreterPath - Mono/.NET Core binary location may differ per distro or Docker container.
>       - FileExtension - .vbs, .vb, or .vba run under non-standard interpreters.
>       - ExecContext - Execution by low-privilege users or from /tmp/.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0231-analytic-0231|AN0231 - Modification of user desktop backgrounds, login screen messages, or system banners by adversaries using admin privileges or script execution. May coincide with tampering in /Lib...]]
>     - Log Sources
>       - macos:unifiedlog - loginwindow or desktopservices modified settings or files
>       - macos:unifiedlog - osascript or AppleScript invocation modifying UI
>     - Mutable Elements
>       - ScriptNames - Uncommon scripts like AppleScript variants or osascript for wallpaper changes
>       - UserContext - Normal users should not alter global visual settings
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0281-analytic-0281|AN0281 - Detects embedded Lua interpreter execution or script injection on devices supporting Lua scripting (e.g., routers, firewalls), often seen in modified firmware or abused APIs.]]
>     - Log Sources
>       - networkdevice:runtime - runtime
>     - Mutable Elements
>       - FirmwareBuildHash - Used to baseline known good versions versus injected scripts.
>       - ScriptInjectionPath - Path to where scripts are allowed or denied based on config.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>   - [[kb/mitre/analytics/AN0313-analytic-0313|AN0313 - Monitoring for modification and execution of login hook scripts or LaunchAgents/LaunchDaemons used for persistence.]]
>     - Log Sources
>       - macos:unifiedlog - log
>       - fs:fsusage - file
>       - macos:osquery - launchd
>     - Mutable Elements
>       - Label - LaunchAgent or LaunchDaemon label name, often environment-specific.
>       - ProgramArguments - Arguments passed to scripts, which may need tuning by environment.
>       - UserContext - Distinguish between user login and system startup agents.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0314-analytic-0314|AN0314 - Detection of modification to ESXi rc.local.d or rc scripts that are used to execute on boot.]]
>     - Log Sources
>       - esxi:vmkernel - boot
>       - esxi:hostd - boot
>     - Mutable Elements
>       - ScriptName - Script path or name may vary across hypervisor versions.
>       - LogSeverity - Log verbosity settings may alter visibility of activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0340-analytic-0340|AN0340 - Creation or modification of Login Items using AppleScript or Service Management Framework. Detection focuses on file creation/modification of `backgrounditems.btm`, new executab...]]
>     - Log Sources
>       - macos:unifiedlog - Post-login execution of unrecognized child process from launchd or loginwindow
>       - macos:unifiedlog - Modification of backgrounditems.btm or creation of LoginItems subdirectory in .app bundle
>       - macos:unifiedlog - Invocation of SMLoginItemSetEnabled by non-system or recently installed application
>       - macos:unifiedlog - AppleScript creating login item via 'System Events' dictionary
>     - Mutable Elements
>       - TimeWindow - Correlate file and process activity within a defined interval post-login (e.g., 0–5 minutes)
>       - UserContext - Distinguish between system users, interactive users, and daemon contexts
>       - ExecutableAllowlist - Define known-good login items to suppress false positives
>       - PathRegexExclusion - Exclude common enterprise paths (e.g., Jamf, MDM-managed apps)
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0345-analytic-0345|AN0345 - Process invokes a standard encoder (e.g., PowerShell -enc, certutil -encode, base64 via .NET/Invoke-Expression) or emits long Base64/hex literals → shortly followed by outbound...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - M365Defender:DeviceNetworkEvents - NetworkConnection: bytes_sent >> bytes_received anomaly
>     - Mutable Elements
>       - PayloadEntropyThreshold - Shannon entropy cutoff to consider payload suspicious (e.g., > 4.5–5.0 for HTTP body).
>       - B64LengthThreshold - Min continuous Base64 token length in command lines/script blocks to alert (e.g., > 100 chars).
>       - TimeWindow - Correlation window between encoding event and egress (default 10m).
>       - KnownAdminTools - Legitimate tools (e.g., backup agents) that routinely encode/compress data.
>       - BytesOutToInRatio - Minimum ratio to treat flow as asymmetric (e.g., ≥ 4:1).
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0511-analytic-0511|AN0511 - Creation or modification of stored procedures invoking xp_cmdshell or CLR assemblies for command execution and persistence.]]
>     - Log Sources
>       - WinEventLog:Application - Stored procedure creation, modification, or xp_cmdshell invocation via SQL logs or SQL Server auditing
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Application - CLR Assembly creation, loading, or modification logs via MSSQL CLR integration
>     - Mutable Elements
>       - xp_cmdshell_invocation_threshold - Adjust if legitimate procedures use xp_cmdshell often in environment
>       - CLRAssemblyNameWhitelist - Organization-defined whitelist of legitimate CLR assemblies
>       - TimeWindow - Tune time window to correlate stored procedure creation with process execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0512-analytic-0512|AN0512 - SQL stored procedures that invoke OS-level commands via `xp_cmdshell` equivalent or via UDF (User-Defined Functions) mechanisms.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - ApplicationLogs:SQL - Stored procedure creation or modification with shell invocation (e.g., system(), exec())
>     - Mutable Elements
>       - CommandRegex - Regex used to detect suspicious OS commands via SQL
>       - TimeWindow - Window for correlating procedure creation and command execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0533-analytic-0533|AN0533 - Use of pbpaste, AppleScript, or third-party automation frameworks (e.g., Automator) to collect clipboard or file content in bursts. Observable via unified logs.]]
>     - Log Sources
>       - macos:unifiedlog - logMessage contains pbpaste or osascript
>       - macos:unifiedlog - subsystem=launchservices
>     - Mutable Elements
>       - AutomationTool - Detectable script interpreters or clipboard tools (pbpaste, osascript).
>       - ClipboardCheckRate - Threshold for how often clipboard access occurs within a given time window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0543-analytic-0543|AN0543 - Detects registry and Group Policy modifications that disable or weaken MFA, suspicious PowerShell usage modifying MFA-related attributes, and anomalous login sessions succeeding...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4739
>       - WinEventLog:PowerShell - Set-ADUser or Set-ADAuthenticationPolicy with MFA attributes disabled
>     - Mutable Elements
>       - WatchedAttributes - List of AD attributes or policy fields tied to MFA enforcement that may vary by organization.
>       - TimeWindow - Correlation window between MFA policy changes and anomalous login behavior.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>   - [[kb/mitre/analytics/AN0578-analytic-0578|AN0578 - Detects interactive or scripted abuse of cmd.exe, batch files, or shell invocation chains. Focuses on parent-child relationships (e.g., cmd.exe launched from unusual parents), a...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=7
>       - EDR:scriptblock - Process Tree + Script Block Logging
>     - Mutable Elements
>       - ParentProcessName - Cmd.exe launched from uncommon parents (e.g., msedge.exe, winword.exe) may indicate abuse.
>       - TimeWindow - Cmd or .bat execution during non-working hours may indicate automation or C2 activity.
>       - CommandLinePattern - Flags suspicious switches (e.g., /c ping, /k whoami) or command chaining (&&, ^).
>       - ScriptStoragePath - Batch file execution from %TEMP%, C:\Users\Public, or external drives.
>       - UserContext - Flags admin-level users executing cmd outside expected baselines.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0658-analytic-0658|AN0658 - Detection of modified or newly created /etc/rc.local or /etc/init.d scripts followed by suspicious execution during system startup.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:syslog - boot logs
>     - Mutable Elements
>       - script_path - Specific path of init script (e.g., /etc/rc.local, /etc/init.d/*) may vary by distribution
>       - user_context - Root vs. non-root modification context depending on configuration
>       - time_window - Tuning window for script creation or modification relative to system boot
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0733-analytic-0733|AN0733 - Detects JavaScript execution through WSH (wscript.exe, cscript.exe) or HTA (mshta.exe), particularly when spawned from Office macros, web browsers, or abnormal user paths. Corre...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - m365:defender - ScriptBlockLogging + AMSI
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - ParentProcess - Execution of wscript.exe, cscript.exe, or mshta.exe from suspicious parent like Excel or Outlook.
>       - ScriptPath - Script loaded from %TEMP%, user download folder, or via UNC/web path.
>       - TimeWindow - Execution of JavaScript during non-business or patch windows.
>       - UserContext - Execution by accounts not typically authorized for scripting (e.g., non-admin users).
>       - EntropyScore - Obfuscated JS with high entropy detected by AMSI or ScriptBlock logging.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0734-analytic-0734|AN0734 - Detects JavaScript for Automation (JXA) via osascript or compiled scripts using OSAKit APIs. Flags execution involving system modification, inter-process scripting, or browser a...]]
>     - Log Sources
>       - macos:unifiedlog - log stream with predicate 'eventMessage CONTAINS "osascript"'
>       - macos:osquery - process_events
>       - macos:syslog - /var/log/system.log
>     - Mutable Elements
>       - ScriptLocation - Execution of JXA from user-controlled paths like ~/Downloads or /Volumes.
>       - ParentProcess - osascript invoked by third-party apps (VSCode, browsers, etc.).
>       - APIInvocation - Use of OSAKit API by apps not typically scripting-enabled.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0735-analytic-0735|AN0735 - Detects Node.js or JavaScript interpreter execution from web shells, cron jobs, or local users. Correlates execution with reverse shell behavior, file modifications, or abnormal...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:syslog - /var/log/syslog
>     - Mutable Elements
>       - ScriptPath - Script launched from /tmp, /var/tmp, or hidden dot directories.
>       - BinaryName - Custom compiled JS binaries like node_shell or interpreter disguises.
>       - UserExecutionContext - Execution by service accounts or low-privilege users running cron scripts.
>       - NetworkFollowUp - Connection attempts to C2 post-node.js execution.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0927-analytic-0927|AN0927 - A process/script constructs or references a custom/alphabet translation table (e.g., 64/85/32+ arbitrary chars, XOR/base-N loops) or emits long high-entropy strings that do NOT...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - m365:defender - NetworkConnection: high out:in ratio, periodic beacons, protocol mismatch
>     - Mutable Elements
>       - EntropyThreshold - Minimum Shannon entropy for the suspected token/payload (e.g., >4.8).
>       - TokenLengthThreshold - Minimum continuous token length to treat as potential non-standard payload (e.g., ≥120 chars).
>       - BytesOutToInRatio - Out:In ratio considered suspicious (e.g., ≥4:1).
>       - FixedPacketStdDevThreshold - Std. dev. threshold (size or interval) to mark packets as 'uniform' (beacon-like).
>       - TimeWindow - Correlation window from encode routine to egress (default 10m).
>       - KnownLegitEncoders - Legitimate in-house/custom encoders to suppress.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1018-analytic-1018|AN1018 - Execution of `ping`, `vmkping`, or `curl` from shell or through automation jobs/scripts to verify Internet egress.]]
>     - Log Sources
>       - esxi:shell - None
>       - esxi:hostd - process
>     - Mutable Elements
>       - SSHSessionOrigin - Distinguish external SSH sessions from internal admin maintenance
>       - TargetIP - Egress test destination may be filtered to known CDNs/test nodes
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1034-analytic-1034|AN1034 - Correlates Group Policy updates that configure network logon scripts with subsequent remote file execution behaviors triggered by user logons to identify potential persistence o...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=5145
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:System - EventCode=4016, 5312
>     - Mutable Elements
>       - TargetObject - Path to network-based script execution; tuning required for environment-specific network shares.
>       - ParentProcessName - Initial execution process that launches the script; may vary depending on script language or user context.
>       - TimeWindow - Acceptable time window to correlate Group Policy update with script execution (e.g., 2–10 minutes).
>       - UserContext - Account initiating execution; useful for filtering known administrative activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0102-network-share-access|Network Share Access]]
>   - [[kb/mitre/analytics/AN1049-analytic-1049|AN1049 - Shell scripts or binaries invoking repeated 'sleep', 'ping', or low-level syscalls (e.g., nanosleep) in short-lived execution chains with no user or system interaction. Frequent...]]
>     - Log Sources
>       - auditd:SYSCALL - execve or nanosleep with no stdout/stderr I/O
>       - auditd:PROCTITLE - scripting loop invoking sleep/ping
>     - Mutable Elements
>       - CommandLineRegex - Environment-specific delay scripts may vary (sleep 300, ping -n 60, etc.).
>       - TimeBetweenSyscalls - Threshold for determining if delay is artificially extended.
>       - UserContext - Root vs. service user context alters risk profile.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1075-analytic-1075|AN1075 - Correlates file enumeration of XML files in the SYSVOL share with suspicious process execution that decodes or reads encrypted credentials embedded in Group Policy Preference fi...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=5145
>       - WinEventLog:PowerShell - Scripts with references to XML parsing, AES decryption, or gpprefdecrypt logic
>     - Mutable Elements
>       - UserContext - Tune to exclude authorized admin users or domain controllers accessing SYSVOL
>       - TimeWindow - Adjust for correlation timing between file access and script execution
>       - KnownToolsSignature - Extend to include known GPP parsing tool names or script hashes
>       - HostType - Distinguish between expected access from DCs vs. lateral movement from workstations
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0102-network-share-access|Network Share Access]]
>   - [[kb/mitre/analytics/AN1082-analytic-1082|AN1082 - Identifies use of sh/bash/zsh in suspicious context, such as user scripts launched from non-standard apps (e.g., Preview.app), embedded in LaunchDaemons, or executed outside Ter...]]
>     - Log Sources
>       - macos:unifiedlog - log stream --predicate 'eventMessage contains "exec"'
>       - macos:osquery - launchd + process_events
>       - macos:syslog - system.log, asl.log
>     - Mutable Elements
>       - ScriptLocation - Execution from /Users/Shared, ~/Library/LaunchAgents, /tmp.
>       - ParentProcess - Shells spawned from Preview, Safari, or AppleScript.
>       - UserRole - Detection thresholds may differ for admin vs standard users.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1442-analytic-1442|AN1442 - Detects AppleScript or Objective-C usage to generate fake authentication windows (e.g., using display dialog or NSAlert) from user-launched or persistence-related processes.]]
>     - Log Sources
>       - macos:unifiedlog - subsystem=com.apple.Security or com.apple.applescript
>       - macos:osquery - process_events
>     - Mutable Elements
>       - ScriptContent - AppleScript snippets like 'display dialog' or 'with hidden answer'
>       - ProcessPath - Tune out Apple-signed and expected automation tasks
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1502-analytic-1502|AN1502 - Monitor for suspicious use of cloud-native administrative command services (e.g., AWS Systems Manager Run Command, Azure RunCommand, GCP OS Config) to execute code inside VMs. D...]]
>     - Log Sources
>       - AWS:CloudTrail - SendCommand, StartSession, ExecuteCommand: Unexpected AWS Systems Manager command execution targeting EC2 instances
>       - azure:activity - Microsoft.Compute/virtualMachines/runCommand/action: Abnormal initiation of Azure RunCommand jobs or PowerShell/Bash payloads
>       - azure:vmguest - Unexpected execution of cloud agent processes (e.g., WindowsAzureGuestAgent.exe, ssm-agent) followed by arbitrary script or binary execution
>     - Mutable Elements
>       - UserContext - Differentiate between known admin/service accounts and non-administrative users triggering RunCommand or SSM.
>       - TimeWindow - Correlate cloud control-plane API calls with host-side execution events within a bounded timeframe (e.g., 5 minutes).
>       - AllowedScripts - Whitelist approved scripts or automation invoked via RunCommand to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1569-analytic-1569|AN1569 - Detects abnormal HID device enumeration via I/O Registry (ioreg -p IOUSB) and keystroke injection targeting AppleScript, osascript, or PowerShell equivalents. Defender correlate...]]
>     - Log Sources
>       - macos:unifiedlog - New IOUSB keyboard/HID device enumerated with suspicious attributes
>       - macos:unifiedlog - osascript, AppleScript, or Python execution triggered immediately after HID connection
>     - Mutable Elements
>       - AllowedAppleScripts - Whitelist of AppleScripts expected in the environment, to minimize false positives.
>       - TimeWindow - Timeframe between HID injection and script execution considered suspicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>   - [[kb/mitre/analytics/AN1619-analytic-1619|AN1619 - Account discovery via VBA macros, COM objects, or embedded scripting.]]
>     - Log Sources
>       - m365:unified - Scripted Activity
>     - Mutable Elements
>       - MacroName - Alert on auto-running macros accessing directory or user info.
>       - ExecutionScope - Focus on macros invoking LDAP, ADODB, or WMI queries.
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>   - [[kb/mitre/analytics/AN2063-analytic-2063|AN2063 - Detection identifies execution of scripts or files that appear visually benign (low printable character ratio) but result in runtime decoding, dynamic evaluation, and subsequent...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - AllocationSizeThreshold - To tune for atypical virtual memory allocations that might indicate non-rendering characters in dense files
>       - ExecutionContext - Allows tuning for atypical processes from script execution (e.g., powershell.exe, wscript.exe, mshta.exe)
>       - UnicodeDensityThreshold - Tune for invisible characters, or atypical amounts of Unicode characters (U+...)
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - Script - None
> - m365:office - VBA auto_open, auto_close, or document_open events
> - macos:unifiedlog - log stream --predicate 'eventMessage contains "python"'
> - linux:syslog - /var/log/syslog
> - WinEventLog:System - EventCode=1502, 1503
> - macos:unifiedlog - log stream --predicate 'eventMessage contains "wscript" OR "vbs"'
> - macos:unifiedlog - osascript or AppleScript invocation modifying UI
> - networkdevice:runtime - runtime
> - macos:unifiedlog - log
> - esxi:vmkernel - boot
> - macos:unifiedlog - AppleScript creating login item via 'System Events' dictionary
> - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
> - WinEventLog:Application - Stored procedure creation, modification, or xp_cmdshell invocation via SQL logs or SQL Server auditing
> - ApplicationLogs:SQL - Stored procedure creation or modification with shell invocation (e.g., system(), exec())
> - macos:unifiedlog - subsystem=launchservices
> - WinEventLog:PowerShell - Set-ADUser or Set-ADAuthenticationPolicy with MFA attributes disabled
> - EDR:scriptblock - Process Tree + Script Block Logging
> - linux:syslog - boot logs
> - m365:defender - ScriptBlockLogging + AMSI
> - macos:unifiedlog - log stream with predicate 'eventMessage CONTAINS "osascript"'
> - etw:Microsoft-Antimalware-Scan-Interface - Amsi/Script content + API verdicts during in-memory staging
> - esxi:shell - None
> - WinEventLog:System - EventCode=4016, 5312
> - auditd:PROCTITLE - scripting loop invoking sleep/ping
> - WinEventLog:PowerShell - Scripts with references to XML parsing, AES decryption, or gpprefdecrypt logic
> - macos:syslog - system.log, asl.log
> - macos:osquery - exec: Unexpected execution of osascript or AppleScript targeting sensitive apps
> - macos:unifiedlog - subsystem=com.apple.Security or com.apple.applescript
> - azure:activity - Microsoft.Compute/virtualMachines/runCommand/action: Abnormal initiation of Azure RunCommand jobs or PowerShell/Bash payloads
> - EDR:AMSI - Malicious inline C#/script blobs embedded in MSBuild projects if intercepted by AMSI-aware loaders (rare but possible via chained LOLBins)
> - macos:unifiedlog - osascript, AppleScript, or Python execution triggered immediately after HID connection
> - m365:unified - Scripted Activity
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0029
