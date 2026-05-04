---
aliases:
  - "DC0059"
  - "File Metadata"
canonical_id: "mitre:data_component:DC0059"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0059"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0059"
generated: true
generated_at: "2026-05-04T11:23:39.013318+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0059-file-metadata.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.273Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0059"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "stat and lstat syscall results on files, including inode and permission info"
    name: "auditd:SYSCALL"
  -
    channel: "BroadcastReceiver registration for android.intent.action.BOOT_COMPLETED by previously unseen or recently installed apps"
    name: "AndroidLogs:Framework"
  -
    channel: "chmod or chown of hook files indicating privilege escalation or execution permission change"
    name: "auditd:CONFIG_CHANGE"
  -
    channel: "file path matches exclusion directories"
    name: "auditd:PATH"
  -
    channel: "PATH"
    name: "auditd:PATH"
  -
    channel: "file path modifications on critical system directories (/etc, /usr/bin, /usr/sbin, /var, /opt)"
    name: "auditd:PATH"
  -
    channel: "Inotify watch creation or auditctl changes on /etc/cron* or /lib/systemd/system/"
    name: "auditd:SYSCALL"
  -
    channel: "PATH"
    name: "auditd:SYSCALL"
  -
    channel: "file write after sleep delay"
    name: "auditd:SYSCALL"
  -
    channel: "syscall in (chmod, fchmod, fchmodat, chown, fchown, fchownat, setxattr, lsetxattr, fsetxattr)"
    name: "auditd:SYSCALL"
  -
    channel: "setuid or setgid bit changes"
    name: "auditd:SYSCALL"
  -
    channel: "syscall in (chmod, fchmod, fchmodat, chown, fchown, fchownat, lchown, setxattr, lsetxattr, fsetxattr, removexattr, lremovexattr, fremovexattr)"
    name: "auditd:SYSCALL"
  -
    channel: "setxattr or getxattr system call"
    name: "auditd:SYSCALL"
  -
    channel: "chmod, chown, setxattr, or file writes to /etc/ssl/* or /usr/local/share/ca-certificates/*"
    name: "auditd:SYSCALL"
  -
    channel: "Unexpected container volume unmount + file deletion"
    name: "ebpf:syscalls"
  -
    channel: "App reputation telemetry"
    name: "EDR:detection"
  -
    channel: "File Metadata Inspection (Low String Entropy, Missing PDB)"
    name: "EDR:file"
  -
    channel: "File Metadata Analysis (PE overlays, entropy)"
    name: "EDR:file"
  -
    channel: "host daemon events related to file or VM permission changes"
    name: "esxi:hostd"
  -
    channel: "Datastore file hidden or renamed unexpectedly"
    name: "esxi:syslog"
  -
    channel: "Upload of file to datastore"
    name: "esxi:vmkernel"
  -
    channel: "Storage access and file ops"
    name: "esxi:vmkernel"
  -
    channel: "VMware kernel events for file system permission modifications"
    name: "esxi:vmkernel"
  -
    channel: "Datastore modification events"
    name: "esxi:vmkernel"
  -
    channel: "None"
    name: "File"
  -
    channel: "/var/log/install.log"
    name: "fs:fileevents"
  -
    channel: "Binary file hash changes outside of update/patch cycles"
    name: "fs:filesystem"
  -
    channel: "file system events indicating permission or attribute changes"
    name: "fs:fsevents"
  -
    channel: "filesystem monitoring of exec/open"
    name: "fs:fsusage"
  -
    channel: "Firmware updates applied or failed"
    name: "fwupd:logs"
  -
    channel: "LaunchServices quarantine"
    name: "gatekeeper/quarantine database"
  -
    channel: "dpkg/apt or yum/dnf transaction logs (install/update of build tools)"
    name: "journald:package"
  -
    channel: "dpkg/apt/yum/dnf transaction logs; vendor updaters in systemd journals"
    name: "journald:package"
  -
    channel: "dpkg/apt install, remove, upgrade events"
    name: "journald:package"
  -
    channel: "yum/dnf install or update transactions"
    name: "journald:package"
  -
    channel: "event-based"
    name: "linux:osquery"
  -
    channel: "file_events, hash"
    name: "linux:osquery"
  -
    channel: "hash, elf_info, file_metadata"
    name: "linux:osquery"
  -
    channel: "file_events"
    name: "linux:osquery"
  -
    channel: "elf_info, hash, yara_matches"
    name: "linux:osquery"
  -
    channel: "Read headers and detect MIME type mismatch"
    name: "linux:osquery"
  -
    channel: "file_events.path"
    name: "linux:osquery"
  -
    channel: "Filesystem modifications to trusted paths"
    name: "linux:osquery"
  -
    channel: "Write or modify .desktop file in XDG autostart path"
    name: "linux:osquery"
  -
    channel: "hash, rpm_packages, deb_packages, file_events"
    name: "linux:osquery"
  -
    channel: "Discrepancies in _VBA_PROJECT p-code vs source code extracted with oletools/pcodedmp"
    name: "linux:syslog"
  -
    channel: "application or system execution logs"
    name: "linux:syslog"
  -
    channel: "file permission modification events in kernel messages"
    name: "linux:syslog"
  -
    channel: "kernel messages related to file system permission changes and security violations"
    name: "linux:syslog"
  -
    channel: "es_event_file_rename_t or es_event_file_write_t"
    name: "macos:endpointsecurity"
  -
    channel: "es_event_authentication"
    name: "macos:endpointsecurity"
  -
    channel: "code_signing, file_metadata"
    name: "macos:osquery"
  -
    channel: "file_events"
    name: "macos:osquery"
  -
    channel: "mach_o_info, file_metadata"
    name: "macos:osquery"
  -
    channel: "softwareupdated/homebrew/install logs, pkginstalld events"
    name: "macos:unifiedlog"
  -
    channel: "AMFI or Gatekeeper signature/notarization failures for newly installed dev components"
    name: "macos:unifiedlog"
  -
    channel: "Detection of altered _VBA_PROJECT or PerformanceCache streams"
    name: "macos:unifiedlog"
  -
    channel: "subsystem:syspolicyd"
    name: "macos:unifiedlog"
  -
    channel: "File metadata updated with UF_HIDDEN flag"
    name: "macos:unifiedlog"
  -
    channel: "Code signature validation fails or is absent post-binary modification"
    name: "macos:unifiedlog"
  -
    channel: "Code signing verification failures or bypassed trust decisions"
    name: "macos:unifiedlog"
  -
    channel: "Creation of new LaunchAgent or LoginItem plist files in ~/Library/LaunchAgents/"
    name: "macos:unifiedlog"
  -
    channel: "filesystem events"
    name: "macos:unifiedlog"
  -
    channel: "xattr -d com.apple.quarantine or similar attribute removal commands"
    name: "macos:unifiedlog"
  -
    channel: "Gatekeeper quarantine policy decision anomalies recorded in com.apple.LaunchServices.QuarantineEventsV2"
    name: "macos:unifiedlog"
  -
    channel: "pkginstalld/softwareupdated/Homebrew install transactions"
    name: "macos:unifiedlog"
  -
    channel: "AMFI/Gatekeeper code signature or notarization failures"
    name: "macos:unifiedlog"
  -
    channel: "kernel extension and system extension logs related to file system security violations or SIP bypass attempts"
    name: "macos:unifiedlog"
  -
    channel: "Unexpected application binary modifications or altered signing status"
    name: "macos:unifiedlog"
  -
    channel: "extended attribute write or modification"
    name: "macos:unifiedlog"
  -
    channel: "New certificate trust settings added by unexpected process"
    name: "macos:unifiedlog"
  -
    channel: "subsystem=com.apple.lsd"
    name: "macos:unifiedlog"
  -
    channel: "installer or system_installd 'PackageKit: install succeeded/failed' with non-notarized or unknown signer"
    name: "macos:unifiedlog"
  -
    channel: "Gatekeeper/AMFI 'code signature invalid' / 'not notarized' messages"
    name: "macos:unifiedlog"
  -
    channel: "File creation or modification with com.apple.ResourceFork extended attribute"
    name: "macos:unifiedlog"
  -
    channel: "OS version query results inconsistent with expected or approved version list"
    name: "networkdevice:syslog"
  -
    channel: "Observed File Transfers"
    name: "NSM:Flow"
  -
    channel: "BSM audit events for file permission modifications"
    name: "OpenBSM:AuditTrail"
  -
    channel: "BSM audit events for file permission, ownership, and attribute modifications with user context"
    name: "OpenBSM:AuditTrail"
  -
    channel: "New file added or modified in PR targeting CI/CD or build config (e.g., `gitlab-ci.yml`, `build.gradle`, `pom.xml`, `.github/workflows/*.yml`)"
    name: "saas:RepoEvents"
  -
    channel: "Invalid/Unsigned image when developer tool launches newly installed binaries"
    name: "WinEventLog:Microsoft-Windows-CodeIntegrity/Operational"
  -
    channel: "Unsigned or invalid image for newly installed/updated binaries"
    name: "WinEventLog:Microsoft-Windows-CodeIntegrity/Operational"
  -
    channel: "Code integrity violations in boot-start drivers or firmware"
    name: "WinEventLog:Microsoft-Windows-CodeIntegrity/Operational"
  -
    channel: "CodeIntegrity reports 'Invalid image hash' or 'Unsigned image' for new/updated binaries"
    name: "WinEventLog:Microsoft-Windows-CodeIntegrity/Operational"
  -
    channel: "SmartScreen or ASR blocks on newly downloaded installer/updater"
    name: "WinEventLog:Microsoft-Windows-Windows Defender/Operational"
  -
    channel: "EventCode=4663, 4670, 4656"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=4663, 4656, 4658"
    name: "WinEventLog:Security"
  -
    channel: "MSI/Product install, repair or update events"
    name: "WinEventLog:Setup"
  -
    channel: "EventCode=15"
    name: "WinEventLog:Sysmon"
  -
    channel: "Operational log"
    name: "WinEventLog:Windows Defender"
  -
    channel: "Operational"
    name: "WinEventLog:Windows Defender"
mitre_mitigations: []
mitre_modified: "2026-04-23T18:33:47.956Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--639e87f3-acb6-448a-9645-258f20da4bc5"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0059"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0014"
  - "mitre:analytic:AN0021"
  - "mitre:analytic:AN0022"
  - "mitre:analytic:AN0023"
  - "mitre:analytic:AN0025"
  - "mitre:analytic:AN0035"
  - "mitre:analytic:AN0036"
  - "mitre:analytic:AN0055"
  - "mitre:analytic:AN0056"
  - "mitre:analytic:AN0057"
  - "mitre:analytic:AN0089"
  - "mitre:analytic:AN0090"
  - "mitre:analytic:AN0093"
  - "mitre:analytic:AN0094"
  - "mitre:analytic:AN0108"
  - "mitre:analytic:AN0140"
  - "mitre:analytic:AN0162"
  - "mitre:analytic:AN0176"
  - "mitre:analytic:AN0279"
  - "mitre:analytic:AN0312"
  - "mitre:analytic:AN0349"
  - "mitre:analytic:AN0356"
  - "mitre:analytic:AN0357"
  - "mitre:analytic:AN0378"
  - "mitre:analytic:AN0397"
  - "mitre:analytic:AN0510"
  - "mitre:analytic:AN0519"
  - "mitre:analytic:AN0523"
  - "mitre:analytic:AN0541"
  - "mitre:analytic:AN0542"
  - "mitre:analytic:AN0555"
  - "mitre:analytic:AN0577"
  - "mitre:analytic:AN0599"
  - "mitre:analytic:AN0600"
  - "mitre:analytic:AN0601"
  - "mitre:analytic:AN0607"
  - "mitre:analytic:AN0631"
  - "mitre:analytic:AN0644"
  - "mitre:analytic:AN0652"
  - "mitre:analytic:AN0654"
  - "mitre:analytic:AN0700"
  - "mitre:analytic:AN0702"
  - "mitre:analytic:AN0712"
  - "mitre:analytic:AN0713"
  - "mitre:analytic:AN0784"
  - "mitre:analytic:AN0800"
  - "mitre:analytic:AN0812"
  - "mitre:analytic:AN0819"
  - "mitre:analytic:AN0834"
  - "mitre:analytic:AN0835"
  - "mitre:analytic:AN0836"
  - "mitre:analytic:AN0837"
  - "mitre:analytic:AN0862"
  - "mitre:analytic:AN0863"
  - "mitre:analytic:AN0864"
  - "mitre:analytic:AN0872"
  - "mitre:analytic:AN0874"
  - "mitre:analytic:AN0974"
  - "mitre:analytic:AN0976"
  - "mitre:analytic:AN0984"
  - "mitre:analytic:AN0985"
  - "mitre:analytic:AN0998"
  - "mitre:analytic:AN0999"
  - "mitre:analytic:AN1035"
  - "mitre:analytic:AN1036"
  - "mitre:analytic:AN1037"
  - "mitre:analytic:AN1068"
  - "mitre:analytic:AN1096"
  - "mitre:analytic:AN1097"
  - "mitre:analytic:AN1099"
  - "mitre:analytic:AN1134"
  - "mitre:analytic:AN1135"
  - "mitre:analytic:AN1136"
  - "mitre:analytic:AN1177"
  - "mitre:analytic:AN1206"
  - "mitre:analytic:AN1211"
  - "mitre:analytic:AN1247"
  - "mitre:analytic:AN1248"
  - "mitre:analytic:AN1387"
  - "mitre:analytic:AN1436"
  - "mitre:analytic:AN1461"
  - "mitre:analytic:AN1462"
  - "mitre:analytic:AN1463"
  - "mitre:analytic:AN1473"
  - "mitre:analytic:AN1480"
  - "mitre:analytic:AN1481"
  - "mitre:analytic:AN1482"
  - "mitre:analytic:AN1560"
  - "mitre:analytic:AN1570"
  - "mitre:analytic:AN1609"
  - "mitre:analytic:AN1626"
  - "mitre:analytic:AN1627"
  - "mitre:analytic:AN1628"
  - "mitre:analytic:AN1641"
  - "mitre:analytic:AN2064"
  - "mitre:data_component:DC0059"
related_mitre_ids:
  - "DC0059"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T11:23:30.103481+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0059"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "File Metadata"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.1"
ws_path: "ws/mitre/data-components/DC0059-file-metadata.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> contextual information about a file, including attributes such as the file's name, size, type, content (e.g., signatures, headers, media), user/owner, permissions, timestamps, and other related properties. File metadata provides insights into a file's characteristics and can be used to detect malicious activity, unauthorized modifications, or other anomalies. Examples: 
>
> - File Ownership and Permissions: Checking the owner and permissions of a critical configuration file like /etc/passwd on Linux or C:\Windows\System32\config\SAM on Windows.
> - Timestamps: Analyzing the creation, modification, and access timestamps of a file.
> - File Content and Signatures: Extracting the headers of an executable file to verify its signature or detect packing/obfuscation.
> - File Attributes: Analyzing attributes like hidden, system, or read-only flags in Windows.
> - File Hashes: Generating MD5, SHA-1, or SHA-256 hashes of files to compare against threat intelligence feeds.
> - File Location: Monitoring files located in unusual directories or paths, such as temporary or user folders.

![[ws/mitre/data-components/DC0059-file-metadata]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0014-analytic-0014|AN0014 - Execution of renamed common utilities (e.g., `bash`, `nc`, `python`, `sh`) from atypical directories or with names intended to deceive defenders or EDRs.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:osquery - event-based
>       - linux:syslog - cron activity
>     - Mutable Elements
>       - ExecutionPath - Path anomalies such as execution from /dev/shm, /tmp, or user home directories
>       - ParentProcessContext - Unusual lineage such as scripts invoking renamed tools
>       - TimeWindow - Correlate between file rename and immediate execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0022-analytic-0022|AN0022 - Developer or CI invokes package managers/compilers (apt/yum + build-essential, npm/yarn/pnpm, pip/pip3, gem, cargo, go, maven/gradle). These write executable or script files int...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - rename, chmod
>       - journald:package - dpkg/apt or yum/dnf transaction logs (install/update of build tools)
>       - NSM:Flow - First-time egress to new registries/CDNs post-install/build
>     - Mutable Elements
>       - ApprovedRepos - Allowed APT/YUM repos and GPG keys for build tools.
>       - PathScope - Monitor /usr/local/bin, /usr/bin, /opt/*/bin, ~/.local/bin, node_modules/.bin, .venv/bin, .cargo/bin, .gradle, .m2.
>       - TimeWindow - Default 90 minutes for write→exec→egress linkage.
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0023-analytic-0023|AN0023 - Developer tools (Homebrew, pip, npm/yarn, Xcode builds) install or update dependencies; new Mach-O or scripts appear under /usr/local, /opt/homebrew, ~/Library/Application Suppo...]]
>     - Log Sources
>       - macos:unifiedlog - softwareupdated/homebrew/install logs, pkginstalld events
>       - macos:endpointsecurity - exec
>       - NSM:Flow - First-time egress to non-approved registries after dependency install
>     - Mutable Elements
>       - AllowedTeamIDs - Apple Developer Team IDs for approved dev tools (Xcode, JetBrains, etc.).
>       - BrewTapsAllowList - Homebrew taps allowed in your environment.
>       - TimeWindow - Default 90 minutes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0025-analytic-0025|AN0025 - Detects inotify or auditd configuration changes that monitor system files coupled with execution of script interpreters or binaries by cron or systemd timers.]]
>     - Log Sources
>       - auditd:SYSCALL - Inotify watch creation or auditctl changes on /etc/cron* or /lib/systemd/system/
>       - linux:syslog - Execution of non-standard script or binary by cron
>       - auditd:SYSCALL - Execution of script interpreters by systemd timer (ExecStart)
>     - Mutable Elements
>       - ExecutablePathRegex - Regex defining suspicious binary/script paths triggered by cron/systemd
>       - WatchTargetPaths - Paths monitored by auditd/inotify for suspicious event registration
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0035-analytic-0035|AN0035 - Execution of Wine or LibreOffice macros with inconsistent VBA metadata. Defender perspective: file analysis showing p-code embedded without matching source streams.]]
>     - Log Sources
>       - auditd:SYSCALL - execve calls to soffice.bin with suspicious macro execution flags
>       - linux:syslog - Discrepancies in _VBA_PROJECT p-code vs source code extracted with oletools/pcodedmp
>     - Mutable Elements
>       - ScannerTooling - Choice of OLE/P-code analysis utilities (oletools, pcodedmp, custom disassembler).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0036-analytic-0036|AN0036 - Opening of Office files where VBA source code appears benign or missing, but p-code remains active. Defender perspective: process execution of Office apps with macro execution l...]]
>     - Log Sources
>       - macos:unifiedlog - Process execution of Microsoft Word, Excel, PowerPoint with macro execution attempts
>       - macos:unifiedlog - Detection of altered _VBA_PROJECT or PerformanceCache streams
>     - Mutable Elements
>       - OfficeVersionScope - Adjust for specific Office versions in use across macOS endpoints.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0055-analytic-0055|AN0055 - Executable or script payloads lacking symbol information and readable strings that are created or dropped by unusual or short-lived processes.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - EDR:file - File Metadata Inspection (Low String Entropy, Missing PDB)
>     - Mutable Elements
>       - EntropyThreshold - Payloads with extremely low string entropy may indicate stripped or obfuscated binaries
>       - ParentProcessName - Used to scope or whitelist common system builders, compilers, or admin tools
>       - TimeWindow - Correlates file creation and process spawning within a short timeframe
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0056-analytic-0056|AN0056 - Executable or binary files created without symbol tables or with stripped sections, especially by non-user shell processes or compilers invoked outside standard dev paths.]]
>     - Log Sources
>       - auditd:EXECVE - EXECVE
>       - auditd:SYSCALL - open, write
>       - linux:osquery - hash, elf_info, file_metadata
>     - Mutable Elements
>       - StripFlags - Flag combinations in compiled binaries indicating symbol table removal
>       - DirectoryScope - Whitelist compiler output directories to reduce false positives
>       - FileSizeRange - Heuristic boundaries for abnormal small or overly large stripped binaries
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0057-analytic-0057|AN0057 - Creation of run-only AppleScripts or Mach-O binaries lacking symbol table and string references, especially when dropped by user space scripting engines or staging apps.]]
>     - Log Sources
>       - macos:unifiedlog - file write
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>       - macos:osquery - code_signing, file_metadata
>     - Mutable Elements
>       - RunOnlyFlag - AppleScript flag to disable reverse engineering (run-only compiled scripts)
>       - ParentProcess - Filter to isolate staging or suspicious scripting engines
>       - SignedStatus - Tuning based on unsigned vs. developer-signed payloads
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0089-analytic-0089|AN0089 - Execution of binaries with invalid digital signatures, where metadata claims code is signed but validation fails. Behavior is often correlated with suspicious parent processes o...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Windows Defender - Operational log
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - SignatureValidationResult - Allow tuning to include 'invalid', 'expired', or 'untrusted root' based on environment tolerance
>       - ParentProcessName - Helps tune false positives by limiting to suspicious parent process executions
>       - TimeWindow - Defines correlation window between metadata check and process execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0090-analytic-0090|AN0090 - Binaries or applications executed with tampered or unverifiable code signatures. Often tied to Gatekeeper bypasses, App Translocation, or use of unsigned launch daemons by untru...]]
>     - Log Sources
>       - macos:unifiedlog - subsystem:syspolicyd
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>       - fs:fileevents - /var/log/install.log
>     - Mutable Elements
>       - CodeSigningStatus - Filters such as 'Unsigned', 'NotTrusted', or 'ModifiedSinceSigning' may vary by policy enforcement level
>       - UserContext - Tune whether detection applies to all users or excludes trusted admin accounts
>       - ExecutablePathPrefix - Enable tuning for known valid locations (e.g., /Applications) vs. suspicious paths (/Users/Shared)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0093-analytic-0093|AN0093 - Use of chflags hidden or SetFile -a V commands to hide files, or creation of hidden files with leading '.'. Defender view: monitoring process execution and file metadata changes...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of chflags hidden or SetFile -a V
>       - macos:unifiedlog - File metadata updated with UF_HIDDEN flag
>     - Mutable Elements
>       - HiddenAttributeScope - Restrict detection to non-standard directories where hidden flags are unexpected.
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0140-analytic-0140|AN0140 - Adversaries writing or moving payloads into directories configured as AV/EDR exclusion paths (e.g., /tmp, /var/lib, or custom directories from auditd exclusion rules). Defender...]]
>     - Log Sources
>       - auditd:SYSCALL - open or creat syscalls targeting excluded paths
>       - auditd:PATH - file path matches exclusion directories
>     - Mutable Elements
>       - ExcludedDirectories - System- or security-tool-configured exclusion directories where files should rarely change.
>       - CorrelationWindow - Time window to correlate file creation in excluded paths with execution or network activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0162-analytic-0162|AN0162 - Correlate unauthorized or anomalous file modifications, deletions, or metadata changes with suspicious process execution or API calls. Detect abnormal changes to structured data...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=2
>       - WinEventLog:Sysmon - EventCode=15
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>     - Mutable Elements
>       - MonitoredFilePaths - List of critical data directories or files; environment-specific tuning required.
>       - TimeWindow - Threshold for correlating process execution with rapid data changes.
>       - AuthorizedProcesses - Expected processes permitted to modify business-critical data.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0279-analytic-0279|AN0279 - Detects invocation of lua or luajit interpreters by users or services outside of expected packages, chained with script drop or memory artifacts.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - PATH
>     - Mutable Elements
>       - ExecutablePath - Lua interpreter path may vary based on distro or adversary staging.
>       - UserContext - May need to exclude service or admin accounts that use Lua legitimately.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0312-analytic-0312|AN0312 - Detection of changes or execution of shell initialization scripts like .bashrc, .profile, or /etc/profile for persistence.]]
>     - Log Sources
>       - auditd:SYSCALL - EXECVE
>       - auditd:PATH - PATH
>       - linux:osquery - file_events
>     - Mutable Elements
>       - FilePath - Initialization script path that can differ across user and system profiles.
>       - UserContext - User-level vs root-level configuration.
>       - TimeWindow - Useful to correlate between file change and subsequent execution.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0349-analytic-0349|AN0349 - Unusual modification or creation of loginwindow-related plist files in '~/Library/Preferences/ByHost' correlated with unauthorized application paths and execution upon login.]]
>     - Log Sources
>       - macos:unifiedlog - Execution of process launched via loginwindow session restore
>       - fs:filesystem - Modification or creation of files matching 'com.apple.loginwindow.*.plist' in ~/Library/Preferences/ByHost
>       - macos:unifiedlog - LoginWindow context with associated PID linked to reopened plist paths
>       - macos:endpointsecurity - es_event_file_rename_t or es_event_file_write_t
>     - Mutable Elements
>       - UserContext - Restrict to targeted users or unexpected users writing to plist
>       - FilePathPattern - Allow tuning for alternative persistence paths or directory redirection
>       - TimeWindow - Correlate plist write and process execution within logon window
>       - BinaryAnomalyScore - Optional scoring of launched binary based on code signing, entropy, and known safe apps
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0356-analytic-0356|AN0356 - Adversary drops renamed binaries in uncommon directories (e.g., /tmp, /dev/shm) or uses special characters in names (e.g., trailing space, Unicode RLO). Execution or cronjob reg...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:syslog - rename
>       - linux:osquery - file_events
>     - Mutable Elements
>       - DropLocationPattern - Directories where new binaries are suspicious (e.g., /tmp)
>       - FilenameAnomalies - Regex for Unicode/RLO/space abuse in filenames
>       - ExecutionDelayWindow - Time range between file write and execution used for joining
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0397-analytic-0397|AN0397 - Script-based execution of sleep loops or time delay commands (e.g., sleep, ping delay, while-loops) followed by file creation or network connections.]]
>     - Log Sources
>       - auditd:SYSCALL - execve of sleep or ping command within script interpreted by bash/python
>       - auditd:SYSCALL - file write after sleep delay
>     - Mutable Elements
>       - SleepLoopCount - Defines how many loop iterations or sleep cycles are considered anomalous in the monitored environment.
>       - ExecutionScriptType - Identifies which scripting interpreter is used (e.g., bash, python, perl) to adjust detection logic.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0510-analytic-0510|AN0510 - Detection correlates file creation or modification of `.lnk` (shortcut) files in autostart locations with anomalous parent-child process lineage or unsigned binaries. Defenders...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=2
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=15
>     - Mutable Elements
>       - TargetPathRegex - Tunable regex to flag suspicious shortcut target paths (e.g., temp folder, base64 in target, unusual executable names)
>       - TimeWindow - Time window used to correlate shortcut creation with process execution (e.g., 5-minute window)
>       - UserContextScope - Filter for expected administrative installs versus end-user initiated shortcut creation
>       - ZoneIdentifierThreshold - Configurable value to filter LNK files tagged with external source markers (e.g., ZoneId=3 for Internet)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0519-analytic-0519|AN0519 - Identify lateral transfer via datastore file uploads or internal scp/ssh sessions that result in new VMX/VMDK or script files. Correlate transfer with VM execution or datastore...]]
>     - Log Sources
>       - esxi:vmkernel - Upload of file to datastore
>       - esxi:hostd - scp/ssh used to move file across hosts
>     - Mutable Elements
>       - DatastoreWhitelist - Known authorized paths for legitimate VM operations
>       - TransferProtocol - Protocols allowed for intra-VM host transfers
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0523-analytic-0523|AN0523 - Monitors tampering with audit logs, volumes, or mounted storage often used for side-channel logging (e.g., /var/log inside containers) post-compromise.]]
>     - Log Sources
>       - docker:daemon - container file operations
>       - ebpf:syscalls - Unexpected container volume unmount + file deletion
>     - Mutable Elements
>       - LogMountPaths - Tune based on how logs are exported (bind-mount, overlay)
>       - ContainerLabelScope - Limit detection to suspicious containers or runtime classes
>     - Data Components
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0541-analytic-0541|AN0541 - Detection of anti-malware quarantining or flagging a tool, followed by a new binary written to disk with a similar function or name and a resumed process chain.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - open, rename
>       - linux:osquery - file_events
>       - EDR:detection - ThreatDetected, QuarantineLog
>     - Mutable Elements
>       - PathWatchlist - Tunable list of directories often abused for dropped binaries (e.g., /tmp, ~/.cache, /opt/soft/).
>       - ProcessAncestryDepth - Limit how far up the tree to trace tool modification behavior for detection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0542-analytic-0542|AN0542 - Detection of XProtect or AV quarantining a known tool, followed by modification (file size, hash, string) and subsequent re-execution by the same or related user.]]
>     - Log Sources
>       - macos:unifiedlog - quarantine or AV-related subsystem
>       - macos:osquery - file_events
>     - Mutable Elements
>       - BinaryChangeThreshold - File hash delta or binary string diff score to tolerate renamed/mutated variants.
>       - UserContext - User or group expected to use dev tools; reduce false positives from legitimate repacking.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0555-analytic-0555|AN0555 - Identify unauthorized creation, deletion, or modification of business-critical stored data such as Office documents, database files, and log archives. Detect anomalous processes...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=23
>       - WinEventLog:Sysmon - EventCode=15
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>     - Mutable Elements
>       - MonitoredDirectories - Paths to sensitive stored data files such as database directories or email archives.
>       - AuthorizedProcesses - List of legitimate processes expected to create, delete, or modify stored data.
>       - TimeWindow - Threshold for correlating multiple suspicious file operations within a short period.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0599-analytic-0599|AN0599 - Detection of executables or scripts containing hidden embedded resources or secondary payloads, often with anomalies in file size vs. functionality or dropped child binaries.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - EDR:file - File Metadata Analysis (PE overlays, entropy)
>     - Mutable Elements
>       - OverlaySizeThreshold - Threshold in bytes where appended sections to binaries are considered suspicious
>       - ProcessTreeDepth - Controls how far child process lineage is analyzed for dropped embedded payloads
>       - TimeWindow - Defines correlation interval between file write and process execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0600-analytic-0600|AN0600 - Detection of shell scripts, ELF binaries, or archives containing embedded secondary payloads, self-extracting components, or unusual compression behavior during runtime.]]
>     - Log Sources
>       - auditd:SYSCALL - open, write
>       - linux:osquery - elf_info, hash, yara_matches
>       - ebpf:syscalls - container_file_activity
>     - Mutable Elements
>       - FileSectionCount - Tuning value for ELF binaries with appended sections or resources
>       - ScriptLength - Threshold for long shell scripts with base64-encoded binary content
>       - ExtractedFileCount - Number of files written from a single script execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0601-analytic-0601|AN0601 - Detection of Mach-O binaries or AppleScripts that contain nested, encoded, or run-only embedded payloads dropped at runtime.]]
>     - Log Sources
>       - macos:unifiedlog - logd:file write
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>       - macos:osquery - mach_o_info, file_metadata
>     - Mutable Elements
>       - ScriptFormatType - Run-only AppleScripts or signed scripting payloads may require scoped detection
>       - DroppedBinaryCount - Threshold on number of binaries created by the parent payload
>       - ParentProcessName - Allows focusing on suspicious interpreter or staging tools
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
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
>   - [[kb/mitre/analytics/AN0631-analytic-0631|AN0631 - Detects when a script or binary is named with misleading or benign-looking extensions (.jpg, .doc) and is then executed via command line or a scheduled task. Includes ELF header...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:osquery - Read headers and detect MIME type mismatch
>     - Mutable Elements
>       - benign_extensions - Linux-targeted masquerade extensions (.jpg, .pdf, .png)
>       - HeaderInspectionEnabled - Whether to parse file signatures or MIME types from file headers
>       - ExecPathScope - Monitored directory scope for adversarial execution (e.g., /tmp/, /home/username/Downloads)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0644-analytic-0644|AN0644 - Monitors Gatekeeper, spctl, and unified log entries for binaries executed with unexpected or untrusted signatures. Correlates file metadata changes with process launches where s...]]
>     - Log Sources
>       - macos:unifiedlog - Code signing verification failures or bypassed trust decisions
>       - macos:unifiedlog - Execution of binaries with unsigned or anomalously signed certificates
>     - Mutable Elements
>       - DeveloperIDAllowList - Maintain list of expected Developer IDs to minimize false positives from enterprise apps
>       - TimeWindow - Correlates file signature changes with subsequent executions
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0652-analytic-0652|AN0652 - Unusual use of steganographic or media processing binaries (e.g., `steghide`, `ffmpeg`, `imagemagick`) followed by outbound communication to external IPs with high data output a...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Flow - Captured File Content
>       - NSM:Flow - Observed File Transfers
>     - Mutable Elements
>       - ToolNameMatch - Specify which binaries to monitor (e.g., steghide, outguess).
>       - OutboundTrafficPattern - Adjust based on known normal file upload services.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0654-analytic-0654|AN0654 - Suspicious modification of file artifacts (e.g., logs, ISO templates) on ESXi datastores, followed by beaconing or POST operations to external IPs potentially hiding payloads in...]]
>     - Log Sources
>       - esxi:vmkernel - Storage access and file ops
>       - esxi:hostd - Service initiated connections
>       - NSM:Flow - Transferred file observations
>     - Mutable Elements
>       - FilenamePattern - Tune for likely stego file names (e.g., wallpaper.jpg, template.iso).
>       - UnusualDestinationIP - Destination outside vCenter management subnet.
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0700-analytic-0700|AN0700 - Execution of Homebrew, pip3, npm, or manually downloaded PKGs from Terminal or shell, followed by the creation of startup agents, interpreter spawns, or outbound connections to...]]
>     - Log Sources
>       - macos:unifiedlog - Command line invocation of pip3, brew install, npm install from interactive Terminal
>       - macos:unifiedlog - Creation of new LaunchAgent or LoginItem plist files in ~/Library/LaunchAgents/
>       - NSM:Flow - Outbound HTTP/S initiated by newly installed interpreter process
>     - Mutable Elements
>       - StartupAgentPaths - Filter user persistence plist directories like ~/Library/LaunchAgents
>       - UnsignedBinaryAlerting - Enable alerting for new binaries lacking Apple or organization signature
>       - InstallToNetWindow - Correlate install action to interpreter-based network behavior
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0702-analytic-0702|AN0702 - Monitor for anomalies in transmitted data streams, including mismatched file integrity checks, API interception, or man-in-the-middle modifications. Detect unexpected use of API...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=15
>     - Mutable Elements
>       - IntegrityBaseline - Hash baselines or digital signature references to validate transmitted data.
>       - MonitoredPorts - List of ports/services where data integrity validation is enforced.
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0712-analytic-0712|AN0712 - Detects extraction or mounting of container/archive files (e.g., .iso, .vhd, .zip) that originated from the Internet but whose contained files lack Zone.Identifier MOTW tagging....]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=15
>     - Mutable Elements
>       - WatchedExtensions - Adjust monitored file types (e.g., .iso, .vhd, .zip, .gz, .rar) based on enterprise usage
>       - TimeWindow - Defines correlation window between extraction/mount and first execution of inner files
>       - TrustedExtractionTools - Whitelist known enterprise archivers and deployment mechanisms to reduce false positives
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0713-analytic-0713|AN0713 - Defender observes unauthorized modification or creation of Python hook files such as `.pth`, `sitecustomize.py`, or `usercustomize.py` in Python `site-packages`, `dist-packages`...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: execve where exe=/usr/bin/python3 or similar interpreter
>       - auditd:PATH - write or create events on *.pth, sitecustomize.py, usercustomize.py in site-packages or dist-packages
>       - auditd:CONFIG_CHANGE - chmod or chown of hook files indicating privilege escalation or execution permission change
>       - NSM:Flow - http::request: Outbound HTTP initiated by Python interpreter
>     - Mutable Elements
>       - HookFilePathPatterns - Absolute or regex paths to Python startup files (.pth, customize.py); vary by distro or virtual environment location
>       - UserContext - Restrict alerts to non-root users, service accounts, or interactive shell sessions
>       - TimeWindow - Correlate file modification and Python execution within short time span (default: 2–5 minutes)
>       - InterpreterWhitelist - Filter out known legitimate Python executions tied to expected cron jobs or automation
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0784-analytic-0784|AN0784 - Identifies archive utilities (e.g., ditto, unzip, xar, pkgutil) used to extract payloads to non-standard paths, then correlates with execution or file permission changes (e.g.,...]]
>     - Log Sources
>       - macos:unifiedlog - Process launch
>       - macos:unifiedlog - filesystem events
>       - fs:fsusage - file open/write
>     - Mutable Elements
>       - DecompressionPathMatch - Target unusual extraction paths (~/Library/, /tmp/, /private/tmp/)
>       - ToolBinaryNames - List of decompression utilities used in the environment
>       - FollowOnExecutionDelta - Time between decompression and first binary execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0800-analytic-0800|AN0800 - Correlates suspicious removal or modification of the com.apple.quarantine extended attribute, manipulation of LSFileQuarantineEnabled values in Info.plist, and unexpected proces...]]
>     - Log Sources
>       - macos:unifiedlog - xattr -d com.apple.quarantine or similar attribute removal commands
>       - macos:unifiedlog - Trust validation failures or bypass attempts during notarization and code signing checks
>       - macos:osquery - Changes to LSFileQuarantineEnabled field in Info.plist
>     - Mutable Elements
>       - QuarantineBypassAllowList - Legitimate enterprise update tools or deployment frameworks that may strip quarantine flags
>       - CertificateAuthorityList - Baseline trusted Apple Developer IDs and enterprise certs used for code signing
>       - TimeWindow - Time correlation window for xattr modification followed by suspicious process execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0812-analytic-0812|AN0812 - Detection of file execution where the file name contains a trailing space to masquerade as a known executable. Adversaries may exploit the way command line interpreters handle f...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:syslog - application or system execution logs
>     - Mutable Elements
>       - ExecutableNameTrailingSpace - This detection may vary based on how different shells and file systems treat trailing spaces. Normalize or regex-match file names with trailing space.
>       - UserContext - Monitor for untrusted or lower-privileged users executing suspicious scripts with disguised names.
>       - TimeWindow - Tune for execution patterns during off-hours to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0819-analytic-0819|AN0819 - User opens a file delivered by email, web, chat, or share. The handler application (Word/PDF reader/archiver) creates a file in user-controlled paths (Downloads, Temp, Desktop)...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=15
>     - Mutable Elements
>       - TimeWindow - Seconds/minutes to correlate file write to child spawn (e.g., 0–5m).
>       - SuspiciousExtensions - Extensions and double-extension patterns to flag (exe,scr,lnk,pif,cpl,js,vbs,bat,cmd,ps1,hta,iso,lnk->cmd,docm,xlsm,pdf->exe, etc.).
>       - UserPaths - Paths considered user-controlled (Downloads, Temp, Desktop, profile AppData staging).
>       - ParentApps - List of user-facing apps that commonly open attachments for your org (reduce FPs or add weight).
>       - SignerAllowList - Trusted code signers/publishers to suppress benign admin tools.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0834-analytic-0834|AN0834 - Sequential behavioral chain of privilege escalation through permission modification: (1) Process creation of permission-modifying utilities (icacls, takeown, attrib, cacls), (2)...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - TimeWindow - Temporal correlation window for linking permission modification with subsequent access attempts (default: 300 seconds)
>       - SensitivePathList - Environment-specific critical file and directory paths requiring permission change monitoring
>       - TrustedUserContext - Administrative accounts authorized to perform legitimate permission modifications
>       - BusinessHoursThreshold - Time-based threshold for elevated alerting on permission changes outside business hours
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>   - [[kb/mitre/analytics/AN0835-analytic-0835|AN0835 - Behavioral sequence of unauthorized privilege escalation via permission modification: (1) chmod/chown/setfacl process execution with suspicious parameters, (2) Targeting of crit...]]
>     - Log Sources
>       - auditd:SYSCALL - syscall in (chmod, fchmod, fchmodat, chown, fchown, fchownat, setxattr, lsetxattr, fsetxattr)
>       - auditd:PROCTITLE - proctitle contains chmod, chown, setfacl, or attr commands with suspicious parameters
>     - Mutable Elements
>       - SuspiciousPermissionValues - Octal permission values that indicate potential malicious intent (default: 777, 755, 4755)
>       - CriticalPathPatterns - Linux filesystem paths requiring enhanced monitoring (/etc/, /usr/bin/, /home/)
>       - AuthorizedAdminUsers - User accounts permitted to perform system-level permission modifications
>       - AnomalyThreshold - Statistical threshold for detecting unusual permission modification frequency
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0836-analytic-0836|AN0836 - macOS-specific permission modification behavioral chain: (1) chmod/chown/chflags process execution, (2) System Integrity Protection (SIP) bypass attempts, (3) Extended attribute...]]
>     - Log Sources
>       - macos:unifiedlog - process execution events for chmod, chown, chflags with unusual parameters or targets
>       - fs:fsevents - file system events indicating permission or attribute changes
>     - Mutable Elements
>       - SIPProtectedPaths - macOS system paths protected by SIP that should never have permission modifications
>       - SuspiciousFlagCombinations - chflags parameter combinations indicating evasive behavior (uchg, schg, hidden)
>       - XattrMonitoringScope - Extended attributes to monitor for unauthorized modifications
>       - UnifiedLogRetention - Log retention period for correlating permission changes with subsequent access
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0837-analytic-0837|AN0837 - ESXi hypervisor permission modification behavioral chain: (1) SSH access to ESXi host, (2) chmod/chown execution on VMFS datastore files or system configuration, (3) Modificatio...]]
>     - Log Sources
>       - esxi:shell - shell command execution for chmod, chown, or file permission modification on VMFS or system files
>       - esxi:hostd - host daemon events related to file or VM permission changes
>       - esxi:vpxd - permission change operations on datastores or VMs
>     - Mutable Elements
>       - AuthorizedSSHUsers - ESXi user accounts authorized for shell access and file system operations
>       - CriticalVMFSPaths - VMFS datastore paths requiring permission change monitoring
>       - ShellAccessTimeWindow - Time correlation window for linking SSH access with permission modifications
>       - vCenterIntegrationScope - Scope of vCenter audit event correlation with ESXi host activities
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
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
>   - [[kb/mitre/analytics/AN0863-analytic-0863|AN0863 - A compromised package/update (deb/rpm/tarball/AppImage/vendor updater) is installed, writing/overwriting files in /usr/local/bin, /usr/bin, /opt, or ~/.local; first run executes...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - journald:package - dpkg/apt/yum/dnf transaction logs; vendor updaters in systemd journals
>       - NSM:Flow - New outbound flows to non-approved vendor hosts post install
>     - Mutable Elements
>       - PathScope - Monitored install paths (/usr/local, /usr/bin, /opt/*, ~/.local/bin, /var/lib/systemd).
>       - ApprovedRepos - Allow-listed APT/YUM repos and GPG keys for vendor updates.
>       - TimeWindow - Default 90 minutes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0864-analytic-0864|AN0864 - A tampered app/pkg/notarized update is installed via installer, softwareupdated, Homebrew, or vendor updater; new Mach-O or bundle contents appear in /Applications, /Library, /u...]]
>     - Log Sources
>       - macos:unifiedlog - pkginstalld/softwareupdated/Homebrew install transactions
>       - macos:endpointsecurity - exec
>       - NSM:Flow - New/rare egress to non-approved update hosts after install
>     - Mutable Elements
>       - AllowedTeamIDs - Apple Developer Team IDs allowed for enterprise.
>       - BrewTapsAllowList - Trusted Homebrew taps.
>       - TimeWindow - Default 90 minutes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0872-analytic-0872|AN0872 - Detection of browser-based or email client-driven file creation (often from temp directories) following navigation to or execution of HTML files containing JavaScript Blob APIs...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - EDR:detection - App reputation telemetry
>       - WinEventLog:Sysmon - EventCode=15
>       - Network Traffic - None
>     - Mutable Elements
>       - TimeWindow - Time range between HTML file open and file drop + execution (e.g., 1–10 minutes)
>       - DroppedFileExtensionWatchlist - Tunable list of file extensions of interest (e.g., .js, .hta, .exe)
>       - ParentProcessName - Expected processes that may drop files (e.g., browser, Outlook); tune for normal behavior
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0874-analytic-0874|AN0874 - Detection of HTML-based downloads via Safari/Chrome that create obfuscated files (e.g., .zip, .app, .js) in user directories and are followed by suspicious executions from previ...]]
>     - Log Sources
>       - macos:unifiedlog - File Events
>       - macos:osquery - process_events
>       - gatekeeper/quarantine database - LaunchServices quarantine
>     - Mutable Elements
>       - QuarantineFlagCheck - Whether downloaded file has a quarantine flag and is bypassed via Gatekeeper
>       - BlobKeywordAlertList - JavaScript strings that may indicate smuggling: msSaveBlob, download.href, createObjectURL
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0974-analytic-0974|AN0974 - Detects usage of shared memory directories (/dev/shm, /run/shm) for temporary storage of obfuscated, encoded, or executable data without persistence to disk.]]
>     - Log Sources
>       - auditd:SYSCALL - open, write, unlink
>       - linux:osquery - file_events.path
>     - Mutable Elements
>       - PathPrefix - Shared memory mount path used (e.g., /dev/shm/ or /run/shm/)
>       - FilenameRegex - Regex to match non-standard, suspicious, or encoded filenames
>       - ExecCorrelationWindow - Time window to correlate process execution from shared memory directories
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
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
>   - [[kb/mitre/analytics/AN0984-analytic-0984|AN0984 - Detects renamed binaries or scripts placed into trusted paths like /usr/bin or /lib with mismatched metadata or unexpected creation/modification times.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - open
>       - auditd:SYSCALL - rename
>       - linux:osquery - Filesystem modifications to trusted paths
>     - Mutable Elements
>       - monitored_paths - Set of system or application directories considered sensitive or trusted
>       - hash_validation_window - Timeframe during which a newly created file should have its hash validated (e.g., within 5 minutes of write)
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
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
>   - [[kb/mitre/analytics/AN0998-analytic-0998|AN0998 - Linux permission escalation behavioral chain: (1) Process creation of permission modification utilities (chmod, chown, chgrp, setfacl) with suspicious parameters indicating priv...]]
>     - Log Sources
>       - auditd:SYSCALL - syscall in (chmod, fchmod, fchmodat, chown, fchown, fchownat, lchown, setxattr, lsetxattr, fsetxattr, removexattr, lremovexattr, fremovexattr)
>       - auditd:PROCTITLE - proctitle contains chmod, chown, chgrp, setfacl, or attr with suspicious parameters (777, 755, +x, -R)
>       - linux:osquery - process execution events for permission modification utilities with command-line analysis
>     - Mutable Elements
>       - SuspiciousPermissionValues - Octal permission values indicating potential malicious intent - customize based on organizational security policy (default: 777, 755, 4755, 2755, 1755 for sticky/setuid/setgid)
>       - CriticalSystemPaths - Linux filesystem paths requiring enhanced permission change monitoring - adapt to environment-specific critical directories (/etc, /usr/bin, /usr/sbin, /var, /opt, /root, /boot)
>       - AuthorizedSystemAdministrators - User accounts and service accounts authorized for system-level permission modifications - maintain current list of legitimate administrators
>       - TemporalCorrelationWindow - Time window for correlating permission changes with subsequent file access or process execution - adjust based on system performance (default: 300 seconds)
>       - RecursiveOperationThreshold - Maximum depth or file count for recursive permission operations before triggering anomaly detection (-R flag monitoring)
>       - ACLComplexityBaseline - Baseline complexity metrics for setfacl operations to detect anomalous extended ACL configurations
>       - FileAccessFrequencyBaseline - Statistical baseline for normal file access patterns post-permission modification to detect privilege abuse
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0999-analytic-0999|AN0999 - macOS permission and attribute manipulation behavioral chain: (1) Process execution of permission utilities (chmod, chown, chgrp) or macOS-specific tools (chflags) with suspicio...]]
>     - Log Sources
>       - macos:unifiedlog - process execution events for chmod, chown, chflags with parameter analysis and target path examination
>       - fs:fsevents - file system events indicating permission, ownership, or extended attribute changes on critical paths. File system modification events with kFSEventStreamEventFlagItemChangeOwner, kFSEventStreamEventFlagItemXattrMod flags
>       - OpenBSM:AuditTrail - BSM audit events for file permission, ownership, and attribute modifications with user context
>     - Mutable Elements
>       - SIPProtectedPaths - macOS system paths protected by SIP that should never have permission modifications - maintain current list based on macOS version (/System, /usr, /bin, /sbin)
>       - SuspiciousFileFlags - chflags parameter combinations indicating potential evasive behavior - customize based on security requirements (uchg, schg, hidden, archived)
>       - CriticalExtendedAttributes - Extended attributes requiring monitoring for unauthorized removal or modification (com.apple.quarantine, com.apple.metadata, com.apple.FinderInfo)
>       - GatekeeperBypassIndicators - Patterns in permission/attribute changes that may indicate Gatekeeper bypass attempts
>       - ApplicationBundleMonitoring - Scope of .app directory monitoring for internal permission modifications indicating bundle tampering
>       - UnifiedLogRetentionPeriod - Log retention period for correlating permission changes with subsequent access patterns - balance storage with detection capability
>       - FSEventsFilteringThreshold - File system event filtering threshold to manage high-volume environments while maintaining detection coverage
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1036-analytic-1036|AN1036 - Monitors for hardware or firmware tampering by correlating system boot logs, hardware inventory changes, and secure boot/firmware verification failures. Behavioral chain: (1) UE...]]
>     - Log Sources
>       - auditd:SYSCALL - firmware_update, kexec_load
>       - fwupd:logs - Firmware updates applied or failed
>     - Mutable Elements
>       - ApprovedFirmwareHashes - List of SHA256/SHA512 firmware hashes allowed.
>       - AllowedDeviceIDs - Known hardware component IDs per host baseline.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN1037-analytic-1037|AN1037 - Detects tampered Mac hardware/firmware by analyzing unified logs, EndpointSecurity events, and Apple Mobile File Integrity (AMFI) checks. Behavioral chain: (1) Boot process repo...]]
>     - Log Sources
>       - macos:unifiedlog - EFI firmware integrity check failed
>       - macos:endpointsecurity - es_event_authentication
>     - Mutable Elements
>       - AllowedTeamIDs - Developer Team IDs approved for kext/system extension loads.
>       - FirmwareVersionBaseline - Expected EFI/firmware version for Mac model.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN1068-analytic-1068|AN1068 - Detects encoded PowerCLI or Base64-encoded payloads staged via datastore uploads or shell access (e.g., ESXi Shell or backdoored VIBs).]]
>     - Log Sources
>       - esxi:vmkernel - Datastore modification events
>       - esxi:hostd - Remote access API calls and file uploads
>     - Mutable Elements
>       - StagingLocation - Tune based on observed adversary paths (e.g., /vmfs/volumes/...)
>       - EncodedLengthThreshold - Tune length of encoded payloads before triggering detection
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN1096-analytic-1096|AN1096 - Correlation of file creation/modification of `.desktop` files within XDG autostart directories, followed by execution of processes at user login initiated by the desktop environ...]]
>     - Log Sources
>       - auditd:SYSCALL - creat
>       - auditd:SYSCALL - open
>       - auditd:EXECVE - Process execution via .desktop Exec path from /etc/xdg/autostart or ~/.config/autostart
>       - linux:osquery - Write or modify .desktop file in XDG autostart path
>       - linux:auth - User login event followed by unexpected process tree
>     - Mutable Elements
>       - ExecCommandPattern - Regex or allowlist of expected Exec paths within .desktop files. Deviations may be suspicious.
>       - AutostartDirectory - May vary by user config (e.g., $XDG_CONFIG_HOME). Must enumerate actual values per system.
>       - TimeWindow - Correlate file creation/mod + exec within login window (e.g., 0–5 min of user logon).
>       - UserContext - Should filter to non-system users, as XDG persistence typically targets interactive sessions.
>       - PackageOriginBaseline - Compare .desktop entries to known package sources (e.g., `dpkg -S`). Unexpected origins may be suspicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN1099-analytic-1099|AN1099 - Monitor for runtime manipulation by observing changes in application bundles, unexpected signing modifications, and runtime API calls that inject or alter how data is displayed....]]
>     - Log Sources
>       - macos:unifiedlog - Unexpected application binary modifications or altered signing status
>       - macos:osquery - CALCULATE: Mismatch in file integrity of critical macOS applications
>     - Mutable Elements
>       - AllowedApps - Whitelisted applications expected to handle sensitive runtime data.
>       - SignatureEnforcement - Policy enforcement for validating application code signing integrity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1134-analytic-1134|AN1134 - Correlates LNK file execution with embedded resource extraction or suspicious network activity following initial launch, often leading to payload delivery via disguised icons.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=15
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - ParentProcessName - Can be tuned to focus on common launcher processes like explorer.exe or winword.exe.
>       - DestinationIP - Filtered to exclude known good domains and internal IPs to reduce false positives.
>       - TimeWindow - Time between LNK execution and subsequent suspicious activity may vary based on adversary delay.
>       - FileExtension - Could be used to focus on .lnk files only or track associated dropped payloads like .dat, .exe, etc.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1135-analytic-1135|AN1135 - Abuse of extended attributes (xattrs) to embed hidden payloads into legitimate files. Defender perspective: detect anomalous use of setfattr or getfattr commands, or direct sysc...]]
>     - Log Sources
>       - auditd:SYSCALL - setxattr or getxattr system call
>       - auditd:EXECVE - execution of setfattr or getfattr commands
>     - Mutable Elements
>       - XattrNamespaces - Namespaces monitored for suspicious activity (user., trusted., security.). Organizations may tune to reduce noise from benign use.
>       - PayloadSizeThreshold - Size of xattr values above which they should be considered anomalous (e.g., >1KB).
>       - CorrelationWindow - Time window to correlate xattr modification with process execution from the same file.
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1136-analytic-1136|AN1136 - Abuse of extended attributes (xattrs) to hide payloads in com.apple.* or custom keys. Defender perspective: monitor suspicious use of xattr command with -w (write) and -p (print...]]
>     - Log Sources
>       - macos:unifiedlog - xattr utility execution with -w or -p flags
>       - macos:unifiedlog - extended attribute write or modification
>     - Mutable Elements
>       - WatchedXattrKeys - Specific xattr keys to monitor (e.g., com.apple.quarantine, com.apple.ResourceFork, unknown custom keys).
>       - EntropyThreshold - High entropy attribute values may indicate encoded or encrypted payloads.
>       - ProcessContext - Expected legitimate applications interacting with xattrs (Finder, Spotlight) to help reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1177-analytic-1177|AN1177 - Multi-stage Windows DACL manipulation behavioral chain: (1) Process creation of permission-modifying utilities (icacls.exe, takeown.exe, attrib.exe, cacls.exe) or PowerShell ACL...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Security - EventCode=4663, 4656, 4658
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:WMI - EventCode=5857, 5858, 5860, 5861
>     - Mutable Elements
>       - TemporalCorrelationWindow - Time window for correlating process creation (4688/sysmon 1) with DACL changes (4670) and subsequent access (4663) - default 300 seconds, adjust based on system performance and network latency
>       - SensitivePathWhitelist - Environment-specific critical directories requiring enhanced monitoring (e.g., C:\Windows\System32, C:\Program Files, %USERPROFILE%\AppData) - customize per organizational security requirements
>       - AuthorizedAdministratorAccounts - User accounts and service accounts authorized to perform legitimate DACL modifications - update to reflect current administrative staff and automated processes
>       - SuspiciousCommandLinePatterns - Regex patterns for detecting malicious intent in permission modification commands - tune to reduce false positives while maintaining detection efficacy
>       - BusinessHoursThreshold - Time-based risk scoring modifier for permission changes occurring outside standard business hours - adjust based on organizational work patterns
>       - PowerShellScriptBlockSizeThreshold - Minimum PowerShell script block size for ACL-related content analysis - balance between detection coverage and log volume
>       - FileAccessFrequencyBaseline - Statistical baseline for normal file access patterns post-permission change - establish through historical analysis and update periodically
>       - WMIMethodInvocationWhitelist - Approved WMI classes and methods for legitimate permission operations (e.g., Win32_SecurityDescriptor) - maintain based on authorized management tools
>     - Data Components
>       - [[kb/mitre/data-components/DC0008-wmi-creation|WMI Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>   - [[kb/mitre/analytics/AN1206-analytic-1206|AN1206 - Suspicious use of NTFS file attributes such as Alternate Data Streams (ADS) or Extended Attributes (EA) to hide data. Defender perspective: anomalous file creations or modificat...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=15
>       - etw:Microsoft-Windows-Kernel-File - ZwSetEaFile or ZwQueryEaFile function calls
>     - Mutable Elements
>       - ADSPathWhitelist - Exclude legitimate ADS usage by system or AV tools.
>       - ProcessScope - Restrict monitoring to suspicious parent processes (e.g., powershell.exe, cmd.exe, wscript.exe).
>       - TimeWindow - Correlate ADS creation with subsequent process execution to strengthen malicious context.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN1211-analytic-1211|AN1211 - Modification or replacement of service executables due to weak file or directory permissions. Defender observes file writes to service binary paths, unexpected modifications of...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=15
>       - WinEventLog:System - EventCode=7045
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - MonitoredServices - List of critical services and their expected executable paths for integrity checking.
>       - HashBaseline - Baseline hashes of legitimate service executables for tamper detection.
>       - TimeWindow - Correlation interval between file modification of service executables and service execution.
>       - PrivilegedAccounts - Accounts allowed to legitimately modify service executables.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>   - [[kb/mitre/analytics/AN1247-analytic-1247|AN1247 - Detection monitors extended attribute manipulation (xattr) to strip quarantine or trust metadata, anomalous installation of root certificates in /etc/ssl or /usr/local/share/ca-...]]
>     - Log Sources
>       - auditd:SYSCALL - chmod, chown, setxattr, or file writes to /etc/ssl/* or /usr/local/share/ca-certificates/*
>       - auditd:EXECVE - Process execution of update-ca-certificates or openssl with suspicious arguments
>     - Mutable Elements
>       - CertificatePathList - Paths to monitor for changes depending on distro-specific trust locations
>       - RegexPatterns - Regex patterns for suspicious use of xattr or openssl parameters
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1248-analytic-1248|AN1248 - Detection monitors modification of code signing attributes, Gatekeeper/quarantine flags, and insertion of new trust certificates via security add-trusted-cert. Identifies advers...]]
>     - Log Sources
>       - macos:unifiedlog - New certificate trust settings added by unexpected process
>       - macos:unifiedlog - xattr -d com.apple.quarantine or similar removal commands
>       - macos:osquery - Unsigned or ad-hoc signed process executions in user contexts
>     - Mutable Elements
>       - QuarantineBypassAllowList - List of enterprise apps where quarantine flag removal is expected
>       - CertificateAuthorityList - Baseline trusted root and intermediate CAs for comparison
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1387-analytic-1387|AN1387 - Abuse of VMFS or ESXi shell to hide datastore files, renaming/moving VMDK or VMX files into hidden directories. Defender view: anomalous ESXi shell commands or file operations o...]]
>     - Log Sources
>       - esxi:shell - mv, rename, or chmod commands moving VM files into hidden directories
>       - esxi:syslog - Datastore file hidden or renamed unexpectedly
>     - Mutable Elements
>       - VMFileScope - Restrict to VMDK, VMX, or log files critical for VM operations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1461-analytic-1461|AN1461 - Execution of files containing right-to-left override characters (U+202E) to masquerade true file extensions. Often found in phishing payloads or file downloads.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Windows Defender - Operational
>     - Mutable Elements
>       - FilenamePattern - RTLO variants such as \u202E, %E2%80%AE, or byte-encoded forms
>       - ExecutionContext - Allows tuning for untrusted sources, e.g., browser downloads or email attachments
>       - TimeWindow - Defines correlation between file creation and process execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1462-analytic-1462|AN1462 - Execution of files with reversed filename extensions using Unicode RTLO character. Frequently used to deceive Gatekeeper and users in Safari or Mail-based phishing.]]
>     - Log Sources
>       - macos:unifiedlog - subsystem=com.apple.lsd
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>       - fs:quarantine - /var/log/quarantine.log
>     - Mutable Elements
>       - FilenameDisplay - Whether user-facing tools display the spoofed name or the true extension
>       - GatekeeperBypassFlag - Whether the execution bypassed translocation or quarantine checks
>       - UserContext - Scope detection to untrusted or non-admin users
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN1463-analytic-1463|AN1463 - Execution of user-downloaded or created scripts with hidden extensions due to RTLO character insertion in filename, often present in desktop environments or phishing campaigns.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:osquery - event-based
>       - desktop:file_manager - nautilus, dolphin, or gvfs logs
>     - Mutable Elements
>       - ExtensionMismatch - Filter based on mismatched visible extension vs. magic bytes or mime-type
>       - ProcessLineage - Correlation between file open and subsequent script interpreter invocation
>       - FilenameEntropy - Suspicious Unicode sequences or byte entropy in filenames
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN1473-analytic-1473|AN1473 - Detects anomalous CI/CD workflow execution originating from forked repositories, with pull request (PR) metadata or commit messages containing suspicious patterns (e.g., encoded...]]
>     - Log Sources
>       - saas:github - Workflow triggered via pull_request_target from forked repo
>       - saas:github - CI/CD secret accessed or exported
>       - saas:github - Artifact generated includes base64/encoded exfil payload or URL
>       - saas:RepoEvents - New file added or modified in PR targeting CI/CD or build config (e.g., `gitlab-ci.yml`, `build.gradle`, `pom.xml`, `.github/workflows/*.yml`)
>       - saas:PRMetadata - Commit message or branch name contains encoded strings or payload indicators
>     - Mutable Elements
>       - TimeWindow - Time delta between PR creation and workflow execution to flag rapid attempts
>       - UserContext - Forked or external user accounts triggering workflows; may differ across orgs
>       - TriggerTypeAllowlist - CI trigger types (e.g., `pull_request_target`) that should or shouldn't be used for forks
>       - ArtifactEntropyThreshold - Entropy threshold for detecting encoded payloads in artifacts
>       - SecretAccessRateThreshold - Rate of secret access in a single workflow run that might indicate abuse
>     - Data Components
>       - [[kb/mitre/data-components/DC0025-cloud-storage-access|Cloud Storage Access]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>       - [[kb/mitre/data-components/DC0070-cloud-service-metadata|Cloud Service Metadata]]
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
>   - [[kb/mitre/analytics/AN1481-analytic-1481|AN1481 - 1) Package manager or curl/wget installs/upgrades from non-approved repos or unsigned packages; 2) new ELF written into PATH directories or replacement of existing binaries/libr...]]
>     - Log Sources
>       - auditd:SYSCALL - execve, unlink
>       - auditd:SYSCALL - open, rename
>       - journald:package - dpkg/apt install, remove, upgrade events
>       - NSM:Flow - First-time egress to unknown registries/mirrors immediately after install
>     - Mutable Elements
>       - ApprovedRepos - Allow-listed APT/YUM repo URLs and GPG key fingerprints.
>       - PathScope - Directories to watch for new ELF writes (e.g., /usr/bin, /usr/local/bin, /lib*/, /opt/*/bin).
>       - MinBinarySize - Ignore tiny helper files; default >16KB.
>       - TimeWindow - Install→first-run correlation window (default 2h).
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1482-analytic-1482|AN1482 - 1) pkg/notarization installs from atypical sources or with Gatekeeper/AMFI warnings; 2) new Mach-O written into /Applications or ~/Library paths or substitution of signed compon...]]
>     - Log Sources
>       - macos:unifiedlog - installer or system_installd 'PackageKit: install succeeded/failed' with non-notarized or unknown signer
>       - macos:osquery - launchd, processes
>       - macos:endpointsecurity - write, rename
>       - NSM:Flow - New egress from app just installed to unknown update endpoints
>     - Mutable Elements
>       - AllowedTeamIDs - Apple Developer Team IDs permitted in your fleet.
>       - TrustedDMGs - Known DMG/Pkg sources and hashes.
>       - TimeWindow - Install→first-run correlation window (default 2h).
>       - RiskScoreThreshold - Adjust alert sensitivity based on org tolerance.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1560-analytic-1560|AN1560 - Processes executing binaries named after legitimate system utilities (e.g., net.exe, findstr.exe, python.exe) from non-standard or application-specific directories, combined wit...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=15
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - SuspiciousBinaryList - Common system utilities often hijacked (e.g., net.exe, cmd.exe, powershell.exe, python.exe).
>       - MonitoredDirectories - Directories where executables should not normally be written (e.g., application folders, user profile subdirs).
>       - TimeWindow - Correlation window between file creation and subsequent process execution.
>       - ParentProcessBaseline - Expected parent processes for critical system binaries, deviations may indicate hijacking.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN1570-analytic-1570|AN1570 - Defenders may observe adversary attempts to downgrade system images by monitoring for anomalous file transfers of OS image files (via TFTP, FTP, SCP), configuration changes poin...]]
>     - Log Sources
>       - networkdevice:cli - Execution of commands such as 'copy tftp flash', 'boot system <image>', 'reload'
>       - networkdevice:config - Configuration changes referencing older image versions or unexpected boot parameters
>       - networkdevice:syslog - OS version query results inconsistent with expected or approved version list
>     - Mutable Elements
>       - ApprovedFirmwareVersions - Whitelist of supported and validated OS versions for devices; helps reduce false positives.
>       - ChecksumBaseline - Baseline cryptographic hashes of valid OS images; deviations indicate possible downgrade or tampering.
>       - TimeWindow - Correlation period to detect the chain of file transfer → boot config change → reboot event.
>       - AuthorizedAdminAccounts - Accounts authorized to perform OS upgrades/downgrades; anomalies suggest misuse or compromise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1609-analytic-1609|AN1609 - Unexpected creation or modification of files with `com.apple.ResourceFork` extended attributes containing unusually large or non-standard data. Defender perspective: detection o...]]
>     - Log Sources
>       - macos:unifiedlog - File creation or modification with com.apple.ResourceFork extended attribute
>       - macos:unifiedlog - Execution of commands like `ls -l@`, `xattr -l`, or custom tools interacting with resource forks
>       - macos:unifiedlog - Process creation involving binaries interacting with resource fork data
>     - Mutable Elements
>       - ResourceForkSizeThreshold - Adjust thresholds for 'unusually large' resource fork data based on baseline usage in the environment.
>       - MonitoredDirectories - Scope monitoring to sensitive directories such as /Users, /Applications, or temporary paths.
>       - CorrelatedActivityWindow - Time window for correlating resource fork activity with subsequent execution or network activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1626-analytic-1626|AN1626 - Detects attempts to modify file timestamps via API usage (e.g., `SetFileTime`), CLI tools (e.g., `w32tm`, PowerShell), or double-timestomp behavior where $SI and $FN timestamps...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=15
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - EDR:file - SetFileTime
>     - Mutable Elements
>       - TimeWindow - Correlate timestamp change with preceding file creation or suspicious access
>       - APINamePattern - Include SetFileTime, NtSetInformationFile, or other timestamp APIs
>       - TimestampDeltaThreshold - Trigger on excessive backdating (e.g., >90 days)
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN1627-analytic-1627|AN1627 - Detects use of timestamp-altering commands like `touch -a -m -t` or `touch -r`, particularly when executed by unusual users or in suspicious directories.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:osquery - file_events
>     - Mutable Elements
>       - MonitoredCommandList - Commands like `touch -r`, `debugfs`, `stat` used in sequence
>       - FilePathRegex - Suspicious paths like `/tmp/`, `/var/lib/`, `/mnt/esxi/`
>       - DeltaThreshold - Mismatch between timestamp and file activity time
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN1628-analytic-1628|AN1628 - Detects timestamp changes using `touch`, `SetFile`, or direct metadata tampering (e.g., xattr manipulation) from Terminal, scripts, or low-level APIs.]]
>     - Log Sources
>       - macos:unifiedlog - log stream --predicate
>       - macos:osquery - file_events
>     - Mutable Elements
>       - CommandMatch - Touch/setfile and backdated timestamps
>       - UserContext - Detects execution under non-interactive/system accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN2064-analytic-2064|AN2064 - Detection identifies execution of scripts containing high concentrations of invisible Unicode characters followed by decoding or interpretation behaviors (e.g., base64 decode, e...]]
>     - Log Sources
>       - auditd:SYSCALL - stat and lstat syscall results on files, including inode and permission info
>       - auditd:EXECVE - execve of script/interpreter (bash, python, node) with suspicious encoded or non-printable content
>     - Mutable Elements
>       - DecodeUtility - May include base64
>       - EntropyThreshold - Useful for tuning sections containing high entropy indicative of Unicode sequences
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - auditd:SYSCALL - stat and lstat syscall results on files, including inode and permission info
> - AndroidLogs:Framework - BroadcastReceiver registration for android.intent.action.BOOT_COMPLETED by previously unseen or recently installed apps
> - auditd:CONFIG_CHANGE - chmod or chown of hook files indicating privilege escalation or execution permission change
> - auditd:PATH - file path matches exclusion directories
> - auditd:PATH - PATH
> - auditd:PATH - file path modifications on critical system directories (/etc, /usr/bin, /usr/sbin, /var, /opt)
> - auditd:SYSCALL - Inotify watch creation or auditctl changes on /etc/cron* or /lib/systemd/system/
> - auditd:SYSCALL - PATH
> - auditd:SYSCALL - file write after sleep delay
> - auditd:SYSCALL - syscall in (chmod, fchmod, fchmodat, chown, fchown, fchownat, setxattr, lsetxattr, fsetxattr)
> - auditd:SYSCALL - setuid or setgid bit changes
> - auditd:SYSCALL - syscall in (chmod, fchmod, fchmodat, chown, fchown, fchownat, lchown, setxattr, lsetxattr, fsetxattr, removexattr, lremovexattr, fremovexattr)
> - auditd:SYSCALL - setxattr or getxattr system call
> - auditd:SYSCALL - chmod, chown, setxattr, or file writes to /etc/ssl/* or /usr/local/share/ca-certificates/*
> - ebpf:syscalls - Unexpected container volume unmount + file deletion
> - EDR:detection - App reputation telemetry
> - EDR:file - File Metadata Inspection (Low String Entropy, Missing PDB)
> - EDR:file - File Metadata Analysis (PE overlays, entropy)
> - esxi:hostd - host daemon events related to file or VM permission changes
> - esxi:syslog - Datastore file hidden or renamed unexpectedly
> - esxi:vmkernel - Upload of file to datastore
> - esxi:vmkernel - Storage access and file ops
> - esxi:vmkernel - VMware kernel events for file system permission modifications
> - esxi:vmkernel - Datastore modification events
> - File - None
> - fs:fileevents - /var/log/install.log
> - fs:filesystem - Binary file hash changes outside of update/patch cycles
> - fs:fsevents - file system events indicating permission or attribute changes
> - fs:fsusage - filesystem monitoring of exec/open
> - fwupd:logs - Firmware updates applied or failed
> - gatekeeper/quarantine database - LaunchServices quarantine
> - journald:package - dpkg/apt or yum/dnf transaction logs (install/update of build tools)
> - journald:package - dpkg/apt/yum/dnf transaction logs; vendor updaters in systemd journals
> - journald:package - dpkg/apt install, remove, upgrade events
> - journald:package - yum/dnf install or update transactions
> - linux:osquery - event-based
> - linux:osquery - file_events, hash
> - linux:osquery - hash, elf_info, file_metadata
> - linux:osquery - file_events
> - linux:osquery - elf_info, hash, yara_matches
> - linux:osquery - Read headers and detect MIME type mismatch
> - linux:osquery - file_events.path
> - linux:osquery - Filesystem modifications to trusted paths
> - linux:osquery - Write or modify .desktop file in XDG autostart path
> - linux:osquery - hash, rpm_packages, deb_packages, file_events
> - linux:syslog - Discrepancies in _VBA_PROJECT p-code vs source code extracted with oletools/pcodedmp
> - linux:syslog - application or system execution logs
> - linux:syslog - file permission modification events in kernel messages
> - linux:syslog - kernel messages related to file system permission changes and security violations
> - macos:endpointsecurity - es_event_file_rename_t or es_event_file_write_t
> - macos:endpointsecurity - es_event_authentication
> - macos:osquery - code_signing, file_metadata
> - macos:osquery - file_events
> - macos:osquery - mach_o_info, file_metadata
> - macos:unifiedlog - softwareupdated/homebrew/install logs, pkginstalld events
> - macos:unifiedlog - AMFI or Gatekeeper signature/notarization failures for newly installed dev components
> - macos:unifiedlog - Detection of altered _VBA_PROJECT or PerformanceCache streams
> - macos:unifiedlog - subsystem:syspolicyd
> - macos:unifiedlog - File metadata updated with UF_HIDDEN flag
> - macos:unifiedlog - Code signature validation fails or is absent post-binary modification
> - macos:unifiedlog - Code signing verification failures or bypassed trust decisions
> - macos:unifiedlog - Creation of new LaunchAgent or LoginItem plist files in ~/Library/LaunchAgents/
> - macos:unifiedlog - filesystem events
> - macos:unifiedlog - xattr -d com.apple.quarantine or similar attribute removal commands
> - macos:unifiedlog - Gatekeeper quarantine policy decision anomalies recorded in com.apple.LaunchServices.QuarantineEventsV2
> - macos:unifiedlog - pkginstalld/softwareupdated/Homebrew install transactions
> - macos:unifiedlog - AMFI/Gatekeeper code signature or notarization failures
> - macos:unifiedlog - kernel extension and system extension logs related to file system security violations or SIP bypass attempts
> - macos:unifiedlog - Unexpected application binary modifications or altered signing status
> - macos:unifiedlog - extended attribute write or modification
> - macos:unifiedlog - New certificate trust settings added by unexpected process
> - macos:unifiedlog - subsystem=com.apple.lsd
> - macos:unifiedlog - installer or system_installd 'PackageKit: install succeeded/failed' with non-notarized or unknown signer
> - macos:unifiedlog - Gatekeeper/AMFI 'code signature invalid' / 'not notarized' messages
> - macos:unifiedlog - File creation or modification with com.apple.ResourceFork extended attribute
> - networkdevice:syslog - OS version query results inconsistent with expected or approved version list
> - NSM:Flow - Observed File Transfers
> - OpenBSM:AuditTrail - BSM audit events for file permission modifications
> - OpenBSM:AuditTrail - BSM audit events for file permission, ownership, and attribute modifications with user context
> - saas:RepoEvents - New file added or modified in PR targeting CI/CD or build config (e.g., `gitlab-ci.yml`, `build.gradle`, `pom.xml`, `.github/workflows/*.yml`)
> - WinEventLog:Microsoft-Windows-CodeIntegrity/Operational - Invalid/Unsigned image when developer tool launches newly installed binaries
> - WinEventLog:Microsoft-Windows-CodeIntegrity/Operational - Unsigned or invalid image for newly installed/updated binaries
> - WinEventLog:Microsoft-Windows-CodeIntegrity/Operational - Code integrity violations in boot-start drivers or firmware
> - WinEventLog:Microsoft-Windows-CodeIntegrity/Operational - CodeIntegrity reports 'Invalid image hash' or 'Unsigned image' for new/updated binaries
> - WinEventLog:Microsoft-Windows-Windows Defender/Operational - SmartScreen or ASR blocks on newly downloaded installer/updater
> - WinEventLog:Security - EventCode=4663, 4670, 4656
> - WinEventLog:Security - EventCode=4663, 4656, 4658
> - WinEventLog:Setup - MSI/Product install, repair or update events
> - WinEventLog:Sysmon - EventCode=15
> - WinEventLog:Windows Defender - Operational log
> - WinEventLog:Windows Defender - Operational
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0059
