---
aliases:
  - "DC0055"
  - "File Access"
canonical_id: "mitre:data_component:DC0055"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0055"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0055"
generated: true
generated_at: "2026-05-04T11:23:39.013318+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0055-file-access.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.273Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0055"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "looking for file access to scripts with abnormal encoding patterns"
    name: "macOS:unifiedlog"
  -
    channel: "READ or COPY operations where path matches external/shared locations of other apps (e.g., /storage/emulated/0/Android/data/<otherpkg>/files/, /storage/emulated/0/Download/<app>/*)"
    name: "android:logcat"
  -
    channel: "KeyChain/AndroidKeyStore read of token alias"
    name: "android:logcat"
  -
    channel: "READ/LIST/STAT of /sdcard|/storage/emulated/0|/Android/media|/Documents with >N distinct paths in TimeWindow"
    name: "android:logcat"
  -
    channel: "/home/*/.mozilla/firefox/*/logins.json OR /home/*/.config/google-chrome/*/Login Data"
    name: "auditd:FILE"
  -
    channel: "/proc/*/mem read attempt"
    name: "auditd:FILE"
  -
    channel: "read: File access to /proc/modules or /sys/module/"
    name: "auditd:FS"
  -
    channel: "Read access to known backup software configuration files (e.g., /etc/rsnapshot.conf, /opt/veeam/config.ini)"
    name: "auditd:PATH"
  -
    channel: "open: Access to sensitive log files (/var/log/auth.log, /var/log/secure, /var/log/syslog)"
    name: "auditd:PATH"
  -
    channel: "PATH"
    name: "auditd:PATH"
  -
    channel: "file read"
    name: "auditd:PATH"
  -
    channel: "open, read, or stat of browser config files"
    name: "auditd:SYSCALL"
  -
    channel: "open: File access attempt on /tmp/krb5cc_* or /tmp/krb5.ccache"
    name: "auditd:SYSCALL"
  -
    channel: "openat"
    name: "auditd:SYSCALL"
  -
    channel: "open"
    name: "auditd:SYSCALL"
  -
    channel: "open, read"
    name: "auditd:SYSCALL"
  -
    channel: "open, flock, fcntl, unlink"
    name: "auditd:SYSCALL"
  -
    channel: "read/open of sensitive files"
    name: "auditd:SYSCALL"
  -
    channel: "Unusual processes accessing or modifying cookie databases"
    name: "auditd:SYSCALL"
  -
    channel: "PATH records referencing /dev/video*"
    name: "auditd:SYSCALL"
  -
    channel: "open, read: /etc/ssl/, /etc/pki/, ~/.pki/nssdb/"
    name: "auditd:SYSCALL"
  -
    channel: "Processes reading credential or token cache files"
    name: "auditd:SYSCALL"
  -
    channel: "read/open of sensitive file directories"
    name: "auditd:SYSCALL"
  -
    channel: "open/read of sensitive config or secret files"
    name: "auditd:SYSCALL"
  -
    channel: "open/read of sensitive directories"
    name: "auditd:SYSCALL"
  -
    channel: "open/read: Access to /proc/self/status with focus on TracerPID field"
    name: "auditd:SYSCALL"
  -
    channel: "open/read access to ~/.bash_history"
    name: "auditd:SYSCALL"
  -
    channel: "open,read"
    name: "auditd:SYSCALL"
  -
    channel: "open/read system calls to ~/.bash_history or /etc/shadow"
    name: "auditd:SYSCALL"
  -
    channel: "read of /run/secrets or docker volumes by non-entrypoint process"
    name: "auditd:SYSCALL"
  -
    channel: "Reads of ~/.bash_history, ~/.mozilla, or access to /dev/input"
    name: "auditd:SYSCALL"
  -
    channel: "open/read"
    name: "auditd:SYSCALL"
  -
    channel: "open: Access to named pipes or FIFO in /tmp or /dev/shm by unexpected processes"
    name: "auditd:SYSCALL"
  -
    channel: "open or read to browser cookie storage"
    name: "auditd:SYSCALL"
  -
    channel: "open, read, mount"
    name: "auditd:SYSCALL"
  -
    channel: "file"
    name: "auditd:SYSCALL"
  -
    channel: "Access to /var/lib/sss/secrets/secrets.ldb or .secrets.mkey"
    name: "auditd:SYSCALL"
  -
    channel: "open/read of sensitive directories (/etc, /home/*)"
    name: "auditd:SYSCALL"
  -
    channel: "PATH"
    name: "auditd:SYSCALL"
  -
    channel: "open/read on ~/.local/share/keepassxc/* OR ~/.password-store/*"
    name: "auditd:SYSCALL"
  -
    channel: "attempts to read /proc/* entries at scale (openat/getdents64/readlink) or access denied for /proc traversal; correlate to app UID"
    name: "auditd:SYSCALL"
  -
    channel: "CollectGuestLogs: Unexpected collection of guest logs by Azure VM Agent outside normal maintenance windows"
    name: "azure:activity"
  -
    channel: "sensitive credential files in buckets or local image storage"
    name: "CloudTrail:GetObject"
  -
    channel: "nautilus, dolphin, or gvfs logs"
    name: "desktop:file_manager"
  -
    channel: "container_file_activity"
    name: "ebpf:syscalls"
  -
    channel: "open/read on secret mount paths"
    name: "ebpf:syscalls"
  -
    channel: "datastore file access"
    name: "esxi:hostd"
  -
    channel: "read: Access to sensitive log files by non-admin users"
    name: "esxi:hostd"
  -
    channel: "datastore/log file access"
    name: "esxi:hostd"
  -
    channel: "vSphere File API Access"
    name: "esxi:hostd"
  -
    channel: "file copy or datastore upload via HTTPS"
    name: "esxi:hostd"
  -
    channel: "guest OS outbound transfer logs"
    name: "esxi:syslog"
  -
    channel: "VMFS access logs"
    name: "esxi:vmkernel"
  -
    channel: "Datastore Access"
    name: "esxis:vmkernel"
  -
    channel: "None"
    name: "File"
  -
    channel: "File system access events with kFSEventStreamEventFlagItemRemoved, kFSEventStreamEventFlagItemRenamed flags for environmental artifact collection (/System/Library, /usr/sbin, plist files)"
    name: "fs:fileevents"
  -
    channel: "file system events indicating access to system configuration files and environmental information sources"
    name: "fs:fsevents"
  -
    channel: "file"
    name: "fs:fsusage"
  -
    channel: "File Access Monitor"
    name: "fs:fsusage"
  -
    channel: "Disk Activity Tracing"
    name: "fs:fsusage"
  -
    channel: "filesystem activity"
    name: "fs:fsusage"
  -
    channel: "Filesystem Call Monitoring"
    name: "fs:fsusage"
  -
    channel: "read/write"
    name: "fs:fsusage"
  -
    channel: "file open for known browser cookie paths"
    name: "fs:fsusage"
  -
    channel: "file reads/writes from /Volumes/"
    name: "fs:fsusage"
  -
    channel: "/var/log/quarantine.log"
    name: "fs:quarantine"
  -
    channel: "Write operations to storage"
    name: "gcp:audit"
  -
    channel: "READ operations from App Group containers (/var/mobile/Containers/Shared/AppGroup/...) or Files/Photos provider mountpoints, especially when group not owned by bundle"
    name: "iOS:unifiedlog"
  -
    channel: "readdir/stat/read of /private/var/mobile/Containers/Shared/AppGroup|/Library/Mobile Documents|/On\\\\ My\\\\ iPhone with >N distinct paths in TimeWindow"
    name: "iOS:unifiedlog"
  -
    channel: "GET or LIST requests to /var/run/secrets/kubernetes.io/serviceaccount/ followed by access to the Kubernetes API server"
    name: "kubernetes:audit"
  -
    channel: "/proc/*/maps access"
    name: "linux:osquery"
  -
    channel: "None"
    name: "linux:osquery"
  -
    channel: "auth.log or custom tool logs"
    name: "linux:syslog"
  -
    channel: "/var/log/syslog"
    name: "linux:syslog"
  -
    channel: "kernel messages related to cryptographic operations, module loading, and filesystem access patterns"
    name: "linux:syslog"
  -
    channel: "FileAccessed, MailboxAccessed"
    name: "m365:unified"
  -
    channel: "Bulk downloads or API extractions from Microsoft-hosted data repositories (e.g., Dynamics 365)"
    name: "m365:unified"
  -
    channel: "ES_EVENT_TYPE_NOTIFY_OPEN: Open of .dylib/.so in user-writable locations"
    name: "macos:endpointsecurity"
  -
    channel: "open: Process opens AppleCamera/IOUSB device nodes or AVFoundation frameworks"
    name: "macos:endpointsecurity"
  -
    channel: "open or read syscall to ~/.bash_history"
    name: "macos:endpointsecurity"
  -
    channel: "es_event_open, es_event_exec"
    name: "macos:endpointsecurity"
  -
    channel: "Access to Keychain DB or system.keychain"
    name: "macos:keychain"
  -
    channel: "~/Library/Keychains, /Library/Keychains"
    name: "macos:keychain"
  -
    channel: "file_events"
    name: "macos:osquery"
  -
    channel: "None"
    name: "macos:osquery"
  -
    channel: "Access to ~/Library/*/Safari or Chrome directories by non-browser processes"
    name: "macos:unifiedlog"
  -
    channel: "file events"
    name: "macos:unifiedlog"
  -
    channel: "Kerberos framework calls to API:{uuid} cache outside normal process lineage"
    name: "macos:unifiedlog"
  -
    channel: "~/Library/Application Support/Google/Chrome/*/Login Data OR ~/Library/Application Support/Firefox/*/logins.json"
    name: "macos:unifiedlog"
  -
    channel: "Read access to Time Machine plist files or CCC configurations in ~/Library/Preferences/"
    name: "macos:unifiedlog"
  -
    channel: "log stream - file subsystem"
    name: "macos:unifiedlog"
  -
    channel: "file read of sensitive directories"
    name: "macos:unifiedlog"
  -
    channel: "Abnormal process access to Safari or Chrome cookie storage"
    name: "macos:unifiedlog"
  -
    channel: "open: Access to /var/log/system.log or related security event logs"
    name: "macos:unifiedlog"
  -
    channel: "open/read of *.plist or .env files"
    name: "macos:unifiedlog"
  -
    channel: "read of user document directories"
    name: "macos:unifiedlog"
  -
    channel: "read access to ~/Library/Keychains/login.keychain-db"
    name: "macos:unifiedlog"
  -
    channel: "filesystem and process events"
    name: "macos:unifiedlog"
  -
    channel: "read access to ~/Library/Keychains or history files by terminal processes"
    name: "macos:unifiedlog"
  -
    channel: "access to /Volumes/SharePoint or network mount"
    name: "macos:unifiedlog"
  -
    channel: "Access to ~/Library/Safari/Bookmarks.plist or recent files"
    name: "macos:unifiedlog"
  -
    channel: "access to keychain database"
    name: "macos:unifiedlog"
  -
    channel: "log stream - file provider subsystem"
    name: "macos:unifiedlog"
  -
    channel: "read/write of user documents prior to upload"
    name: "macos:unifiedlog"
  -
    channel: "open/read access to private key files (id_rsa, *.pem, *.p12)"
    name: "macos:unifiedlog"
  -
    channel: "read: File access to /System/Library/Extensions/ or related kernel extension paths"
    name: "macos:unifiedlog"
  -
    channel: "*.opvault OR *.ldb OR *.kdbx"
    name: "macos:unifiedlog"
  -
    channel: "Recent download opened or executed"
    name: "macos:unifiedlog"
  -
    channel: "Application reads multiple local container files, browser-history artifacts, messaging artifacts, or local records in rapid sequence during the collection phase"
    name: "MobileEDR:telemetry"
  -
    channel: "Application performs burst reads across local system paths, external storage, media directories, cache locations, or local database files within a short interval as the primary collection phase"
    name: "MobileEDR:telemetry"
  -
    channel: "application loads executable or library from external or writable directory (e.g., /sdcard/, app cache) prior to execution"
    name: "MobileEDR:telemetry"
  -
    channel: "Suspicious file execution on removable media path"
    name: "WinEventLog:Microsoft-Windows-Windows Defender/Operational"
  -
    channel: "EventCode=4663, 4670, 4656"
    name: "WinEventLog:Security"
mitre_mitigations: []
mitre_modified: "2026-04-23T18:39:07.536Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--235b7491-2d2b-4617-9a52-3c0783680f71"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0055"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0019"
  - "mitre:analytic:AN0038"
  - "mitre:analytic:AN0039"
  - "mitre:analytic:AN0040"
  - "mitre:analytic:AN0042"
  - "mitre:analytic:AN0043"
  - "mitre:analytic:AN0044"
  - "mitre:analytic:AN0054"
  - "mitre:analytic:AN0069"
  - "mitre:analytic:AN0070"
  - "mitre:analytic:AN0096"
  - "mitre:analytic:AN0105"
  - "mitre:analytic:AN0106"
  - "mitre:analytic:AN0107"
  - "mitre:analytic:AN0125"
  - "mitre:analytic:AN0130"
  - "mitre:analytic:AN0139"
  - "mitre:analytic:AN0157"
  - "mitre:analytic:AN0162"
  - "mitre:analytic:AN0195"
  - "mitre:analytic:AN0199"
  - "mitre:analytic:AN0229"
  - "mitre:analytic:AN0241"
  - "mitre:analytic:AN0242"
  - "mitre:analytic:AN0243"
  - "mitre:analytic:AN0244"
  - "mitre:analytic:AN0282"
  - "mitre:analytic:AN0283"
  - "mitre:analytic:AN0292"
  - "mitre:analytic:AN0293"
  - "mitre:analytic:AN0313"
  - "mitre:analytic:AN0331"
  - "mitre:analytic:AN0332"
  - "mitre:analytic:AN0333"
  - "mitre:analytic:AN0342"
  - "mitre:analytic:AN0343"
  - "mitre:analytic:AN0344"
  - "mitre:analytic:AN0368"
  - "mitre:analytic:AN0373"
  - "mitre:analytic:AN0391"
  - "mitre:analytic:AN0392"
  - "mitre:analytic:AN0423"
  - "mitre:analytic:AN0425"
  - "mitre:analytic:AN0436"
  - "mitre:analytic:AN0437"
  - "mitre:analytic:AN0438"
  - "mitre:analytic:AN0439"
  - "mitre:analytic:AN0485"
  - "mitre:analytic:AN0486"
  - "mitre:analytic:AN0532"
  - "mitre:analytic:AN0569"
  - "mitre:analytic:AN0570"
  - "mitre:analytic:AN0600"
  - "mitre:analytic:AN0616"
  - "mitre:analytic:AN0617"
  - "mitre:analytic:AN0618"
  - "mitre:analytic:AN0620"
  - "mitre:analytic:AN0648"
  - "mitre:analytic:AN0649"
  - "mitre:analytic:AN0650"
  - "mitre:analytic:AN0672"
  - "mitre:analytic:AN0673"
  - "mitre:analytic:AN0680"
  - "mitre:analytic:AN0705"
  - "mitre:analytic:AN0706"
  - "mitre:analytic:AN0707"
  - "mitre:analytic:AN0708"
  - "mitre:analytic:AN0709"
  - "mitre:analytic:AN0712"
  - "mitre:analytic:AN0720"
  - "mitre:analytic:AN0724"
  - "mitre:analytic:AN0725"
  - "mitre:analytic:AN0726"
  - "mitre:analytic:AN0783"
  - "mitre:analytic:AN0787"
  - "mitre:analytic:AN0788"
  - "mitre:analytic:AN0789"
  - "mitre:analytic:AN0790"
  - "mitre:analytic:AN0798"
  - "mitre:analytic:AN0813"
  - "mitre:analytic:AN0841"
  - "mitre:analytic:AN0847"
  - "mitre:analytic:AN0857"
  - "mitre:analytic:AN0858"
  - "mitre:analytic:AN0859"
  - "mitre:analytic:AN0860"
  - "mitre:analytic:AN0895"
  - "mitre:analytic:AN0896"
  - "mitre:analytic:AN0897"
  - "mitre:analytic:AN0898"
  - "mitre:analytic:AN0984"
  - "mitre:analytic:AN0988"
  - "mitre:analytic:AN0991"
  - "mitre:analytic:AN1038"
  - "mitre:analytic:AN1041"
  - "mitre:analytic:AN1042"
  - "mitre:analytic:AN1043"
  - "mitre:analytic:AN1046"
  - "mitre:analytic:AN1071"
  - "mitre:analytic:AN1072"
  - "mitre:analytic:AN1074"
  - "mitre:analytic:AN1085"
  - "mitre:analytic:AN1086"
  - "mitre:analytic:AN1096"
  - "mitre:analytic:AN1112"
  - "mitre:analytic:AN1146"
  - "mitre:analytic:AN1147"
  - "mitre:analytic:AN1154"
  - "mitre:analytic:AN1155"
  - "mitre:analytic:AN1158"
  - "mitre:analytic:AN1163"
  - "mitre:analytic:AN1183"
  - "mitre:analytic:AN1184"
  - "mitre:analytic:AN1198"
  - "mitre:analytic:AN1199"
  - "mitre:analytic:AN1200"
  - "mitre:analytic:AN1234"
  - "mitre:analytic:AN1281"
  - "mitre:analytic:AN1306"
  - "mitre:analytic:AN1307"
  - "mitre:analytic:AN1310"
  - "mitre:analytic:AN1311"
  - "mitre:analytic:AN1315"
  - "mitre:analytic:AN1354"
  - "mitre:analytic:AN1358"
  - "mitre:analytic:AN1400"
  - "mitre:analytic:AN1403"
  - "mitre:analytic:AN1404"
  - "mitre:analytic:AN1410"
  - "mitre:analytic:AN1411"
  - "mitre:analytic:AN1412"
  - "mitre:analytic:AN1413"
  - "mitre:analytic:AN1414"
  - "mitre:analytic:AN1415"
  - "mitre:analytic:AN1417"
  - "mitre:analytic:AN1418"
  - "mitre:analytic:AN1423"
  - "mitre:analytic:AN1444"
  - "mitre:analytic:AN1462"
  - "mitre:analytic:AN1463"
  - "mitre:analytic:AN1494"
  - "mitre:analytic:AN1512"
  - "mitre:analytic:AN1513"
  - "mitre:analytic:AN1515"
  - "mitre:analytic:AN1517"
  - "mitre:analytic:AN1518"
  - "mitre:analytic:AN1528"
  - "mitre:analytic:AN1529"
  - "mitre:analytic:AN1532"
  - "mitre:analytic:AN1533"
  - "mitre:analytic:AN1552"
  - "mitre:analytic:AN1553"
  - "mitre:analytic:AN1571"
  - "mitre:analytic:AN1572"
  - "mitre:analytic:AN1573"
  - "mitre:analytic:AN1574"
  - "mitre:analytic:AN1585"
  - "mitre:analytic:AN1596"
  - "mitre:analytic:AN1597"
  - "mitre:analytic:AN1613"
  - "mitre:analytic:AN1626"
  - "mitre:analytic:AN1631"
  - "mitre:analytic:AN1642"
  - "mitre:analytic:AN1643"
  - "mitre:analytic:AN2036"
  - "mitre:analytic:AN2065"
  - "mitre:data_component:DC0055"
related_mitre_ids:
  - "DC0055"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T11:23:30.103481+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0055"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "File Access"
unsafe_content_notes: []
unsafe_content_removed: false
version: "3.0"
ws_path: "ws/mitre/data-components/DC0055-file-access.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> To events where a file is opened or accessed, making its contents available to the requester. This includes reading, executing, or interacting with files by authorized or unauthorized entities. Examples include logging file access events (e.g., Windows Event ID 4663), monitoring file reads, and detecting unusual file access patterns. Examples: 
>
> - File Read Operations: A user opens a sensitive document (e.g., financial_report.xlsx) on a shared drive.
> - File Execution: A script or executable file is accessed and executed (e.g., malware.exe is run from a temporary directory).
> - Unauthorized File Access: An unauthorized user attempts to access a protected configuration file (e.g., `/etc/passwd` on Linux or `System32` files on Windows).
> - File Access Patterns: Bulk access to multiple files in a short time (e.g., mass access to documents on a file server).
> - File Access via Network: Files on a network share are accessed remotely (e.g., logs of SMB file access).

![[ws/mitre/data-components/DC0055-file-access]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0019-analytic-0019|AN0019 - Login to M365 or Google Workspace from CLI tools or unexpected source IPs, followed by mailbox or document access]]
>     - Log Sources
>       - m365:unified - FileAccessed, MailboxAccessed
>       - m365:unified - UserLoggedIn
>     - Mutable Elements
>       - DevicePlatformMismatch - Raise alerts on login from CLI when user typically uses web-only
>       - SensitiveDocumentAccessPattern - Track access to documents labeled as internal/confidential
>       - AccessFrequencyThreshold - Tune for high-volume document reads post login
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0038-analytic-0038|AN0038 - Unauthorized shell or script-based access to browser config or SQLite history files, typically in ~/.config/google-chrome/, ~/.mozilla/, or ~/.var/app folders, indicating enumer...]]
>     - Log Sources
>       - auditd:SYSCALL - open, read, or stat of browser config files
>       - linux:syslog - Suspicious script or command execution targeting browser folders
>     - Mutable Elements
>       - BrowserProfilePath - User-specific browser data folders, e.g., ~/.config/chromium/Default/History
>       - ShellRegex - Shell pattern detecting suspicious access to .sqlite or .json files
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0039-analytic-0039|AN0039 - Scripting or CLI tool access to ~/Library/Application Support/Google/Chrome or ~/Library/Safari bookmarks, cookies, or history databases. Detection relies on unexpected processe...]]
>     - Log Sources
>       - macos:unifiedlog - Access to ~/Library/*/Safari or Chrome directories by non-browser processes
>       - macos:osquery - process reading browser configuration paths
>     - Mutable Elements
>       - BrowserDBPath - System-specific paths to browser databases in user Library folders
>       - NonBrowserProcessList - Processes not expected to touch browser DBs (e.g., curl, bash, python)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0040-analytic-0040|AN0040 - Detects staging of sensitive files into temporary or public directories, compression with 7zip/WinRAR, or batch copy prior to exfiltration.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - StagingDirectoryList - Temp folders or user profile staging directories
>       - CompressionToolList - 7z.exe, rar.exe, zip.exe paths
>       - TimeWindow - Temporal bounds for detecting batch staging activities
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0042-analytic-0042|AN0042 - Detects files collected into user temp or shared directories followed by compression with ditto, zip, or custom scripts.]]
>     - Log Sources
>       - macos:unifiedlog - file events
>       - macos:unifiedlog - exec logs
>     - Mutable Elements
>       - CompressionUtilityList - e.g., 'ditto', 'zip', 'tar'
>       - SharedDirectoryIndicators - e.g., /Users/Shared/ or /private/tmp/
>       - ScriptInvocationContext - osascript or Terminal automation by non-GUI processes
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0043-analytic-0043|AN0043 - Detects virtual disk expansion or file copy operations to cloud buckets or mounted volumes from isolated instances.]]
>     - Log Sources
>       - AWS:CloudTrail - GetObject, CopyObject
>       - gcp:audit - Write operations to storage
>     - Mutable Elements
>       - CloudBucketList - Staging bucket or mount point for data
>       - InstanceTag - Behavior restricted to specific ephemeral instances
>       - ObjectWriteThreshold - Volume or size of files pushed in burst
>     - Data Components
>       - [[kb/mitre/data-components/DC0025-cloud-storage-access|Cloud Storage Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0044-analytic-0044|AN0044 - Detects snapshots or data stored in VMFS volumes from root CLI or remote agents.]]
>     - Log Sources
>       - esxi:vmkernel - VMFS access logs
>       - esxi:shell - snapshot create/copy, esxcli
>     - Mutable Elements
>       - SnapshotFrequency - Number of snapshots in short time period
>       - AccessUserList - Non-admins or automation accounts writing to datastores
>       - CLIContext - Manual or unexpected API calls triggering snapshots
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0069-analytic-0069|AN0069 - Detects unauthorized access, copying, or modification of Kerberos ccache files (krb5cc_%UID% or krb5.ccache) in /tmp or custom paths defined by KRB5CCNAME. Correlates file acces...]]
>     - Log Sources
>       - auditd:SYSCALL - open: File access attempt on /tmp/krb5cc_* or /tmp/krb5.ccache
>       - auditd:SYSCALL - execve: Execution of klist, kinit, or tools interacting with ccache outside normal user context
>     - Mutable Elements
>       - CcachePathBaseline - Expected directories or environment variable (KRB5CCNAME) paths for ccache files in the environment.
>       - AllowedProcesses - Baseline list of processes legitimately interacting with ccache (e.g., klist, kinit).
>       - TimeWindow - Correlation window for linking file access, process execution, and Kerberos requests.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0070-analytic-0070|AN0070 - Detects abnormal interaction with memory-based Kerberos ccache (API:{uuid}) or file-based overrides. Focus on processes attempting to enumerate or extract Kerberos tickets outsi...]]
>     - Log Sources
>       - macos:unifiedlog - Kerberos framework calls to API:{uuid} cache outside normal process lineage
>       - macos:osquery - Execution of non-standard binaries accessing Kerberos APIs
>     - Mutable Elements
>       - KerberosAPIProcessBaseline - Expected processes using the Kerberos framework (e.g., loginwindow, kinit).
>       - SuspiciousBinaryList - List of tools or binaries not normally expected to query Kerberos ccache entries.
>       - TimeWindow - Window to link suspicious process activity with Kerberos authentication anomalies.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN0107-analytic-0107|AN0107 - Detects abnormal access to Safari credential stores (Keychain-backed) or Chrome/Firefox login databases. Observes processes executing `security dump-keychain` or directly readin...]]
>     - Log Sources
>       - macos:unifiedlog - execution of security, sqlite3, or unauthorized binaries
>       - macos:unifiedlog - ~/Library/Application Support/Google/Chrome/*/Login Data OR ~/Library/Application Support/Firefox/*/logins.json
>     - Mutable Elements
>       - PrivilegedUsers - Expected user context authorized to unlock Keychain or browser databases
>       - TimeWindow - Correlation window for process execution and credential file access
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0125-analytic-0125|AN0125 - Manual or scripted installation of Chrome extensions using user scripts or config files, followed by unexpected network connections from browser processes.]]
>     - Log Sources
>       - auditd:SYSCALL - open
>       - NSM:Flow - Browser connections to known C2 or dynamic DNS domains
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - ExtensionDir - Location of Chrome/Chromium extensions under user profile may vary
>       - DomainWatchlist - Custom list of suspicious destination domains for browser traffic
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0130-analytic-0130|AN0130 - Detection focuses on processes that attempt to locate, access, or exfiltrate local Outlook data files (.pst/.ost) using file system access, native Windows utilities (e.g., Power...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TargetFilePathPattern - Regex or wildcard patterns for sensitive Outlook file paths (.ost/.pst) depending on organizational deployment.
>       - TimeWindow - Timeframe used to correlate related file access, process creation, and exfiltration events.
>       - UserContext - Limit detection to user accounts not normally interacting with Outlook file locations (e.g., service accounts, low-privileged users).
>       - ProcessAllowList - Filter known legitimate Outlook-accessing processes to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0139-analytic-0139|AN0139 - Creation or modification of files in directories known to be excluded from AV scanning (e.g., C:\Windows\Temp, Exchange server directories, or default AV exclusions). Defender p...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>     - Mutable Elements
>       - ExcludedPaths - List of directories excluded from scanning in the environment (customizable per organization).
>       - ProcessAllowlist - Legitimate processes typically writing to excluded paths to minimize false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN0195-analytic-0195|AN0195 - Detects inbound SCP, rsync, or NFS mounts from remote systems followed by aggregation of files into known staging paths like /mnt/staging or /var/tmp.]]
>     - Log Sources
>       - auditd:SYSCALL - open
>       - auditd:SYSCALL - execve
>       - NSM:Flow - SSH logins or scp activity
>     - Mutable Elements
>       - RemoteHosts - Expected inbound transfer hosts to filter normal activity from staging behavior
>       - MountTargets - Directory destinations used as centralized locations
>       - TransferVolumeThreshold - Threshold of transferred files or data volume over time
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0229-analytic-0229|AN0229 - Adversary modifies internal UI messages (e.g., login banners, desktop wallpapers) or hosted intranet web pages by creating or altering content files using scripts or unauthorize...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=2
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - FilePathPattern - Location of web content or system UI config files that may vary across deployments (e.g., %SystemRoot%\Web, %APPDATA%\wallpaper.jpg)
>       - TimeWindow - Allowed hours for file/content modification events; defacement likely occurs during off-hours
>       - UserContext - System or domain accounts used to perform the modifications may be anomalous
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0241-analytic-0241|AN0241 - Defender observes use of CLI tools (`find`, `grep`, `ls`, `dpkg`, `rpm`, `systemctl`, `ps aux`) to discover backup agents or config files (e.g., rsnapshot, duplicity, veeam). Th...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of discovery commands targeting backup binaries, processes, or config paths
>       - auditd:PATH - Read access to known backup software configuration files (e.g., /etc/rsnapshot.conf, /opt/veeam/config.ini)
>     - Mutable Elements
>       - BackupConfigPaths - Directory paths and filenames related to backup agents
>       - ToolchainScope - Shells, interpreters, or binaries used by attacker scripts for discovery
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0242-analytic-0242|AN0242 - Defender detects execution of `mdfind`, `launchctl`, or GUI-based enumeration (e.g., `/Applications/Time Machine.app`) along with command-line usage of `find`, `grep`, or `syste...]]
>     - Log Sources
>       - macos:unifiedlog - Process execution logs showing discovery commands like mdfind, system_profiler, or launchctl list
>       - macos:unifiedlog - Read access to Time Machine plist files or CCC configurations in ~/Library/Preferences/
>     - Mutable Elements
>       - InstallLocationScope - Directories or bundles where backup tools are commonly installed
>       - KnownAppPlistPaths - Plist files related to backup software configurations
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN0244-analytic-0244|AN0244 - Detects non-system processes accessing /dev/input/* or issuing ptrace/evdev syscalls used for reading keystroke buffers directly.]]
>     - Log Sources
>       - auditd:SYSCALL - open, read
>       - auditd:SYSCALL - ptrace, ioctl
>     - Mutable Elements
>       - ProcessName - Exclude known good applications (e.g. Xorg, GNOME Shell)
>       - DevicePath - Typically /dev/input/event*, but tunable to match custom input buses
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN0283-analytic-0283|AN0283 - Detects use of tools/scripts accessing input devices like /dev/input/* or evdev via suspicious processes lacking GUI context.]]
>     - Log Sources
>       - auditd:SYSCALL - open, read
>       - auditd:SYSCALL - write
>       - auditd:SYSCALL - ptrace, ioctl
>     - Mutable Elements
>       - ProcessName - Unusual process accessing device files
>       - DevicePath - Typically /dev/input/*, but tunable to exact endpoint config
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN0293-analytic-0293|AN0293 - Execution of hash cracking binaries or scripts (e.g., john, hashcat) following access to shadow file or dumped hashes]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:syslog - auth.log or custom tool logs
>     - Mutable Elements
>       - ShadowAccessPattern - Access to /etc/shadow or known dumped hash files
>       - CrackingBinaryPath - Tool path or name associated with hash cracking
>       - CPUUsageThreshold - Sustained CPU load post-credential dump can be an indicator
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN0331-analytic-0331|AN0331 - Detects execution of image viewers or PowerShell scripts accessing or decoding files with mismatched MIME headers or embedded script-like byte patterns; often correlated with su...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>     - Mutable Elements
>       - ParentProcessImage - Tune to identify image editors/viewers invoking script interpreters (e.g., `mspaint.exe` > `powershell.exe`)
>       - MimeHeaderMismatchTolerance - Adjust tolerance for image file headers that do not match file extensions or content structure
>       - TimeWindow - Define the temporal range to correlate decoding → execution → network beaconing
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0332-analytic-0332|AN0332 - Detects access to media files followed by execution of scripts (bash, Python, etc.) referencing those same files, or outbound traffic triggered shortly after file read. Correlat...]]
>     - Log Sources
>       - auditd:SYSCALL - open
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - connect
>     - Mutable Elements
>       - MonitoredToolsList - Define the list of steganographic or image-parsing tools to alert on (e.g., `steghide`, `imagemagick`)
>       - ScriptInterpreterMatch - Tune to detect script engines accessing media files (e.g., `python script.py image.png`)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0333-analytic-0333|AN0333 - Detects manipulation of PNG, JPG, or GIF files by user-initiated scripts followed by script execution or exfiltration behavior, especially from `osascript`, `python`, or `bash`,...]]
>     - Log Sources
>       - macos:osquery - file_events
>       - macos:osquery - process_events
>       - macos:unifiedlog - network connection events
>     - Mutable Elements
>       - StegoToolNamePatterns - Adapt to known or emerging tools using stego methods on macOS (e.g., `Invoke-PSImage`, `stegsolve`)
>       - ParentScriptSources - Update list of trusted versus unknown scripting hosts launching activity tied to image handling
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0342-analytic-0342|AN0342 - Detects removable drive insertion followed by unusual file access, compression, or staging activity by unauthorized users or unexpected processes.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:System - EventCode=1006, 10001
>     - Mutable Elements
>       - DriveTypeFilter - Filter on removable (e.g., USB) drives only.
>       - ProcessNameExclusionList - Exclude known, approved backup or sync utilities.
>       - TimeWindow - Limit correlation of file access and device mount to a defined window (e.g., <5 minutes).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0343-analytic-0343|AN0343 - Detects mounted external devices (via /media or /mnt) followed by large file read or copy operations by shell scripts, unauthorized users, or staging tools (e.g., tar, rsync).]]
>     - Log Sources
>       - auditd:SYSCALL - open
>       - auditd:SYSCALL - device event logs
>     - Mutable Elements
>       - MountPointPattern - Monitor mount points like /media, /mnt, or /run/media.
>       - UserGroupScope - Restrict detection to non-root or unexpected users.
>       - AccessVolumeThreshold - Alert on large file access or copy events.
>     - Data Components
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0344-analytic-0344|AN0344 - Detects mounting of external volumes followed by high-volume or sensitive file access via Finder, terminal, or third-party apps (e.g., rsync, zip).]]
>     - Log Sources
>       - macos:unifiedlog - Volume Mount + File Read
>       - macos:osquery - file_events
>       - fs:fsusage - file system activity monitor
>     - Mutable Elements
>       - VolumeNamePattern - Detect suspicious or unrecognized drive labels (e.g., UNTITLED, BACKUP_VOL).
>       - ProcessOrigin - Detect CLI-based copy operations vs. expected GUI usage.
>       - UserSessionCheck - Alert if process and session context are mismatched (e.g., script from screensaver context).
>     - Data Components
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0368-analytic-0368|AN0368 - Detects file exfiltration using tools like curl, scp, or custom binaries over protocols such as FTP, HTTP/S, or DNS tunneling, especially outside baseline user behavior.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - connect
>       - auditd:SYSCALL - open
>       - auditd:SYSCALL - write
>       - NSM:Flow - NetFlow/Zeek conn.log
>     - Mutable Elements
>       - ProtocolType - Flag unexpected protocols (e.g., HTTP on port 53 or FTP traffic from non-standard tools).
>       - UserContext - Scope for privilege escalation or service account behavior.
>       - FileExtensionSensitivity - Track movement of file types of interest (e.g., `.csv`, `.sql`, `.key`).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0373-analytic-0373|AN0373 - File lock acquired via open() + flock() or lockf() on predictable path (e.g., /tmp/.lock123) followed by conditional early exit or divergent process behavior.]]
>     - Log Sources
>       - auditd:SYSCALL - open, flock, fcntl, unlink
>       - auditd:SYSCALL - exit_group
>     - Mutable Elements
>       - lockfile_path_regex - Detect patterns like /tmp/.lock*, /var/run/*lock used by malware.
>       - exit_code - Track specific exit codes (e.g., 1, 2) that signal lock acquisition failure.
>       - TimeWindow - Correlate lockfile access + early process termination within N seconds.
>     - Data Components
>       - [[kb/mitre/data-components/DC0033-process-termination|Process Termination]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN0392-analytic-0392|AN0392 - Detects adversary behavior deleting artifacts (e.g., dropped payloads, evidence files) using native or external utilities (e.g., del, erase, SDelete). Detects deletion events co...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=23
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - TimeWindow - Defines correlation window after suspicious binary execution or login session.
>       - FilePathPattern - Focuses on deletion of temp files, malware staging dirs, or known indicators.
>       - UserContext - Privilege level or impersonated user deleting sensitive files.
>     - Data Components
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0423-analytic-0423|AN0423 - Detects data access or staging events followed by outbound data flows using unencrypted protocols (e.g., FTP, HTTP) initiated by unexpected processes or to rare destinations.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - NSM:Flow - http.log, ftp.log
>     - Mutable Elements
>       - UnencryptedProtocolList - Set of protocols considered suspicious for outbound data exfiltration (e.g., FTP, HTTP).
>       - DataTransferSizeThreshold - Defines what amount of outbound data is considered abnormal for a host/user.
>       - ParentProcessDenylist - Processes that should not launch FTP/HTTP clients (e.g., winword.exe launching ftp.exe).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0425-analytic-0425|AN0425 - Detects abnormal outbound HTTP/FTP connections by local scripts or binaries outside of standard browser activity, following access to local documents or user data.]]
>     - Log Sources
>       - macos:osquery - socket_events
>       - macos:osquery - process_events
>       - macos:unifiedlog - log stream - file subsystem
>       - NSM:Flow - http.log, ftp.log
>     - Mutable Elements
>       - ScriptedClientAllowlist - Defines allowed automated agents that may transmit HTTP or FTP data (e.g., backup tools).
>       - PayloadInspectionKeywordList - Terms or patterns indicating structured or sensitive data leaving via HTTP/FTP.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0436-analytic-0436|AN0436 - Unusual processes (e.g., powershell.exe, wscript.exe, mshta.exe) posting data to webhook endpoints (Discord, Slack, webhook.site) using HTTP POST/PUT requests. Defender perspect...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>     - Mutable Elements
>       - WebhookDomains - Domains to monitor such as discord.com/api/webhooks, slack.com/api, webhook.site.
>       - UploadSizeThreshold - Threshold for abnormal data sent via webhook requests.
>       - ApprovedApps - List of approved business apps using webhooks to reduce noise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0437-analytic-0437|AN0437 - Processes such as curl, wget, or custom scripts initiating POST requests to webhook endpoints with encoded or bulk data. Defender perspective: abnormal chaining of file compress...]]
>     - Log Sources
>       - auditd:EXECVE - curl -X POST, wget --post-data
>       - auditd:SYSCALL - read/open of sensitive files
>       - NSM:Flow - large HTTPS POST requests to webhook endpoints
>     - Mutable Elements
>       - AllowedTools - Expected command-line utilities allowed to interact with webhooks in enterprise environments.
>       - TimeWindow - Expected timeframe for legitimate webhook traffic (e.g., CI/CD deployments).
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0438-analytic-0438|AN0438 - Unexpected apps or scripts (osascript, curl, Automator workflows) exfiltrating data via webhooks. Defender perspective: correlation of clipboard/file read operations followed by...]]
>     - Log Sources
>       - macos:unifiedlog - execution of osascript, curl, or unexpected automation
>       - macos:unifiedlog - file read of sensitive directories
>       - macos:unifiedlog - HTTPS POST to known webhook URLs
>     - Mutable Elements
>       - WebhookEndpoints - Webhook URLs monitored for exfiltration.
>       - EntropyThreshold - High entropy payloads may indicate encoded/encrypted exfiltration.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0439-analytic-0439|AN0439 - VMware services or management daemons generating HTTP POST requests to webhook endpoints, chained with unusual datastore or log access. Defender perspective: exfiltration from V...]]
>     - Log Sources
>       - esxi:hostd - datastore file access
>       - esxi:vmkernel - HTTPS POST connections to webhook endpoints
>     - Mutable Elements
>       - DatastoreExfilThreshold - Minimum data volume to flag exfiltration attempts from VM files.
>       - ApprovedIntegrations - Whitelisted CI/CD or automation webhooks tied to vSphere/ESXi.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0485-analytic-0485|AN0485 - On Linux, defenders may observe forged cookie activity as unauthorized modifications to browser cookie databases (e.g., ~/.mozilla/firefox/*/cookies.sqlite, ~/.config/chromium/D...]]
>     - Log Sources
>       - auditd:SYSCALL - Unusual processes accessing or modifying cookie databases
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - CredentialFilePaths - Paths to cookie/session storage files to monitor.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0486-analytic-0486|AN0486 - Forged cookies on macOS may show up as abnormal access to Safari/Chrome cookie databases in ~/Library/Cookies, combined with unexpected logon sessions authenticated by those coo...]]
>     - Log Sources
>       - macos:unifiedlog - Abnormal process access to Safari or Chrome cookie storage
>       - macos:unifiedlog - New session initiated using cookies without normal MFA or password validation
>     - Mutable Elements
>       - AuthorizedKeychainApps - Applications permitted to use Keychain to generate cookies or tokens.
>     - Data Components
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0532-analytic-0532|AN0532 - Repeated or automated access to user document directories or clipboard using shell scripts or utilities like xclip/pbpaste. Detectable via auditd syscall logs or osquery file ev...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - open
>     - Mutable Elements
>       - AccessPath - Tunable location for sensitive files like /home/*/Documents.
>       - ScriptInterpreterList - Shells or scripting engines to monitor (e.g., bash, python, perl).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN0570-analytic-0570|AN0570 - A non-whitelisted process receives TCC camera entitlement (kTCCServiceCamera), opens AppleCamera/AVFoundation device handles, writes .mov/.mp4 artifacts to unusual locations, an...]]
>     - Log Sources
>       - macos:unifiedlog - Access decisions to kTCCServiceCamera for unexpected binaries
>       - macos:endpointsecurity - open: Process opens AppleCamera/IOUSB device nodes or AVFoundation frameworks
>       - macos:endpointsecurity - exec: Exec of ffmpeg, avfoundation-based binaries, or custom signed apps accessing camera
>       - macos:unifiedlog - Process wrote large .mov/.mp4 in user temp/hidden dirs
>     - Mutable Elements
>       - TCCAllowList - Legitimate apps (Zoom, Teams, FaceTime) that are permitted to camera.
>       - VideoExtensions - Mov/mp4/mkv/yuv etc., tuned to environment workloads.
>       - TimeWindow - Correlation between TCC grant → file write → network egress.
>       - MinFileSizeMB - Reduce FP from thumbnails/snapshots.
>       - LaunchAgentPaths - Allowed persistence paths to reduce false positives when correlating with persistence.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN0616-analytic-0616|AN0616 - Detects USB device insertion followed by high-volume or sensitive file access and staging activity by suspicious processes or accounts.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:System - EventCode=2003
>     - Mutable Elements
>       - SensitiveFilePathRegex - Match data staging or export paths (e.g., *.docx, *.csv, *.db) to USB volume letters.
>       - UserContext - Limit to users who do not normally use removable devices (e.g., service accounts).
>       - TimeWindow - Correlate events within a short period following USB insert (e.g., 5–10 minutes).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0617-analytic-0617|AN0617 - Detects USB block device mount followed by file access in sensitive directories or high-volume copy operations by user-controlled processes.]]
>     - Log Sources
>       - auditd:SYSCALL - open, read
>       - auditd:SYSCALL - Kernel Device Events - USB Block Devices
>     - Mutable Elements
>       - MountPath - Look for /media/, /mnt/, /run/media/ paths associated with removable storage.
>       - CopyCommandSignature - Detect rsync, cp, tar, zip activity writing to USB mount point.
>       - AccessRateThreshold - Define abnormal access patterns (e.g., >100 files in <5 min).
>     - Data Components
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0618-analytic-0618|AN0618 - Detects external volume mount with Finder, Terminal, or script-initiated file copy from user profiles, sensitive folders, or cloud storage sync directories to USB.]]
>     - Log Sources
>       - macos:unifiedlog - Volume Mount + Process Trace + File Read
>       - fs:fsusage - Disk Activity Tracing
>       - macos:osquery - process_events
>     - Mutable Elements
>       - DriveLabelFilter - Flag removable volumes with suspicious or default names (e.g., NO NAME, BACKUP_01).
>       - ScriptExecutionContext - Watch for shell or AppleScript execution tied to USB copy.
>       - VolumeMountFrequency - Detect repeated or abnormal device mounts during work hours.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0620-analytic-0620|AN0620 - Processes accessing ALSA/PulseAudio devices or executing audio capture binaries like 'arecord', followed by file creation or suspicious child process spawning.]]
>     - Log Sources
>       - auditd:SYSCALL - open
>       - linux:Sysmon - EventCode=1
>       - auditd:SYSCALL - write
>     - Mutable Elements
>       - ExecutableName - Capture binaries like arecord, parecord, or ffmpeg.
>       - DevicePath - Log attempts to access /dev/snd/*, /dev/dsp, /proc/asound/*.
>       - UserContext - Whether the user has audio access rights or is running under elevated privileges.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN0672-analytic-0672|AN0672 - Monitor for file access to certificate directories, commands invoking OpenSSL or PKCS#12 utilities to export or modify certificates, and processes accessing sensitive key storag...]]
>     - Log Sources
>       - auditd:SYSCALL - open, read: /etc/ssl/, /etc/pki/, ~/.pki/nssdb/
>       - auditd:SYSCALL - execve: openssl pkcs12, certutil, keytool
>     - Mutable Elements
>       - PathExclusions - Exempt trusted automated services regularly accessing PKI stores.
>       - UserContext - Differentiate root/system accounts versus user-level access to key material.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0673-analytic-0673|AN0673 - Monitor for security commands and API calls interacting with the Keychain, as well as file access attempts to stored certificates and private keys in ~/Library/Keychains or /Lib...]]
>     - Log Sources
>       - macos:unifiedlog - process calling security find-certificate, export, or import
>       - macos:keychain - ~/Library/Keychains, /Library/Keychains
>     - Mutable Elements
>       - ApplicationAllowList - Whitelist legitimate apps that interact with Keychain to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0680-analytic-0680|AN0680 - Unusual or excessive database/table exports from SaaS database platforms (e.g., Snowflake, Firebase, BigQuery, Airtable) by users or apps not in known analytics or dev groups. D...]]
>     - Log Sources
>       - saas:Snowflake - QUERY: Large or repeated SELECT * queries to sensitive tables
>       - m365:unified - Bulk downloads or API extractions from Microsoft-hosted data repositories (e.g., Dynamics 365)
>     - Mutable Elements
>       - BaselineQueryTemplates - Query hash or shape for common BI/ETL jobs to reduce false positives
>       - OffHoursAccessWindow - Window to define after-hours activity thresholds for DB access
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0705-analytic-0705|AN0705 - Monitor for use of native utilities such as wevtutil.exe or PowerShell cmdlets (Get-WinEvent, Get-EventLog) to enumerate or export logs. Unusual access to security or system eve...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>     - Mutable Elements
>       - WhitelistedAdminTools - Expected log management scripts executed by administrators should be excluded from alerts.
>       - TimeWindow - Correlate enumeration attempts with file export or network transfer within a defined timeframe.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0706-analytic-0706|AN0706 - Monitor for suspicious use of commands such as cat, less, grep, or journalctl accessing /var/log/ files. Abnormal enumeration of authentication logs (auth.log, secure) or bulk a...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of cat, less, grep, journalctl targeting log directories (/var/log/)
>       - auditd:PATH - open: Access to sensitive log files (/var/log/auth.log, /var/log/secure, /var/log/syslog)
>     - Mutable Elements
>       - AdminMaintenanceScripts - Filter routine scripts used for log rotation or troubleshooting.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0707-analytic-0707|AN0707 - Detect abnormal access to unified logs via log show or fs_usage targeting system log files. Monitor for execution of shell utilities (cat, grep) against /var/log/system.log and...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of log show, fs_usage, or cat targeting system.log
>       - macos:unifiedlog - open: Access to /var/log/system.log or related security event logs
>     - Mutable Elements
>       - DebugToolsContext - Allowlist developers or administrators expected to review logs during debugging.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0708-analytic-0708|AN0708 - Monitor for cloud API calls that export or collect guest or system logs. Abnormal use of Azure VM Agent’s CollectGuestLogs.exe or AWS CloudWatch GetLogEvents across multiple ins...]]
>     - Log Sources
>       - AWS:CloudTrail - GetLogEvents: High frequency log exports from CloudWatch or equivalent services
>       - azure:activity - CollectGuestLogs: Unexpected collection of guest logs by Azure VM Agent outside normal maintenance windows
>     - Mutable Elements
>       - LogExportThreshold - Define thresholds for volume/frequency of log export requests considered suspicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0709-analytic-0709|AN0709 - Monitor ESXi shell or API access to host logs under /var/log/. Abnormal enumeration of vmkernel.log, hostd.log, or vpxa.log by unauthorized accounts should be flagged.]]
>     - Log Sources
>       - esxi:shell - Execution of cat, tail, grep targeting /var/log/vmkernel.log or /var/log/hostd.log
>       - esxi:hostd - read: Access to sensitive log files by non-admin users
>     - Mutable Elements
>       - AdminSessions - Correlate with legitimate administrator access sessions to reduce noise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0720-analytic-0720|AN0720 - On Linux systems, forged credentials may be injected into browser session files, curl/wget headers, or token caches in memory. Detection can leverage auditd to track processes a...]]
>     - Log Sources
>       - auditd:SYSCALL - Processes reading credential or token cache files
>       - WinEventLog:Sysmon - Outbound requests with forged tokens/cookies in headers
>     - Mutable Elements
>       - CredentialFilePaths - Define which credential and session files should trigger monitoring.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0724-analytic-0724|AN0724 - Detects file reads across locations followed by writes to temp or staging directories, often compressed or encrypted, indicating local staging behavior.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>     - Mutable Elements
>       - StagingDirList - Paths such as C:\Temp, C:\Windows\Tasks, etc.
>       - ArchivingToolPatterns - Matches to 7z.exe, rar.exe, zip.exe, or custom scripts.
>       - TimeWindow - How long to correlate file reads followed by compression.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0725-analytic-0725|AN0725 - Detects aggregation of files from different directories into /tmp, /mnt, or user-specified directories with archiving tools like tar or gzip.]]
>     - Log Sources
>       - auditd:SYSCALL - open
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - StagingDirs - e.g., /tmp, /var/tmp, custom user dirs
>       - ArchiveUtilities - tar, gzip, zip, 7z
>       - UserThreshold - Number of files or size written in short time
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0726-analytic-0726|AN0726 - Detects staged data aggregated in /Users/Shared, /private/tmp with compression tools like ditto or zip, initiated via Terminal or AppleScript.]]
>     - Log Sources
>       - macos:unifiedlog - file events
>       - macos:unifiedlog - exec logs
>     - Mutable Elements
>       - StagingTargets - Shared dirs commonly abused for local collection
>       - CompressionBinaries - zip, tar, ditto
>       - TimeWindow - Seconds/minutes between source file read and output staging write
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0783-analytic-0783|AN0783 - Detects sequential command-line compression utilities (e.g., gzip, tar, zip, 7z) followed by execution of unpacked files, especially in temp directories or under non-standard lo...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - write
>       - auditd:SYSCALL - openat
>       - auditd:SYSCALL - chmod
>     - Mutable Elements
>       - PathRegex - Flag compressed archives extracted to /tmp, /dev/shm, or user’s home dir
>       - CompressionToolPatterns - gzip, tar, bzip2, xz, 7z – tune to suppress admin packaging workflows
>       - ExecutionAfterUnpackWindow - How soon a new file is executed after it’s unpacked
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0787-analytic-0787|AN0787 - Unexpected processes (e.g., powershell.exe, wscript.exe, office apps) initiating HTTP POST/PUT requests to text storage domains like pastebin.com or hastebin.com, particularly w...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TextStorageDomains - Domains to monitor such as pastebin.com, hastebin.com, ghostbin.com.
>       - UploadSizeThreshold - Minimum data size (e.g., >500KB) to trigger alerts for suspicious uploads.
>       - UserContext - User accounts with legitimate business justification for posting to text storage sites.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0788-analytic-0788|AN0788 - Use of curl, wget, or custom scripts to POST data to pastebin-like services. Defender perspective: identify chained behavior where files are compressed/read followed by HTTPS PO...]]
>     - Log Sources
>       - auditd:EXECVE - curl -d, wget --post-data
>       - auditd:SYSCALL - read/open of sensitive file directories
>       - NSM:Flow - large HTTPS POST requests to text storage domains
>     - Mutable Elements
>       - AllowedTools - Whitelist of tools (e.g., curl for package repos) to reduce false positives.
>       - WorkHours - Expected time ranges for developer interactions with external paste sites.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0789-analytic-0789|AN0789 - Processes such as osascript, curl, or office applications sending data to text storage APIs/domains. Defender perspective: anomalous clipboard or file reads by unexpected applic...]]
>     - Log Sources
>       - macos:unifiedlog - execution of curl, osascript, or unexpected Office processes
>       - macos:unifiedlog - file read of sensitive directories
>       - macos:unifiedlog - HTTPS POST requests to pastebin.com or similar
>     - Mutable Elements
>       - WatchedApps - Processes not normally associated with data uploads (e.g., Preview, Calculator).
>       - EntropyThreshold - High entropy detection to flag encoded or encrypted data exfiltration.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0790-analytic-0790|AN0790 - ESXi services (vmx, hostd) generating outbound HTTPS POST requests to text storage sites. Defender perspective: anomalous datastore or log reads chained with traffic to pastebin...]]
>     - Log Sources
>       - esxi:hostd - datastore/log file access
>       - esxi:vmkernel - HTTPS POST connections to pastebin-like domains
>     - Mutable Elements
>       - DatastoreExfilThreshold - Threshold of bytes exfiltrated from ESXi datastore files.
>       - ApprovedDestinations - Whitelist of domains approved for API communication to prevent false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0798-analytic-0798|AN0798 - Cause→effect chain: (1) Browser/Office/reader process logs crash/segfault or abnormal sandbox message, (2) new executable/script/write occurs in $HOME (Downloads, ~/.cache, /tmp...]]
>     - Log Sources
>       - linux:syslog - browser/office crash, segfault, abnormal termination
>       - auditd:SYSCALL - open
>       - auditd:SYSCALL - creat
>       - auditd:SYSCALL - rename,chmod
>       - auditd:SYSCALL - execve
>       - NetFlow:Flow - new outbound connections from exploited process tree
>     - Mutable Elements
>       - TimeWindow - 5–20m correlation window.
>       - UserPaths - HOME write targets: ~/Downloads, ~/.config/autostart, ~/.local/share, /tmp.
>       - HighRiskChildren - bash, sh, python, perl, node, curl, wget, socat, openssl, xxd.
>       - PackageUpdaters - Allow-list common updaters (snap, flatpak, packagekit) to reduce FP.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0813-analytic-0813|AN0813 - Execution of renamed or dropped files with a trailing space to deceive users or analysts, especially in LaunchAgents or LaunchDaemons.]]
>     - Log Sources
>       - macos:unifiedlog - process events
>       - fs:fsusage - filesystem activity
>     - Mutable Elements
>       - FilenamePattern - Tunable regex or path rule to match common masquerade attempts (e.g., 'Terminal .app').
>       - TargetPath - Analytic can be scoped to key directories (e.g., /Users/Library/LaunchAgents/).
>       - UserContext - Focus detection on suspicious user sessions or service creation under non-admin users.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0841-analytic-0841|AN0841 - Execution of files originating from removable media after drive mount, with correlation to file write activity, autorun usage, or lateral spread via staged tools.]]
>     - Log Sources
>       - WinEventLog:System - EventCode=1006
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Microsoft-Windows-Windows Defender/Operational - Suspicious file execution on removable media path
>     - Mutable Elements
>       - DriveLetterMatch - Detect activity on mounted drives typically used by USB (e.g., E:, F:, G:). Tune based on enterprise usage.
>       - FileExecutionWindow - Set timing threshold for execution shortly after drive mount (e.g., < 5 minutes).
>       - ParentProcess - Restrict detection to suspicious process lineage like explorer.exe, powershell.exe, or unsigned binaries.
>       - FileEntropy - Use entropy thresholding to detect packed/obfuscated payloads dropped to removable media.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0847-analytic-0847|AN0847 - Enumeration of local users or groups via file access (/etc/passwd) or commands like id, groups.]]
>     - Log Sources
>       - auditd:PATH - PATH
>       - linux:Sysmon - EventCode=1
>     - Mutable Elements
>       - AccessedFile - Monitors sensitive file access such as '/etc/passwd', '/etc/group'.
>       - ExecutionScope - Restrict detection to user-initiated sessions or specific parent processes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0857-analytic-0857|AN0857 - File reads or process executions involving insecurely stored credential files (e.g., config files with password fields) by non-root or anomalous users followed by ssh authentica...]]
>     - Log Sources
>       - auditd:SYSCALL - open/read of sensitive config or secret files
>       - auditd:EXECVE - grep/cat/awk on files with password fields
>       - linux:syslog - authentication success after file access
>     - Mutable Elements
>       - RegexPatterns - Patterns like password, secret, token can be expanded or customized
>       - UserContextScope - Scope of users monitored (e.g., root vs all users)
>       - TimeWindow - Time between suspicious file access and credential use
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0858-analytic-0858|AN0858 - Terminal-based grep or open of plist/config files containing credentials, correlated with Keychain or system login attempts.]]
>     - Log Sources
>       - macos:unifiedlog - grep/cat on files matching credential patterns
>       - macos:unifiedlog - open/read of *.plist or .env files
>       - macos:unifiedlog - Keychain or user login post-access
>     - Mutable Elements
>       - KeychainToolAccess - Monitor unexpected use of security CLI or Keychain helper binaries
>       - FileTypeList - Add or remove watched file types based on system usage
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0859-analytic-0859|AN0859 - Container processes accessing mounted secrets or configuration paths (e.g., /run/secrets, /mnt/config) followed by network access or credential use.]]
>     - Log Sources
>       - ebpf:syscalls - open/read on secret mount paths
>       - kubernetes:audit - process execution involving curl, grep, or awk on secrets
>       - cni:netflow - outbound connection to internal or external APIs
>     - Mutable Elements
>       - SecretMountPaths - Customize based on deployment structure (e.g., /mnt/, /run/secrets/)
>       - ProcessBaselineDeviation - Tune anomaly scoring for container image deviations
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0860-analytic-0860|AN0860 - Access to local credential/config files (e.g., ~/.aws/credentials) followed by metadata API calls or cloud role assumptions.]]
>     - Log Sources
>       - CloudTrail:GetObject - sensitive credential files in buckets or local image storage
>       - AWS:CloudTrail - command-line execution invoking credential enumeration
>       - AWS:CloudTrail - sudden role assumption after credential file access
>     - Mutable Elements
>       - CredentialFilePattern - Regex to match common credential files (e.g., *.aws/credentials, token.txt)
>       - RoleAssumptionScope - Adjust scope of roles monitored (e.g., admin, service accounts)
>       - TimeWindow - Correlation timing between file access and AssumeRole
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0895-analytic-0895|AN0895 - Processes such as PowerShell, Git, or curl initiating outbound HTTPS POST requests to known code repository APIs (e.g., github.com, gitlab.com) immediately following large file...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - MonitoredDomains - List of external code repository domains to monitor (github.com, gitlab.com, bitbucket.org).
>       - ExfilVolumeThreshold - Threshold for outbound data volume per session to flag suspicious uploads.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0896-analytic-0896|AN0896 - Processes like git, curl, or python scripts executing commands that package files (tar, gzip) followed by HTTPS uploads to code repository endpoints. Defender view: detect unusu...]]
>     - Log Sources
>       - auditd:EXECVE - git push, curl -X POST
>       - auditd:SYSCALL - open/read of sensitive directories
>       - NSM:Flow - large outbound HTTPS uploads to repo domains
>     - Mutable Elements
>       - WorkHours - Baseline normal developer activity periods to reduce false positives.
>       - RepoDomainList - Known allowed internal or external repository domains.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0897-analytic-0897|AN0897 - Office or scripting applications initiating unusual HTTPS traffic to code repository APIs with high outbound-to-inbound ratios. Defender perspective: monitor for sensitive file...]]
>     - Log Sources
>       - macos:unifiedlog - execution of curl, git, or Office processes with network connections
>       - macos:unifiedlog - read of user document directories
>       - macos:unifiedlog - outbound HTTPS connections to code repository APIs
>     - Mutable Elements
>       - MonitoredApplications - Applications not expected to upload large data sets to repos (Word, Excel, Preview).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0898-analytic-0898|AN0898 - ESXi host processes (vmx, hostd) initiating HTTPS sessions toward external code repositories. Defender perspective: detect datastore reads followed by outbound web traffic incon...]]
>     - Log Sources
>       - esxi:hostd - datastore file access
>       - esxi:vmkernel - HTTPS traffic to repository domains
>     - Mutable Elements
>       - DatastoreTransferThreshold - Amount of data moved from datastore to external services before raising alert.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0988-analytic-0988|AN0988 - Identifies suspicious outbound traffic volume mismatches from processes that typically do not generate network activity, particularly over C2 protocols like HTTPS, DNS, or custo...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - NSM:Flow - Flow/PCAP analysis for outbound payloads
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>     - Mutable Elements
>       - DataVolumeThreshold - Set threshold for outbound transfer size exceeding typical C2 traffic (e.g., >1MB in <5min).
>       - KnownBenignProcesses - List of approved processes that may exhibit high outbound traffic (e.g., updates).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0991-analytic-0991|AN0991 - Detects VMs sending outbound traffic through non-standard services or to unknown destinations. Exfiltration over reverse shells tunneled via VMkernel or custom payloads routed v...]]
>     - Log Sources
>       - esxi:vpxa - connection attempts and data transmission logs
>       - esxi:vmkernel - network stack module logs
>       - esxi:syslog - guest OS outbound transfer logs
>     - Mutable Elements
>       - GuestOSAllowList - Limit detection to sensitive or externally-exposed VMs handling confidential data.
>       - TransferSizeThresholdMB - Minimum outbound transfer size before flagging anomalous C2-based exfiltration.
>       - ProtocolAllowList - Define expected protocols for outbound data (e.g., disallow FTP/SCP over high ports).
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1038-analytic-1038|AN1038 - Correlate file modifications in shell startup scripts (e.g., .bashrc, .profile) with embedded `trap` commands and observe if those changes are followed by the unexpected executi...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - Modification of user shell profile or trap registration via echo/redirection (e.g., echo "trap 'malicious_cmd' INT" >> ~/.bashrc)
>       - auditd:SYSCALL - open
>     - Mutable Elements
>       - TargetShellFilePath - The path to user profile scripts (e.g., ~/.bashrc, ~/.zshrc); may differ by distro or shell type.
>       - SignalTrapName - Trap signal (e.g., INT, HUP, TERM) can be environment-specific or attacker-tuned to evade.
>       - TimeWindow - Temporal threshold to correlate trap insertion and process execution (e.g., 10s-5min)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1041-analytic-1041|AN1041 - Use of file enumeration commands (e.g., 'ls', 'find', 'locate') executed by suspicious users or scripts accessing broad file hierarchies or restricted directories.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:PATH - PATH
>     - Mutable Elements
>       - FilePathDepth - Max depth of recursive access to tune noise vs anomaly
>       - UserContext - Helpful to exclude known scripts or automation accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1042-analytic-1042|AN1042 - Execution of file or directory discovery commands (e.g., 'ls', 'find') from terminal or script-based tooling, especially outside normal user workflows.]]
>     - Log Sources
>       - macos:unifiedlog - log collect --predicate
>       - fs:fsusage - Filesystem Call Monitoring
>     - Mutable Elements
>       - PredicateScope - Adjust macOS unified log filter to include/exclude system paths
>       - TimeWindow - Tune based on burst access patterns
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1043-analytic-1043|AN1043 - Execution of esxcli commands to enumerate datastore, configuration files, or directory structures by unauthorized or remote users.]]
>     - Log Sources
>       - esxi:shell - Shell Access/Command Execution
>       - esxi:hostd - vSphere File API Access
>     - Mutable Elements
>       - CLICommandPattern - Match on esxcli storage|filesystem commands
>       - AccessSource - Limit alerting to non-vCenter or remote IPs
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1046-analytic-1046|AN1046 - Monitor access to /proc/self/status where TracerPID field is queried, as this is a common technique for debugger detection. Detect processes that attempt to trigger exceptions i...]]
>     - Log Sources
>       - auditd:SYSCALL - open/read: Access to /proc/self/status with focus on TracerPID field
>     - Mutable Elements
>       - MonitoredPaths - Set of /proc paths to monitor for suspicious access
>       - SyscallThreshold - Rate of syscalls (open/read) used to detect repeated probing for debug artifacts
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1071-analytic-1071|AN1071 - Adversaries using bash scripts or tools to recursively enumerate user home directories, config files, or SSH keys.]]
>     - Log Sources
>       - auditd:SYSCALL - open
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - TimeWindow - Time span to correlate multiple file access events indicative of scripted or bulk access.
>       - ScriptToolName - List of tools (e.g., `find`, `grep`, `tar`, `scp`) that may be benign but are context-sensitive.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1072-analytic-1072|AN1072 - Adversary use of bash/zsh or AppleScript to locate files and exfil targets like user keychains or documents.]]
>     - Log Sources
>       - macos:unifiedlog - process:spawn
>       - fs:fsusage - read/write
>     - Mutable Elements
>       - UserContext - Useful for excluding known admin or scheduled jobs.
>       - TargetVolume - Focus monitoring on removable drives or external paths.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1074-analytic-1074|AN1074 - Adversaries accessing datastore or configuration files via `vim-cmd`, `esxcli`, or SCP to extract logs, VMs, or host configurations.]]
>     - Log Sources
>       - esxis:vmkernel - Datastore Access
>       - esxi:hostd - Command Execution
>     - Mutable Elements
>       - AccessPathRegex - Regex for filtering targeted VM paths or files like *.vmdk, *.vmx.
>       - InteractiveShellUsage - Tune to distinguish between interactive and script-driven data access.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1085-analytic-1085|AN1085 - A process outside of interactive shell context reads ~/.bash_history directly (e.g., using cat, less, grep), often shortly after privilege escalation or user switch (su/sudo). T...]]
>     - Log Sources
>       - auditd:SYSCALL - open/read access to ~/.bash_history
>       - auditd:EXECVE - cat|less|grep accessing .bash_history from a non-shell process
>       - auditd:SYSCALL - write or create file after .bash_history access
>     - Mutable Elements
>       - UserContext - Filter by users with elevated privileges or service accounts
>       - TimeWindow - Correlate access to .bash_history within X seconds of user switch or privilege escalation
>       - ProcessNamePatterns - Add/remove CLI utilities used to read bash history
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN1112-analytic-1112|AN1112 - Detects suspicious access to macOS Keychain files and APIs. Observes processes invoking the 'security' utility or accessing Keychain databases directly, correlates these with ab...]]
>     - Log Sources
>       - macos:unifiedlog - execution of security or osascript
>       - macos:unifiedlog - access or unlock attempt to keychain database
>       - macos:unifiedlog - read access to ~/Library/Keychains/login.keychain-db
>     - Mutable Elements
>       - AllowedApplications - Whitelist of applications (e.g., Safari, Mail) normally permitted to access Keychain
>       - AlertThreshold - Number of failed keychain unlock attempts before raising an alert
>       - ParentProcessContext - Legitimate parent-child process relationships for security tool invocations
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1146-analytic-1146|AN1146 - Unusual access or copying of files from mounted network drives (e.g., NFS, CIFS/SMB) by user shells or scripts followed by large data transfer.]]
>     - Log Sources
>       - auditd:SYSCALL - open,read
>       - linux:syslog - mount/umount or file copy logs
>     - Mutable Elements
>       - MountPoint - Organization-specific share mount paths may vary (/mnt/share1, /srv/data etc.)
>       - UID - May need to scope to service accounts or user ID patterns specific to enterprise policy.
>     - Data Components
>       - [[kb/mitre/data-components/DC0054-drive-access|Drive Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1147-analytic-1147|AN1147 - Detection of file access from mounted SMB shares followed by copy or exfil commands from Terminal or script interpreter processes.]]
>     - Log Sources
>       - macos:unifiedlog - filesystem and process events
>       - fs:fsusage - open/read/mount operations
>     - Mutable Elements
>       - ProcessPath - Script interpreters may vary (e.g., zsh, bash, python, osascript).
>       - SharePath - Network drive mount points may differ across enterprises.
>     - Data Components
>       - [[kb/mitre/data-components/DC0054-drive-access|Drive Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1154-analytic-1154|AN1154 - Reading of sensitive files like .bash_history, /etc/shadow, or private key directories by unauthorized users or unusual processes.]]
>     - Log Sources
>       - auditd:SYSCALL - open/read system calls to ~/.bash_history or /etc/shadow
>       - auditd:SYSCALL - execution of tools like cat, grep, or awk on credential files
>     - Mutable Elements
>       - SensitivePaths - Paths to credential files such as /etc/shadow or ~/.bash_history
>       - UserContext - Whether the process runs under a privileged or non-interactive session
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1155-analytic-1155|AN1155 - Unusual access to ~/Library/Keychains, ~/.bash_history, or Terminal command history by unauthorized processes or users.]]
>     - Log Sources
>       - macos:unifiedlog - read access to ~/Library/Keychains or history files by terminal processes
>       - macos:unifiedlog - execution of 'security', 'cat', or 'grep' commands accessing credential storage
>     - Mutable Elements
>       - ProcessName - Tool or command used to query credentials (e.g., security, grep)
>       - TargetPath - Credential file paths (e.g., ~/Library/Keychains)
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1158-analytic-1158|AN1158 - Access to container image layers or mounted secrets (e.g., Docker secrets) by processes not tied to entrypoint or orchestration context.]]
>     - Log Sources
>       - auditd:SYSCALL - read of /run/secrets or docker volumes by non-entrypoint process
>       - containerd:Events - unusual process spawned from container image context
>     - Mutable Elements
>       - EntrypointAllowlist - Container entrypoints that are permitted to read secrets
>       - VolumeMountPath - Paths to credentials/secrets inside container images
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1163-analytic-1163|AN1163 - Access of mounted cloud shares or document repositories via browser, terminal, or Finder by users not typically interacting with those resources. Includes script-based enumerati...]]
>     - Log Sources
>       - macos:unifiedlog - access to /Volumes/SharePoint or network mount
>       - macos:osquery - curl, python scripts, rsync with internal share URLs
>     - Mutable Elements
>       - AccessedMountPath - Paths to sensitive volumes may differ based on org setup.
>       - UserGroup - Expected user groups that typically access shared data.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1183-analytic-1183|AN1183 - Access to shell history or GUI input state (xdotool, xinput) for presence validation prior to payload execution.]]
>     - Log Sources
>       - auditd:SYSCALL - Reads of ~/.bash_history, ~/.mozilla, or access to /dev/input
>       - auditd:SYSCALL - Execution of xev, xdotool, or input activity emulators
>     - Mutable Elements
>       - ArtifactCountThreshold - Number of distinct user files accessed before trigger
>       - KnownToolSignatures - Suppress expected automation tools
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1184-analytic-1184|AN1184 - API usage or filesystem access revealing user state or browser artifacts (e.g., Safari bookmarks, CGEventState).]]
>     - Log Sources
>       - macos:unifiedlog - Execution of input detection APIs (e.g., CGEventSourceKeyState)
>       - macos:unifiedlog - Access to ~/Library/Safari/Bookmarks.plist or recent files
>     - Mutable Elements
>       - TimeWindow - Temporal correlation between login and file access
>       - UserContext - Exclude expected UI activity from login agents
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN1199-analytic-1199|AN1199 - Detects access to known password store files (e.g., /etc/shadow, GNOME Keyring, KWallet, browser credential databases). Monitors anomalous process read attempts and suspicious A...]]
>     - Log Sources
>       - auditd:SYSCALL - open/read
>       - auditd:EXECVE - execve
>     - Mutable Elements
>       - MonitoredFiles - Paths to password storage files (e.g., /etc/shadow, ~/.local/share/keyrings/)
>       - SuspiciousCommands - Process or command-line keywords that indicate password extraction attempts
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1200-analytic-1200|AN1200 - Monitors Keychain database access and suspicious invocations of security and osascript utilities. Correlates process execution with attempts to dump or unlock Keychain data.]]
>     - Log Sources
>       - macos:unifiedlog - access to keychain database
>       - macos:unifiedlog - execution of security or osascript
>     - Mutable Elements
>       - AllowedApplications - Whitelist of legitimate processes accessing the Keychain
>       - AlertThreshold - Number of failed access attempts before raising an alert
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1234-analytic-1234|AN1234 - Adversaries attempt to read sensitive files such as /etc/passwd and /etc/shadow for credential dumping. This may involve access to the files directly via command-line utilities...]]
>     - Log Sources
>       - auditd:SYSCALL - open, read
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - exe - Executable name used to access credentials (e.g., cat, cp, awk); can vary across environments
>       - user - User context under which the access occurs; typically root, but can be non-standard in attacks
>       - PATH - Target file paths (e.g., /etc/passwd, /etc/shadow); may vary in containerized or customized systems
>       - TimeWindow - Time correlation threshold for chaining access and execution events
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1281-analytic-1281|AN1281 - File access to NetworkManager connection configs and attempts to read PSK credentials from `/etc/NetworkManager/system-connections/*`.]]
>     - Log Sources
>       - auditd:PATH - file read
>       - auditd:EXECVE - execve
>     - Mutable Elements
>       - FilenamePattern - Filter for filenames like *.nmconnection or profiles containing SSID names
>       - UserContext - Distinguish between root/admin script usage vs. non-privileged terminal access
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1306-analytic-1306|AN1306 - Linux environmental keying behavioral chain: (1) System information gathering through native commands (uname, hostname, id, whoami, ifconfig/ip) and file system enumeration, (2)...]]
>     - Log Sources
>       - auditd:SYSCALL - execve syscalls for discovery commands (uname, hostname, id, whoami, ps, netstat, mount) with command-line parameter analysis
>       - linux:syslog - kernel messages related to cryptographic operations, module loading, and filesystem access patterns
>       - linux:osquery - process_events
>     - Mutable Elements
>       - DiscoveryCommandSequenceThreshold - Number of distinct discovery commands within time window to trigger detection - adjust based on normal system administration patterns in environment
>       - ProcessAncestryDepth - Depth of process parent-child relationships to analyze for discovery activity clustering - balance between detection efficacy and performance
>       - CryptographicLibraryIndicators - Shared libraries and system calls indicating cryptographic operations (libcrypto, libssl, openssl) - customize based on environment-specific crypto tools
>       - TargetSpecificFilesystems - Organization-specific mount points, network filesystems, or device paths that adversaries might validate against
>       - AuthorizedDiscoveryUsers - User accounts and service accounts authorized for extensive system discovery operations - maintain for false positive reduction
>       - NetworkConfigurationBaseline - Normal network interface configurations and routing tables to identify anomalous network discovery patterns
>       - ContainerContextIdentifiers - Container runtime identifiers and namespace patterns to detect environmental assessment targeting container environments
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1307-analytic-1307|AN1307 - macOS environmental keying behavioral chain: (1) System information discovery through native utilities (system_profiler, sw_vers, hostname, dscl) and Security framework queries,...]]
>     - Log Sources
>       - macos:unifiedlog - process execution events for discovery utilities (system_profiler, sw_vers, dscl, networksetup) with command-line parameter analysis
>       - macos:unifiedlog - Security framework operations including keychain access, cryptographic operations, and certificate validation
>       - fs:fsevents - file system events indicating access to system configuration files and environmental information sources
>     - Mutable Elements
>       - SystemProfilerDataTypes - Specific system_profiler data types that adversaries commonly target (SPHardwareDataType, SPSoftwareDataType, SPNetworkDataType) - customize based on threat intelligence
>       - SecurityFrameworkOperationPatterns - Security.framework and CommonCrypto API usage patterns indicating cryptographic operations for environmental keying
>       - UnifiedLogRetentionWindow - Time window for correlating discovery activities with subsequent cryptographic operations - balance between detection coverage and log volume
>       - ApplicationBundleValidationPaths - Specific application bundle paths and identifiers that might be subject to environmental validation
>       - NetworkConfigurationIdentifiers - Organization-specific network configurations, WiFi SSIDs, and network services that adversaries might validate against
>       - MacOSVersionBaseline - Expected macOS versions and configurations in environment to identify version-specific environmental targeting
>       - FSEventsFilteringCriteria - File system event filtering criteria to focus on security-relevant file access patterns while managing event volume
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1310-analytic-1310|AN1310 - Detects file access to mbox/maildir files in conjunction with curl/wget/postfix execution, or anomalous shell scripts harvesting user mail directories.]]
>     - Log Sources
>       - auditd:SYSCALL - open
>       - linux:syslog - postfix/smtpd
>       - linux:osquery - process_events
>     - Mutable Elements
>       - WatchedMailDirs - Specify user mail directories (/var/mail, ~/Maildir)
>       - ProcessNameList - Tune based on local mail clients or curl usage in environment
>       - TimeWindow - Define how close together access and exfil events must occur
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1311-analytic-1311|AN1311 - Monitors Mail.app database or maildir file access, automation via AppleScript, and abnormal mail rule creation using scripting or UI automation frameworks.]]
>     - Log Sources
>       - macos:unifiedlog - Mail or AppleScript subsystem
>       - macos:endpointsecurity - es_event_open, es_event_exec
>     - Mutable Elements
>       - ScriptProcessNameList - Script interpreters or automation tools (osascript, Automator, etc.)
>       - WatchedMailFiles - Mail.app SQLite DB or .emlx directory
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1315-analytic-1315|AN1315 - Cause→effect chain: (1) User app/browser/archiver logs an open/click or abnormal exit, (2) new executable/script/archive extracted into $HOME/Downloads, /tmp, or ~/.cache, (3) p...]]
>     - Log Sources
>       - linux:syslog - opened document|clicked link|segfault|abnormal termination|sandbox
>       - auditd:SYSCALL - open
>       - auditd:SYSCALL - creat
>       - auditd:SYSCALL - rename,chmod
>       - auditd:SYSCALL - execve
>       - NSM:Flow - new outbound connection from browser/office lineage
>     - Mutable Elements
>       - TimeWindow - 5–20 minute correlation window.
>       - UserPaths - $HOME/Downloads, /tmp, ~/.cache, ~/.config/autostart, ~/.local/share.
>       - HighRiskChildren - bash, sh, zsh, python*, perl, node, curl, wget, xdg-open, kde-open, gio open, unzip/tar extraction leading to exec.
>       - PkgUpdaters - Allow-list snap/flatpak/packagekit/apt workers to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1354-analytic-1354|AN1354 - Enumeration of USB and other peripheral hardware via udevadm, lshw, or /sys or /proc interfaces in proximity to collection or mounting behavior.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - open/read
>       - linux:osquery - hardware_events
>     - Mutable Elements
>       - ExecutableList - Set of binaries used for peripheral enumeration (e.g., 'lshw', 'lsusb', 'udevadm')
>       - UserContext - Tuning based on which users/scripts are authorized to query device state
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0054-drive-access|Drive Access]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1358-analytic-1358|AN1358 - Detects abuse of UNIX domain sockets, pipes, or message queues for unauthorized code execution. Correlates unexpected socket creation with suspicious binaries, abnormal shell pi...]]
>     - Log Sources
>       - auditd:SYSCALL - socket: Suspicious creation of AF_UNIX sockets outside expected daemons
>       - auditd:SYSCALL - open: Access to named pipes or FIFO in /tmp or /dev/shm by unexpected processes
>     - Mutable Elements
>       - SocketPathBaseline - Expected UNIX socket paths used by system services and applications.
>       - FIFOAccessPatterns - Legitimate processes expected to open pipes in shared directories.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1400-analytic-1400|AN1400 - Detects ptrace- or memfd-based process injection through audit logs capturing system calls (e.g., ptrace, mmap) targeting running processes along with suspicious file descriptor...]]
>     - Log Sources
>       - auditd:SYSCALL - ptrace, mmap, process_vm_writev
>       - auditd:SYSCALL - open
>       - linux:procfs - /proc/[pid]/maps, /proc/[pid]/mem
>     - Mutable Elements
>       - TargetPIDThreshold - Limit to sensitive or unexpected processes being targeted (e.g., sshd, init)
>       - TimeWindow - Correlate mmap or writev usage to process access within a short timeframe
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN1410-analytic-1410|AN1410 - Adversary mounts a USB device and begins enumerating, copying, or compressing files using scripting engines, cmd, or remote access tools.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:System - EventCode=2003
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - VolumeLabel - Can tune based on known removable device labels or whitelist
>       - TimeWindow - Controls timing between device mount and sensitive file access
>       - TargetFileType - Tune for sensitive file extensions (e.g., .docx, .pdf, .csv)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1411-analytic-1411|AN1411 - Adversary mounts external drive to /media or /mnt then accesses or copies targeted data via shell, cp, or tar.]]
>     - Log Sources
>       - auditd:SYSCALL - open, read, mount
>       - journald:systemd - udisks2 or udevd logs
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - MountPathRegex - Filter for unexpected or user-defined mount locations (e.g., /media/usb*)
>       - AccessMask - Tune based on read/write access types seen during collection
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1412-analytic-1412|AN1412 - Adversary attaches USB drive and accesses sensitive files using Finder, cp, or bash scripts.]]
>     - Log Sources
>       - macos:unifiedlog - log stream --predicate 'eventMessage contains "USBMSC"'
>       - fs:fsusage - file reads/writes from /Volumes/
>       - macos:osquery - process_events
>     - Mutable Elements
>       - VolumePath - Tune by filtering removable media mounted under /Volumes
>       - UserContext - Correlate activity to admin or service accounts for priority
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1413-analytic-1413|AN1413 - Detects non-browser processes that establish encrypted outbound connections (e.g., TLS/SSL) to unfamiliar or atypical destinations for the host/user, following a data staging or...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - NSM:Flow - ssl.log - Certificate Analysis
>     - Mutable Elements
>       - TimeWindow - Correlates file access, encryption, and network transmission within a timeframe (e.g., 5 minutes).
>       - CertificateIssuerDenylist - Blocks or flags untrusted certificate authorities in SSL/TLS handshakes.
>       - BinaryAllowlist - Whitelist for known-good applications allowed to use encrypted outbound traffic.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1414-analytic-1414|AN1414 - Detects staged file access (e.g., archive or obfuscation), followed by an encrypted outbound connection (TLS/HTTPS) from unusual processes such as curl/wget, Python scripts, or...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - connect
>       - NSM:Flow - ssl.log, conn.log
>       - auditd:SYSCALL - open, read
>     - Mutable Elements
>       - ConnectionDestinationScope - Restrict outbound connections to non-corporate domains or IPs.
>       - FileAccessExtensionList - List of extensions considered sensitive or exfil-worthy (e.g., .zip, .db, .xlsx).
>       - SSLClientProcessBaseline - Define normal encrypted-traffic-capable binaries.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1415-analytic-1415|AN1415 - Detects abnormal encrypted network connections (via TLS/HTTPS) initiated by non-browser binaries, particularly after sensitive file access or compression events.]]
>     - Log Sources
>       - macos:osquery - socket_events
>       - macos:osquery - process_events
>       - macos:unifiedlog - log stream - file provider subsystem
>       - NSM:Flow - ssl.log, x509.log
>     - Mutable Elements
>       - OutboundTrafficVolumeThreshold - Trigger detection for large amounts of outbound encrypted data.
>       - FileSensitivityContext - Tagging and prioritizing high-value directories/files in detection logic.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1423-analytic-1423|AN1423 - Access and retrieval of container service account tokens followed by unauthorized API requests using those tokens to interact with the Kubernetes API server or internal services.]]
>     - Log Sources
>       - kubernetes:audit - GET or LIST requests to /var/run/secrets/kubernetes.io/serviceaccount/ followed by access to the Kubernetes API server
>     - Mutable Elements
>       - TimeWindow - Adjust based on how quickly tokens are expected to be used post-access
>       - UserContext - Tuning for known service accounts that legitimately access the API
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1444-analytic-1444|AN1444 - Detects suspicious access to SSSD secrets database and Kerberos key material indicating ticket theft or replay attempts. Correlates anomalous file access with unusual Kerberos s...]]
>     - Log Sources
>       - auditd:SYSCALL - Access to /var/lib/sss/secrets/secrets.ldb or .secrets.mkey
>       - linux:syslog - Unusual kinit or klist activity
>     - Mutable Elements
>       - SecretsAccessThreshold - Alert threshold for frequency of access to Kerberos secrets files.
>       - UnusualServiceAccounts - Baseline accounts normally performing Kerberos requests; anomalies flagged.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0084-active-directory-credential-request|Active Directory Credential Request]]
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
>   - [[kb/mitre/analytics/AN1494-analytic-1494|AN1494 - Detects adversary behavior where a process enumerates and modifies another process's memory using /proc/[pid]/maps and /proc/[pid]/mem files. This includes identifying gadgets v...]]
>     - Log Sources
>       - auditd:SYSCALL - open/write to /proc/*/mem or /proc/*/maps
>       - auditd:SYSCALL - execve of dd or sed targeting /proc/*/mem
>       - linux:osquery - /proc/*/maps access
>     - Mutable Elements
>       - TargetProcNameRegex - Regex list of high-value processes attackers may inject into, such as `sshd`, `nginx`, or `sleep`
>       - TimeWindowBetweenMapAccessAndMemWrite - Time span (e.g., <15s) between map read and memory write that may indicate enumeration-to-injection
>       - InvokerBinaryAllowlist - Allowlist of processes allowed to access /proc/[pid]/mem (e.g., gdb, strace)
>       - FileWriteThreshold - Alert if written bytes to /proc/[pid]/mem exceed a suspicious threshold (e.g., >4096 bytes)
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1512-analytic-1512|AN1512 - Processes (tar, curl, python scripts) accessing large file sets and initiating outbound HTTPS POST requests with payload sizes inconsistent with baseline activity. Defender pers...]]
>     - Log Sources
>       - auditd:EXECVE - curl or wget with POST/PUT options
>       - auditd:SYSCALL - open/read of sensitive directories (/etc, /home/*)
>       - NSM:Flow - sustained outbound HTTPS sessions with high data volume
>     - Mutable Elements
>       - MonitoredTools - Suspicious command-line utilities used for exfiltration (curl, wget, python).
>       - DataVolumeThreshold - Bytes transferred threshold per session to flag unusual uploads.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1513-analytic-1513|AN1513 - Office apps or scripts writing files followed by xattr manipulation (to evade quarantine) and subsequent HTTPS uploads. Defender perspective: anomalous file modification + outbo...]]
>     - Log Sources
>       - macos:unifiedlog - execution of Office binaries with network activity
>       - macos:unifiedlog - read/write of user documents prior to upload
>       - macos:unifiedlog - outbound TLS connections to cloud storage providers
>     - Mutable Elements
>       - WatchedApplications - Applications not expected to perform bulk data transfers (Office apps, Preview).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1515-analytic-1515|AN1515 - ESXi guest OS or management interface processes establishing unexpected external HTTPS connections. Defender perspective: monitor vmx or hostd processes making outbound web requ...]]
>     - Log Sources
>       - esxi:vmkernel - network session initiation with external HTTPS services
>       - esxi:hostd - file copy or datastore upload via HTTPS
>     - Mutable Elements
>       - DatastoreTransferThreshold - Threshold for outbound transfers from ESXi datastores.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1517-analytic-1517|AN1517 - User or script-based access to ~/.ssh or other directories containing private keys followed by unusual shell activity or network connections.]]
>     - Log Sources
>       - auditd:SYSCALL - openat
>       - auditd:EXECVE - execve
>     - Mutable Elements
>       - FilePathRegex - Directory/file path regex for ~/.ssh, *.pem, *.key, *.p12
>       - CommandLineMatch - Script or user agent seen accessing keys (e.g., cat ~/.ssh/id_rsa, tar ~/.gnupg)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1518-analytic-1518|AN1518 - Access to user private key directories (e.g., /Users/*/.ssh) via Terminal, scripting engines, or non-default processes.]]
>     - Log Sources
>       - macos:unifiedlog - open/read access to private key files (id_rsa, *.pem, *.p12)
>       - macos:unifiedlog - launch of bash/zsh/python/osascript targeting key file locations
>     - Mutable Elements
>       - ProcessName - Processes reading key files (osascript, python, bash, etc.)
>       - FileAccessPath - Private key and certificate paths like /Users/*/.ssh, /Library/Keychains/
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1528-analytic-1528|AN1528 - Detects the creation or execution of padded binary files (e.g., large size but minimal legitimate content) followed by process execution or lateral movement from the host.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - FileSizeThresholdMB - Threshold size in MB to determine suspicious padding
>       - TimeWindow - Correlation time window between file creation and execution
>       - UserContext - Scope the detection to suspicious or non-standard user accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1529-analytic-1529|AN1529 - Detects abnormal creation of binary files with significant size that are subsequently executed or accessed by non-standard users.]]
>     - Log Sources
>       - auditd:SYSCALL - open
>       - auditd:SYSCALL - execve
>       - linux:osquery - file_events
>     - Mutable Elements
>       - FileSizeThresholdMB - Defines how large a file must be to consider it padded
>       - UserContext - Target abnormal user behavior outside of expected automation
>       - TimeWindow - Time window for correlating file creation and execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1532-analytic-1532|AN1532 - Use of hcitool, bluetoothctl, or rfcomm to initialize Bluetooth connection paired with recent file reads by the same user or session.]]
>     - Log Sources
>       - auditd:SYSCALL - None
>       - linux:syslog - None
>       - linux:osquery - None
>     - Mutable Elements
>       - BluetoothUtility - List of CLI tools to monitor (e.g., hcitool, rfcomm, obexftp).
>       - SessionWindow - Amount of time after interface config a file must be accessed to be linked.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1533-analytic-1533|AN1533 - Observation of `blueutil`/`networksetup` commands or low-level APIs toggling Bluetooth or initiating transfers, especially if paired with recent large file read activity by non-...]]
>     - Log Sources
>       - macos:unifiedlog - None
>       - macos:osquery - None
>       - macos:osquery - None
>     - Mutable Elements
>       - ProcessContext - Limit to background processes or scripts with no GUI interaction.
>       - PayloadType - Focus on specific sensitive file types (e.g., zip, docx, keychain db).
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1552-analytic-1552|AN1552 - Linux environmental validation behavioral chain: (1) Intensive system enumeration through command execution (uname, hostname, ifconfig, lsblk, mount), (2) File system reconnaiss...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - open
>       - auditd:SYSCALL - openat,connect -k discovery
>       - auditd:PROCTITLE - command-line execution patterns for system discovery utilities (uname, hostname, ifconfig, netstat, lsof, ps, mount)
>       - linux:syslog - authentication and authorization events during environmental validation phase
>     - Mutable Elements
>       - SystemDiscoveryCommandList - Linux commands commonly used for system reconnaissance - customize based on environment-specific discovery patterns
>       - ReconnaissanceBurstThreshold - Number of discovery commands within time window indicating reconnaissance burst - tune based on legitimate administrative activity
>       - EnvironmentalCheckPatterns - File paths and system properties commonly validated by environmental keying - adapt to organizational infrastructure
>       - NetworkDiscoveryBaseline - Normal network discovery activity patterns to distinguish from malicious reconnaissance
>       - ConditionalExecutionIndicators - Script patterns and conditional logic indicating environment-based execution decisions
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1553-analytic-1553|AN1553 - macOS environmental validation behavioral chain: (1) System profiling through system_profiler, sysctl, and hardware discovery commands, (2) Network interface and configuration e...]]
>     - Log Sources
>       - macos:unifiedlog - process execution events for system discovery utilities (system_profiler, sysctl, networksetup, ioreg) with parameter analysis
>       - fs:fileevents - File system access events with kFSEventStreamEventFlagItemRemoved, kFSEventStreamEventFlagItemRenamed flags for environmental artifact collection (/System/Library, /usr/sbin, plist files)
>     - Mutable Elements
>       - MacOSDiscoveryTools - macOS-specific system discovery utilities commonly used for environmental validation
>       - SecurityFeatureEnumeration - Security features and configurations typically validated by macOS execution guardrails
>       - HardwareFingerprintBaseline - Normal hardware discovery patterns to distinguish from environmental validation attempts
>       - SIPBypassIndicators - Patterns indicating attempts to validate or bypass System Integrity Protection
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1571-analytic-1571|AN1571 - Unusual processes (e.g., powershell.exe, excel.exe) accessing large local files and subsequently initiating HTTPS POST requests to domains associated with cloud storage services...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - CloudStorageDomains - List of monitored domains for cloud services (dropbox.com, drive.google.com, onedrive.live.com).
>       - ExfilVolumeThreshold - Data volume threshold (e.g., >10MB in single session) used to flag abnormal transfers.
>       - UserContext - User accounts permitted to use sanctioned cloud services versus unexpected accounts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1572-analytic-1572|AN1572 - Processes such as curl, wget, rclone, or custom scripts executing uploads to cloud storage endpoints. Defender perspective: detect chained events where tar/gzip is executed to c...]]
>     - Log Sources
>       - auditd:EXECVE - curl -T, rclone copy
>       - auditd:SYSCALL - read/open of sensitive file directories
>       - NSM:Flow - large HTTPS outbound uploads
>     - Mutable Elements
>       - AllowedTools - Known tools used legitimately for backups (rclone, gsutil). Deviations raise suspicion.
>       - WorkHours - Baseline normal data transfer hours to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1573-analytic-1573|AN1573 - Applications or scripts invoking cloud storage APIs (Dropbox sync, iCloud, Google Drive client) in unexpected contexts. Defender perspective: detect sensitive file reads by non-...]]
>     - Log Sources
>       - macos:unifiedlog - execution of curl, rclone, or Office apps invoking network sessions
>       - macos:unifiedlog - file read of sensitive directories
>       - macos:unifiedlog - outbound HTTPS connections to cloud storage APIs
>     - Mutable Elements
>       - WatchedApps - Track processes that normally should not upload data (e.g., Preview, Calculator).
>       - EntropyThreshold - High-entropy file uploads may indicate encrypted payloads designed for exfiltration.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1574-analytic-1574|AN1574 - Unusual ESXi processes (vmx, hostd) reading datastore files and generating outbound HTTPS traffic toward external cloud storage endpoints. Defender perspective: anomalous datast...]]
>     - Log Sources
>       - esxi:hostd - datastore file access
>       - esxi:vmkernel - network flows to external cloud services
>     - Mutable Elements
>       - DatastoreTransferThreshold - Threshold for outbound data exfiltration from ESXi datastore files.
>       - ApprovedStorageServices - Whitelist of sanctioned storage providers used by admins for backup operations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1585-analytic-1585|AN1585 - Execution of built-in or AppleScript-based system enumeration via `arp`, `netstat`, `ping`, and discovery of `/etc/hosts` contents.]]
>     - Log Sources
>       - macos:unifiedlog - process
>       - macos:osquery - file_events
>     - Mutable Elements
>       - ExecutionUser - Limit detection to suspicious users or automation contexts
>       - CommandSignature - Adapt for expected enumeration tooling used in IT
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1596-analytic-1596|AN1596 - Detect attempts to enumerate kernel modules through lsmod, modinfo, or inspection of /proc/modules and /dev entries. Focus on unusual execution contexts such as unprivileged use...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of lsmod, modinfo, or cat /proc/modules
>       - auditd:FS - read: File access to /proc/modules or /sys/module/
>     - Mutable Elements
>       - KnownAdminUsers - Limit detection noise by filtering expected kernel module inspection by root or system maintenance scripts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1597-analytic-1597|AN1597 - Detect loading or inspection of kernel extensions (kextstat, kextfind) and file access to /System/Library/Extensions/. Monitor unexpected usage of these utilities by non-adminis...]]
>     - Log Sources
>       - macos:unifiedlog - exec: Execution of kextstat, kextfind, or ioreg targeting driver information
>       - macos:unifiedlog - read: File access to /System/Library/Extensions/ or related kernel extension paths
>     - Mutable Elements
>       - AllowedMaintenanceTasks - Tune detection by excluding expected system diagnostic or patch-related invocations of kext utilities.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1613-analytic-1613|AN1613 - Enumeration of users and groups through suspicious shell commands or unauthorized access to /etc/passwd or /etc/shadow.]]
>     - Log Sources
>       - auditd:SYSCALL - PATH
>       - linux:Sysmon - EventCode=1
>     - Mutable Elements
>       - AccessedFile - Tune based on file paths such as '/etc/passwd', '/etc/group', '/etc/shadow'.
>       - ParentProcessName - Filter known admin processes to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN2036-analytic-2036|AN2036 - Detects user-authorized execution of downloaded content or scripts after communication prompts, including browser downloads followed by osascript, shell, or installer execution...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of osascript, sh, bash, zsh, installer, open
>       - NSM:Connections - Outbound connection after script or installer launch
>       - macos:unifiedlog - Recent download opened or executed
>     - Mutable Elements
>       - DownloadToExecutionWindow - Time between download and launch
>       - InstallerParentAllowlist - Legitimate software deployment parents
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN2065-analytic-2065|AN2065 - Detection identifies execution of scripts or applications containing invisible Unicode payloads reconstructed at runtime, correlated with abnormal AppleScript, JavaScript for Au...]]
>     - Log Sources
>       - NSM:Flow - log entries indicating network connection initiation on macOS
>       - macos:unifiedlog - Execution of osascript, sh, bash, zsh, installer, open
>       - macOS:unifiedlog - looking for file access to scripts with abnormal encoding patterns
>     - Mutable Elements
>       - ExecutionContext - Use of abnormal AppleScript or JavaScript functions (such as eval()) not typically expected
>       - UnicodeCharacterSet - Specific unicode ranges monitored (zero-width, PUA, bidi) 
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - macOS:unifiedlog - looking for file access to scripts with abnormal encoding patterns
> - android:logcat - READ or COPY operations where path matches external/shared locations of other apps (e.g., /storage/emulated/0/Android/data/<otherpkg>/files/, /storage/emulated/0/Download/<app>/*)
> - android:logcat - KeyChain/AndroidKeyStore read of token alias
> - android:logcat - READ/LIST/STAT of /sdcard|/storage/emulated/0|/Android/media|/Documents with >N distinct paths in TimeWindow
> - auditd:FILE - /home/*/.mozilla/firefox/*/logins.json OR /home/*/.config/google-chrome/*/Login Data
> - auditd:FILE - /proc/*/mem read attempt
> - auditd:FS - read: File access to /proc/modules or /sys/module/
> - auditd:PATH - Read access to known backup software configuration files (e.g., /etc/rsnapshot.conf, /opt/veeam/config.ini)
> - auditd:PATH - open: Access to sensitive log files (/var/log/auth.log, /var/log/secure, /var/log/syslog)
> - auditd:PATH - PATH
> - auditd:PATH - file read
> - auditd:SYSCALL - open, read, or stat of browser config files
> - auditd:SYSCALL - open: File access attempt on /tmp/krb5cc_* or /tmp/krb5.ccache
> - auditd:SYSCALL - openat
> - auditd:SYSCALL - open
> - auditd:SYSCALL - open, read
> - auditd:SYSCALL - open, flock, fcntl, unlink
> - auditd:SYSCALL - read/open of sensitive files
> - auditd:SYSCALL - Unusual processes accessing or modifying cookie databases
> - auditd:SYSCALL - PATH records referencing /dev/video*
> - auditd:SYSCALL - open, read: /etc/ssl/, /etc/pki/, ~/.pki/nssdb/
> - auditd:SYSCALL - Processes reading credential or token cache files
> - auditd:SYSCALL - read/open of sensitive file directories
> - auditd:SYSCALL - open/read of sensitive config or secret files
> - auditd:SYSCALL - open/read of sensitive directories
> - auditd:SYSCALL - open/read: Access to /proc/self/status with focus on TracerPID field
> - auditd:SYSCALL - open/read access to ~/.bash_history
> - auditd:SYSCALL - open,read
> - auditd:SYSCALL - open/read system calls to ~/.bash_history or /etc/shadow
> - auditd:SYSCALL - read of /run/secrets or docker volumes by non-entrypoint process
> - auditd:SYSCALL - Reads of ~/.bash_history, ~/.mozilla, or access to /dev/input
> - auditd:SYSCALL - open/read
> - auditd:SYSCALL - open: Access to named pipes or FIFO in /tmp or /dev/shm by unexpected processes
> - auditd:SYSCALL - open or read to browser cookie storage
> - auditd:SYSCALL - open, read, mount
> - auditd:SYSCALL - file
> - auditd:SYSCALL - Access to /var/lib/sss/secrets/secrets.ldb or .secrets.mkey
> - auditd:SYSCALL - open/read of sensitive directories (/etc, /home/*)
> - auditd:SYSCALL - PATH
> - auditd:SYSCALL - open/read on ~/.local/share/keepassxc/* OR ~/.password-store/*
> - auditd:SYSCALL - attempts to read /proc/* entries at scale (openat/getdents64/readlink) or access denied for /proc traversal; correlate to app UID
> - azure:activity - CollectGuestLogs: Unexpected collection of guest logs by Azure VM Agent outside normal maintenance windows
> - CloudTrail:GetObject - sensitive credential files in buckets or local image storage
> - desktop:file_manager - nautilus, dolphin, or gvfs logs
> - ebpf:syscalls - container_file_activity
> - ebpf:syscalls - open/read on secret mount paths
> - esxi:hostd - datastore file access
> - esxi:hostd - read: Access to sensitive log files by non-admin users
> - esxi:hostd - datastore/log file access
> - esxi:hostd - vSphere File API Access
> - esxi:hostd - file copy or datastore upload via HTTPS
> - esxi:syslog - guest OS outbound transfer logs
> - esxi:vmkernel - VMFS access logs
> - esxis:vmkernel - Datastore Access
> - File - None
> - fs:fileevents - File system access events with kFSEventStreamEventFlagItemRemoved, kFSEventStreamEventFlagItemRenamed flags for environmental artifact collection (/System/Library, /usr/sbin, plist files)
> - fs:fsevents - file system events indicating access to system configuration files and environmental information sources
> - fs:fsusage - file
> - fs:fsusage - File Access Monitor
> - fs:fsusage - Disk Activity Tracing
> - fs:fsusage - filesystem activity
> - fs:fsusage - Filesystem Call Monitoring
> - fs:fsusage - read/write
> - fs:fsusage - file open for known browser cookie paths
> - fs:fsusage - file reads/writes from /Volumes/
> - fs:quarantine - /var/log/quarantine.log
> - gcp:audit - Write operations to storage
> - iOS:unifiedlog - READ operations from App Group containers (/var/mobile/Containers/Shared/AppGroup/...) or Files/Photos provider mountpoints, especially when group not owned by bundle
> - iOS:unifiedlog - readdir/stat/read of /private/var/mobile/Containers/Shared/AppGroup|/Library/Mobile Documents|/On\\ My\\ iPhone with >N distinct paths in TimeWindow
> - kubernetes:audit - GET or LIST requests to /var/run/secrets/kubernetes.io/serviceaccount/ followed by access to the Kubernetes API server
> - linux:osquery - /proc/*/maps access
> - linux:osquery - None
> - linux:syslog - auth.log or custom tool logs
> - linux:syslog - /var/log/syslog
> - linux:syslog - kernel messages related to cryptographic operations, module loading, and filesystem access patterns
> - m365:unified - FileAccessed, MailboxAccessed
> - m365:unified - Bulk downloads or API extractions from Microsoft-hosted data repositories (e.g., Dynamics 365)
> - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_OPEN: Open of .dylib/.so in user-writable locations
> - macos:endpointsecurity - open: Process opens AppleCamera/IOUSB device nodes or AVFoundation frameworks
> - macos:endpointsecurity - open or read syscall to ~/.bash_history
> - macos:endpointsecurity - es_event_open, es_event_exec
> - macos:keychain - Access to Keychain DB or system.keychain
> - macos:keychain - ~/Library/Keychains, /Library/Keychains
> - macos:osquery - file_events
> - macos:osquery - None
> - macos:unifiedlog - Access to ~/Library/*/Safari or Chrome directories by non-browser processes
> - macos:unifiedlog - file events
> - macos:unifiedlog - Kerberos framework calls to API:{uuid} cache outside normal process lineage
> - macos:unifiedlog - ~/Library/Application Support/Google/Chrome/*/Login Data OR ~/Library/Application Support/Firefox/*/logins.json
> - macos:unifiedlog - Read access to Time Machine plist files or CCC configurations in ~/Library/Preferences/
> - macos:unifiedlog - log stream - file subsystem
> - macos:unifiedlog - file read of sensitive directories
> - macos:unifiedlog - Abnormal process access to Safari or Chrome cookie storage
> - macos:unifiedlog - open: Access to /var/log/system.log or related security event logs
> - macos:unifiedlog - open/read of *.plist or .env files
> - macos:unifiedlog - read of user document directories
> - macos:unifiedlog - read access to ~/Library/Keychains/login.keychain-db
> - macos:unifiedlog - filesystem and process events
> - macos:unifiedlog - read access to ~/Library/Keychains or history files by terminal processes
> - macos:unifiedlog - access to /Volumes/SharePoint or network mount
> - macos:unifiedlog - Access to ~/Library/Safari/Bookmarks.plist or recent files
> - macos:unifiedlog - access to keychain database
> - macos:unifiedlog - log stream - file provider subsystem
> - macos:unifiedlog - read/write of user documents prior to upload
> - macos:unifiedlog - open/read access to private key files (id_rsa, *.pem, *.p12)
> - macos:unifiedlog - read: File access to /System/Library/Extensions/ or related kernel extension paths
> - macos:unifiedlog - *.opvault OR *.ldb OR *.kdbx
> - macos:unifiedlog - Recent download opened or executed
> - MobileEDR:telemetry - Application reads multiple local container files, browser-history artifacts, messaging artifacts, or local records in rapid sequence during the collection phase
> - MobileEDR:telemetry - Application performs burst reads across local system paths, external storage, media directories, cache locations, or local database files within a short interval as the primary collection phase
> - MobileEDR:telemetry - application loads executable or library from external or writable directory (e.g., /sdcard/, app cache) prior to execution
> - WinEventLog:Microsoft-Windows-Windows Defender/Operational - Suspicious file execution on removable media path
> - WinEventLog:Security - EventCode=4663, 4670, 4656
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0055
