---
aliases:
  - "DC0063"
  - "Windows Registry Key Modification"
canonical_id: "mitre:data_component:DC0063"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0063"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/data-components/DC0063"
generated: true
generated_at: "2026-05-04T08:12:46.337127+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0063-windows-registry-key-modification.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.273Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0063"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "EventCode=4657"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=4663, 4670, 4656"
    name: "WinEventLog:Security"
  -
    channel: "StubPath value written under HKLM\\SOFTWARE\\Microsoft\\Active Setup\\Installed Components"
    name: "WinEventLog:Sysmon"
  -
    channel: "MacroSecuritySettingsChanged or SafeModeDisabled"
    name: "m365:unified"
  -
    channel: "EventCode=13, 14"
    name: "WinEventLog:Sysmon"
  -
    channel: "modification to Winlogon registry keys such as Shell, Notify, or Userinit"
    name: "WinEventLog:Security"
  -
    channel: "Registry key modification HKLM\\Software\\Policies\\Microsoft\\Windows NT\\DNSClient\\EnableMulticast"
    name: "WinEventLog:Security"
  -
    channel: "g_CiOptions modification or SIP state change"
    name: "macos:unifiedlog"
  -
    channel: "Autoruns reports DLLs in AppInit_DLLs key"
    name: "WinEventLog:Sysmon"
mitre_mitigations: []
mitre_modified: "2026-03-13T23:12:09.029Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--da85d358-741a-410d-9433-20d6269a6170"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/data-components/DC0063"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0009"
  - "mitre:analytic:AN0021"
  - "mitre:analytic:AN0024"
  - "mitre:analytic:AN0051"
  - "mitre:analytic:AN0074"
  - "mitre:analytic:AN0094"
  - "mitre:analytic:AN0113"
  - "mitre:analytic:AN0118"
  - "mitre:analytic:AN0123"
  - "mitre:analytic:AN0133"
  - "mitre:analytic:AN0137"
  - "mitre:analytic:AN0153"
  - "mitre:analytic:AN0170"
  - "mitre:analytic:AN0176"
  - "mitre:analytic:AN0235"
  - "mitre:analytic:AN0240"
  - "mitre:analytic:AN0243"
  - "mitre:analytic:AN0251"
  - "mitre:analytic:AN0287"
  - "mitre:analytic:AN0311"
  - "mitre:analytic:AN0323"
  - "mitre:analytic:AN0341"
  - "mitre:analytic:AN0360"
  - "mitre:analytic:AN0406"
  - "mitre:analytic:AN0441"
  - "mitre:analytic:AN0520"
  - "mitre:analytic:AN0535"
  - "mitre:analytic:AN0577"
  - "mitre:analytic:AN0580"
  - "mitre:analytic:AN0583"
  - "mitre:analytic:AN0589"
  - "mitre:analytic:AN0595"
  - "mitre:analytic:AN0609"
  - "mitre:analytic:AN0622"
  - "mitre:analytic:AN0629"
  - "mitre:analytic:AN0667"
  - "mitre:analytic:AN0687"
  - "mitre:analytic:AN0694"
  - "mitre:analytic:AN0764"
  - "mitre:analytic:AN0778"
  - "mitre:analytic:AN0781"
  - "mitre:analytic:AN0823"
  - "mitre:analytic:AN0862"
  - "mitre:analytic:AN0871"
  - "mitre:analytic:AN0880"
  - "mitre:analytic:AN0894"
  - "mitre:analytic:AN0909"
  - "mitre:analytic:AN0932"
  - "mitre:analytic:AN0933"
  - "mitre:analytic:AN0973"
  - "mitre:analytic:AN0975"
  - "mitre:analytic:AN0995"
  - "mitre:analytic:AN1001"
  - "mitre:analytic:AN1028"
  - "mitre:analytic:AN1029"
  - "mitre:analytic:AN1030"
  - "mitre:analytic:AN1032"
  - "mitre:analytic:AN1094"
  - "mitre:analytic:AN1097"
  - "mitre:analytic:AN1116"
  - "mitre:analytic:AN1133"
  - "mitre:analytic:AN1153"
  - "mitre:analytic:AN1185"
  - "mitre:analytic:AN1186"
  - "mitre:analytic:AN1195"
  - "mitre:analytic:AN1221"
  - "mitre:analytic:AN1222"
  - "mitre:analytic:AN1246"
  - "mitre:analytic:AN1271"
  - "mitre:analytic:AN1274"
  - "mitre:analytic:AN1303"
  - "mitre:analytic:AN1319"
  - "mitre:analytic:AN1323"
  - "mitre:analytic:AN1366"
  - "mitre:analytic:AN1369"
  - "mitre:analytic:AN1384"
  - "mitre:analytic:AN1436"
  - "mitre:analytic:AN1446"
  - "mitre:analytic:AN1447"
  - "mitre:analytic:AN1452"
  - "mitre:analytic:AN1495"
  - "mitre:analytic:AN1527"
  - "mitre:analytic:AN1536"
  - "mitre:analytic:AN1551"
  - "mitre:analytic:AN1575"
  - "mitre:analytic:AN1588"
  - "mitre:analytic:AN1595"
  - "mitre:analytic:AN1598"
  - "mitre:analytic:AN2043"
  - "mitre:data_component:DC0063"
related_mitre_ids:
  - "DC0063"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T08:12:44.163959+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/data-components/DC0063"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Windows Registry Key Modification"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.0"
ws_path: "ws/mitre/data-components/DC0063-windows-registry-key-modification.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Changes made to an existing registry key or its values. These modifications can include altering permissions, modifying stored data, or updating configuration settings.
>
> *Data Collection Measures:*
>
> - Windows Event Logs
>     - Event ID 4657 - Registry Value Modified: Logs changes to registry values, including modifications to startup entries, security settings, or system configurations.
> - Sysmon (System Monitor) for Windows
>     - Sysmon Event ID 13 - Registry Value Set: Captures changes to specific registry values.
>     - Sysmon Event ID 14 - Registry Key & Value Renamed: Logs renaming of registry keys, which may indicate evasion attempts.
> - Endpoint Detection and Response (EDR) Solutions
>     - Monitor registry modifications for suspicious behavior.

![[ws/mitre/data-components/DC0063-windows-registry-key-modification]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0009-analytic-0009|AN0009 - Abnormal modification of the PATH environment variable or registry keys controlling system paths, combined with execution of binaries named after legitimate system tools from us...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - MonitoredRegistryKeys - PATH environment keys under HKCU and HKLM to monitor for changes.
>       - SuspiciousBinaryList - List of high-value system binaries commonly hijacked (e.g., net.exe, python.exe, powershell.exe).
>       - TimeWindow - Correlation window between PATH modification and execution of a hijacked binary.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0021-analytic-0021|AN0021 - Adversary manipulates dependencies/dev tools used by developers or CI: a package manager (npm/yarn/pnpm, pip/pipenv, nuget/dotnet, chocolatey/winget, maven/gradle) or a compiler...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Microsoft-Windows-CodeIntegrity/Operational - Invalid/Unsigned image when developer tool launches newly installed binaries
>       - NSM:Flow - First-time outbound connections to package registries or unknown hosts immediately after restore/build
>     - Mutable Elements
>       - TimeWindow - Correlate file write by package manager to first execution and egress (default 90 minutes).
>       - ApprovedRegistries - Allow-listed registries (e.g., registry.npmjs.org, pypi.org, nuget.org, maven.apache.org, company proxies/CDNs).
>       - DevHosts - Limit analytics to engineering endpoints/CI agents to reduce noise.
>       - TrustedPublishers - Code-signing publishers acceptable for dev tools.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0024-analytic-0024|AN0024 - Correlates unexpected modifications to WMI event filters, scheduled task triggers, or registry autorun keys with subsequent execution of non-standard binaries by SYSTEM-level pr...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4698
>       - WinEventLog:WMI - Creation or modification of __EventFilter, __FilterToConsumerBinding, or CommandLineEventConsumer
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - UserContext - Filters triggering on SYSTEM or LOCAL SERVICE vs. user-initiated triggers
>       - TimeWindow - Correlates trigger definition and execution timing (e.g., within 5 minutes)
>       - PathAnomalyThreshold - Process or binary path deviation scoring for execution anomalies
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0008-wmi-creation|WMI Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0051-analytic-0051|AN0051 - Correlated modification of AppCompat registry keys and execution of sdbinst.exe to install custom shim databases. Followed by DLL injection via shim behavior into target applica...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - CustomShimPathAllowlist - Filter out known-good .sdb paths in AppPatch\Custom folders
>       - TimeWindow - Tunable window for correlating registry modification and sdbinst.exe execution
>       - DLLInjectionTarget - Expected target applications or binaries for injected DLLs
>       - UserContext - Limit alerting to admin or SYSTEM-context initiated shim installations
>       - ShimCommandLinePattern - Expected or benign sdbinst.exe command-line patterns to exclude
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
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
>   - [[kb/mitre/analytics/AN0094-analytic-0094|AN0094 - Defenders can observe suspicious replacement or tampering of system accessibility binaries (e.g., utilman.exe, sethc.exe, osk.exe) and anomalous modifications to registry keys u...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=15
>     - Mutable Elements
>       - TimeWindow - Time between registry modification and suspicious binary execution (e.g., < 1 hour) can be tuned.
>       - TargetBinaryNames - Specific binaries monitored (e.g., utilman.exe, sethc.exe) can be adjusted per OS version and risk tolerance.
>       - ParentProcess - Parent process of cmd.exe (e.g., winlogon.exe) may vary across legitimate and adversarial cases.
>       - UserContext - Context of SYSTEM account execution vs. administrative sessions may influence tuning.
>       - CommandLineContains - Tunable patterns such as launching cmd.exe, powershell, or LOLBins from accessibility binaries.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0113-analytic-0113|AN0113 - Detects adversary activity that removes persistence artifacts such as services, registry keys, scheduled tasks, user accounts, and binaries through commands like `sc delete`, `s...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4726, 4657
>       - WinEventLog:TaskScheduler - EventCode=106
>       - WinEventLog:Security - EventCode=4657
>     - Mutable Elements
>       - TargetRegistryPathRegex - Filters known persistence keys like Run/RunOnce, Image File Execution Options
>       - DeletedScheduledTaskName - Monitors known or suspicious task names deleted post-persistence
>       - DeletedAccountGroupScope - Focuses on highly privileged or recently created accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0009-user-account-deletion|User Account Deletion]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0118-analytic-0118|AN0118 - Detects abuse of verclsid.exe to execute COM objects by monitoring process creation, CLSID arguments, DLLs or scriptlet engines loaded into memory, and If the CLSID points to re...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - AllowedCLSIDs - Baseline CLSIDs frequently invoked by verclsid.exe in normal shell extension verification.
>       - ParentProcessFilter - Unusual parents (e.g., winword.exe, excel.exe) spawning verclsid.exe should be treated as suspicious.
>       - TimeWindow - Correlation window between verclsid.exe start, module load, and network activity.
>       - ExternalIPRange - Restrict detection to external IPs not in approved ranges to cut noise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0123-analytic-0123|AN0123 - Installation of a new browser extension followed by suspicious file writes or outbound network connections to untrusted domains by the browser process.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - UserContext - Extension installation by privileged or domain users may require higher scrutiny
>       - BrowserExecutablePath - Custom or portable browsers may not match default paths
>       - ExtensionInstallPath - Installation paths may vary by version or user profile
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0133-analytic-0133|AN0133 - Detects attempts to clear RDP/network history and modify network configuration artifacts through command execution, registry key deletion, firewall rule changes, and suspicious...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=1
>       - EDR:cli - Command Line Telemetry
>       - WinEventLog:Security - Firewall Rule Modification
>     - Mutable Elements
>       - TargetPathRegex - Filter file/registry paths like *\Terminal Server Client\* or *Default.rdp*
>       - TimeWindow - Correlate command/registry edits within close proximity to suspicious connection activity
>       - UserContext - Detect cleanup behavior from non-interactive or SYSTEM accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0051-firewall-rule-modification|Firewall Rule Modification]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0137-analytic-0137|AN0137 - An adversary writes or drops a malicious Office Add-in (e.g., WLL, XLL, COM) to a trusted directory or modifies registry keys to load malicious add-ins on Office application lau...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=2
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - AddInExtension - Malicious add-ins may have varying extensions (.wll, .xll, .dll, .vsto)
>       - TrustedPath - Office trusted add-in paths may differ across enterprise configurations
>       - RegistryPath - Registry keys used to load add-ins may be version- and app-specific
>       - ChildProcessName - Office processes spawning mshta.exe, powershell.exe, or rundll32.exe are abnormal
>       - TimeWindow - Add-in loading may occur only during Office launch windows
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0153-analytic-0153|AN0153 - Detection of unauthorized modifications to Windows root certificate stores by monitoring registry keys, certificate installation processes, and creation of new certificate entri...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=12
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TrustedRootHashList - Baseline list of root certificate hashes; defenders can tune based on organizational certificate policies.
>       - MonitoredProcesses - Processes associated with certificate management that should be flagged if executed by non-admin users or in unusual contexts.
>       - TimeWindow - Correlation window for registry modifications, certificate installation, and process creation to strengthen detection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0056-windows-registry-key-creation|Windows Registry Key Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0170-analytic-0170|AN0170 - Detects modification of registry keys used for default file handlers, followed by anomalous process execution from user-initiated file opens. This includes tracking changes unde...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4672
>     - Mutable Elements
>       - TimeWindow - Defines how long after the registry modification to correlate a suspicious process execution
>       - UserContext - Tune to ignore known admin or installer behavior in specific user profiles
>       - SuspiciousHandlerPathRegex - Pattern match for suspicious handler paths (e.g., powershell.exe, rundll32.exe)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0176-analytic-0176|AN0176 - Unquoted service or shortcut paths that contain spaces and allow path interception by higher-level executables. Defender observes registry service configurations with unquoted p...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=15
>     - Mutable Elements
>       - MonitoredServices - List of critical services to check for unquoted paths in ImagePath registry keys.
>       - SuspiciousBinaryList - Executables with names matching potential interception targets (e.g., program.exe, net.exe).
>       - TimeWindow - Correlation interval between file creation in parent directories and execution of unquoted path process.
>       - BaselineServiceConfig - Known good service paths for comparison against modified or unquoted values.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0235-analytic-0235|AN0235 - An adversary running with SYSTEM-level privileges executes commands or accesses registry keys to dump the SAM hive or directly reads sensitive local files from the config direct...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=2
>     - Mutable Elements
>       - CommandLinePattern - Detectable variations include `reg save`, `reg.exe save`, or PowerShell equivalents for dumping SAM/SYSTEM hives.
>       - TargetFilePath - Defenders can tune based on dump file path patterns (e.g., `%TEMP%\sam.save`, `C:\Users\Public\*.dmp`).
>       - RegistryPath - Tune for HKLM\SAM, HKLM\SYSTEM or access via direct \Device\Harddisk paths.
>       - TimeWindow - Temporal gap between SAM and SYSTEM hive dumping can be tuned (e.g., 3 minutes).
>       - ParentProcessName - Useful for suppressing known-good access (e.g., backup tools).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0240-analytic-0240|AN0240 - Defender observes execution of commands like `tasklist`, `sc query`, `reg query`, or PowerShell WMI/Registry queries targeting known backup products (e.g., Veeam, Acronis, Crash...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - KnownBackupVendors - List of software vendors to match in command-line or registry queries
>       - UserContextScope - Focus on low-privilege or interactive user contexts rather than service accounts
>       - SuspiciousParentProcesses - Flag execution from scripting tools, interpreters, or LOLBins
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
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
>   - [[kb/mitre/analytics/AN0251-analytic-0251|AN0251 - Installation or execution of a malicious browser or IDE extension, followed by abnormal registry entries or outbound network connections from the host application]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - Image - Path of browser or IDE launching subprocesses—may vary depending on installed applications
>       - ParentImage - Legitimate parent-child process relationships for known safe extensions
>       - RegistryPath - Expected registry keys under HKCU/HKLM for installed extensions
>       - TimeWindow - Tunable interval to correlate extension install with follow-on C2 traffic
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0311-analytic-0311|AN0311 - Monitoring modification and execution of user or system logon scripts such as in registry Run keys or startup folders.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:TaskScheduler - EventCode=106
>     - Mutable Elements
>       - TargetObject - Registry path that may vary by user or policy configuration.
>       - ParentProcessName - Can be tuned to known parent processes to reduce false positives.
>       - TimeWindow - Logon activity clustered during specific user shifts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0323-analytic-0323|AN0323 - Abuse of safe mode via BCD modification, boot configuration utilities (bcdedit.exe, bootcfg.exe), and registry persistence under SafeBoot keys. Defender view: suspicious boot co...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=12
>     - Mutable Elements
>       - SafeBootRegistryPaths - Customize monitored registry paths for safe mode service additions.
>       - AllowedAdminTools - Whitelist legitimate administrative use of bcdedit/bootcfg for troubleshooting.
>       - TimeWindow - Correlate registry modifications and boot configuration commands within a short timeframe.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0056-windows-registry-key-creation|Windows Registry Key Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0341-analytic-0341|AN0341 - Behavioral correlation of privileged registry key creation under the W32Time TimeProviders path combined with a new DLL written to disk and potential process activity by LocalSe...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - RegistryPathScope - May need to be tuned to only monitor `W32Time\TimeProviders` subkey path for performance optimization
>       - UserContext - Should focus on activity from administrative or SYSTEM accounts
>       - TimeWindow - Controls correlation window between registry modification and DLL drop
>       - DllPathEntropyThreshold - Used for anomaly scoring on DLL path patterns (e.g., random names or temp directories)
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0360-analytic-0360|AN0360 - Suspicious use of scripting parameters or registry edits to hide process windows (e.g., powershell.exe -WindowStyle Hidden, or registry modifications pushing window positions of...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - HiddenProcessScope - Restrict to processes where hidden execution is unexpected (e.g., PowerShell, cmd, wscript).
>       - ParentProcessCorrelation - Correlate hidden execution with suspicious parent processes to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0406-analytic-0406|AN0406 - Detection of firewall tampering by monitoring processes executing netsh, PowerShell Set-NetFirewallProfile, or sc stop mpssvc. Registry modifications under HKLM\SYSTEM\CurrentCo...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - MonitoredCommands - List of admin tools and scripts allowed to legitimately modify firewall settings.
>       - AlertThreshold - Number of firewall rule changes within a time window before triggering alert.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0441-analytic-0441|AN0441 - Unusual screensaver (.scr) executions correlated with recent registry modifications to HKCU\Control Panel\Desktop values such as SCRNSAVE.exe, ScreenSaveTimeout, and ScreenSaveA...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - TimeWindow - Adjust the user inactivity threshold that defines 'screensaver trigger window'; shorter timeouts may increase sensitivity.
>       - SuspiciousPathRegex - Allow tuning based on expected paths for legitimate .scr files vs suspicious locations (e.g., user temp directories).
>       - ParentProcessAllowList - Allowlisting known legitimate initiators of .scr files (e.g., user32.dll context) to reduce false positives.
>       - RegistryEditorProcessName - Monitor for registry modification performed by unusual processes (e.g., powershell.exe, reg.exe).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0520-analytic-0520|AN0520 - Monitors sequences involving deletion/modification of logs, registry keys, scheduled tasks, or prefetch files following suspicious process activity or elevated access escalation.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=23
>       - WinEventLog:Security - EventCode=1102
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - TimeWindow - Correlate indicator removal within X mins after persistence/setup activities
>       - TargetFilePathPattern - Customize detection to log file paths or common registry hives
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0535-analytic-0535|AN0535 - Detection of attempts to disable or tamper with Windows Event Logging. This includes stopping or disabling the EventLog service, modifying registry keys related to EventLog and...]]
>     - Log Sources
>       - WinEventLog:System - EventCode=7035
>       - WinEventLog:Security - EventCode=1102
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - AuthorizedAdminAccounts - List of accounts authorized to legitimately modify audit policies or disable services.
>       - TimeWindow - Correlation window between registry modification, service stop, and audit policy commands.
>       - ServiceNames - Customizable set of monitored services such as EventLog, Sysmon, or custom loggers.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0577-analytic-0577|AN0577 - DLL hijacking behaviors including unexpected DLL loads from non-standard directories, replacement of DLLs, phantom DLL insertion, redirection file creation, and substitution of...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=15
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - AllowedDllPaths - Known safe DLL directories to suppress false positives (e.g., C:\Windows\System32).
>       - ProcessAllowList - Applications expected to load DLLs from non-standard locations (e.g., development tools).
>       - TimeWindow - Correlation interval between DLL file creation, registry changes, and module load.
>       - HashBaseline - Baseline hashes for legitimate DLLs used to detect substitution.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0580-analytic-0580|AN0580 - Detects suspicious registry modifications under `HKLM\SYSTEM\CurrentControlSet\Control\Print\Monitors\*\Driver`, DLL loads by `spoolsv.exe` of non-standard or unsigned modules,...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=13
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Application - API call to AddMonitor invoked by non-installer process
>     - Mutable Elements
>       - TargetDLLDirectory - Expected directory path for legitimate monitor DLLs (e.g., C:\Windows\System32)
>       - SignedImageValidation - Enable/disable signature validation on DLLs loaded by spoolsv.exe
>       - UserContextScope - Define whether only SYSTEM/user installs are expected to make changes to the port monitor registry keys
>       - TimeWindow - Timeframe between registry modification and subsequent spoolsv.exe DLL load
>       - AddMonitorCallContext - Filter on calling process of AddMonitor API to detect anomalies outside installer/updater
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0583-analytic-0583|AN0583 - Registry modification of the LSA Authentication Packages key followed by LSASS loading a non-standard or unsigned DLL. This includes unusual write access to `HKLM\SYSTEM\Current...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - TimeWindow - Time between registry write and DLL load; tune based on reboot cycles or scheduled maintenance
>       - ImageSignatureStatus - Allow listing of known signed LSASS-authenticated DLLs versus unknown/untrusted ones
>       - RegistryPathScope - Allow tuning for subkeys beyond just `Authentication Packages` (e.g., `Security Packages`, `Notification Packages`)
>       - UserContext - Correlate user responsible for registry edit; tune for expected administrative/service accounts
>       - ParentProcess - Validate process lineage for registry modification; expected tools like `reg.exe` or `powershell.exe`
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0589-analytic-0589|AN0589 - Registry read access associated with suspicious or non-interactive processes querying system config, installed software, or security settings.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - TargetRegistryPath - Focus detection on registry hives or keys likely to reveal environment info (e.g., HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion).
>       - ParentProcess - May tune for suspicious parent processes such as cmd.exe, wscript.exe, or mshta.exe.
>       - TimeWindow - Controls how closely registry access must follow process creation for correlation.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0595-analytic-0595|AN0595 - Adversary modifies or replaces the Terminal Services DLL (`termsrv.dll`) or changes the associated `ServiceDll` Registry value to load an arbitrary or patched DLL that enables p...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TargetDLLPath - Defenders may tune for non-standard DLLs loaded by svchost.exe or termsrv.exe processes.
>       - RegistryKeyTarget - Environment-specific variations in the path to `ServiceDll` registry key (e.g., nested group policies).
>       - TimeWindow - Correlation time window for registry change followed by DLL load or svchost restart.
>       - ParentProcessName - Some environments may spawn registry changes from automation tools or administrative scripts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0609-analytic-0609|AN0609 - Unusual modifications to service binary paths, registry keys, or DLL load paths resulting in alternate execution flow. Defender observes registry key modifications, suspicious f...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - ServiceBaseline - Expected registry keys and service paths for comparison.
>       - AllowedDllPaths - Directories considered valid for DLL loading.
>       - TimeWindow - Correlation interval between registry/file modification and process execution.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0622-analytic-0622|AN0622 - Abuse of mmc.exe to execute non-Microsoft or user-staged .msc files and malicious COM CLSIDs. Behavioral chain: (1) suspicious mmc.exe invocation with /a or -Embedding and non-s...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=12
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Microsoft-Windows-COM/Operational - CLSID activation events where ProcessName=mmc.exe and CLSID not in allowed baseline
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - TimeWindow - Correlation window (e.g., 5–10 minutes) tying .msc creation → mmc.exe start → module loads → COM/net activity.
>       - AllowedMSCList - Set of Microsoft-supplied .msc names/paths allowed in the environment to suppress noise.
>       - SuspiciousMSCPathRegex - Regex for user-writable and network paths indicating risky .msc staging (Users, AppData, Downloads, Desktop, UNC).
>       - AllowedCLSIDs - Baseline of CLSIDs expected to be activated by mmc.exe; alert on unknown/new.
>       - ParentProcessAllowList - Expected parents for mmc.exe (explorer.exe, services) vs. unusual (powershell, wscript, office apps).
>       - SignedToUnsignedTransition - Flag when signed mmc.exe results in loading unsigned DLLs.
>       - ExternalIPAllowlist - Approved external ranges/domains to exclude when mmc.exe makes network requests.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0056-windows-registry-key-creation|Windows Registry Key Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0629-analytic-0629|AN0629 - Unauthorized creation or modification of DLLs loaded by LSASS, abnormal registry values under LSA extensions, and anomalous DLL load activity into the lsass.exe process context—...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=3033
>       - WinEventLog:Sysmon - EventCode=6
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=2
>       - WinEventLog:Sysmon - EventCode=12
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - TimeWindow - Correlate DLL file creation/modification with LSASS execution within a configurable timeframe (e.g., 5 min)
>       - ImagePathPattern - Tune based on known legitimate LSASS plugin DLL paths
>       - SignatureValidation - Flag unsigned DLLs loaded into lsass.exe or those signed by unexpected publishers
>       - RegistryKeyScope - Scope to specific registry keys: HKLM\SYSTEM\CurrentControlSet\Control\Lsa\Authentication Packages
>       - FileHashAllowList - Exclude known-good LSASS plugin DLLs based on cryptographic hash
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0056-windows-registry-key-creation|Windows Registry Key Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0079-driver-load|Driver Load]]
>   - [[kb/mitre/analytics/AN0667-analytic-0667|AN0667 - Correlates registry modifications to EventLog or WMI Autologger keys, suspicious use of Set-EtwTraceProvider, and Sysmon configuration changes. Defender sees interruption or red...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=16
>       - WinEventLog:Security - EventCode=4657
>     - Mutable Elements
>       - MonitoredETWProviders - List of ETW providers to baseline and monitor for unexpected removal.
>       - AuthorizedConfigChanges - Whitelist of expected admin actions modifying Sysmon or ETW configurations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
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
>   - [[kb/mitre/analytics/AN0694-analytic-0694|AN0694 - Defenders observe command-line executions or API-based registry reads targeting sensitive paths like HKLM or HKCU with keyword filters such as 'password', 'cred', or 'logon'. Ty...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - EDR:hunting - Behavioral rule for registry enumeration under credential-related paths
>     - Mutable Elements
>       - KeywordMatch - List of strings searched in registry queries (e.g., password, credential, login). May need to expand for localized OS or app-specific terms.
>       - ParentProcessFilter - Parent process used for registry access. Can tune for suspicious ancestry (e.g., cmd.exe > reg.exe vs. services.exe > reg.exe).
>       - TimeWindow - Time-based correlation window for detecting chained activity between registry reads and subsequent credential use or exfiltration.
>       - RegistryHiveScope - HKLM vs. HKCU vs. others. May limit scope to user or system context depending on risk appetite.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0050-windows-registry-key-access|Windows Registry Key Access]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0764-analytic-0764|AN0764 - Correlation of registry key modification for Run/RunOnce with abnormal parent-child process relationships and outlier execution at user logon or system startup]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - ParentProcessName - Customize based on expected parent-child process lineage for autostarts
>       - StartupRegistryPath - May vary based on organization policy or installed software
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0778-analytic-0778|AN0778 - Monitor for abnormal creation or modification of Windows services (e.g., via sc.exe, PowerShell, or API calls) that load non-standard executables. Correlate registry changes in...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4697
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - ServiceAllowlist - Known good services and installers that regularly modify or create services
>       - TimeWindow - Threshold for correlating service creation with unusual process execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0781-analytic-0781|AN0781 - Behavior chain involving abnormal registry modifications via CLI, PowerShell, WMI, or direct API calls, especially targeting persistence, privilege escalation, or defense evasio...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - RegistryKeyPathPatterns - Environment-specific list of monitored or critical registry keys, e.g., Run, Services, Security Settings, LSASS
>       - ParentProcessAllowList - Allowlist of legitimate registry tools (e.g., regedit.exe, msiexec.exe); used to filter known safe writes
>       - TimeWindow - Correlate registry change with nearby process/service execution within a defined timeframe
>       - SignatureCheck - Flag unsigned executables or abnormal parent-child lineage performing registry modification
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0823-analytic-0823|AN0823 - Detects suspicious DNS/ARP poisoning attempts, unauthorized modifications to registry/network configuration, or abnormal TLS downgrade activity. Correlates changes in system con...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - MonitoredRegistryPaths - Specific network stack and DNS registry keys that vary by enterprise configuration.
>       - DowngradeCipherList - List of weak/legacy ciphers tuned per environment for TLS downgrade detection.
>       - TimeWindow - Correlation period between config changes and abnormal network connections.
>     - Data Components
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0862-analytic-0862|AN0862 - Adversary ships a tampered application or update: an updater/installer (msiexec/setup/update.exe/vendor service) writes or replaces binaries; on first run it spawns scripts/shel...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=6
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Microsoft-Windows-CodeIntegrity/Operational - Unsigned or invalid image for newly installed/updated binaries
>       - NSM:Flow - First-time egress to non-approved update hosts right after install/update
>     - Mutable Elements
>       - TimeWindow - Correlate write→first-run→egress (default 90 minutes).
>       - ApprovedUpdateHosts - Allow-list of vendor update endpoints, enterprise proxy/cache.
>       - ApprovedSigners - Code-signing publishers allowed for programs/services.
>       - ProgramPaths - Monitored install locations (e.g., C:\Program Files, C:\ProgramData, %LOCALAPPDATA%).
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0079-driver-load|Driver Load]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0871-analytic-0871|AN0871 - Multi-event correlation of Registry creation under Active Setup with anomalous execution of processes at user logon. Behavioral patterns include creation/modification of HKLM Ac...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4672
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=12
>     - Mutable Elements
>       - TimeWindow - Correlate registry change and process execution within a specific user logon session (e.g., 5–10 minutes)
>       - ParentProcessName - Expected parent processes for Active Setup launched binaries (e.g., explorer.exe). Deviations may indicate abuse.
>       - StubPathValueEntropy - Degree of randomness/uncommonness in StubPath values. High entropy may indicate obfuscation.
>       - SignedBinaryStatus - Flag if launched binary in StubPath is unsigned or uncommon for baseline
>       - RegistryKeyOwner - Check which user/context added the Active Setup key to detect privilege abuse
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0056-windows-registry-key-creation|Windows Registry Key Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0880-analytic-0880|AN0880 - Adversaries create the 'Office Test\Special\Perf' registry key and specify a malicious DLL path that is auto-loaded when an Office application starts. This DLL is injected into...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Microsoft-Office-Alerts - Unexpected DLL or component loaded at Office startup
>     - Mutable Elements
>       - RegistryPath - Path to 'Office test\Special\Perf' may vary by Office version, 32/64-bit, or architecture (HKCU vs HKLM)
>       - DLLPath - Injected DLL may reside in different user-writable locations (e.g., %APPDATA%, %TEMP%, or network shares)
>       - OfficeProcessName - Process name (e.g., winword.exe, excel.exe) may vary by Office deployment and usage
>       - TimeWindow - Time between DLL registry creation and first Office execution may vary depending on user activity
>       - UserContext - Malicious DLL may target only specific users, necessitating correlation with interactive logon sessions
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0894-analytic-0894|AN0894 - Disabling of security macros or safe mode settings within Word/Excel/Outlook. Detect registry edits or configuration file changes that weaken macro enforcement.]]
>     - Log Sources
>       - m365:unified - MacroSecuritySettingsChanged or SafeModeDisabled
>     - Mutable Elements
>       - ApplicationScope - Specify which Office applications are monitored for macro security configuration changes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0909-analytic-0909|AN0909 - Unusual execution of virtualization binaries (VBoxManage.exe, vmware-vmx.exe, vmwp.exe) with headless or suppressed notification arguments. Registry and service modifications li...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:System - EventCode=7045
>       - WinEventLog:Security - EventCode=4657
>     - Mutable Elements
>       - VirtualizationBinaryWhitelist - Exclude known administrative VM software usage in enterprise environments.
>       - TimeWindow - Correlate registry and service modifications with VM process starts within a narrow time frame.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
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
>   - [[kb/mitre/analytics/AN0933-analytic-0933|AN0933 - Process chains that use native utilities (vssadmin, wbadmin, diskshadow, bcdedit, REAgentC, wmic) with arguments to delete shadow copies, disable recovery, or remove backup cata...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Microsoft-Windows-Backup - Windows Backup Catalog deletion or catalog corruption
>       - WinEventLog:System - Service stopped or RecoveryDisabled set via REAgentC
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - TimeWindow - Used to track rapid recovery feature changes over short intervals
>       - CommandLinePattern - Can be tuned to catch variations in destructive flags (/all, /quiet, -delete)
>       - ParentProcessContext - Tune based on common parent-child chains (e.g., powershell → diskshadow)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0973-analytic-0973|AN0973 - Detects abuse of fileless storage mechanisms such as Registry keys, WMI classes, and Event Logs used to stage payloads, scripts, or encoded content outside traditional files.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Application - WMI Object Creation Events
>     - Mutable Elements
>       - RegistryPathFilter - Scoped to suspicious or abused paths like HKCU\Software\Classes\ or HKLM\SYSTEM\CurrentControlSet\Services\
>       - PayloadEntropyThreshold - Minimum entropy level to flag suspicious registry or WMI content as encoded payloads
>       - TimeWindow - Temporal window for correlating WMI/registry modifications with process creation or network usage
>     - Data Components
>       - [[kb/mitre/data-components/DC0008-wmi-creation|WMI Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0975-analytic-0975|AN0975 - Correlate registry modifications (e.g., UAC bypass registry keys), unusual parent-child process relationships (e.g., control.exe spawning cmd.exe), and unsigned elevated process...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Security - EventCode=4672
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - ElevatedProcessPath - Paths to monitor for unsigned or unexpected elevated binaries
>       - ParentProcessName - Parent-child execution chains that are suspicious in the local environment
>       - TimeWindow - Time between registry modification and elevated process spawn
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0995-analytic-0995|AN0995 - Detection of processes launching downgraded PowerShell versions (e.g., v2) or other legacy binaries that lack logging or security features. Correlates command-line arguments, pr...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4657
>     - Mutable Elements
>       - AllowedInterpreterVersions - Defines which versions of interpreters like PowerShell are permitted in the environment.
>       - RegistryDefenderKeys - Specific registry paths for monitoring Defender/HVCI configurations that may vary by Windows version.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1001-analytic-1001|AN1001 - Registry modifications to HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon\SpecialAccounts\UserList setting user visibility to 0, or creation of user accounts not show...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4720
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - AccountScope - Restrict monitoring to privileged or unexpected accounts.
>       - BaselineHiddenUsers - Whitelist accounts that are intentionally hidden by administrators.
>     - Data Components
>       - [[kb/mitre/data-components/DC0014-user-account-creation|User Account Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1028-analytic-1028|AN1028 - Abuse of Regsvcs.exe or Regasm.exe to execute arbitrary code embedded in .NET assemblies via [ComRegisterFunction]/[ComUnregisterFunction]. Behavioral chain: (1) Process creatio...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=12
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - AssemblyPathRegex - Environment-specific paths to flag (e.g., %TEMP%, Downloads, OneDrive, SMB shares). Helps suppress known-good installers.
>       - SuspiciousFlags - Arguments like /unregister (/u), /codebase, /regfile which may indicate abuse. Tune per enterprise use of regasm/regsvcs.
>       - ParentProcessAllowList - Legitimate parents (e.g., setup.exe, msiexec.exe). Analyst can prune false positives from Office or script hosts.
>       - KnownGoodAssemblies - Hashes or publisher info for approved assemblies commonly registered in the environment.
>       - RegistryKeyAllowList - Approved CLSIDs/ProgIDs written during sanctioned software installs.
>       - TimeWindow - Correlation window (e.g., 5–10 min) between file drop → regasm/regsvcs exec → registry writes → child activity.
>       - SignedToUnsignedTransition - Alert if Microsoft-signed regasm/regsvcs loads or triggers unsigned assemblies/children.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0056-windows-registry-key-creation|Windows Registry Key Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1029-analytic-1029|AN1029 - Detection of AppCert DLL abuse involves correlating registry modifications to the AppCertDLLs key with subsequent unexpected DLL load behavior during process creation events. Sp...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - TargetObject - Registry path for AppCertDLLs may vary by control set or group policy context
>       - ImageLoaded - Loaded DLLs may differ by malware family or environment
>       - ParentImage - Parent processes to monitor for DLL injection can be tuned to exclude known-good cases
>       - TimeWindow - Time correlation between registry modification and DLL load events may vary
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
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
>   - [[kb/mitre/analytics/AN1032-analytic-1032|AN1032 - Correlation of Registry key creation/modification events under known Run/Startup keys with new or unusual binary paths or script-based payloads. Multi-event detection includes r...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Microsoft-Windows-Shell-Core - New startup folder shortcut or binary placed in Startup directory
>     - Mutable Elements
>       - ImagePath - Full path of the binary/script being registered in Run keys. Tunable to exclude known software baselines.
>       - RegistryKeyPath - Tunable list of startup-related registry keys to monitor more/less aggressively based on enterprise software context.
>       - TimeWindow - Correlate registry key creation and process execution within this window. Defaults between 5–10 minutes.
>       - UserContext - Filter for specific user SIDs or exclude known admin/script accounts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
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
>   - [[kb/mitre/analytics/AN1097-analytic-1097|AN1097 - Monitor for runtime data manipulations by detecting suspicious modification of application binaries, API hooking, or unexpected behavior from processes responsible for rendering...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=15
>       - WinEventLog:Security - EventCode=4657
>     - Mutable Elements
>       - MonitoredPaths - Directory paths of business-critical applications where runtime manipulations are most impactful.
>       - HashBaseline - Expected cryptographic hashes of application binaries used for runtime data display.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1116-analytic-1116|AN1116 - Office-based persistence via Office template macros, Outlook forms/rules/homepage, or registry-persistent scripts. Adversary modifies registry keys or Office application directo...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Application - Outlook rule creation, form load, or homepage redirection
>     - Mutable Elements
>       - ParentProcessName - Tune based on expected Office process tree (e.g., WINWORD.EXE spawning cmd.exe)
>       - RegistryPath - Specific keys related to Office startup such as Outlook Today, AddIns, or Template Macros
>       - TimeWindow - Window of process execution after user login or Outlook launch
>       - UserContext - Detect persistence within high-value user mailboxes (e.g., admin, finance, C-suite)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1133-analytic-1133|AN1133 - Monitor Windows Registry modifications to Winlogon keys (Shell, Userinit, Notify) that introduce new executable or DLL paths. Correlate these changes with subsequent DLL loading...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - modification to Winlogon registry keys such as Shell, Notify, or Userinit
>       - Autoruns:RegistryScan - Enumerate Winlogon subkeys for unknown or unsigned binaries
>     - Mutable Elements
>       - TimeWindow - Time correlation between registry modification and malicious module load or process creation
>       - UserContext - Privilege level or user context under which registry changes or process executions occur
>       - BinarySignatureValidation - Whether to validate binary signatures when DLLs are loaded via Winlogon helper paths
>       - ExecutablePathScope - Scope of directories considered suspicious for helper DLLs (e.g., temp paths, non-System32 locations)
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0050-windows-registry-key-access|Windows Registry Key Access]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1153-analytic-1153|AN1153 - Unusual access to bash history, registry credentials paths, or private key files by unauthorized or scripting tools, with correlated file and process activity.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - TimeWindow - Defines the threshold time for accessing multiple sensitive files indicating automation.
>       - SuspiciousProcessList - Process names to monitor (e.g., reg.exe, cmd.exe, powershell.exe, etc.)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1185-analytic-1185|AN1185 - Detection focuses on abnormal service executions initiated via service control manager APIs, sc.exe, net.exe, or PsExec creating temporary services. Defenders observe process cr...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4697
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - ServiceBinaryAllowlist - Known binaries/services expected to be invoked via services.exe
>       - ParentProcessCorrelationWindow - Time window for correlating service creation with execution events
>       - RemoteExecutionHosts - Approved remote hosts that may trigger service execution (e.g., via PsExec)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1195-analytic-1195|AN1195 - Unauthorized modification of service-related registry keys such as ImagePath, FailureCommand, ServiceDll, or Performance/Parameters keys. Defender correlates registry modificati...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:System - EventCode=7040
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - MonitoredServiceKeys - Registry subkeys for critical services (ImagePath, ServiceDll, FailureCommand, Parameters).
>       - BaselineServiceConfig - Known good service registry configurations and paths for comparison.
>       - TimeWindow - Correlation interval between registry/service modifications and service execution.
>       - PrivilegedAccounts - Accounts permitted to modify service configurations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0065-service-modification|Service Modification]]
>   - [[kb/mitre/analytics/AN1221-analytic-1221|AN1221 - Detects the creation, modification, or deletion of scheduled tasks through Task Scheduler, WMI, PowerShell, or API-based methods followed by execution from svchost.exe or tasken...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4698
>       - WinEventLog:Security - EventCode=4702
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - TimeWindow - Defines threshold for grouping task creation and associated execution within suspicious time proximity.
>       - UserContext - Filters based on non-standard user accounts or execution under SYSTEM when not typical for the environment.
>       - TaskNamePattern - Allows defenders to flag obfuscated, randomized, or suspicious task names outside normal conventions.
>       - CommandLineEntropyThreshold - Flags tasks executing heavily obfuscated PowerShell or binary blobs via base64 or encoding.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0012-scheduled-job-modification|Scheduled Job Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1222-analytic-1222|AN1222 - Detection of anomalous registry modifications to Subject Interface Packages (SIPs) or trust provider DLL mappings, unexpected loading of non-Microsoft cryptographic modules, or...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:CodeIntegrity - EventCode=3033
>     - Mutable Elements
>       - RegistryPathBaselines - Monitor for changes in Registry paths.
>       - TimeWindow - Correlate between changes in Registry values, system files, and modules loaded.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1246-analytic-1246|AN1246 - Detection correlates abnormal installation or modification of root or code-signing certificates, creation/modification of suspicious registry keys for trust providers, and unusu...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TrustedPublisherList - Baseline list of approved certificate authorities that should not change frequently
>       - FilePathAllowList - Exclusions for legitimate enterprise-signed binaries stored in unusual directories
>       - TimeWindow - Correlation window for registry + file + process activity
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1271-analytic-1271|AN1271 - Anomalous creation or mounting of hidden partitions or virtual file systems. Defender view: detection of registry modifications linked to non-standard file systems, suspicious d...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - etw:Microsoft-Windows-Kernel-Storage - Raw disk I/O operations bypassing NTFS APIs
>     - Mutable Elements
>       - MonitoredRegistryKeys - Specify registry paths for mount points and hidden partition configs.
>       - DiskIOThreshold - Tune thresholds for raw disk access outside expected drivers.
>       - TimeWindow - Correlate boot-time anomalies with hidden file system mounting activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0004-firmware-modification|Firmware Modification]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1274-analytic-1274|AN1274 - Detects anomalous network traffic on UDP 5355 (LLMNR) and UDP 137 (NBT-NS) combined with unauthorized SMB relay attempts, registry modifications re-enabling multicast name resol...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4697
>       - WinEventLog:Security - Registry key modification HKLM\Software\Policies\Microsoft\Windows NT\DNSClient\EnableMulticast
>       - NSM:Flow - Unusual responses to LLMNR (UDP 5355) or NBT-NS (UDP 137) queries from unauthorized hosts
>       - NSM:Flow - Abnormal SMB authentication attempts correlated with poisoned LLMNR/NBT-NS sessions
>     - Mutable Elements
>       - TrustedResponderList - Defines expected LLMNR/NBT-NS responders to tune out legitimate services.
>       - TimeWindow - Correlation period for linking poisoned name resolution with SMB relay attempts.
>       - SMBServiceBaseline - Normal services and SMB relay patterns in the enterprise environment.
>     - Data Components
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1303-analytic-1303|AN1303 - Detects suspicious registration of new password filter DLLs into the authentication process. Correlates registry modifications to LSASS Notification Packages with subsequent DLL...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - RegistryPath - Specific registry path monitored for modification (e.g., HKLM\SYSTEM\CurrentControlSet\Control\Lsa\Notification Packages).
>       - AllowedDLLs - Known and approved password filter DLLs; deviations from baseline may indicate malicious injection.
>       - TimeWindow - Time window for correlating registry modification, file creation, and module load events.
>       - FilePathPatterns - Expected directories for legitimate password filter DLLs; anomalous paths may signal compromise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1319-analytic-1319|AN1319 - Modification of COR_PROFILER-related environment variables or Registry keys (COR_ENABLE_PROFILING, COR_PROFILER, COR_PROFILER_PATH), combined with anomalous .NET process creatio...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - AllowedProfilers - List of known good COR_PROFILER CLSIDs and DLLs expected in developer or monitoring environments.
>       - ProcessScope - Processes expected to load COR_PROFILER (e.g., Visual Studio) for baseline comparison.
>       - TimeWindow - Interval between registry modification or file creation and profiler DLL load into .NET processes.
>       - ProfilerDllPaths - Directories considered legitimate for profiler DLLs; deviations should raise alerts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1323-analytic-1323|AN1323 - Correlate suspicious registry modifications to known COM object CLSIDs with subsequent DLL loads or unexpected binary execution paths. Detect placement of COM CLSID entries unde...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - RegistryPathScope - Defenders may tune specific monitored CLSIDs depending on known-good application behavior.
>       - BinaryPathAnomalyThreshold - May require tuning based on environment to distinguish rare-but-legit COM DLLs vs suspicious ones.
>       - TimeWindow - Correlating registry changes to DLL load or process execution may require configurable time window.
>       - UserContextFilter - Tuning detection by isolating activity to specific user SIDs or admin-level activity may reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1366-analytic-1366|AN1366 - Chain of remote access tool behavior: (1) initial execution of remote-control/assist agent or GUI under user context; (2) persistence via service or autorun; (3) long-lived outb...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:System - EventCode=7045
>       - WinEventLog:Sysmon - EventCode=12
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TimeWindow - Correlation period binding start→persistence→egress→child (default 15m, adjust per environment).
>       - UserContext - Differentiate help-desk/jump hosts and admin accounts from standard endpoints.
>       - ProcessAllowlist - Known-good remote support tools; suppress expected events while still correlating anomalous sequences.
>       - InstallPathRegex - Alert when services/agents execute from user-writable or temp paths.
>       - ExternalIPAllowlist - Vendors’ support clouds/CDNs to reduce false positives on egress detection.
>       - ShellSpawnRegex - Define which child shells from GUI parents are acceptable versus suspicious.
>       - EgressHeuristics - Thresholds for session duration, connection counts, and bytes_out/bytes_in ratio.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0056-windows-registry-key-creation|Windows Registry Key Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1369-analytic-1369|AN1369 - Detection of adversary behavior that disables or modifies security tools, including killing AV/EDR processes, stopping services, altering Sysmon registry keys, or tampering with...]]
>     - Log Sources
>       - WinEventLog:System - EventCode=7045
>       - WinEventLog:Sysmon - EventCode=5
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - ProcessNameExclusions - List of expected administrative tools/processes to prevent false positives.
>       - TimeWindow - Defines correlation window linking process termination, registry edits, and service stoppage.
>       - ServiceNames - Customizable list of security service names per enterprise deployment.
>     - Data Components
>       - [[kb/mitre/data-components/DC0033-process-termination|Process Termination]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1384-analytic-1384|AN1384 - Abuse of file/registry attributes to hide malicious files, directories, or services. Defender view: detection of attrib.exe setting hidden/system flags, creation of Alternate Da...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - FileExtensions - Filter for sensitive file types likely targeted for hiding.
>       - ADSDetection - Enable or disable detection of Alternate Data Streams depending on business use.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1436-analytic-1436|AN1436 - Adversaries inject VBA macros into Office templates such as Normal.dotm or Personal.xlsb or redirect Office template load path via registry key (GlobalDotName) to gain persisten...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=15
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Microsoft-Office-Alerts - Office application warning or alert on macro execution from template
>     - Mutable Elements
>       - TemplatePath - Path to Normal.dotm, Personal.xlsb, or Excel/Word startup templates may vary by Office version and user
>       - RegistryPath - GlobalDotName or equivalent registry keys may differ across Office versions or deployments
>       - TimeWindow - Office process creation and macro execution timing after system or user login
>       - UserContext - May be scoped to high-value users or those with access to sensitive templates
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1446-analytic-1446|AN1446 - Monitors execution of administrative utilities (e.g., bcdedit.exe) or registry modifications that disable Driver Signature Enforcement (DSE) or enable Test Signing. Correlates c...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Security - EventCode=4657
>     - Mutable Elements
>       - MonitoredExecutables - Expand or restrict monitored utilities (e.g., bcdedit.exe, reg.exe) based on enterprise usage
>       - RegistryPaths - Customize registry paths tied to Driver Signing enforcement depending on OS version
>       - TimeWindow - Correlation window between registry modification and subsequent unsigned binary execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1447-analytic-1447|AN1447 - Detects modification of System Integrity Protection (SIP) or code signing enforcement policies through csrutil or kernel variable tampering. Correlates execution of csrutil disa...]]
>     - Log Sources
>       - macos:unifiedlog - csrutil disable
>       - macos:unifiedlog - g_CiOptions modification or SIP state change
>       - macos:unifiedlog - Unsigned binary execution following SIP change
>     - Mutable Elements
>       - PolicyPaths - Track configuration files and kernel extensions tied to SIP enforcement
>       - AllowedUsers - Restrict or expand which privileged accounts are monitored for SIP/CSRUTIL changes
>       - TimeWindow - Define correlation between csrutil execution and unsigned process activity
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1452-analytic-1452|AN1452 - Detection of processes executing system environment inspection operations followed by access to OS configuration APIs or registry locations that expose OS version, architecture,...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - TimeWindow - Detect multiple discovery commands executed in short succession.
>       - UserContext - Scope alerts to unusual user accounts or service accounts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1495-analytic-1495|AN1495 - Monitor registry modifications to `HKLM\SYSTEM\CurrentControlSet\Control\Lsa\Security Packages` or `...\OSConfig\Security Packages`, especially insertions of new DLL entries. Co...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TimeWindow - Controls how long after registry modification to expect a DLL load into LSASS (e.g., after reboot)
>       - DLLSignatureValidation - Use to detect unsigned DLLs or those not matching known trusted publisher certificates
>       - CustomSSPNameList - Define allowed SSP values for your org to reduce false positives
>       - BootContextCorrelation - Whether detection should correlate boot-time registry and process events
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1527-analytic-1527|AN1527 - Detects creation or modification of Windows Services through command-line tools (e.g., `sc.exe`, `powershell.exe`), Registry key changes under `HKLM\System\CurrentControlSet\Ser...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4697
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=6
>     - Mutable Elements
>       - ServiceNamePattern - Regex for suspicious or uncommon service names (e.g., `svhostx`, `winhelp`, etc.)
>       - ImagePathFilter - Flag services whose image path resides in uncommon directories (e.g., `C:\Users\`, `C:\Temp\`)
>       - DriverExtensionList - Watch for `.sys` files loaded by `sc`, Registry, or `ZwLoadDriver` APIs
>       - StartupTypeChangeWindow - Temporal window to correlate Registry `Start` key changes with service creation
>       - UnsignedBinaryAlert - Raise alerts for unsigned binaries registered as services
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0079-driver-load|Driver Load]]
>   - [[kb/mitre/analytics/AN1536-analytic-1536|AN1536 - Registry key modification to AppInit_DLLs value followed by anomalous DLL loading by processes importing user32.dll, especially unsigned or uncommon DLLs, suggesting unauthorize...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - ImagePathWhitelist - Paths or filenames of known-good DLLs to exclude from alerting
>       - UserContext - Context of the user modifying the registry key (e.g., admin vs standard user)
>       - TimeWindow - Temporal threshold for correlating registry modification and DLL load
>       - DLLSignatureStatus - Filter or flag unsigned or suspiciously signed DLLs
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1551-analytic-1551|AN1551 - Windows environmental validation behavioral chain: (1) Rapid system discovery reconnaissance through WMI queries, registry enumeration, and network share discovery, (2) Environm...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Security - EventCode=4648
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=8
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:WMI - EventCode=5857, 5858, 5860, 5861
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - DiscoveryTimeWindow - Maximum time window for correlating multiple discovery activities indicating reconnaissance phase - adjust based on normal system behavior (default: 300 seconds)
>       - DiscoveryActivityThreshold - Minimum number of different discovery techniques within time window to trigger detection - balance between false positives and coverage (default: 4 activities)
>       - CryptographicLibraryWhitelist - Approved cryptographic libraries and modules for legitimate organizational use - maintain based on approved software inventory
>       - WMIQueryComplexityThreshold - Complexity score for WMI queries indicating reconnaissance vs. legitimate administration - tune based on administrative patterns
>       - EnvironmentalArtifactList - Environment-specific values commonly targeted by guardrails (hostnames, domains, network shares) - customize for organizational environment
>       - ExecutionDelayBaseline - Statistical baseline for normal delay between discovery and execution activities - establish through historical analysis
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0008-wmi-creation|WMI Creation]]
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1575-analytic-1575|AN1575 - Detects command-line or API-based creation/modification of Windows Services via `sc.exe`, `powershell.exe`, `services.exe`, or `ChangeServiceConfig`. Looks for creation/modifica...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4697
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - ServiceNamePattern - Regex patterns to flag unusual service names or binaries
>       - ParentProcessFilter - List of non-administrative processes starting service management tools
>       - RegistryPathList - Monitored autorun locations (e.g., `HKLM\System\CurrentControlSet\Services`)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1588-analytic-1588|AN1588 - Detection focuses on monitoring registry modifications under HKLM\SOFTWARE\Microsoft\Netsh that indicate the addition of helper DLLs, followed by anomalous child process activit...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - TimeWindow - Defines the time window in which correlated registry and execution events are considered suspicious (e.g., within 10 minutes)
>       - NetshChildProcessWhitelist - List of expected or approved child processes spawned by netsh.exe in the enterprise environment
>       - DLLLoadPath - Directory or filename heuristics to distinguish benign DLLs from malicious helper DLLs
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1595-analytic-1595|AN1595 - Monitor for suspicious usage of driver enumeration utilities (driverquery.exe) or API calls such as EnumDeviceDrivers(). Registry queries against HKLM\SYSTEM\CurrentControlSet\S...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - AllowedUtilities - Whitelist expected administrative usage of driverquery.exe or other enumeration utilities.
>       - TimeWindow - Correlation window between process creation and registry queries to identify suspicious chaining of events.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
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
>   - [[kb/mitre/analytics/AN2043-analytic-2043|AN2043 - Detects processes or users modifying Windows Defender Firewall profiles, policies, or rules followed by measurable network exposure changes. Correlates firewall management execu...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=12
>       - WinEventLog:System - EventCode=7036
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Security - EventCode=5156, 5157
>     - Mutable Elements
>       - AuthorizedAdminAccounts - Known administrators allowed to manage host firewall settings
>       - MaintenanceWindow - Approved change windows where firewall modifications are expected
>       - ExposureCorrelationWindow - Time window to correlate firewall change with new connections/listeners
>       - SensitivePorts - Ports of concern such as RDP, SMB, WinRM, SSH, custom admin ports
>       - AllowedManagementParents - Expected parent processes such as SCCM, Intune agent, GPO client
>       - RuleScopeThreshold - Detect widening from subnet/local scope to Any/0.0.0.0/0
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0056-windows-registry-key-creation|Windows Registry Key Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - WinEventLog:Security - EventCode=4657
> - WinEventLog:Security - EventCode=4663, 4670, 4656
> - WinEventLog:Sysmon - StubPath value written under HKLM\SOFTWARE\Microsoft\Active Setup\Installed Components
> - m365:unified - MacroSecuritySettingsChanged or SafeModeDisabled
> - WinEventLog:Sysmon - EventCode=13, 14
> - WinEventLog:Security - modification to Winlogon registry keys such as Shell, Notify, or Userinit
> - WinEventLog:Security - Registry key modification HKLM\Software\Policies\Microsoft\Windows NT\DNSClient\EnableMulticast
> - macos:unifiedlog - g_CiOptions modification or SIP state change
> - WinEventLog:Sysmon - Autoruns reports DLLs in AppInit_DLLs key
>
> **References:**
> - https://attack.mitre.org/data-components/DC0063
