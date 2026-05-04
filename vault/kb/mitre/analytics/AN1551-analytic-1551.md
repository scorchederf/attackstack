---
aliases:
  - "AN1551"
  - "Analytic 1551"
canonical_id: "mitre:analytic:AN1551"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "AN1551"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/detectionstrategies/DET0562#AN1551"
generated: true
generated_at: "2026-05-04T08:12:46.337127+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/analytics/AN1551-analytic-1551.md"
mitre_analytic_refs: []
mitre_created: "2025-10-21T15:10:28.402Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "AN1551"
mitre_log_source_references:
  -
    channel: "EventCode=4688"
    name: "WinEventLog:Security"
    x_mitre_data_component_ref: "x-mitre-data-component--3d20385b-24ef-40e1-9f56-f39750379077"
  -
    channel: "EventCode=4648"
    name: "WinEventLog:Security"
    x_mitre_data_component_ref: "x-mitre-data-component--a953ca55-921a-44f7-9b8d-3d40141aa17e"
  -
    channel: "EventCode=4624, 4648"
    name: "WinEventLog:Security"
    x_mitre_data_component_ref: "x-mitre-data-component--9ce98c86-8d30-4043-ba54-0784d478d0b5"
  -
    channel: "EventCode=3, 22"
    name: "WinEventLog:Sysmon"
    x_mitre_data_component_ref: "x-mitre-data-component--181a9f8c-c780-4f1f-91a8-edb770e904ba"
  -
    channel: "EventCode=7"
    name: "WinEventLog:Sysmon"
    x_mitre_data_component_ref: "x-mitre-data-component--c0a4a086-cc20-4e1e-b7cb-29d99dfa3fb1"
  -
    channel: "EventCode=8"
    name: "WinEventLog:Sysmon"
    x_mitre_data_component_ref: "x-mitre-data-component--d5fca4e4-e47a-487b-873f-3d22f8865e96"
  -
    channel: "EventCode=11"
    name: "WinEventLog:Sysmon"
    x_mitre_data_component_ref: "x-mitre-data-component--2b3bfe19-d59a-460d-93bb-2f546adc2d2c"
  -
    channel: "EventCode=13, 14"
    name: "WinEventLog:Sysmon"
    x_mitre_data_component_ref: "x-mitre-data-component--da85d358-741a-410d-9433-20d6269a6170"
  -
    channel: "EventCode=5857, 5858, 5860, 5861"
    name: "WinEventLog:WMI"
    x_mitre_data_component_ref: "x-mitre-data-component--05645013-2fed-4066-8bdc-626b2e201dd4"
  -
    channel: "EventCode=4103, 4104, 4105, 4106"
    name: "WinEventLog:PowerShell"
    x_mitre_data_component_ref: "x-mitre-data-component--685f917a-e95e-4ba0-ade1-c7d354dae6e0"
mitre_log_sources: []
mitre_mitigations: []
mitre_modified: "2025-11-12T22:03:39.105Z"
mitre_mutable_elements:
  -
    description: "Maximum time window for correlating multiple discovery activities indicating reconnaissance phase - adjust based on normal system behavior (default: 300 seconds)"
    field: "DiscoveryTimeWindow"
  -
    description: "Minimum number of different discovery techniques within time window to trigger detection - balance between false positives and coverage (default: 4 activities)"
    field: "DiscoveryActivityThreshold"
  -
    description: "Approved cryptographic libraries and modules for legitimate organizational use - maintain based on approved software inventory"
    field: "CryptographicLibraryWhitelist"
  -
    description: "Complexity score for WMI queries indicating reconnaissance vs. legitimate administration - tune based on administrative patterns"
    field: "WMIQueryComplexityThreshold"
  -
    description: "Environment-specific values commonly targeted by guardrails (hostnames, domains, network shares) - customize for organizational environment"
    field: "EnvironmentalArtifactList"
  -
    description: "Statistical baseline for normal delay between discovery and execution activities - establish through historical analysis"
    field: "ExecutionDelayBaseline"
mitre_platforms:
  - "Windows"
mitre_revoked: false
mitre_stix_id: "x-mitre-analytic--8089daf3-72b0-4714-b800-2856f27dc21c"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-analytic"
mitre_url: "https://attack.mitre.org/detectionstrategies/DET0562#AN1551"
mitre_version: ""
module: "mitre"
object_type: "analytic"
related_canonical_ids:
  - "mitre:analytic:AN1551"
  - "mitre:data_component:DC0002"
  - "mitre:data_component:DC0008"
  - "mitre:data_component:DC0016"
  - "mitre:data_component:DC0020"
  - "mitre:data_component:DC0032"
  - "mitre:data_component:DC0039"
  - "mitre:data_component:DC0063"
  - "mitre:data_component:DC0064"
  - "mitre:data_component:DC0067"
  - "mitre:data_component:DC0082"
  - "mitre:detection_strategy:DET0562"
related_mitre_ids:
  - "AN1551"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T08:12:44.163959+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/detectionstrategies/DET0562#AN1551"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "analytic"
title: "Analytic 1551"
unsafe_content_notes: []
unsafe_content_removed: false
version: "1.0"
ws_path: "ws/mitre/analytics/AN1551-analytic-1551.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Windows environmental validation behavioral chain: (1) Rapid system discovery reconnaissance through WMI queries, registry enumeration, and network share discovery, (2) Environment-specific artifact collection (hostname, domain, IP addresses, installed software, hardware identifiers), (3) Cryptographic operations or conditional logic based on collected environmental values, (4) Selective payload execution contingent on environmental validation results, (5) Temporal correlation between discovery activities and subsequent execution or network communication

![[ws/mitre/analytics/AN1551-analytic-1551]]

> [!example]- detect
> - MITRE ATT&CK Detection Strategies
>   - [[kb/mitre/detection-strategies/DET0562-multi-platform-execution-guardrails-environmental-validation-detection-strategy|Multi-Platform Execution Guardrails Environmental Validation Detection Strategy]]
>     - [[kb/mitre/analytics/AN1551-analytic-1551|AN1551 - Windows environmental validation behavioral chain: (1) Rapid system discovery reconnaissance through WMI queries, registry enumeration, and network share discovery, (2) Environm...]]
>       - Log Sources
>         - WinEventLog:Security - EventCode=4688
>         - WinEventLog:Security - EventCode=4648
>         - WinEventLog:Security - EventCode=4624, 4648
>         - WinEventLog:Sysmon - EventCode=3, 22
>         - WinEventLog:Sysmon - EventCode=7
>         - WinEventLog:Sysmon - EventCode=8
>         - WinEventLog:Sysmon - EventCode=11
>         - WinEventLog:Sysmon - EventCode=13, 14
>         - WinEventLog:WMI - EventCode=5857, 5858, 5860, 5861
>         - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - Mutable Elements
>         - DiscoveryTimeWindow - Maximum time window for correlating multiple discovery activities indicating reconnaissance phase - adjust based on normal system behavior (default: 300 seconds)
>         - DiscoveryActivityThreshold - Minimum number of different discovery techniques within time window to trigger detection - balance between false positives and coverage (default: 4 activities)
>         - CryptographicLibraryWhitelist - Approved cryptographic libraries and modules for legitimate organizational use - maintain based on approved software inventory
>         - WMIQueryComplexityThreshold - Complexity score for WMI queries indicating reconnaissance vs. legitimate administration - tune based on administrative patterns
>         - EnvironmentalArtifactList - Environment-specific values commonly targeted by guardrails (hostnames, domains, network shares) - customize for organizational environment
>         - ExecutionDelayBaseline - Statistical baseline for normal delay between discovery and execution activities - establish through historical analysis
>       - Data Components
>         - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>         - [[kb/mitre/data-components/DC0008-wmi-creation|WMI Creation]]
>         - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>         - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>         - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>         - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>         - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>         - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>         - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>         - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>     - [[kb/mitre/analytics/AN1552-analytic-1552|AN1552 - Linux environmental validation behavioral chain: (1) Intensive system enumeration through command execution (uname, hostname, ifconfig, lsblk, mount), (2) File system reconnaiss...]]
>       - Log Sources
>         - auditd:SYSCALL - execve
>         - auditd:SYSCALL - open
>         - auditd:SYSCALL - openat,connect -k discovery
>         - auditd:PROCTITLE - command-line execution patterns for system discovery utilities (uname, hostname, ifconfig, netstat, lsof, ps, mount)
>         - linux:syslog - authentication and authorization events during environmental validation phase
>       - Mutable Elements
>         - SystemDiscoveryCommandList - Linux commands commonly used for system reconnaissance - customize based on environment-specific discovery patterns
>         - ReconnaissanceBurstThreshold - Number of discovery commands within time window indicating reconnaissance burst - tune based on legitimate administrative activity
>         - EnvironmentalCheckPatterns - File paths and system properties commonly validated by environmental keying - adapt to organizational infrastructure
>         - NetworkDiscoveryBaseline - Normal network discovery activity patterns to distinguish from malicious reconnaissance
>         - ConditionalExecutionIndicators - Script patterns and conditional logic indicating environment-based execution decisions
>       - Data Components
>         - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>         - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>         - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>         - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>         - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>     - [[kb/mitre/analytics/AN1553-analytic-1553|AN1553 - macOS environmental validation behavioral chain: (1) System profiling through system_profiler, sysctl, and hardware discovery commands, (2) Network interface and configuration e...]]
>       - Log Sources
>         - macos:unifiedlog - process execution events for system discovery utilities (system_profiler, sysctl, networksetup, ioreg) with parameter analysis
>         - fs:fileevents - File system access events with kFSEventStreamEventFlagItemRemoved, kFSEventStreamEventFlagItemRenamed flags for environmental artifact collection (/System/Library, /usr/sbin, plist files)
>       - Mutable Elements
>         - MacOSDiscoveryTools - macOS-specific system discovery utilities commonly used for environmental validation
>         - SecurityFeatureEnumeration - Security features and configurations typically validated by macOS execution guardrails
>         - HardwareFingerprintBaseline - Normal hardware discovery patterns to distinguish from environmental validation attempts
>         - SIPBypassIndicators - Patterns indicating attempts to validate or bypass System Integrity Protection
>       - Data Components
>         - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>         - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>     - [[kb/mitre/analytics/AN1554-analytic-1554|AN1554 - ESXi hypervisor environmental validation behavioral chain: (1) Virtual machine inventory and configuration enumeration through vim-cmd and esxcli commands, (2) Host hardware and...]]
>       - Log Sources
>         - esxi:shell - shell command execution for system discovery (vim-cmd, esxcli, vmware-cmd) targeting VM inventory and host configuration
>         - esxi:hostd - host daemon events related to VM operations and configuration queries during reconnaissance
>       - Mutable Elements
>         - ESXiDiscoveryCommands - ESXi commands commonly used for hypervisor and VM reconnaissance
>         - VMInventoryEnumerationThreshold - Number of VM inventory queries within time window indicating reconnaissance activity
>         - HypervisorEnvironmentBaseline - Normal hypervisor management activity patterns for distinguishing malicious reconnaissance
>         - DatastoreAccessPatterns - Unusual datastore access patterns indicating environmental validation or target selection
>       - Data Components
>         - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>         - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]

> [!info]- data components
> - MITRE ATT&CK Data Components
>   - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/data-components/DC0008-wmi-creation|WMI Creation]]
>   - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>   - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>   - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - WinEventLog:Security - EventCode=4688
> - WinEventLog:Security - EventCode=4648
> - WinEventLog:Security - EventCode=4624, 4648
> - WinEventLog:Sysmon - EventCode=3, 22
> - WinEventLog:Sysmon - EventCode=7
> - WinEventLog:Sysmon - EventCode=8
> - WinEventLog:Sysmon - EventCode=11
> - WinEventLog:Sysmon - EventCode=13, 14
> - WinEventLog:WMI - EventCode=5857, 5858, 5860, 5861
> - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>
> **Mutable Elements:**
> - DiscoveryTimeWindow - Maximum time window for correlating multiple discovery activities indicating reconnaissance phase - adjust based on normal system behavior (default: 300 seconds)
> - DiscoveryActivityThreshold - Minimum number of different discovery techniques within time window to trigger detection - balance between false positives and coverage (default: 4 activities)
> - CryptographicLibraryWhitelist - Approved cryptographic libraries and modules for legitimate organizational use - maintain based on approved software inventory
> - WMIQueryComplexityThreshold - Complexity score for WMI queries indicating reconnaissance vs. legitimate administration - tune based on administrative patterns
> - EnvironmentalArtifactList - Environment-specific values commonly targeted by guardrails (hostnames, domains, network shares) - customize for organizational environment
> - ExecutionDelayBaseline - Statistical baseline for normal delay between discovery and execution activities - establish through historical analysis
>
> **References:**
> - https://attack.mitre.org/detectionstrategies/DET0562#AN1551
