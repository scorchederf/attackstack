---
aliases:
  - "DC0016"
  - "Module Load"
canonical_id: "mitre:data_component:DC0016"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0016"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/data-components/DC0016"
generated: true
generated_at: "2026-05-04T08:12:46.337127+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0016-module-load.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.272Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0016"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "None"
    name: "Module"
  -
    channel: "EventCode=7"
    name: "WinEventLog:Sysmon"
  -
    channel: "provider: ETW LoadImage events for images from user-writable/UNC paths"
    name: "ETW:LoadImage"
  -
    channel: "openat/read/mmap: Open/mmap .so files from non-standard paths"
    name: "auditd:SYSCALL"
  -
    channel: "select: Open files path LIKE '/tmp/%.so' OR '/dev/shm/%.so'"
    name: "linux:osquery"
  -
    channel: "dyld/unified log entries indicating image load from non-system paths"
    name: "macos:unifiedlog"
  -
    channel: "select: path LIKE '%/Library/%/*.dylib' OR '/tmp/*.dylib'"
    name: "macos:osquery"
  -
    channel: "dynamic loading of sleep-related functions or sandbox detection libraries"
    name: "macos:unifiedlog"
  -
    channel: "LD_PRELOAD Logging"
    name: "auditd:SYSCALL"
  -
    channel: "Dynamic Linking State"
    name: "linux:osquery"
  -
    channel: "DYLD event subsystem"
    name: "macos:unifiedlog"
  -
    channel: "Process linked with libcrypto.so making external connections"
    name: "linux:osquery"
  -
    channel: "process execution events with dylib load activity"
    name: "macos:unifiedlog"
  -
    channel: "EventCode=7"
    name: "linux:Sysmon"
  -
    channel: "CLR Assembly creation, loading, or modification logs via MSSQL CLR integration"
    name: "WinEventLog:Application"
  -
    channel: "Process memory maps new dylib (dylib_load event)"
    name: "macos:unifiedlog"
  -
    channel: "Dylib loaded from abnormal location"
    name: "macos:unifiedlog"
  -
    channel: "EventCode=3033"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=3063"
    name: "WinEventLog:Security"
  -
    channel: "load: Loading of libzip.so, libz.so, or libbz2.so by processes not normally associated with archiving"
    name: "auditd:MMAP"
  -
    channel: "Loading of libz.dylib, libarchive.dylib by non-standard applications"
    name: "macos:unifiedlog"
  -
    channel: "suspicious dlopen/dlsym usage in non-development processes"
    name: "macos:unifiedlog"
  -
    channel: "Non-standard Office startup component detected (e.g., unexpected DLL path)"
    name: "m365:unified"
  -
    channel: "mmap"
    name: "auditd:SYSCALL"
  -
    channel: "unexpected module load"
    name: "esxi:vmkernel"
  -
    channel: "Status change in cryptographic hardware modules (enabled -> disabled)"
    name: "snmp:status"
  -
    channel: "module load"
    name: "esxi:vmkernel"
  -
    channel: "delay/sleep library usage in user context"
    name: "macos:unifiedlog"
  -
    channel: "kmod"
    name: "linux:syslog"
  -
    channel: "subsystem=com.apple.kextd"
    name: "macos:unifiedlog"
  -
    channel: "loading of unexpected dylibs compared to historical baselines"
    name: "macos:unifiedlog"
  -
    channel: "open of suspicious .so from non-standard paths"
    name: "auditd:file-events"
  -
    channel: "DYLD_INSERT_LIBRARIES anomalies"
    name: "macos:syslog"
  -
    channel: "dmesg"
    name: "auditd:SYSCALL"
  -
    channel: "ES_EVENT_TYPE_NOTIFY_KEXTLOAD"
    name: "macos:endpointsecurity"
  -
    channel: "module load or memory map path"
    name: "auditd:SYSCALL"
  -
    channel: "launch and dylib load"
    name: "macos:unifiedlog"
  -
    channel: "Processes linked with libssl/libcrypto performing network activity"
    name: "linux:osquery"
  -
    channel: "provider: Unsigned/user-writable image loads into msbuild.exe"
    name: "etw:Microsoft-Windows-Kernel-ImageLoad"
  -
    channel: "DexClassLoader/PathClassLoader load attempt from non-standard path or recently created file"
    name: "android:logcat"
  -
    channel: "Short burst of file I/O followed by JNI/dlopen of a newly created .so"
    name: "android:logcat"
  -
    channel: "dyld: dlopen/dyld_cache load from non-standard app-writable path"
    name: "iOS:unifiedlog"
  -
    channel: "DexClassLoader/PathClassLoader loading from app-writable path OR reflective defineClass on byte[] payload"
    name: "android:logcat"
  -
    channel: "dlopen/image load from app-writable path (tmp, Caches) outside bundled resources"
    name: "iOS:unifiedlog"
  -
    channel: "DexClassLoader|PathClassLoader load from app-writable path OR dlopen of a freshly created .so"
    name: "android:logcat"
mitre_mitigations: []
mitre_modified: "2026-01-29T17:21:27.873Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--c0a4a086-cc20-4e1e-b7cb-29d99dfa3fb1"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/data-components/DC0016"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0016"
  - "mitre:analytic:AN0021"
  - "mitre:analytic:AN0048"
  - "mitre:analytic:AN0051"
  - "mitre:analytic:AN0052"
  - "mitre:analytic:AN0053"
  - "mitre:analytic:AN0054"
  - "mitre:analytic:AN0071"
  - "mitre:analytic:AN0074"
  - "mitre:analytic:AN0085"
  - "mitre:analytic:AN0108"
  - "mitre:analytic:AN0118"
  - "mitre:analytic:AN0127"
  - "mitre:analytic:AN0129"
  - "mitre:analytic:AN0184"
  - "mitre:analytic:AN0185"
  - "mitre:analytic:AN0209"
  - "mitre:analytic:AN0219"
  - "mitre:analytic:AN0226"
  - "mitre:analytic:AN0236"
  - "mitre:analytic:AN0237"
  - "mitre:analytic:AN0250"
  - "mitre:analytic:AN0263"
  - "mitre:analytic:AN0287"
  - "mitre:analytic:AN0327"
  - "mitre:analytic:AN0341"
  - "mitre:analytic:AN0388"
  - "mitre:analytic:AN0389"
  - "mitre:analytic:AN0390"
  - "mitre:analytic:AN0391"
  - "mitre:analytic:AN0396"
  - "mitre:analytic:AN0400"
  - "mitre:analytic:AN0401"
  - "mitre:analytic:AN0430"
  - "mitre:analytic:AN0435"
  - "mitre:analytic:AN0445"
  - "mitre:analytic:AN0462"
  - "mitre:analytic:AN0472"
  - "mitre:analytic:AN0473"
  - "mitre:analytic:AN0478"
  - "mitre:analytic:AN0488"
  - "mitre:analytic:AN0502"
  - "mitre:analytic:AN0511"
  - "mitre:analytic:AN0550"
  - "mitre:analytic:AN0558"
  - "mitre:analytic:AN0568"
  - "mitre:analytic:AN0577"
  - "mitre:analytic:AN0578"
  - "mitre:analytic:AN0580"
  - "mitre:analytic:AN0581"
  - "mitre:analytic:AN0583"
  - "mitre:analytic:AN0595"
  - "mitre:analytic:AN0607"
  - "mitre:analytic:AN0609"
  - "mitre:analytic:AN0611"
  - "mitre:analytic:AN0622"
  - "mitre:analytic:AN0628"
  - "mitre:analytic:AN0629"
  - "mitre:analytic:AN0643"
  - "mitre:analytic:AN0733"
  - "mitre:analytic:AN0747"
  - "mitre:analytic:AN0748"
  - "mitre:analytic:AN0749"
  - "mitre:analytic:AN0757"
  - "mitre:analytic:AN0759"
  - "mitre:analytic:AN0785"
  - "mitre:analytic:AN0791"
  - "mitre:analytic:AN0814"
  - "mitre:analytic:AN0831"
  - "mitre:analytic:AN0838"
  - "mitre:analytic:AN0840"
  - "mitre:analytic:AN0862"
  - "mitre:analytic:AN0880"
  - "mitre:analytic:AN0881"
  - "mitre:analytic:AN0919"
  - "mitre:analytic:AN0920"
  - "mitre:analytic:AN0952"
  - "mitre:analytic:AN0961"
  - "mitre:analytic:AN0968"
  - "mitre:analytic:AN0980"
  - "mitre:analytic:AN0987"
  - "mitre:analytic:AN1000"
  - "mitre:analytic:AN1028"
  - "mitre:analytic:AN1029"
  - "mitre:analytic:AN1035"
  - "mitre:analytic:AN1048"
  - "mitre:analytic:AN1050"
  - "mitre:analytic:AN1062"
  - "mitre:analytic:AN1063"
  - "mitre:analytic:AN1094"
  - "mitre:analytic:AN1095"
  - "mitre:analytic:AN1133"
  - "mitre:analytic:AN1207"
  - "mitre:analytic:AN1210"
  - "mitre:analytic:AN1212"
  - "mitre:analytic:AN1220"
  - "mitre:analytic:AN1222"
  - "mitre:analytic:AN1241"
  - "mitre:analytic:AN1252"
  - "mitre:analytic:AN1288"
  - "mitre:analytic:AN1289"
  - "mitre:analytic:AN1303"
  - "mitre:analytic:AN1305"
  - "mitre:analytic:AN1308"
  - "mitre:analytic:AN1319"
  - "mitre:analytic:AN1323"
  - "mitre:analytic:AN1335"
  - "mitre:analytic:AN1393"
  - "mitre:analytic:AN1398"
  - "mitre:analytic:AN1399"
  - "mitre:analytic:AN1401"
  - "mitre:analytic:AN1420"
  - "mitre:analytic:AN1421"
  - "mitre:analytic:AN1433"
  - "mitre:analytic:AN1458"
  - "mitre:analytic:AN1464"
  - "mitre:analytic:AN1465"
  - "mitre:analytic:AN1466"
  - "mitre:analytic:AN1467"
  - "mitre:analytic:AN1480"
  - "mitre:analytic:AN1495"
  - "mitre:analytic:AN1496"
  - "mitre:analytic:AN1497"
  - "mitre:analytic:AN1535"
  - "mitre:analytic:AN1536"
  - "mitre:analytic:AN1551"
  - "mitre:analytic:AN1588"
  - "mitre:analytic:AN1598"
  - "mitre:analytic:AN1633"
  - "mitre:analytic:AN2063"
  - "mitre:data_component:DC0016"
related_mitre_ids:
  - "DC0016"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T08:12:44.163959+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/data-components/DC0016"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Module Load"
unsafe_content_notes: []
unsafe_content_removed: false
version: "3.0"
ws_path: "ws/mitre/data-components/DC0016-module-load.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> When a process or program dynamically attaches a shared library, module, or plugin into its memory space. This action is typically performed to extend the functionality of an application, access shared system resources, or interact with kernel-mode components.

![[ws/mitre/data-components/DC0016-module-load]]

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
>   - [[kb/mitre/analytics/AN0048-analytic-0048|AN0048 - Adversary executes commands to enumerate installed antivirus, EDR, or firewall agents using WMI, registry queries, and built-in tools (e.g., tasklist, netsh, sc query). Correlat...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - ParentProcess - Defenders can tune based on trusted or known-good parent process relationships
>       - ImagePathContains - Regex match on adversary tool or enumeration script used
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0054-analytic-0054|AN0054 - A process loads a non-system .dylib/.so via dyld (dlopen/dlsym) from user-writable locations (~/Library, /tmp) or after the library was recently created/downloaded, often follow...]]
>     - Log Sources
>       - macos:unifiedlog - dyld/unified log entries indicating image load from non-system paths
>       - macos:endpointsecurity - exec: Process execution context for loaders calling dlopen/dlsym
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_OPEN: Open of .dylib/.so in user-writable locations
>     - Mutable Elements
>       - SuspiciousDirs - ~/Library, /tmp, /Users/*/.* (hidden dirs) – tune to enterprise layout.
>       - UnsignedOnly - Alert only when code-signing is invalid or absent.
>       - TimeWindow - Correlate write/open to module load within N minutes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0071-analytic-0071|AN0071 - Abuse of trusted Electron apps (Teams, Slack, Chrome) to spawn child processes or execute payloads via malicious command-line arguments (e.g., --gpu-launcher) and modified app r...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TimeWindow - Correlation window tying app launch, file tampering, child process, and network events (5–10 minutes typical).
>       - UserContext - Flag admin/service accounts versus standard users executing Electron apps.
>       - AllowedElectronApps - Baseline of Electron-based executables expected in the enterprise.
>       - AllowedChildProcesses - Whitelist normal child processes (chrome.exe → crashpad_handler.exe) versus anomalies (powershell.exe).
>       - ElectronAppDomainAllowlist - Approved service domains for Teams, Slack, etc. to suppress benign traffic.
>       - AsarIntegrityHash - Expected hash/signature of app.asar resources to detect tampering.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0085-analytic-0085|AN0085 - Adversary uses a tool like Ruler to insert a malicious custom form into the user's Outlook mailbox. The form is designed to auto-execute on Outlook startup or on receipt of a sp...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Application - Outlook errors loading or processing custom form templates
>       - WinEventLog:PowerShell - Execution of Microsoft script to enumerate custom forms in Outlook mailbox
>     - Mutable Elements
>       - FormStorageLocation - Malicious forms may be stored in various user-specific locations in the Outlook mailbox (e.g., IPM.Note class)
>       - ChildProcessName - Child process spawned by outlook.exe may vary (e.g., powershell.exe, rundll32.exe, mshta.exe)
>       - TimeWindow - Form-triggered execution may happen immediately upon Outlook startup or with delay after crafted message arrival
>       - OutlookVersion - Form behavior and error logs may vary across Outlook 2013, 2016, and M365 builds
>       - UserContext - Attack may target only specific users; contextual correlation needed for account baselining
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0108-analytic-0108|AN0108 - Executables written or modified in installer directories (e.g., %TEMP% subdirectories or Program Files installer paths) followed by execution under elevated context. Defender ob...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=15
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - MonitoredDirectories - Specific writable directories to monitor (e.g., %TEMP%, C:\ProgramData, installer unpack paths).
>       - HashBaseline - Known good hashes of installer binaries to detect replacement.
>       - TimeWindow - Correlation interval between file overwrite and execution event.
>       - UserContext - Differentiate expected admin-installer execution vs. anomalous user writes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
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
>   - [[kb/mitre/analytics/AN0127-analytic-0127|AN0127 - Execution of discovery commands or API calls for virtualization artifacts (e.g., registry keys, device drivers, services), sleep/skipped execution behavior, or sandbox evasion D...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - TimeWindow - Time range in which multiple discovery processes or sleep/delay operations are executed to avoid sandbox detonation.
>       - KnownVMArtifactList - Registry paths, DLLs, services or device names indicative of sandbox/VM environments.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0129-analytic-0129|AN0129 - Execution of scripts or binaries that check for virtualization indicators (e.g., system_profiler, ioreg -l, kextstat), combined with delay functions or anomalous launchd activity.]]
>     - Log Sources
>       - macos:unifiedlog - execution of system_profiler, ioreg, kextstat with argument patterns related to VM/sandbox checks
>       - macos:unifiedlog - dynamic loading of sleep-related functions or sandbox detection libraries
>     - Mutable Elements
>       - ProcessCommandPattern - Detection regex or substring matching sandbox-related checks
>       - SleepThreshold - Maximum duration of sleep execution before alert (e.g., > 5 minutes)
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0184-analytic-0184|AN0184 - Adversary installs or modifies IIS components (ISAPI filters, extensions, or modules) using DLL files registered via configuration changes or administrative tools like AppCmd.ex...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:System - Changes to applicationhost.config or DLLs loaded by w3wp.exe
>       - WinEventLog:Microsoft-IIS-Configuration - Module or ISAPI filter registration events
>     - Mutable Elements
>       - TimeWindow - Adjustable time frame for detecting chained events (e.g., config change + module load)
>       - UserContext - Scope detection to specific users or roles allowed to modify IIS components
>       - WatchedPaths - Specific directories such as %windir%\System32\inetsrv\ for DLL monitoring
>       - DLLNameEntropyThreshold - Entropy or name patterns to flag suspicious DLLs registered as components
>       - ParentProcessName - Restrict to DLLs loaded by w3wp.exe or invoked via AppCmd.exe
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0065-service-modification|Service Modification]]
>   - [[kb/mitre/analytics/AN0185-analytic-0185|AN0185 - Chain: (1) a new external device is recognized by Windows (USB/Thunderbolt/PCIe) or a new block device appears; (2) within a short window, the same user/session spawns processes...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=6416
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=6
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:System - Kernel-PnP 410/400 device install, disk added
>       - wineventlog:dhcp - DHCP Lease Granted
>     - Mutable Elements
>       - TrustedDeviceVIDPID - Vendor/Product IDs that are approved (e.g., keyboards, mice). Unknown/rare VID:PID raise risk.
>       - ExpectedBusTypes - Allow-listed bus types for server classes (e.g., USB disabled on DCs).
>       - TimeWindow - Correlation window between device recognition and follow-on process/mount/network activity (e.g., 10m–60m).
>       - TrustedMACs - Known NIC/USB-NIC MAC addresses allowed by policy.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0079-driver-load|Driver Load]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0209-analytic-0209|AN0209 - Detects execution of VB-based scripts or macros (VBS/VBA/VBScript) through cscript.exe/wscript.exe, Office-based process chains, or HTA usage. Focuses on chained behavior: Offic...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - ParentProcess - Microsoft Word/Excel or mshta.exe spawning wscript.exe/cscript.exe.
>       - UserContext - Script execution by non-admin users or service accounts.
>       - TimeWindow - Script execution outside normal business hours or patching cycle.
>       - PayloadEntropyThreshold - High entropy indicative of obfuscation or encoding in the script.
>       - ModuleName - Loading of vbscript.dll, scrrun.dll, or other scripting engine modules.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0219-analytic-0219|AN0219 - Adversary sends crafted HTTP/S (or other service) input to an Internet-facing app (IIS/ASP.NET, API, device portal). Chain: (1) abnormal request patterns to public endpoint → (2...]]
>     - Log Sources
>       - ApplicationLog:IIS - IIS W3C logs in C:\inetpub\logs\LogFiles\W3SVC* (spikes in 5xx, RCE/SQLi/path traversal/JNDI patterns)
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - PublicVIPs - List of public IPs/hostnames that front apps; used to scope web log and Zeek/proxy data.
>       - SuspiciousPatterns - Regex set for exploit-like inputs (../, union select, cmd=, ${jndi:, rO0AB (Java serialization), %00, ${env:}, ${${::-j}ndi}).
>       - ErrorRateThreshold - Spike threshold for HTTP status 5xx/4xx per client or URI (e.g., >5 in 5m).
>       - TimeWindow - Correlation horizon between request, error, process spawn, and egress (e.g., 15 minutes).
>       - AllowedChildList - Known child processes of app pools (e.g., msbuild.exe in CI) to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0226-analytic-0226|AN0226 - Execution of trusted, Microsoft-signed binaries such as `rundll32.exe`, `msiexec.exe`, or `regsvr32.exe` used to execute externally hosted, unsigned, or suspicious payloads thro...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - ParentProcessName - Used to profile unexpected parent-child relationships (e.g., regsvr32.exe not launched by explorer.exe)
>       - SignedBinaryList - List of known signed binaries allowed for execution (e.g., msiexec.exe, regsvr32.exe)
>       - CommandLineRegex - Regex to match suspicious arguments, such as URLs, script paths, or DLL entrypoints
>       - RemoteDomainAllowlist - Filter to suppress activity contacting legitimate enterprise domains
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0236-analytic-0236|AN0236 - Monitor for creation of WMI EventFilter, EventConsumer, and FilterToConsumerBinding objects through WMI or MOF file execution. Detect command-line execution of `mofcomp.exe`, us...]]
>     - Log Sources
>       - WinEventLog:WMI - EventCode=5857, 5858, 5860, 5861
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - TimeWindow - Defines temporal correlation range between WMI creation and child process execution
>       - UserContext - Tune for specific accounts (e.g., SYSTEM or attacker-controlled users)
>       - ProcessNameAllowlist - Used to exclude known benign consumers triggered via WMI (e.g., backup tools)
>       - ParentProcessAnomalyThreshold - Defines what constitutes anomalous spawning from WmiPrvSE.exe
>     - Data Components
>       - [[kb/mitre/data-components/DC0008-wmi-creation|WMI Creation]]
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0250-analytic-0250|AN0250 - Behavioral chain involving suspicious use of GetProcAddress and LoadLibrary following memory allocation and manual mapping, often paired with low entropy strings, abnormal API u...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - etw:Microsoft-Windows-Kernel-Process - API tracing / stack tracing via ETW or telemetry-based EDR
>     - Mutable Elements
>       - APILoadWithoutImport - Tunable logic to flag suspicious modules used without static IAT entries
>       - TimeWindow - Correlates module load to suspicious memory allocation or API lookup within timeframe
>       - EntropyThreshold - Used to detect obfuscated strings or hashed function names
>       - StackTraceFilter - Optional filtering of known safe modules or patterns from telemetry
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0263-analytic-0263|AN0263 - Adversary uses a tool like Ruler or MFCMapi to create a malicious Outlook rule that triggers execution upon receipt of a crafted email. On email delivery, Outlook executes the r...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Application - Outlook rule execution failure or abnormal rule execution context
>       - WinEventLog:PowerShell - PowerShell launched from outlook.exe or triggered without user invocation
>     - Mutable Elements
>       - ChildProcessName - Outlook may spawn mshta.exe, powershell.exe, or wscript.exe depending on attacker payload
>       - RuleTriggerCondition - Rule execution may depend on message subject, sender, or message header content
>       - ParentProcessName - Legitimate Outlook activity should not spawn scripting or interpreter processes
>       - TimeWindow - Execution may occur with delay after message receipt or folder interaction
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0388-analytic-0388|AN0388 - Execution of InstallUtil.exe from .NET framework directories with arguments specifying non-standard or attacker-supplied assemblies, especially when followed by suspicious child...]]
>     - Log Sources
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - InstallUtilPathRegex - Regex pattern for InstallUtil.exe in .NET directories; tune to exclude known good administrative scripts
>       - AssemblyPathRegex - Patterns for identifying suspicious assemblies (e.g., in temp folders, user profiles)
>       - ChildProcessList - List of suspicious child processes spawned from InstallUtil.exe (e.g., cmd.exe, powershell.exe, rundll32.exe)
>       - TimeWindow - Time correlation window between file creation of assembly and its execution via InstallUtil.exe
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0390-analytic-0390|AN0390 - Detects credential interception via malicious LD_PRELOAD-based shared libraries loaded into ssh, sudo, or scp processes. Correlates environment variable injection, unexpected li...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - LD_PRELOAD Logging
>     - Mutable Elements
>       - InjectedLibraryName - Watch for user-defined suspicious .so files (e.g., libhook.so, libshadow.so)
>       - TargetProcessName - Hooked binaries vary by use case (e.g., ssh, login, gdm)
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0391-analytic-0391|AN0391 - Detects DYLD_INSERT_LIBRARIES abuse to hook credential-sensitive applications by correlating process spawns with unauthorized library injection and monitoring changes to the __T...]]
>     - Log Sources
>       - macos:unifiedlog - DYLD event subsystem
>       - fs:fsusage - File Access Monitor
>       - macos:osquery - Memory Mappings
>     - Mutable Elements
>       - DYLDInjectedPath - Tunable based on naming patterns or location of malicious dylibs
>       - ParentProcessName - Hooking attempts may stem from terminal.app, bash, or AppleScript-based launchers
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0396-analytic-0396|AN0396 - Process creation involving suspicious delays (e.g., Sleep, ping -n loops, WaitForSingleObject), followed by sensitive system access or lateral movement behaviors.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - SleepDurationThreshold - Defines maximum allowable sleep duration in milliseconds before triggering anomaly detection.
>       - TimeBetweenExecutionAndNextStage - Temporal window between initial process and next stage (e.g., lateral movement or persistence), used to correlate dormant activity.
>       - UserContext - Whether the activity occurs in SYSTEM or user context may affect legitimacy scoring.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0400-analytic-0400|AN0400 - Processes that typically do not perform cryptographic operations loading symmetric encryption libraries (e.g., bcryptprimitives.dll, aes.dll), then initiating outbound connectio...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - AllowedCryptoProcesses - Processes normally expected to use symmetric crypto (e.g., disk encryption, secure messaging).
>       - EntropyThreshold - Minimum payload entropy score for flagging unusual encrypted sessions.
>       - TimeWindow - Correlation window between module load and encrypted connection creation.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0401-analytic-0401|AN0401 - Unexpected processes (e.g., bash, python, custom binaries) dynamically loading libcrypto or performing AES/RC4 encryption operations, then initiating outbound sessions with abno...]]
>     - Log Sources
>       - auditd:SYSCALL - execve or socket/connect system calls from processes using crypto libraries
>       - linux:syslog - System daemons initiating encrypted sessions with unexpected destinations
>       - linux:osquery - Process linked with libcrypto.so making external connections
>     - Mutable Elements
>       - TrustedCryptoLibs - Baseline expected crypto libraries to suppress false positives.
>       - TrafficAsymmetryRatio - Ratio of sent/received bytes indicating possible hidden C2.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0435-analytic-0435|AN0435 - Detection focuses on adversaries placing or modifying malicious dylibs in locations searched by legitimate applications. From the defender’s perspective, observable patterns inc...]]
>     - Log Sources
>       - macos:unifiedlog - process execution events with dylib load activity
>       - macos:unifiedlog - create/modify dylib files in monitored directories
>       - macos:unifiedlog - replace existing dylibs
>     - Mutable Elements
>       - MonitoredDirectories - Application bundle directories (e.g., /Applications/*/Contents/MacOS, /Library/Frameworks). Adversaries may use non-standard paths like /tmp.
>       - BaselineDylibs - Historical record of dylibs typically loaded by applications. Deviations should be flagged.
>       - CorrelationWindow - Timeframe to correlate dylib file modification with subsequent process execution and module loads.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0445-analytic-0445|AN0445 - Detection of msiexec.exe execution where command-line arguments reference remote MSI packages, UNC paths, HTTP/HTTPS URLs, or DLLs, correlated with subsequent module loads and/o...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - SuspiciousCommandlinePatterns - Patterns for identifying malicious msiexec.exe usage (e.g., UNC paths, external domains, DLL execution flags)
>       - SuspiciousDestinationList - List of external domains or IP ranges considered suspicious for msiexec network connections
>       - TimeWindow - Time range in seconds/minutes for correlating msiexec.exe execution with module load and network activity
>       - LegitimateMSIHashes - Hash list of MSI packages considered known-good to reduce false positives
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0462-analytic-0462|AN0462 - Adversary installs/uses packet-capture or raw-socket capability (WinPcap/Npcap, wpcap/packet DLLs or raw socket attach) and sets a filter. A crafted inbound packet is observed;...]]
>     - Log Sources
>       - WinEventLog:System - EventCode=7045
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=6
>       - WinEventLog:Sysmon - EventCode=7
>       - NSM:Flow - Single, low-volume inbound packet (REJ/S0/OTH or uncommon dport/protocol) from src_ip followed by outbound SF connection to src_ip.
>     - Mutable Elements
>       - TimeWindow - Seconds to correlate inbound trigger → process library load/driver start → outbound connect (default 120s).
>       - CaptureLibIndicators - DLL/driver names to match (wpcap.dll, packet.dll, npcap.sys, npf.sys) – extend for EDR drivers in your fleet.
>       - AllowedInstallers - Signed/expected processes allowed to install/start Npcap (software distribution tools).
>       - ReversePorts - Likely egress ports to watch after trigger (4444, 53, 80/443, 8080, high ephemeral).
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0079-driver-load|Driver Load]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0472-analytic-0472|AN0472 - Adversary registers a malicious Microsoft Exchange transport agent DLL (.NET assembly), configures it via PowerShell or Exchange Management Shell, and persists code execution by...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Application - Exchange Transport Service loads unusual .NET assembly or errors upon transport agent execution
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - TimeWindow - May need tuning based on frequency of Exchange agent updates in environment.
>       - AssemblyPath - Specific DLL paths used by Exchange for registered agents may vary between deployments.
>       - CmdletInvocationThreshold - Tunable threshold for repeated use of transport agent management cmdlets.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0473-analytic-0473|AN0473 - Adversary installs or modifies email content filters or transport scripts (e.g., Postfix milter, Sendmail milter, Exim filters) using shell access or configuration manipulation.]]
>     - Log Sources
>       - auditd:SYSCALL - write
>       - linux:syslog - milter configuration updated, transport rule initialized, unexpected script execution
>       - auditd:EXECVE - /usr/sbin/postfix, /usr/sbin/exim, /usr/sbin/sendmail
>       - auditd:SYSCALL - write
>       - linux:Sysmon - EventCode=7
>     - Mutable Elements
>       - MailTransportScriptPath - Path to custom scripts or filters depends on mail daemon (e.g., /etc/postfix/milter/, /etc/exim4/).
>       - UserContext - Mail agents may run under different service users (postfix, exim, etc.), which should be scoped.
>       - ExecFrequencyThreshold - Frequency of filter script re-execution per daemon restart or reload may vary.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0502-analytic-0502|AN0502 - Adversary uses a tool like Ruler to configure a malicious Outlook folder Home Page that loads a remote or embedded HTML payload upon folder interaction. Execution chain begins w...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Application - Outlook logs indicating failure to load or render HTML page in Home Page view
>       - WinEventLog:PowerShell - Execution of PowerShell script to enumerate or remove malicious Home Page folder config
>     - Mutable Elements
>       - TargetFolder - Home Page can be configured on any folder like Calendar, Inbox, or custom folders
>       - HTMLPayloadLocation - The Home Page URL may point to internal or external content, hosted on trusted or unknown domains
>       - ChildProcessName - Execution may result in launch of scripting hosts (e.g., mshta.exe, wscript.exe) from outlook.exe
>       - TimeWindow - Execution may occur only when the specific folder is accessed after launch, not immediately at startup
>       - FormViewBehavior - Behavior may vary if the folder's form view is customized or suppressed via GPO
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0558-analytic-0558|AN0558 - Execution of control.exe or rundll32.exe with parameters pointing to CPL files, especially from non-standard directories or newly created files, followed by suspicious child pro...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=12
>     - Mutable Elements
>       - CPLPathRegex - Regex to match CPL file paths; tune to exclude legitimate CPLs in System32
>       - ParentProcessName - Helps filter known parent processes that legitimately use control.exe
>       - NewFileTimeWindow - Time delta between CPL file creation and execution to detect rapid execution of newly dropped files
>       - RegistryKeyAllowlist - Whitelist of known good CPL registry entries
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0056-windows-registry-key-creation|Windows Registry Key Creation]]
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
>   - [[kb/mitre/analytics/AN0581-analytic-0581|AN0581 - Execution of XSL scripts via msxsl.exe or wmic.exe using embedded JScript or VBScript for proxy execution. Detection correlates process creation, command-line patterns, and modu...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - CommandLinePattern - May need to tune based on encoded input or custom extensions (e.g., .jpeg instead of .xsl).
>       - ParentProcess - Legitimate administrative or developer tools may use msxsl; validate the parent process chain.
>       - TimeWindow - Temporal correlation window between script engine DLL load and suspicious process spawn.
>       - RemoteXSLDomainWhitelist - Filter known safe URLs used by enterprise for XSL transformations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0607-analytic-0607|AN0607 - Detection focuses on unauthorized modification of Mach-O binaries to include LC_LOAD_DYLIB headers pointing to malicious dylibs. Behavior is identified via a chain of file metad...]]
>     - Log Sources
>       - macos:unifiedlog - Process memory maps new dylib (dylib_load event)
>       - macos:unifiedlog - Mach-O binary modified or LC_LOAD_DYLIB segment inserted
>       - macos:unifiedlog - Code signature validation fails or is absent post-binary modification
>     - Mutable Elements
>       - TimeWindow - Correlates binary modification and dylib load within a defined time interval (e.g., 1 hour)
>       - DylibPathRegex - Regular expression to match known malicious or uncommon library paths
>       - UnsignedDylibThreshold - Number of unsigned or unrecognized dylibs mapped into memory per process
>       - UserContext - Scope monitoring to non-admin users or sensitive system directories
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0611-analytic-0611|AN0611 - Abuse of DYLD_INSERT_LIBRARIES or hijacking framework paths for malicious libraries. Defender observes processes invoking abnormal dylibs, modified plist files, or persistence e...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of process with DYLD_INSERT_LIBRARIES set
>       - macos:unifiedlog - Modified application plist or binary replacement in /Applications
>       - macos:unifiedlog - Dylib loaded from abnormal location
>     - Mutable Elements
>       - AllowedDylibPaths - Baseline directories for dylib loading.
>       - PlistMonitors - Specific plist files used for persistence monitoring.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0628-analytic-0628|AN0628 - Detects anomalous use of COM objects for execution, such as Office applications spawning scripting engines, enumeration of COM interfaces via registry queries, or processes load...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>     - Mutable Elements
>       - COMObjectAllowList - Legitimate COM CLSIDs and ProgIDs used by enterprise applications, to reduce false positives.
>       - ParentProcessExclusions - Expected parent-child process relationships (e.g., explorer.exe spawning dllhost.exe).
>       - TimeWindow - Threshold for correlating COM object execution with subsequent process creation or DLL load.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0050-windows-registry-key-access|Windows Registry Key Access]]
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
>   - [[kb/mitre/analytics/AN0643-analytic-0643|AN0643 - Detects execution of binaries signed with unusual or recently issued certificates, correlation of process execution with abnormal publisher metadata, and mismatched certificate...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - AllowedCertificateAuthorities - Define trusted issuers to suppress noise from legitimate enterprise signing chains
>       - TimeWindow - Correlation window for detecting execution of binaries with newly observed or anomalous certificates
>       - CertificateAgeThreshold - Baseline normal age of certificates; flag very recent or expired certificates
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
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
>   - [[kb/mitre/analytics/AN0747-analytic-0747|AN0747 - Detects adversarial archiving using libraries (zlib, zip APIs) invoked by scripts or binaries. Correlates process executions of Python, PowerShell, or custom .NET binaries with...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - LibraryAllowlist - Known business applications using compression libraries.
>       - SuspiciousExtensions - Archive extensions considered sensitive in monitored environments.
>       - TimeWindow - Correlation window between script/library invocation and file creation.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0748-analytic-0748|AN0748 - Detects adversarial archiving by scripts or binaries calling compression libraries (libzip, zlib, bzip2). Correlates execution of Python, Perl, or compiled binaries with dynamic...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of python, perl, or custom binaries invoking compression libraries
>       - auditd:MMAP - load: Loading of libzip.so, libz.so, or libbz2.so by processes not normally associated with archiving
>       - auditd:FILE - create: Creation of .zip, .gz, .bz2 files in /tmp, /var/tmp, or /home directories
>     - Mutable Elements
>       - MonitoredLibraries - List of shared objects linked to compression/encryption.
>       - ArchivePaths - Directories where archive creation is flagged as anomalous.
>       - EntropyThreshold - Entropy level used to distinguish encryption from normal compression.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0749-analytic-0749|AN0749 - Detects malicious archiving via system or third-party libraries (libz, libarchive) invoked by Python, Swift, or Objective-C binaries. Correlates unified logs of library loads wi...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of Python, Swift, or other binaries invoking archiving libraries
>       - macos:unifiedlog - Loading of libz.dylib, libarchive.dylib by non-standard applications
>       - macos:unifiedlog - Creation of .zip, .gz, .dmg archives in /Users, /tmp, or application directories
>     - Mutable Elements
>       - AllowedProcesses - Applications allowed to load compression libraries (e.g., backup agents).
>       - UserContext - Flag archiving under privileged or system accounts as suspicious.
>       - FileExtensionFilter - Targeted monitoring of sensitive file formats or compressed containers.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0759-analytic-0759|AN0759 - Processes that normally do not initiate network connections establishing outbound encrypted TLS/SSL sessions, especially with asymmetric traffic volumes (client sending more tha...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - AllowedEncryptedProcesses - Whitelist processes expected to use TLS (e.g., browsers, mail clients).
>       - EntropyThreshold - Payload randomness threshold to distinguish C2 encryption from legitimate traffic.
>       - TimeWindow - Correlation window between process creation, module load, and encrypted connection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0785-analytic-0785|AN0785 - Detection focuses on identifying anomalous regsvr32.exe executions that deviate from normal administrative or system use. Defenders may observe regsvr32.exe loading scriptlets o...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - AllowedDLLPaths - Directories where DLL loading via regsvr32.exe is expected (e.g., C:\Windows\System32).
>       - ScriptletExtensions - File extensions considered suspicious when executed by regsvr32.exe (e.g., .sct, .ocx).
>       - TimeWindow - Timeframe to correlate regsvr32.exe process creation with subsequent module loads and network connections.
>       - ParentProcessWhitelist - Parent processes from which regsvr32.exe is expected (e.g., explorer.exe during legitimate COM object registration).
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0791-analytic-0791|AN0791 - A remote DCOM invocation by a privileged account using RPC (port 135), followed by abnormal process instantiation or module loading on the remote system indicative of code execu...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - TimeWindow - Correlate RPC activity with remote process creation within a configurable time window (e.g., 300s)
>       - UserContext - Identify rare or first-time DCOM invocations by specific accounts
>       - ProcessName - List of suspicious executables commonly abused via DCOM (e.g., excel.exe, wmiprvse.exe)
>       - RemoteHostList - Known set of systems that should or should not be invoking DCOM activity
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0814-analytic-0814|AN0814 - Detects injection or tampering of DLLs in hybrid identity agents (e.g., AzureADConnectAuthenticationAgentService), registry or configuration changes tied to PTA/AD FS, and anoma...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Security - EventCode=5136
>       - WinEventLog:Security - Anomalous logon without MFA enforcement
>     - Mutable Elements
>       - WatchedServices - Hybrid identity services monitored for tampering, e.g., PTA agent, AD FS.
>       - TimeWindow - Window correlating DLL/module load events with logon anomalies.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0831-analytic-0831|AN0831 - Detects adversarial archiving using built-in or third-party utilities (makecab, diantz, xcopy, certutil, 7z, WinRAR, WinZip). Correlates suspicious process creation events with...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - SuspiciousExtensions - List of archive extensions considered high risk (.cab, .zip, .7z, .rar).
>       - ProcessAllowlist - Known business utilities allowed to create archives without alerting.
>       - FileSizeThresholdMB - Minimum archive size threshold to filter out benign small compressions.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0840-analytic-0840|AN0840 - Suspicious calls to dlopen(), dlsym(), or mmap with RWX flags in processes that do not typically perform dynamic module loading. Monitor anonymous memory regions executed by use...]]
>     - Log Sources
>       - macos:unifiedlog - execve or dylib load from memory without backing file
>       - macos:unifiedlog - suspicious dlopen/dlsym usage in non-development processes
>     - Mutable Elements
>       - ApplicationScope - Developer tools may legitimately call dlopen/dlsym; narrow scope to production workloads.
>       - ExecutionTimeWindow - Correlate suspicious loads with subsequent process activity in a defined window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0881-analytic-0881|AN0881 - Office application auto-loads a non-standard DLL during startup triggered via Office Test Registry key, often without macro warning banners. DLL persistence mechanism circumvent...]]
>     - Log Sources
>       - m365:unified - Non-standard Office startup component detected (e.g., unexpected DLL path)
>       - m365:office - Startup execution includes non-default component
>     - Mutable Elements
>       - TrustedLocationBypass - DLL may be placed in location trusted by Office configuration or signed to evade alerts
>       - AuditPolicyScope - Only specific tenants or users may have Office auditing enabled at granular DLL load level
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0920-analytic-0920|AN0920 - Detects files or processes where execution results in frequent re-creation or modification of ELF binaries or interpreter scripts, often using chmod + execve with abnormal entropy.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - mmap
>       - auditd:SYSCALL - chmod
>     - Mutable Elements
>       - WriteExecThreshold - Tune to alert on write followed by chmod + exec in quick succession.
>       - FileEntropyDeviation - Detect high deviation from average entropy score of baseline ELF/script files.
>       - ExecutionFrequency - Abnormal burst executions of file with identical functionality but varying hash.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0952-analytic-0952|AN0952 - Detects unauthorized modification of host binaries, modules, or services within ESXi. Correlates tampered files with subsequent unexpected service behavior or malicious module l...]]
>     - Log Sources
>       - esxi:hostd - binary or module replacement event
>       - esxi:vmkernel - unexpected module load
>     - Mutable Elements
>       - MonitoredModules - Define critical ESXi binaries and kernel modules requiring integrity validation
>       - CorrelationWindow - Adjust timing correlation between binary modification and module/service anomalies
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0961-analytic-0961|AN0961 - Defenders may observe unauthorized modifications to encryption-related configuration files, firmware, or crypto modules on network devices. Suspicious patterns include changes t...]]
>     - Log Sources
>       - networkdevice:config - Configuration change events referencing encryption, TLS/SSL, or IPSec settings
>       - NSM:Flow - Traffic patterns showing downgrade from strong encryption (AES-256) to weaker or plaintext protocols
>       - snmp:status - Status change in cryptographic hardware modules (enabled -> disabled)
>     - Mutable Elements
>       - CipherSuiteWhitelist - List of approved encryption algorithms and key lengths; customizable to organizational policy.
>       - TimeWindow - Correlation period between configuration changes and abnormal traffic; adjustable to reduce false positives.
>       - AuthorizedFirmwareSources - Known trusted sources of firmware updates; deviations indicate possible compromise.
>       - TrafficEntropyThreshold - Baseline entropy measurements of encrypted traffic; deviations may reveal weakening of encryption.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0968-analytic-0968|AN0968 - Execution of hh.exe to open a .chm file followed by suspicious child processes or script engine invocation (VBScript, JScript, mshta, powershell). Behavior includes loading a CH...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - CHMPathRegex - Regex matching CHM file locations; tune to exclude trusted internal software help files
>       - ChildProcessList - List of suspicious children of hh.exe (powershell.exe, cmd.exe, mshta.exe, wscript.exe)
>       - NetworkDestinationAllowlist - Filter for legitimate update/help servers accessed by hh.exe
>       - TimeWindow - Threshold time between hh.exe execution and suspicious follow-on activity
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0980-analytic-0980|AN0980 - Unusual use of screen capture APIs (e.g., CopyFromScreen) or command-line tools to write image files to disk.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - ParentProcessName - Depends on allowed parent process behaviors in the environment (e.g., explorer.exe vs powershell.exe)
>       - TimeWindow - Can tune alert thresholds for rapid or scheduled screenshots (e.g., interval-based screen capture)
>       - ImageExtension - To detect file writes (e.g., .bmp, .png) that deviate from typical user activity
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0987-analytic-0987|AN0987 - Detects VIBs, scripts, or binaries placed into directories like /bin or /etc/vmware with names mimicking standard ESXi components. Also monitors unauthorized creation of services.]]
>     - Log Sources
>       - esxi:vmkernel - Exec
>       - esxi:vmkernel - module load
>       - esxi:hostd - Service events
>       - esxi:hostd - task creation events
>     - Mutable Elements
>       - esxi_baseline_file_list - Known good binaries and their expected paths
>       - service_creation_alert_threshold - Threshold for unknown service names or mismatched digital signatures
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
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
>   - [[kb/mitre/analytics/AN1048-analytic-1048|AN1048 - Correlated use of sleep/delay mechanisms (e.g., kernel32!Sleep, NTDLL APIs) in short-lived processes, combined with parent processes invoking suspicious scripts (e.g., wscript,...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - TimeWindow - Delay duration that distinguishes benign scripts from evasive behavior.
>       - ParentProcessName - Legitimate parent-child combinations may differ across environments.
>       - SleepFunctionPattern - Different APIs may be used to invoke sleep (e.g., Sleep, NtDelayExecution).
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1050-analytic-1050|AN1050 - Execution of AppleScript, bash, or launchd jobs that invoke delay functions (e.g., sleep, delay in AppleScript) with limited parent interaction and staged follow-on commands.]]
>     - Log Sources
>       - macos:unifiedlog - launchd or osascript spawns process with delay command
>       - macos:unifiedlog - delay/sleep library usage in user context
>     - Mutable Elements
>       - ScriptPattern - AppleScript vs shell scripts differ per threat and org.
>       - UserContext - Execution under user vs daemon context changes severity.
>       - DelayDurationThreshold - Amount of delay that distinguishes benign usage vs evasion.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1062-analytic-1062|AN1062 - Abnormal loading of kernel modules, direct tampering with /dev, /proc, or LD_PRELOAD behaviors hiding processes or files.]]
>     - Log Sources
>       - auditd:EXECVE - None
>       - linux:osquery - file_events
>       - linux:syslog - kmod
>     - Mutable Elements
>       - MonitoredDirectories - Directories where kernel modules or tampering could be staged (e.g., /lib/modules/).
>       - ModuleNamePattern - Regex or heuristic match to anomalous module names (e.g., suspicious entropy or gibberish).
>       - LD_PRELOAD - Monitor presence of suspicious preload values that mask processes or files.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1063-analytic-1063|AN1063 - Execution of unsigned kernel extensions (KEXTs), tampering with LaunchDaemons, or userspace hooks into system libraries.]]
>     - Log Sources
>       - macos:unifiedlog - subsystem=com.apple.kextd
>       - macos:osquery - launch_daemons
>       - fs:fsevents - Extensions
>     - Mutable Elements
>       - KextSignatureStatus - Allowable level of unsigned/3rd-party kernel extensions varies by organization.
>       - KextLoadOrigin - Detect whether the extension was loaded by an untrusted process or non-root user.
>       - AnomalousLaunchAgent - Detection tuned based on deviation from known/approved LaunchDaemon plist files.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1210-analytic-1210|AN1210 - Detection centers on DYLD_INSERT_LIBRARIES and DYLD_LIBRARY_PATH abuse. Defender perspective: monitor for modification of these environment variables in shell or plist files, fi...]]
>     - Log Sources
>       - macos:unifiedlog - execution of process with DYLD_INSERT_LIBRARIES set
>       - macos:unifiedlog - create/modify dylib in monitored directories
>       - macos:unifiedlog - loading of unexpected dylibs compared to historical baselines
>     - Mutable Elements
>       - WatchedEnvVars - macOS linker variables like DYLD_INSERT_LIBRARIES. Tunable to development environments where use may be expected.
>       - BaselineDylibs - Known dylibs typically loaded by apps. Deviations highlight potential hijacking.
>       - MonitoredDirectories - Locations where dylibs are monitored for tampering (e.g., /Applications, /System/Library, /tmp).
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1241-analytic-1241|AN1241 - Detects the redirection of syscall execution flow via modification of VDSO code stubs or GOT entries to load and execute a malicious shared object through mmap and ptrace.]]
>     - Log Sources
>       - auditd:SYSCALL - ptrace, mmap, mprotect, open, dlopen
>       - auditd:memprotect - change from PROT_READ|PROT_WRITE to PROT_EXEC
>       - auditd:file-events - open of suspicious .so from non-standard paths
>       - linux:osquery - child process invoking dynamic linker post-ptrace
>     - Mutable Elements
>       - SuspiciousSharedObjectPathRegex - Regex to filter dynamic library paths outside of `/lib`, `/usr/lib`, etc. (e.g., `/tmp`, `/dev/shm`)
>       - TimeWindow_PtraceToMmap - Max delay allowed between ptrace attach and mmap/mprotect execution in target process
>       - ExecMemoryProtectionThreshold - Flag when executable memory mappings deviate from normal runtime behavior
>       - AnomalousParentProcessList - Parent processes unlikely to legitimately call ptrace (e.g., nginx, apache2, sshd)
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN1308-analytic-1308|AN1308 - Detects rundll32.exe invoked with atypical arguments (.dll, .cpl, javascript:, mshtml). DLLs not normally loaded by rundll32 are mapped into memory. Control_RunDLL or RunHTMLApp...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TimeWindow - Correlating rundll32 invocation with DLL load or network activity within X seconds.
>       - ParentProcessFilter - Limit detection to suspicious parent processes (e.g., explorer.exe, office apps) vs. trusted installers.
>       - AllowedDLLs - Baseline list of legitimate DLLs frequently executed by rundll32 in the environment.
>       - ExternalIPRange - Scope of external IP ranges considered anomalous for rundll32 network connections.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1335-analytic-1335|AN1335 - Identifies abuse of odbcconf.exe to execute malicious DLLs using the REGSVR command flag. Behavior chain: (1) Process creation of odbcconf.exe with /REGSVR or /A {REGSVR ...} ar...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - ParentProcessName - List of approved processes that may legitimately invoke odbcconf.exe
>       - AllowedCommandPatterns - Known-good odbcconf.exe arguments in the environment
>       - TimeWindow - Time range for correlating module loads and network activity after odbcconf.exe execution
>       - ApprovedModuleHashes - Baseline of legitimate DLLs loaded by odbcconf.exe
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1393-analytic-1393|AN1393 - Detects anomalous use of Dynamic Data Exchange (DDE) for code execution, such as Office applications (WINWORD.EXE, EXCEL.EXE) spawning command interpreters, or loading unusual m...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>     - Mutable Elements
>       - AllowedParentChildPairs - Define legitimate parent-child relationships for Office processes to reduce false positives.
>       - TimeWindow - Threshold for correlating Office process creation with subsequent command execution via DDE.
>       - SuspiciousDLLList - Maintain allow/block list of DLLs that Office is expected to load.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0050-windows-registry-key-access|Windows Registry Key Access]]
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
>   - [[kb/mitre/analytics/AN1421-analytic-1421|AN1421 - Detects use of vulnerable kernel extensions or entitlements abused via setuid or AppleScript injection chains.]]
>     - Log Sources
>       - macos:unifiedlog - process:exec and kext load events
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_KEXTLOAD
>     - Mutable Elements
>       - EntitlementList - Entitlements vary by app and OS version; some allow unexpected behavior.
>       - TimeWindow - Correlate SUID execution or AppleScript injection with privilege gain or module load.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1433-analytic-1433|AN1433 - Detection focuses on unauthorized manipulation of .NET AppDomainManager behavior. Defenders may observe suspicious creation of new AppDomains within trusted processes, anomalous...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - TargetProcesses - List of monitored .NET host processes (e.g., powershell.exe, w3wp.exe, svchost.exe).
>       - AssemblyWhitelist - Known benign .NET assemblies expected to load via AppDomainManager.
>       - ConfigFilePaths - Directory paths where configuration tampering should be monitored (application directories, system32, program files).
>       - TimeWindow - Correlation period between file modification of config/environment settings and subsequent anomalous module load.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1458-analytic-1458|AN1458 - Detects adversarial archiving of files prior to exfiltration by correlating execution of compression/encryption utilities (e.g., makecab.exe, rar.exe, 7z.exe, powershell Compres...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - ArchiveExtensions - List of file extensions treated as suspicious when created outside of expected paths.
>       - ProcessAllowlist - Known business processes permitted to use compression/encryption utilities.
>       - FileSizeThresholdMB - Minimum file size for flagging archive creation to reduce noise from benign small compressions.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1464-analytic-1464|AN1464 - Execution of PubPrn.vbs via cscript.exe using the 'script:' moniker to load and execute a remote .sct scriptlet file, bypassing signature validation and proxying remote payloads...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - CommandLineRegex - Detects 'script:' moniker with HTTP/HTTPS URI as argument to pubprn.vbs
>       - ParentProcessName - May vary between cscript.exe, wscript.exe, or cmd.exe depending on execution method
>       - NetworkDestinationDomain - Used to detect external domains being contacted for remote scriptlet execution
>       - TimeWindow - Maximum allowed time delta between pubprn.vbs invocation and network connection or child process
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1467-analytic-1467|AN1467 - Execution of processes that link to CoreServices or Foundation APIs followed by creation of memory regions, code execution, or abnormal library injection.]]
>     - Log Sources
>       - macos:unifiedlog - launch and dylib load
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>     - Mutable Elements
>       - API Framework Name - Filter on CoreServices, Cocoa, Foundation framework usage
>       - Execution Context - Tune to exclude known developer tools or test environments
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1480-analytic-1480|AN1480 - 1) New or updated software is delivered/installed from atypical sources or with signature/hash mismatches; 2) installer/updater writes binaries to unexpected paths or replaces e...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Microsoft-Windows-CodeIntegrity/Operational - CodeIntegrity reports 'Invalid image hash' or 'Unsigned image' for new/updated binaries
>       - NSM:Flow - First-time egress from host after new install to unknown update endpoints
>     - Mutable Elements
>       - TimeWindow - Correlation window between install events and first-run activity (default 2h; adjust for staged rollouts).
>       - TrustedPublishers - Publisher/Signer allow-list to suppress expected updates.
>       - TrustedUpdateHosts - Known update CDNs/APIs (e.g., download.microsoft.com) to reduce egress false positives.
>       - RiskScoreThreshold - Score cut-off for alerting when combining path, signer, and reputation features.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1496-analytic-1496|AN1496 - Processes not typically associated with encryption loading asymmetric crypto libraries (e.g., rsaenh.dll, crypt32.dll) and subsequently initiating outbound TLS/SSL connections w...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - AllowedCryptoProcesses - Whitelist browsers, mail clients, or apps expected to use asymmetric crypto.
>       - CertificateAuthorityList - Baseline CA list for validating abnormal certs.
>       - HandshakeTimeout - Detection of incomplete or malformed handshakes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1497-analytic-1497|AN1497 - Processes (e.g., bash, python, custom binaries) dynamically linking libcrypto/libssl for RSA key exchange, then creating external connections with abnormal certificate validatio...]]
>     - Log Sources
>       - auditd:SYSCALL - execve or socket/connect system calls for processes using RSA handshake
>       - linux:syslog - Non-standard processes negotiating SSL/TLS key exchanges
>       - linux:osquery - Processes linked with libssl/libcrypto performing network activity
>     - Mutable Elements
>       - ExpectedCryptoLibs - Baseline libraries that normally handle asymmetric crypto.
>       - TrafficAsymmetryRatio - Threshold for client-heavy data sending vs server.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN1633-analytic-1633|AN1633 - Detects exploitation attempts targeting defensive security software or OS services. Defender observation includes abnormal process behavior (e.g., AV or EDR crashing unexpectedl...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - DefensiveProcessList - List of defensive services/processes (e.g., AV, EDR) monitored in the environment.
>       - AllowedModulePaths - Whitelisted DLL/module paths normally loaded by defensive tools.
>       - CrashThreshold - Number of abnormal terminations of defensive processes tolerated before triggering an alert.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
> - Module - None
> - WinEventLog:Sysmon - EventCode=7
> - ETW:LoadImage - provider: ETW LoadImage events for images from user-writable/UNC paths
> - auditd:SYSCALL - openat/read/mmap: Open/mmap .so files from non-standard paths
> - linux:osquery - select: Open files path LIKE '/tmp/%.so' OR '/dev/shm/%.so'
> - macos:unifiedlog - dyld/unified log entries indicating image load from non-system paths
> - macos:osquery - select: path LIKE '%/Library/%/*.dylib' OR '/tmp/*.dylib'
> - macos:unifiedlog - dynamic loading of sleep-related functions or sandbox detection libraries
> - auditd:SYSCALL - LD_PRELOAD Logging
> - linux:osquery - Dynamic Linking State
> - macos:unifiedlog - DYLD event subsystem
> - linux:osquery - Process linked with libcrypto.so making external connections
> - macos:unifiedlog - process execution events with dylib load activity
> - linux:Sysmon - EventCode=7
> - WinEventLog:Application - CLR Assembly creation, loading, or modification logs via MSSQL CLR integration
> - macos:unifiedlog - Process memory maps new dylib (dylib_load event)
> - macos:unifiedlog - Dylib loaded from abnormal location
> - WinEventLog:Security - EventCode=3033
> - WinEventLog:Security - EventCode=3063
> - auditd:MMAP - load: Loading of libzip.so, libz.so, or libbz2.so by processes not normally associated with archiving
> - macos:unifiedlog - Loading of libz.dylib, libarchive.dylib by non-standard applications
> - macos:unifiedlog - suspicious dlopen/dlsym usage in non-development processes
> - m365:unified - Non-standard Office startup component detected (e.g., unexpected DLL path)
> - auditd:SYSCALL - mmap
> - esxi:vmkernel - unexpected module load
> - snmp:status - Status change in cryptographic hardware modules (enabled -> disabled)
> - esxi:vmkernel - module load
> - macos:unifiedlog - delay/sleep library usage in user context
> - linux:syslog - kmod
> - macos:unifiedlog - subsystem=com.apple.kextd
> - macos:unifiedlog - loading of unexpected dylibs compared to historical baselines
> - auditd:file-events - open of suspicious .so from non-standard paths
> - macos:syslog - DYLD_INSERT_LIBRARIES anomalies
> - auditd:SYSCALL - dmesg
> - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_KEXTLOAD
> - auditd:SYSCALL - module load or memory map path
> - macos:unifiedlog - launch and dylib load
> - linux:osquery - Processes linked with libssl/libcrypto performing network activity
> - etw:Microsoft-Windows-Kernel-ImageLoad - provider: Unsigned/user-writable image loads into msbuild.exe
> - android:logcat - DexClassLoader/PathClassLoader load attempt from non-standard path or recently created file
> - android:logcat - Short burst of file I/O followed by JNI/dlopen of a newly created .so
> - iOS:unifiedlog - dyld: dlopen/dyld_cache load from non-standard app-writable path
> - android:logcat - DexClassLoader/PathClassLoader loading from app-writable path OR reflective defineClass on byte[] payload
> - iOS:unifiedlog - dlopen/image load from app-writable path (tmp, Caches) outside bundled resources
> - android:logcat - DexClassLoader|PathClassLoader load from app-writable path OR dlopen of a freshly created .so
>
> **References:**
> - https://attack.mitre.org/data-components/DC0016
