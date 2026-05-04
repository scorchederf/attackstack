---
aliases:
  - "DC0039"
  - "File Creation"
canonical_id: "mitre:data_component:DC0039"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0039"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0039"
generated: true
generated_at: "2026-05-04T08:12:46.337127+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0039-file-creation.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.273Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0039"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "None"
    name: "File"
  -
    channel: "EventCode=11"
    name: "WinEventLog:Sysmon"
  -
    channel: "creat"
    name: "auditd:SYSCALL"
  -
    channel: "file write"
    name: "macos:unifiedlog"
  -
    channel: "CREATE/MODIFY: Modification of app.asar inside .app bundle"
    name: "macos:osquery"
  -
    channel: "File creation with name starting with '.'"
    name: "auditd:FILE"
  -
    channel: "Creation or modification of browser extension .plist files"
    name: "macos:unifiedlog"
  -
    channel: "open or creat syscalls targeting excluded paths"
    name: "auditd:SYSCALL"
  -
    channel: "file creation in AV exclusion directories"
    name: "macos:unifiedlog"
  -
    channel: "file creation/modification"
    name: "auditd:SYSCALL"
  -
    channel: "file write/create"
    name: "macos:unifiedlog"
  -
    channel: "file write"
    name: "esxi:vmkernel"
  -
    channel: "firmware write/log event"
    name: "snmp:syslog"
  -
    channel: "open,creat,rename: Writes in $HOME/Downloads, /tmp, ~/.cache with exe/script/archive/office extensions"
    name: "auditd:SYSCALL"
  -
    channel: "Create in /Users/*/Downloads or /private/var/folders/* with quarantine attribute"
    name: "fs:fsevents"
  -
    channel: "file events"
    name: "macos:unifiedlog"
  -
    channel: "VMFS file creation"
    name: "esxi:vmkernel"
  -
    channel: "write/open, FIM audit"
    name: "auditd:SYSCALL"
  -
    channel: "open/write/exec calls"
    name: "fs:fsusage"
  -
    channel: "Creation of .plist under /Library/Managed Preferences/"
    name: "macos:unifiedlog"
  -
    channel: "creat"
    name: "fs:fileevents"
  -
    channel: "disk activity on /Library/LaunchAgents or LaunchDaemons"
    name: "fs:fsusage"
  -
    channel: "file_events"
    name: "macos:osquery"
  -
    channel: "open: Write to ~/.vscode-cli/code_tunnel.json"
    name: "auditd:SYSCALL"
  -
    channel: "creation of ~/.vscode-cli/code_tunnel.json"
    name: "macos:unifiedlog"
  -
    channel: "create/modify dylib files in monitored directories"
    name: "macos:unifiedlog"
  -
    channel: "write"
    name: "auditd:SYSCALL"
  -
    channel: "New files in /tmp, /var/tmp, $HOME/.cache, executed within TimeWindow after browser HTTP fetch"
    name: "linux:Sysmon"
  -
    channel: "New files written to /var/folders, /tmp, ~/Library/Caches, or ~/Downloads by browser context or its children"
    name: "macos:unifiedlog"
  -
    channel: "create: New file created in system binaries or temp directories"
    name: "auditd:FILE"
  -
    channel: "File created in ~/Library/LaunchAgents or executable directories"
    name: "macos:unifiedlog"
  -
    channel: "open, unlink, rename: File creation or deletion involving critical stored data"
    name: "auditd:SYSCALL"
  -
    channel: "Process wrote large .mov/.mp4 in user temp/hidden dirs"
    name: "macos:unifiedlog"
  -
    channel: "logd:file write"
    name: "macos:unifiedlog"
  -
    channel: "File IO"
    name: "fs:fsusage"
  -
    channel: "creat, open, write on /etc/systemd/system and /usr/lib/systemd/system"
    name: "auditd:SYSCALL"
  -
    channel: "File creation"
    name: "macos:unifiedlog"
  -
    channel: "Attachment files written to ~/Downloads or temporary folders"
    name: "macos:unifiedlog"
  -
    channel: "file activity"
    name: "fs:fsusage"
  -
    channel: "PutObject"
    name: "CloudTrail:PutObject"
  -
    channel: "Creation of files with extensions .sql, .csv, .sqlite, especially in user directories"
    name: "auditd:PATH"
  -
    channel: "Writes of .sql/.csv/.xlsx files to user documents/downloads"
    name: "macos:unifiedlog"
  -
    channel: "New .py/.js/.sh files written to ~/.local/, ~/.cache/, or /tmp/ within 5 min of package install"
    name: "auditd:PATH"
  -
    channel: "write, open, or rename to /etc/systemd/system/*.service"
    name: "auditd:SYSCALL"
  -
    channel: "create: Creation of .zip, .gz, .bz2 files in /tmp, /var/tmp, or /home directories"
    name: "auditd:FILE"
  -
    channel: "Creation of .zip, .gz, .dmg archives in /Users, /tmp, or application directories"
    name: "macos:unifiedlog"
  -
    channel: "file open/write"
    name: "fs:fsusage"
  -
    channel: "ES_EVENT_TYPE_NOTIFY_CREATE: path under /Users/*/(Downloads|Desktop|Library/*/Containers|Library/Group Containers) AND extension in SuspiciousExtensions"
    name: "macos:endpointsecurity"
  -
    channel: "open/create/rename: name in (/home/*/Downloads/*|/tmp/*|/run/user/*|/media/*) AND ext in SuspiciousExtensions"
    name: "auditd:SYSCALL"
  -
    channel: "create: Creation of archive files in /tmp, /var/tmp, or user home directories"
    name: "auditd:FILE"
  -
    channel: "Creation of .zip, .dmg, .tar.gz files in /Users, /tmp, or application directories"
    name: "macos:unifiedlog"
  -
    channel: "file_events"
    name: "linux:osquery"
  -
    channel: "File Events"
    name: "macos:unifiedlog"
  -
    channel: "File creations of *.qcow2, *.vdi, *.vmdk outside standard VM directories"
    name: "auditd:SYSCALL"
  -
    channel: "Creation or modification of postinstall scripts within .pkg or .mpkg contents"
    name: "macos:unifiedlog"
  -
    channel: "open: File creation under /tmp, /var/tmp, ~/.cache with executable bit or shell shebang"
    name: "auditd:SYSCALL"
  -
    channel: "create: New files in /tmp or ~/Library/Application Support/* with executable or script extensions"
    name: "macos:unifiedlog"
  -
    channel: "open, write, unlink"
    name: "auditd:SYSCALL"
  -
    channel: "File creation of suspicious scripts/binaries in temporary directories"
    name: "WinEventLog:Sysmon"
  -
    channel: "File creation of unsigned binaries/scripts in user cache or download directories"
    name: "macos:unifiedlog"
  -
    channel: "File creation events in /var/mail or /var/spool/mail exceeding baseline thresholds"
    name: "auditd:SYSCALL"
  -
    channel: "create: Attachment file creation in ~/Library/Mail directories"
    name: "fs:fsusage"
  -
    channel: "New startup folder shortcut or binary placed in Startup directory"
    name: "WinEventLog:Microsoft-Windows-Shell-Core"
  -
    channel: "write or create file after .bash_history access"
    name: "auditd:SYSCALL"
  -
    channel: "new file created in /var/www/html, /srv/http, or similar web root"
    name: "auditd:SYSCALL"
  -
    channel: "file_create"
    name: "fs:launchdaemons"
  -
    channel: "mount target path within /proc/*"
    name: "auditd:PATH"
  -
    channel: "/Library/StartupItems/, ~/Library/LaunchAgents/"
    name: "macos:fsevents"
  -
    channel: "write or chmod to ~/Library/LaunchAgents/*.plist"
    name: "fs:fsusage"
  -
    channel: "creation of .so files in non-standard directories (e.g., /tmp, /home/*)"
    name: "auditd:PATH"
  -
    channel: "create: Creation of files with anomalous headers and entropy levels in /tmp or user directories"
    name: "auditd:FILE"
  -
    channel: "Creation of files with anomalous headers and entropy values"
    name: "macos:unifiedlog"
  -
    channel: "Access or modification to /lib/modules or creation of .ko files"
    name: "auditd:SYSCALL"
  -
    channel: "Directory events (kFSEventStreamEventFlagItemCreated)"
    name: "fs:fsevents"
  -
    channel: "drive.activity logs"
    name: "gcp:workspaceaudit"
  -
    channel: "create/write/rename in user-writable paths"
    name: "fs:fileevents"
  -
    channel: "WRITE: Drop of binaries/scripts in ~/.local, /tmp, or /opt tool dirs"
    name: "auditd:PATH"
  -
    channel: "CREATE/MODIFY: Creation of LaunchAgents/Daemons plists in user/system locations"
    name: "macos:osquery"
  -
    channel: "open,create"
    name: "auditd:SYSCALL"
  -
    channel: "Creation of hidden files (.*) in sensitive directories (/etc, /var, /usr/bin)"
    name: "auditd:FILE"
  -
    channel: "Creation of LaunchAgents/LaunchDaemons in hidden or non-standard directories"
    name: "macos:unifiedlog"
  -
    channel: "create: Creation of files ending in .tar, .gz, .bz2, .zip in /tmp or /var/tmp"
    name: "auditd:FILE"
  -
    channel: "Creation of .zip or .dmg files in user-accessible or temporary directories"
    name: "macos:unifiedlog"
  -
    channel: "file write"
    name: "fs:fsusage"
  -
    channel: "es_event_open"
    name: "macos:endpointsecurity"
  -
    channel: "file create or modify in /etc/emond.d/rules or /private/var/db/emondClients"
    name: "macos:unifiedlog"
  -
    channel: "open,creat,rename,write"
    name: "auditd:SYSCALL"
  -
    channel: "Writes under ~/Library/Application Support/Code*/extensions or JetBrains plugins"
    name: "macos:unifiedlog"
  -
    channel: "PutObject"
    name: "AWS:CloudTrail"
  -
    channel: "App UID writes new file with suspicious extension/location (.tmp, .dat, .enc, /data/data/<pkg>/files/, /sdcard/Download/) and high estimated entropy"
    name: "android:logcat"
  -
    channel: "NSFileHandle/NSFileManager writes creating high-entropy files within app container (/var/mobile/Containers/Data/Application/<GUID>/tmp|Library/Caches)"
    name: "iOS:unifiedlog"
  -
    channel: "App UID writes edited media to container paths (e.g., /data/data/<pkg>/files/, .../cache/, /storage/emulated/0/Pictures/<pkg>/) with high delta in size vs. original and elevated estimated segment entropy  "
    name: "android:logcat"
  -
    channel: "Create/write of high-entropy files in /data/data/<pkg>/(files|cache)/ or /storage/emulated/0/<...> with .dex/.so/.jar/.tmp/.bin"
    name: "android:logcat"
  -
    channel: "Create/write of high-entropy Mach-O/bundle or generic blob in /var/mobile/Containers/Data/Application/<GUID>/(tmp|Library/Caches)/"
    name: "iOS:unifiedlog"
  -
    channel: "Create/write under /data/data/<pkg>/(files|cache)/ or /storage/emulated/0/ with extension .dex/.jar/.so/.zip/.tmp/.js and elevated entropy"
    name: "android:logcat"
  -
    channel: "Create/write in /var/mobile/Containers/Data/Application/<GUID>/(tmp|Library/Caches)/ for .js/.bundle/.dylib/.zip with elevated entropy"
    name: "iOS:unifiedlog"
  -
    channel: "CREATE/WRITE of archive or container (.zip/.gz/.7z/.db copy) that aggregates files pulled from other-package paths"
    name: "android:logcat"
  -
    channel: "CREATE/WRITE of archive/container (.zip/.gz/.7z/.db export) aggregating recently read items"
    name: "iOS:unifiedlog"
  -
    channel: "CREATE/WRITE to app-writable DB/file path indicating clipboard dump (e.g., clipboard.db, clip_*.txt)"
    name: "android:logcat"
  -
    channel: "CREATE/WRITE of clipboard dump artifacts in container (clipboard.db, clip_*.txt, caches)"
    name: "iOS:unifiedlog"
  -
    channel: "CREATE/WRITE paths like /data/data/<pkg>/files/(keys|inputs)/.*\\\\.db|\\\\.txt|\\\\.log"
    name: "android:logcat"
  -
    channel: "CREATE/WRITE clipboard/keylog artifacts (clipboard.db, keys_*.txt) in container"
    name: "iOS:unifiedlog"
  -
    channel: "CREATE/WRITE to /data/data/<pkg>/(files|databases)/(keys|inputs|clipboard).*\\\\.(db|sqlite|txt|log)"
    name: "android:logcat"
  -
    channel: "CREATE/WRITE of keylog artifacts (keys_*.txt, inputs.db) within app/keyboard container"
    name: "iOS:unifiedlog"
  -
    channel: "CREATE/WRITE to /data/data/<pkg>/(files|databases)/(creds|form|prompt).*\\\\.(db|sqlite|json|txt)"
    name: "android:logcat"
  -
    channel: "CREATE/WRITE of form cache/credential-like artifacts (forms.db, creds.json) in container"
    name: "iOS:unifiedlog"
  -
    channel: "CREATE/WRITE /data/data/<pkg>/(files|databases)/(app_inventory|pkg_list).*\\\\.(json|txt|db)"
    name: "android:logcat"
  -
    channel: "CREATE/WRITE container paths like /Library/Caches/app_inventory.*\\\\.(json|plist|db)"
    name: "iOS:unifiedlog"
  -
    channel: "CREATE/WRITE /data/data/<pkg>/(files|databases)/(security_inventory|policy_audit).*\\\\.(json|txt|db|plist)"
    name: "android:logcat"
  -
    channel: "CREATE/WRITE of /Library/Caches/security_inventory.*\\\\.(json|plist|db)"
    name: "iOS:unifiedlog"
  -
    channel: "Browser/WebView process creates downloaded payloads, temporary files, dropped archives, or unusual cached web artifacts shortly after visiting external content"
    name: "MobileEDR:telemetry"
  -
    channel: "File writes from removable-media or USB-associated paths into download, package staging, temp, or application-accessible storage shortly after USB connection"
    name: "MobileEDR:telemetry"
  -
    channel: "large file write originating from /mnt/usb or external mounted storage"
    name: "MobileEDR:telemetry"
  -
    channel: "Recently installed or updated trusted app writes staging, cache, buffer, or export artifacts inconsistent with its approved function, especially when temporally adjacent to sensitive resource access or outbound transfer"
    name: "MobileEDR:telemetry"
  -
    channel: "App stages, buffers, caches, or exports data locally immediately before communication with legitimate external web-service endpoints in a way inconsistent with normal sync or offline workflow"
    name: "MobileEDR:telemetry"
  -
    channel: "Burst write to cache, buffer, temp, staging, or export path occurred between inbound retrieval and outbound write to same public web-service class"
    name: "MobileEDR:telemetry"
  -
    channel: "Burst write to media, cache, temp, export, or staging path occurred during or immediately after camera session from same app identity"
    name: "MobileEDR:telemetry"
  -
    channel: "App writes encoded/encrypted blobs (high entropy data) to local storage or memory buffers prior to transmission"
    name: "MobileEDR:telemetry"
  -
    channel: "App writes high-entropy encrypted blobs to local storage or memory buffers prior to transmission"
    name: "MobileEDR:telemetry"
  -
    channel: "App writes asymmetric-encrypted blobs or encoded ciphertext to local buffers or files prior to transmission"
    name: "MobileEDR:telemetry"
  -
    channel: "Application reads multiple user-data files, media objects, message stores, or app-private records in burst sequence immediately before packaging or encryption activity"
    name: "MobileEDR:telemetry"
  -
    channel: "Application writes archive-like container or high-entropy packaged blob to app storage, cache, temp path, or shared external path after burst collection activity"
    name: "MobileEDR:telemetry"
  -
    channel: "Application writes new large container, temp package, or high-entropy blob after clustered local data access and before outbound communication"
    name: "MobileEDR:telemetry"
  -
    channel: "Application performs burst reads across local system paths, external storage, media directories, cache locations, or local database files within a short interval as the primary collection phase"
    name: "MobileEDR:telemetry"
  -
    channel: "Application writes newly retrieved binary, archive, script-like asset, overlay content, library, or opaque payload to app-private, cache, temp, or shared external path as the primary local effect of transfer"
    name: "MobileEDR:telemetry"
  -
    channel: "Managed app writes newly retrieved container-local asset, dylib-like resource, archive, or opaque payload shortly after remote retrieval as the strongest local effect"
    name: "MobileEDR:telemetry"
  -
    channel: "APK, DEX, native library, or package-associated executable content is written, expanded, or swapped in app package paths, staging paths, or installer cache immediately before or during application replacement"
    name: "MobileEDR:telemetry"
  -
    channel: "application modifies protected configuration, local control files, security settings, or tool-related data immediately before security service degradation or non-reporting state"
    name: "MobileEDR:telemetry"
mitre_mitigations: []
mitre_modified: "2026-04-23T17:17:05.280Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--2b3bfe19-d59a-460d-93bb-2f546adc2d2c"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0039"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0009"
  - "mitre:analytic:AN0012"
  - "mitre:analytic:AN0021"
  - "mitre:analytic:AN0034"
  - "mitre:analytic:AN0037"
  - "mitre:analytic:AN0040"
  - "mitre:analytic:AN0041"
  - "mitre:analytic:AN0051"
  - "mitre:analytic:AN0052"
  - "mitre:analytic:AN0055"
  - "mitre:analytic:AN0057"
  - "mitre:analytic:AN0065"
  - "mitre:analytic:AN0071"
  - "mitre:analytic:AN0072"
  - "mitre:analytic:AN0073"
  - "mitre:analytic:AN0074"
  - "mitre:analytic:AN0091"
  - "mitre:analytic:AN0092"
  - "mitre:analytic:AN0094"
  - "mitre:analytic:AN0108"
  - "mitre:analytic:AN0123"
  - "mitre:analytic:AN0124"
  - "mitre:analytic:AN0130"
  - "mitre:analytic:AN0137"
  - "mitre:analytic:AN0139"
  - "mitre:analytic:AN0140"
  - "mitre:analytic:AN0141"
  - "mitre:analytic:AN0162"
  - "mitre:analytic:AN0165"
  - "mitre:analytic:AN0166"
  - "mitre:analytic:AN0167"
  - "mitre:analytic:AN0168"
  - "mitre:analytic:AN0169"
  - "mitre:analytic:AN0176"
  - "mitre:analytic:AN0178"
  - "mitre:analytic:AN0179"
  - "mitre:analytic:AN0180"
  - "mitre:analytic:AN0184"
  - "mitre:analytic:AN0185"
  - "mitre:analytic:AN0188"
  - "mitre:analytic:AN0194"
  - "mitre:analytic:AN0196"
  - "mitre:analytic:AN0197"
  - "mitre:analytic:AN0212"
  - "mitre:analytic:AN0229"
  - "mitre:analytic:AN0235"
  - "mitre:analytic:AN0240"
  - "mitre:analytic:AN0247"
  - "mitre:analytic:AN0248"
  - "mitre:analytic:AN0249"
  - "mitre:analytic:AN0251"
  - "mitre:analytic:AN0252"
  - "mitre:analytic:AN0253"
  - "mitre:analytic:AN0260"
  - "mitre:analytic:AN0275"
  - "mitre:analytic:AN0278"
  - "mitre:analytic:AN0292"
  - "mitre:analytic:AN0297"
  - "mitre:analytic:AN0320"
  - "mitre:analytic:AN0327"
  - "mitre:analytic:AN0341"
  - "mitre:analytic:AN0342"
  - "mitre:analytic:AN0367"
  - "mitre:analytic:AN0369"
  - "mitre:analytic:AN0372"
  - "mitre:analytic:AN0375"
  - "mitre:analytic:AN0376"
  - "mitre:analytic:AN0377"
  - "mitre:analytic:AN0388"
  - "mitre:analytic:AN0411"
  - "mitre:analytic:AN0428"
  - "mitre:analytic:AN0430"
  - "mitre:analytic:AN0435"
  - "mitre:analytic:AN0472"
  - "mitre:analytic:AN0473"
  - "mitre:analytic:AN0484"
  - "mitre:analytic:AN0488"
  - "mitre:analytic:AN0498"
  - "mitre:analytic:AN0499"
  - "mitre:analytic:AN0500"
  - "mitre:analytic:AN0510"
  - "mitre:analytic:AN0516"
  - "mitre:analytic:AN0517"
  - "mitre:analytic:AN0518"
  - "mitre:analytic:AN0531"
  - "mitre:analytic:AN0540"
  - "mitre:analytic:AN0555"
  - "mitre:analytic:AN0556"
  - "mitre:analytic:AN0558"
  - "mitre:analytic:AN0568"
  - "mitre:analytic:AN0570"
  - "mitre:analytic:AN0576"
  - "mitre:analytic:AN0577"
  - "mitre:analytic:AN0580"
  - "mitre:analytic:AN0595"
  - "mitre:analytic:AN0599"
  - "mitre:analytic:AN0601"
  - "mitre:analytic:AN0602"
  - "mitre:analytic:AN0609"
  - "mitre:analytic:AN0614"
  - "mitre:analytic:AN0616"
  - "mitre:analytic:AN0619"
  - "mitre:analytic:AN0620"
  - "mitre:analytic:AN0621"
  - "mitre:analytic:AN0622"
  - "mitre:analytic:AN0629"
  - "mitre:analytic:AN0630"
  - "mitre:analytic:AN0645"
  - "mitre:analytic:AN0651"
  - "mitre:analytic:AN0653"
  - "mitre:analytic:AN0655"
  - "mitre:analytic:AN0657"
  - "mitre:analytic:AN0659"
  - "mitre:analytic:AN0666"
  - "mitre:analytic:AN0676"
  - "mitre:analytic:AN0677"
  - "mitre:analytic:AN0678"
  - "mitre:analytic:AN0698"
  - "mitre:analytic:AN0699"
  - "mitre:analytic:AN0701"
  - "mitre:analytic:AN0712"
  - "mitre:analytic:AN0714"
  - "mitre:analytic:AN0724"
  - "mitre:analytic:AN0747"
  - "mitre:analytic:AN0748"
  - "mitre:analytic:AN0749"
  - "mitre:analytic:AN0765"
  - "mitre:analytic:AN0767"
  - "mitre:analytic:AN0774"
  - "mitre:analytic:AN0782"
  - "mitre:analytic:AN0783"
  - "mitre:analytic:AN0784"
  - "mitre:analytic:AN0797"
  - "mitre:analytic:AN0798"
  - "mitre:analytic:AN0819"
  - "mitre:analytic:AN0820"
  - "mitre:analytic:AN0821"
  - "mitre:analytic:AN0831"
  - "mitre:analytic:AN0832"
  - "mitre:analytic:AN0833"
  - "mitre:analytic:AN0834"
  - "mitre:analytic:AN0841"
  - "mitre:analytic:AN0854"
  - "mitre:analytic:AN0856"
  - "mitre:analytic:AN0862"
  - "mitre:analytic:AN0872"
  - "mitre:analytic:AN0873"
  - "mitre:analytic:AN0874"
  - "mitre:analytic:AN0880"
  - "mitre:analytic:AN0910"
  - "mitre:analytic:AN0913"
  - "mitre:analytic:AN0914"
  - "mitre:analytic:AN0921"
  - "mitre:analytic:AN0932"
  - "mitre:analytic:AN0938"
  - "mitre:analytic:AN0939"
  - "mitre:analytic:AN0940"
  - "mitre:analytic:AN0942"
  - "mitre:analytic:AN0949"
  - "mitre:analytic:AN0962"
  - "mitre:analytic:AN0963"
  - "mitre:analytic:AN0964"
  - "mitre:analytic:AN0968"
  - "mitre:analytic:AN0974"
  - "mitre:analytic:AN0983"
  - "mitre:analytic:AN0992"
  - "mitre:analytic:AN0993"
  - "mitre:analytic:AN0994"
  - "mitre:analytic:AN1008"
  - "mitre:analytic:AN1009"
  - "mitre:analytic:AN1011"
  - "mitre:analytic:AN1028"
  - "mitre:analytic:AN1030"
  - "mitre:analytic:AN1032"
  - "mitre:analytic:AN1033"
  - "mitre:analytic:AN1040"
  - "mitre:analytic:AN1061"
  - "mitre:analytic:AN1064"
  - "mitre:analytic:AN1066"
  - "mitre:analytic:AN1070"
  - "mitre:analytic:AN1075"
  - "mitre:analytic:AN1085"
  - "mitre:analytic:AN1096"
  - "mitre:analytic:AN1097"
  - "mitre:analytic:AN1108"
  - "mitre:analytic:AN1109"
  - "mitre:analytic:AN1116"
  - "mitre:analytic:AN1126"
  - "mitre:analytic:AN1145"
  - "mitre:analytic:AN1153"
  - "mitre:analytic:AN1177"
  - "mitre:analytic:AN1196"
  - "mitre:analytic:AN1197"
  - "mitre:analytic:AN1206"
  - "mitre:analytic:AN1207"
  - "mitre:analytic:AN1208"
  - "mitre:analytic:AN1209"
  - "mitre:analytic:AN1211"
  - "mitre:analytic:AN1213"
  - "mitre:analytic:AN1214"
  - "mitre:analytic:AN1215"
  - "mitre:analytic:AN1216"
  - "mitre:analytic:AN1221"
  - "mitre:analytic:AN1243"
  - "mitre:analytic:AN1245"
  - "mitre:analytic:AN1246"
  - "mitre:analytic:AN1288"
  - "mitre:analytic:AN1298"
  - "mitre:analytic:AN1300"
  - "mitre:analytic:AN1301"
  - "mitre:analytic:AN1303"
  - "mitre:analytic:AN1308"
  - "mitre:analytic:AN1314"
  - "mitre:analytic:AN1315"
  - "mitre:analytic:AN1316"
  - "mitre:analytic:AN1319"
  - "mitre:analytic:AN1321"
  - "mitre:analytic:AN1366"
  - "mitre:analytic:AN1367"
  - "mitre:analytic:AN1368"
  - "mitre:analytic:AN1381"
  - "mitre:analytic:AN1382"
  - "mitre:analytic:AN1383"
  - "mitre:analytic:AN1384"
  - "mitre:analytic:AN1385"
  - "mitre:analytic:AN1386"
  - "mitre:analytic:AN1397"
  - "mitre:analytic:AN1407"
  - "mitre:analytic:AN1433"
  - "mitre:analytic:AN1436"
  - "mitre:analytic:AN1458"
  - "mitre:analytic:AN1459"
  - "mitre:analytic:AN1460"
  - "mitre:analytic:AN1480"
  - "mitre:analytic:AN1501"
  - "mitre:analytic:AN1511"
  - "mitre:analytic:AN1516"
  - "mitre:analytic:AN1528"
  - "mitre:analytic:AN1529"
  - "mitre:analytic:AN1530"
  - "mitre:analytic:AN1531"
  - "mitre:analytic:AN1534"
  - "mitre:analytic:AN1535"
  - "mitre:analytic:AN1548"
  - "mitre:analytic:AN1549"
  - "mitre:analytic:AN1550"
  - "mitre:analytic:AN1551"
  - "mitre:analytic:AN1560"
  - "mitre:analytic:AN1598"
  - "mitre:analytic:AN1610"
  - "mitre:analytic:AN1611"
  - "mitre:analytic:AN1625"
  - "mitre:analytic:AN2035"
  - "mitre:analytic:AN2063"
  - "mitre:data_component:DC0039"
related_mitre_ids:
  - "DC0039"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T08:12:44.163959+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0039"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "File Creation"
unsafe_content_notes: []
unsafe_content_removed: false
version: "3.0"
ws_path: "ws/mitre/data-components/DC0039-file-creation.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> A new file is created on a system or network storage. This action often signifies an operation such as saving a document, writing data, or deploying a file. Logging these events helps identify legitimate or potentially malicious file creation activities. Examples include logging file creation events (e.g., Sysmon Event ID 11 or Linux auditd logs).

![[ws/mitre/data-components/DC0039-file-creation]]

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
>   - [[kb/mitre/analytics/AN0012-analytic-0012|AN0012 - Execution of binaries where the on-disk filename does not match PE metadata such as OriginalFilename or InternalName. Often observed with renamed LOLBAS or system binaries like...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - EDR:AMSI - None
>     - Mutable Elements
>       - ImagePath - Filter by suspicious or non-standard directory paths
>       - PEInternalNameMismatch - Enable tuning based on mismatch rules between metadata and disk filename
>       - CommandLinePattern - Flag unusual or rare argument combinations for LOLBAS-like tools
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0034-analytic-0034|AN0034 - Discrepancies between VBA source code and p-code inside Office documents. Defender perspective: anomalies in file metadata streams, execution of Office processes loading macros...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - MonitoredExtensions - Expand or restrict which Office file types (.docm, .xlsm, .pptm) are flagged for VBA project analysis.
>       - TimeWindow - Correlate Office process execution with subsequent script execution within a narrow window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0037-analytic-0037|AN0037 - Access to browser artifact locations (e.g., Chrome, Edge, Firefox) by processes like PowerShell, cmd.exe, or unknown tools, followed by file reads, decoding, or export operation...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - TargetPathRegex - Location of browser data folders like %APPDATA%\Google\Chrome\User Data or %APPDATA%\Mozilla\Firefox
>       - ParentProcess - Used to exclude known browser maintenance or backup processes
>       - ScriptBlockPattern - Used to detect suspicious PowerShell commands targeting browser data
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0041-analytic-0041|AN0041 - Detects script or user activity copying files to a central temp or /mnt directory followed by archive/compression utilities.]]
>     - Log Sources
>       - auditd:SYSCALL - creat
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - StagingDirectoryList - e.g., /tmp/, /var/tmp/, /mnt/
>       - ArchivingCommandPatterns - grep for 'tar', 'zip', 'gzip', '7z'
>       - UserContext - Interactive or elevated shells running archiving commands
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0065-analytic-0065|AN0065 - Adversary stages a lure that references a remote resource (e.g., LNK/SCF/Office template). When the user opens/renders the file or a shell enumerates icons, the host automatical...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - NSM:Flow - HTTP/WebDAV requests that contain NTLMSSP or PROPFIND/MOVE/OPTIONS with Authorization: NTLM
>       - NSM:Flow - Outbound connections to TCP 139,445 and HTTP/HTTPS to WebDAV endpoints from workstation subnets
>     - Mutable Elements
>       - UserLocations - Folders where lures are most effective (Desktop, Public, Downloads, Temp, Cache, Start Menu, Startup). Adjust to enterprise layout.
>       - LureExtensions - File types commonly abused (.lnk, .scf, .url, .doc/.xls/.ppt/.pdf/.html). Extend for your tooling and languages.
>       - UntrustedCIDR/DNS - Org-specific list of external/unknown networks or domains; used to suppress sanctioned file servers and WebDAV gateways.
>       - TimeWindow - Correlation horizon (e.g., 15–30 minutes) between file access and outbound NTLM attempt.
>       - WorkstationZones - Asset/zone tags that distinguish workstations from servers; helps flag workstation→workstation SMB, which is often abnormal.
>       - OfficeTemplatePaths - Paths to Office templates to catch template injection references and abnormal loads.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0072-analytic-0072|AN0072 - Abuse of Linux Electron binaries by modifying app.asar or config JS files and spawning unexpected child processes (bash, curl, python).]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Electron-based binary spawning shell or script interpreter
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - AsarIntegrityCheck - Baseline of expected asar package signatures per app.
>       - SuspiciousChildProcesses - Flag shells/python spawned from Electron parent.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0073-analytic-0073|AN0073 - Abuse of macOS Electron apps by modifying app.asar bundles and spawning child processes (osascript, curl, sh) from Electron executables.]]
>     - Log Sources
>       - macos:unifiedlog - Electron app spawning unexpected child process
>       - macos:osquery - CREATE/MODIFY: Modification of app.asar inside .app bundle
>     - Mutable Elements
>       - AllowedAppBundlePaths - Baseline of legitimate Electron app paths under /Applications.
>       - SignedToUnsignedTransition - Alert when signed Electron parent spawns unsigned child.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0091-analytic-0091|AN0091 - Suspicious use of attrib.exe or PowerShell commands to set hidden attributes on files/directories. Defender view: processes modifying file attributes to 'hidden' or creating fil...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - MonitoredExtensions - Filter hidden file detection by sensitive file extensions (.exe, .dll, .bat).
>       - ADSMonitoring - Enable detection of alternate data streams depending on organizational usage.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0092-analytic-0092|AN0092 - Creation of files or directories with a leading '.' in privileged directories (/etc, /var, /usr/bin). Defender view: monitoring auditd logs for file creations where name begins...]]
>     - Log Sources
>       - auditd:FILE - File creation with name starting with '.'
>       - auditd:EXECVE - Use of mv or cp to rename files with '.' prefix
>     - Mutable Elements
>       - DirectoryScope - Restrict detection to critical directories to avoid noise from benign hidden files like .ssh or .config.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0124-analytic-0124|AN0124 - Installation of malicious .mobileconfig profiles or browser extension plist entries followed by abnormal browser child process activity.]]
>     - Log Sources
>       - macos:unifiedlog - profiles install -type=configuration
>       - macos:unifiedlog - Creation or modification of browser extension .plist files
>       - macos:unifiedlog - Unexpected child process of Safari or Chrome
>     - Mutable Elements
>       - PlistPath - Different versions may store extensions in variant preference folders
>       - CommandLineFlags - May vary with OS version; some install flags deprecated in macOS 11+
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0141-analytic-0141|AN0141 - Suspicious file creation or modification in directories ignored by XProtect or AV exclusions (e.g., ~/Library, temporary cache directories). Defender perspective: monitor file e...]]
>     - Log Sources
>       - macos:unifiedlog - file creation in AV exclusion directories
>       - macos:unifiedlog - process writes or modifies files in excluded paths
>     - Mutable Elements
>       - AVExclusionPaths - Paths ignored by AV/XProtect that should be monitored for abnormal writes.
>       - ProcessContext - Expected user or application context writing to excluded directories.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0165-analytic-0165|AN0165 - Unusual or uncommon processes initiate network connections to external destinations followed by file creation (tools downloaded).]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - ParentProcessName - Tune for known good updaters (e.g., ChromeUpdate, OneDrive)
>       - DestinationIPCategory - Allow filtering by internal vs external IP blocks
>       - FilePathRegex - Focus on uncommon file drop paths (e.g., C:\Users\Public\)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0166-analytic-0166|AN0166 - Shell-based tools (curl, wget, scp) initiate connections to external domains followed by creation of executable files on disk.]]
>     - Log Sources
>       - auditd:SYSCALL - connect, execve, write
>       - auditd:SYSCALL - file creation/modification
>       - iptables:LOG - TCP connections
>     - Mutable Elements
>       - ToolName - Match on curl, wget, rsync, etc. based on environment
>       - DownloadExtension - Tunable filter to limit to suspicious file types (.sh, .bin, .elf)
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0167-analytic-0167|AN0167 - Process execution of curl or wget followed by a network connection and a file created in temporary or user-specific directories.]]
>     - Log Sources
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>       - macos:unifiedlog - file write/create
>       - macos:unifiedlog - connection open
>     - Mutable Elements
>       - DirectoryTargeted - Restrict to high-risk directories like /Users/Shared, /tmp/
>       - ProcessPath - May tune based on custom tooling or MDM activity
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0168-analytic-0168|AN0168 - Command line interface or vCLI triggers remote transfer using wget or curl, writing files into datastore paths or local tmp directories.]]
>     - Log Sources
>       - esxi:hostd - command execution
>       - esxi:vmkernel - file write
>     - Mutable Elements
>       - ToolName - Tune for wget, curl, netcat, and scripting languages in use
>       - DatastorePath - Filter or prioritize specific paths (e.g., /vmfs/volumes/)
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0169-analytic-0169|AN0169 - Network device logs show anomalous inbound file transfers or uncharacteristic flows with high payload volume to network devices with storage or automation hooks.]]
>     - Log Sources
>       - NSM:Flow - connection metadata
>       - snmp:syslog - firmware write/log event
>     - Mutable Elements
>       - PayloadVolumeThreshold - Tune based on expected update size vs anomalous bulk data transfers
>       - ProtocolUsed - Flag unexpected protocols like TFTP, FTP, HTTP
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0178-analytic-0178|AN0178 - Behavioral chain: (1) a user-facing app (browser/Office/email client) launches a URL or handles a link, then (2) the same process lineage makes an outbound connection to an untr...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=11
>       - NSM:Flow - Suspicious URL patterns, uncommon TLDs, short-lived domains, URL shorteners; HTTP method GET/POST
>     - Mutable Elements
>       - TimeWindow - Correlation window (e.g., 15m) between link click / first egress / file write.
>       - BrowserParents - Processes considered link sources: chrome.exe, msedge.exe, firefox.exe, winword.exe, outlook.exe, teams.exe.
>       - UserPaths - User-writable directories to monitor (%USERPROFILE%\Downloads, %TEMP%, %APPDATA%\*, OneDrive caches).
>       - SuspiciousTLDs - High-risk TLD and domain list (e.g., .top .xyz .monster; newly observed domains/NOD).
>       - AllowedCDNs - Corporate CDNs/update hosts to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0179-analytic-0179|AN0179 - Behavioral chain: (1) browser/office/GUI mail client opens a URL, (2) outbound connection to untrusted domain, (3) a new file is saved in $HOME/Downloads, /tmp, or cache immedia...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execs of chromium, google-chrome, firefox, libreoffice with http(s) in cmdline
>       - auditd:SYSCALL - open,creat,rename: Writes in $HOME/Downloads, /tmp, ~/.cache with exe/script/archive/office extensions
>       - NSM:Flow - Suspicious URL patterns, uncommon TLDs, URL shorteners
>     - Mutable Elements
>       - TimeWindow - Typical 10–20m between click and write.
>       - UserPaths - $HOME/Downloads, /tmp, ~/.cache, ~/.local/share.
>       - HighRiskExtensions - exe, elf, sh, js, py, jar, iso, img, zip, rar, xlsm, docm, xll.
>       - DomainRiskScore - Heuristic or TI score threshold for domains.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0180-analytic-0180|AN0180 - Behavioral chain: (1) Safari/Chrome/Firefox/Office handles a URL; unified logs show open/click or LSQuarantine assignment, (2) outbound connection to untrusted domain, (3) a new...]]
>     - Log Sources
>       - macos:unifiedlog - open URL|clicked link|LSQuarantineAttach
>       - NSM:Connections - New outbound connection from Safari/Chrome/Firefox/Word
>       - fs:fsevents - Create in /Users/*/Downloads or /private/var/folders/* with quarantine attribute
>     - Mutable Elements
>       - TimeWindow - 10–30m correlation.
>       - QuarantinePolicy - Alert when com.apple.quarantine missing on newly downloaded executables.
>       - SuspiciousTLDs - Org-specific risky domains/TLDs.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0188-analytic-0188|AN0188 - Unusual inbound email activity where attachments or embedded URLs are delivered to users followed by execution of new processes or suspicious document behavior. Detection involv...]]
>     - Log Sources
>       - m365:unified - Send/Receive: Emails with suspicious sender domains, spoofed headers, or anomalous attachment types
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - SuspiciousFileTypes - Attachment types considered high risk (e.g., .exe, .js, .vbs, .scr, macro-enabled docs).
>       - AllowedSenders - Whitelist of known trusted senders to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0194-analytic-0194|AN0194 - Detects file transfers or mounting operations from remote hosts followed by write actions into a local staging directory, often using SMB or remote shell activity.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Microsoft-Windows-SMBClient/Security - EventCode=31001
>       - WinEventLog:PowerShell - CommandLine=copy-item or robocopy from UNC path
>     - Mutable Elements
>       - StagingDirectory - Common directories such as C:\Temp, Downloads, or hidden folders used for remote staging
>       - RemotePathPatterns - UNC paths like \\10.* or \\domain\share indicating lateral data staging
>       - CopyToolPatterns - Usage of robocopy, xcopy, copy-item, or scheduled tasks performing cross-host copies
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0102-network-share-access|Network Share Access]]
>   - [[kb/mitre/analytics/AN0196-analytic-0196|AN0196 - Detects rsync or scp inbound from other hosts that then aggregate content into /Users/Shared or /private/tmp, often involving compressed files or scripts.]]
>     - Log Sources
>       - macos:unifiedlog - exec logs
>       - macos:unifiedlog - file events
>       - NSM:Flow - remote login and transfer
>     - Mutable Elements
>       - StagingPaths - Monitored remote-to-local write destinations such as /Users/Shared
>       - CompressionIndicators - Presence of .zip, .7z, or tar.gz indicating consolidation
>       - TimeWindow - Temporal correlation of transfer and staging write operations
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0197-analytic-0197|AN0197 - Detects remote writes or snapshots mounted from other systems into a central ESXi VMFS path or NFS store used for remote staging of files before exfiltration.]]
>     - Log Sources
>       - esxi:vmkernel - VMFS file creation
>       - esxi:vob - NFS/remote access logs
>       - esxi:shell - invoked remote scripts (esxcli)
>     - Mutable Elements
>       - SnapshotFrequency - How often snapshots are mounted or restored from peer nodes
>       - RemoteWriteVolume - Threshold for staging behavior vs. backup/operational activity
>       - StorageMountPaths - Common local destinations for incoming data
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0212-analytic-0212|AN0212 - Execution of file transfer or network access activity through non-primary interfaces (e.g., WiFi, Bluetooth, cellular) by processes not typically associated with such behavior (...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:System - EventCode=5005 (WLAN), EventCode=302 (Bluetooth)
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - InterfaceType - Filter for specific interface categories (e.g., WiFi, Bluetooth, 4G).
>       - FileSizeThreshold - Tunable for environment-specific large file access events pre-transfer.
>       - TimeWindow - Temporal correlation window for file read followed by network activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0247-analytic-0247|AN0247 - Behavioral sequence where removable media is mounted, files are written/updated, and subsequently read/executed on a separate host, suggesting removable-media relay communication.]]
>     - Log Sources
>       - WinEventLog:System - EventCode=1006
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - RemovableDriveLetter - Adjust drive letters used in detection (e.g., E:, F:, G:) depending on enterprise usage.
>       - WriteToReadTimeWindow - Tunable window for file write on one host followed by file read or execution on another (e.g., within 10 minutes).
>       - FileNamePattern - Common naming schemes for payload, tasking, or exfil files (e.g., task.txt, beacon.log, data.bin).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>   - [[kb/mitre/analytics/AN0248-analytic-0248|AN0248 - Detection of file write-access to USB-mount directories (e.g., /media/, /run/media/) followed by same-file access or execution on another host.]]
>     - Log Sources
>       - auditd:SYSCALL - write/open, FIM audit
>       - auditd:SYSCALL - Removable media mount notification
>     - Mutable Elements
>       - MountPathPattern - Typical mount paths to monitor (e.g., /media/usb*, /run/media/username/*).
>       - TimeWindowBetweenHosts - Tunable detection window to correlate read/write between different hosts within a short interval (e.g., <15m).
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>   - [[kb/mitre/analytics/AN0249-analytic-0249|AN0249 - Correlates removable volume mounts (disk arbitration) with file I/O events on that volume, followed by same file execution shortly after insert.]]
>     - Log Sources
>       - macos:unifiedlog - com.apple.diskarbitration
>       - fs:fsusage - open/write/exec calls
>     - Mutable Elements
>       - VolumeNameFilter - Known suspicious USB volume labels or types (e.g., NO NAME, SECUREDATA).
>       - ProcessContext - Unusual processes accessing USB drives (e.g., bash, Python, unsigned binaries).
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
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
>   - [[kb/mitre/analytics/AN0252-analytic-0252|AN0252 - Installation of configuration profiles or plist entries associated with malicious or unauthorized browser extensions]]
>     - Log Sources
>       - macos:unifiedlog - Execution of 'profiles install -type=configuration'
>       - macos:unifiedlog - Creation of .plist under /Library/Managed Preferences/
>       - macos:unifiedlog - Suspicious outbound traffic from browser binary to non-standard domains
>     - Mutable Elements
>       - PlistPath - Directory path for user-specific extension configuration files
>       - CommandLine - Usage of profiles CLI tool—can be modified by legitimate tools or MDMs
>       - TimeWindow - Correlation window between configuration install and observable extension behavior
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0253-analytic-0253|AN0253 - Manual or script-based installation of extension-like modules into browser config directories or IDE plugin paths, followed by suspicious network activity]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - fs:fileevents - creat
>       - NSM:Flow - Abnormal browser traffic volume or destination
>     - Mutable Elements
>       - DirectoryPath - Common plugin or extension directories may vary by distro or browser (e.g., ~/.config/google-chrome/Default/Extensions)
>       - ExecPath - Path to scripting tools used in installation (e.g., bash, curl, unzip)
>       - TimeWindow - Tunable interval between install and first network beacon
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0260-analytic-0260|AN0260 - Detects creation or alteration of LaunchAgents or LaunchDaemons with corresponding plist modification followed by execution of associated binaries.]]
>     - Log Sources
>       - macos:unifiedlog - process launch
>       - fs:fsusage - disk activity on /Library/LaunchAgents or LaunchDaemons
>       - macos:osquery - launchd_jobs
>     - Mutable Elements
>       - PlistLabel - Labels not associated with known applications or vendors.
>       - LaunchPath - Executable path outside of standard directories (/usr/bin, /Applications).
>       - JobRunInterval - Unexpected periodic job intervals (e.g., every minute).
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0275-analytic-0275|AN0275 - Unexpected write operations to BIOS/UEFI firmware regions or EFI boot partitions that do not correlate with legitimate vendor firmware updates. API calls or utilities such as fw...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=9
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - AllowedFirmwareUpdateTools - Legitimate vendor tools permitted to perform firmware flashing or BIOS updates.
>       - TimeWindow - Expected time periods for approved firmware updates, used for correlating suspicious activity outside patch cycles.
>       - KnownGoodFirmwareHashes - Baseline hashes of vendor BIOS/UEFI firmware for integrity comparison.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0054-drive-access|Drive Access]]
>   - [[kb/mitre/analytics/AN0278-analytic-0278|AN0278 - Detects execution of Lua interpreters or scripts (.lua), especially when correlated with suspicious parent processes or file drop events, indicating malicious use of embedded sc...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - ParentProcessName - May vary depending on delivery vector (e.g., explorer.exe, cmd.exe, rundll32.exe)
>       - TimeWindow - Used to correlate file drop and execution of Lua scripts in close succession.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0320-analytic-0320|AN0320 - Inbound spearphishing attempts delivered via third-party services (e.g., Gmail, LinkedIn messages) leading to malicious file downloads or browser-initiated script execution. Def...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - MonitoredServices - List of third-party services (e.g., Gmail, LinkedIn, Dropbox) relevant to the organization’s threat profile.
>       - SuspiciousProcessPatterns - Process lineage and parent-child execution relationships considered abnormal (e.g., outlook.exe → powershell.exe).
>       - TimeWindow - Correlates file creation and outbound connection activity within a tunable time period after message receipt.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0367-analytic-0367|AN0367 - Detects unusual outbound file transfer behavior using protocols like FTP, SMB, SMTP, or DNS, involving non-standard processes, off-hour activity, or uncommonly high volume.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - DataVolumeThresholdMB - Set threshold for outbound volume (e.g., >50MB in a single connection).
>       - ProtocolAllowList - Allow-listed protocols in use for specific machines or users (e.g., FTP allowed for backups).
>       - TimeWindow - Define allowed time-of-day windows (e.g., flag after-hours file transfer).
>       - ParentProcessAnomaly - Identify anomalous parent-child process relationships (e.g., `winword.exe` spawning `ftp.exe`).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0369-analytic-0369|AN0369 - Detects non-native file transfer via curl, Python scripts, or AppleScript using uncommon protocols like FTP, SMTP, or DNS exfiltration through mDNSResponder abuse.]]
>     - Log Sources
>       - macos:unifiedlog - log stream (subsystem: com.apple.system.networking)
>       - macos:osquery - process_events
>       - macos:osquery - file_events
>     - Mutable Elements
>       - ProtocolUnusualnessScore - Weight rarely-used protocols in user space.
>       - ExecutableBaselining - Track which binaries usually call curl/nc and alert on deviation.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0372-analytic-0372|AN0372 - Adversary-created named mutex using system APIs (e.g., CreateMutexW) followed by conditional process termination or alternate code path indicating malware avoiding reinfection.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - mutex_name_entropy_threshold - Filter out common benign mutex names; highlight suspicious high-entropy/dynamic names.
>       - parent_process_path - Limit alerting to non-standard parent-child relationships indicative of malware staging or self-spawning.
>       - TimeWindow - Correlate mutex creation + rapid process exit or lack of further activity within a short timeframe.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0375-analytic-0375|AN0375 - Detection of the creation of VSCode or JetBrains CLI tunneling profiles followed by persistent remote access via IDE-integrated tunnels, potentially authenticated via GitHub or...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - NSM:Flow - Outbound connection to *.tunnels.api.visualstudio.com or *.devtunnels.ms
>     - Mutable Elements
>       - TimeWindow - Used to define the temporal proximity between tunnel profile creation and outbound connection.
>       - TunnelDomainPatterns - Domain patterns for tunnel endpoints may change with IDE versions or organizations.
>       - AuthorizedUserList - Helps filter tunnel usage from trusted developer accounts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0376-analytic-0376|AN0376 - Creation of VSCode tunnel configuration file combined with interactive remote session via code CLI or ssh with JetBrains gateway.]]
>     - Log Sources
>       - auditd:SYSCALL - execve on code or jetbrains-gateway with remote flags
>       - auditd:SYSCALL - open: Write to ~/.vscode-cli/code_tunnel.json
>       - NSM:Flow - Connections to *.devtunnels.ms or tunnels.api.visualstudio.com
>     - Mutable Elements
>       - PathRegex - Regex patterns for user home directory file paths may vary by distro or user.
>       - TunnelCLIFlags - Tunnel flags used by CLI tools can be customized or obfuscated by adversaries.
>       - Username - The Linux user account associated with tunnel initiation; may vary across developer environments
>       - TunnelArtifactPath - The filepath to the .vscode-cli/code_tunnel.json file may vary by distribution or IDE version
>       - CommandLineFlags - Different IDEs or wrapper scripts may launch with different tunnel-related CLI options (e.g., --remote, --host)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0377-analytic-0377|AN0377 - Detection of JetBrains or VSCode tunnel profile creation followed by unusual persistent SSH or IDE-based tunnel communications to devtunnel APIs.]]
>     - Log Sources
>       - macos:unifiedlog - process: code or jetbrains-gateway launching with --tunnel or --remote
>       - macos:unifiedlog - creation of ~/.vscode-cli/code_tunnel.json
>       - NSM:Flow - HTTPs connection to tunnels.api.visualstudio.com
>     - Mutable Elements
>       - ParentProcessName - Helps scope tunnel launch context to non-interactive or suspicious parent processes.
>       - RemoteTunnelPersistence - Allows tracking of tunnel re-establishment across reboots for persistence.
>       - RemoteFlag - May include values like --remote, -R, or embedded ssh arguments passed by IDEs
>       - LaunchAgentPath - If the IDE uses persistence via LaunchAgents, defenders may choose where to monitor for tunnel auto-launching
>       - TunnelReconnectInterval - Frequency of retry attempts for tunnel reconnection can affect correlation window
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0411-analytic-0411|AN0411 - Adversary spawns command-line tools (e.g., del, cipher /w, SDelete) or scripts to recursively delete or overwrite user/system files. This may be correlated with abnormal file IO...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=23
>     - Mutable Elements
>       - TargetFilename - Filter file deletion activity to sensitive locations (e.g., %System32%, Documents, DB paths).
>       - ProcessCommandLine - Tune for aggressive overwrite flags (e.g., /w, /q, /s) or temp file overwrites.
>       - VolumeThreshold - Threshold of unique file deletions or modifications within time window.
>       - TimeWindow - Correlate rapid file delete/overwrite behavior from same process/user.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>   - [[kb/mitre/analytics/AN0428-analytic-0428|AN0428 - Detection of raw access to physical drives, modification of boot records (MBR/VBR), and suspicious file creation or alteration within the EFI System Partition (ESP). Correlates...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=9
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - KnownGoodMBRHashes - Baseline hashes of clean MBR/VBR sectors for comparison
>       - ESPFileWhitelist - Approved EFI executables within ESP directories
>       - TimeWindow - Correlation window between privileged access, raw disk modification, and EFI file creation
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0054-drive-access|Drive Access]]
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
>   - [[kb/mitre/analytics/AN0484-analytic-0484|AN0484 - Forged web cookies on Windows endpoints can be detected by monitoring unusual modifications of browser cookie stores (e.g., Chrome SQLite DB, Edge cache) by processes outside of...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4624, 4648
>     - Mutable Elements
>       - BrowserCookiePaths - List of monitored cookie file paths on Windows systems.
>       - ProcessWhitelist - Approved processes allowed to write to browser cookie stores.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0498-analytic-0498|AN0498 - Correlated evidence of anomalous browser/network behavior (suspicious external resource fetches and script injection patterns) followed by atypical child processes, ephemeral ex...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Application - Browser or plugin/application logs showing script errors, plugin enumerations, or unusual extension load events
>       - etw:Microsoft-Windows-Kernel-Process - Memory Modification / Unmapped module load or suspicious RWX allocations in the process space of a browser process
>       - WinEventLog:Sysmon - EventCode=11
>       - NSM:Flow - http.request: HTTP requests and responses for specific script resources, unexpected content-types (application/octet-stream for script URLs), suspicious referrers, or obfuscated javascript resources
>     - Mutable Elements
>       - TimeWindow - Correlation time window between suspicious network fetch and subsequent process/file events. Tweak for environment latency and caching; default 2 minutes.
>       - KnownGoodDomainsList - Allowlist of high-volume, benign domains used by corporate sites or CDNs to reduce false positives.
>       - PayloadEntropyThreshold - Entropy threshold for downloaded script/binary content to surface likely obfuscated/packed payloads.
>       - UserContext - Exclude or treat differently known administrative service accounts or build machines versus end-user contexts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0499-analytic-0499|AN0499 - Correlated evidence of browser or webview fetches to uncommon domains or mutated JS resources (proxy/NGFW logs + Zeek/HTTP logs) followed by unexpected interpreters or script en...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: execve calls where a browser/webview process is parent and child is interpreter (python, sh, ruby) or downloader (curl, wget)
>       - linux:syslog - Application or browser logs (webview errors, plugin enumerations) indicating suspicious script evaluation or plugin loads
>       - NSM:Flow - http::response: HTTP responses with suspicious content-type for scripts, long obfuscated javascript bodies, or redirects to exploit kit domains
>       - linux:Sysmon - New files in /tmp, /var/tmp, $HOME/.cache, executed within TimeWindow after browser HTTP fetch
>       - NSM:Connections - Outbound connections from newly spawned child processes or from the browser to uncommon endpoints or on anomalous ports
>     - Mutable Elements
>       - TempPathPatterns - Paths used for staging differ by distro and package manager; tune to include company-specific temp paths or exclude known benign build machines.
>       - UserShellWhitelist - Whitelist known server/service accounts or CI/CD runners where shell executions are expected.
>       - DomainRarityThreshold - Threshold for flagging domains based on internal popularity vs global rarity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0500-analytic-0500|AN0500 - Correlated evidence where Safari/Chrome/WebKit-based processes issue network requests for uncommon or obfuscated JS resources followed by spawning of script interpreters, launch...]]
>     - Log Sources
>       - macos:unifiedlog - Logs from unifiedlogging that show browser crashes, plugin enumerations, extension installs or errors around the same time as suspicious network fetches
>       - macos:unifiedlog - process_create: Process creation where parent is Safari/Google Chrome and child is script interpreter or signed-but-unusual helper binary
>       - macos:unifiedlog - New files written to /var/folders, /tmp, ~/Library/Caches, or ~/Downloads by browser context or its children
>       - NSM:Flow - HTTP/HTTPS requests for script resources flagged by content inspection (excessive obfuscation, eval usage, unusual redirects)
>       - macos:unifiedlog - Anomalous dyld dynamic library loads or RWX memory mappings in browser process
>     - Mutable Elements
>       - SleepyUserThreshold - Volume thresholds for interactive user browsing vs. automated systems (e.g., shared kiosks) — tune to reduce FP in heavy-browsing employees.
>       - ExtensionInstallPolicy - Policy setting that influences how extension installs are treated: strict policy reduces FP from known extension behavior.
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0516-analytic-0516|AN0516 - Correlate suspicious file transfers over SMB or Admin$ shares with process creation events (e.g., cmd.exe, powershell.exe, certutil.exe) that do not align with normal administra...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=5140
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TimeWindow - Time period between file transfer and execution used to correlate events
>       - UserContext - Accounts allowed to perform legitimate administrative transfers
>       - FilePathWhitelist - Exclude known legitimate software update directories
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0102-network-share-access|Network Share Access]]
>   - [[kb/mitre/analytics/AN0517-analytic-0517|AN0517 - Monitor scp, rsync, curl, sftp, or ftp processes initiating transfers to internal systems combined with file creation events in unusual directories. Correlate transfer activity...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Invocation of scp, rsync, curl, or sftp
>       - auditd:FILE - create: New file created in system binaries or temp directories
>     - Mutable Elements
>       - AllowedTools - Define legitimate transfer utilities expected in the environment
>       - DestinationDirectories - Restrict to suspicious or non-standard directories for transferred files
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0518-analytic-0518|AN0518 - Detect anomalous use of scp, rsync, curl, or third-party sync apps transferring executables into user directories. Correlate new file creation with immediate execution events.]]
>     - Log Sources
>       - macos:unifiedlog - Execution of scp, rsync, curl with remote destination
>       - macos:unifiedlog - File created in ~/Library/LaunchAgents or executable directories
>     - Mutable Elements
>       - SyncApplications - Whitelisted apps like Dropbox or OneDrive if sanctioned
>       - EntropyThreshold - Adjust threshold for unusual filenames/hashes transferred internally
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0531-analytic-0531|AN0531 - Automated execution of native utilities and scripts to discover, enumerate, and exfiltrate files and clipboard content. Focus is on detecting repeated file access, scripting eng...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - TimeWindow - Defines the lookback period for identifying burst activity or patterns in process/file events.
>       - SuspiciousFileExtensions - Tunable list of file extensions associated with collection (e.g., .pdf, .docx).
>       - ProcessCountThreshold - The number of times a process executes before considered anomalous.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0540-analytic-0540|AN0540 - Detection of known tools or malware flagged by antivirus, followed by a near-term drop of a similar binary with modified signature and resumed activity (execution, C2, or persis...]]
>     - Log Sources
>       - WinEventLog:Application - EventCode=1000
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - AVAlertMessage - Vendor-specific signature string or detection message that can be correlated to threat intel context.
>       - TimeWindow - The time between AV alert and similar file/process activity (e.g., 5–30 minutes)
>       - FilenameSimilarityThreshold - String or hash similarity thresholds between original and modified binary.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0556-analytic-0556|AN0556 - Detect suspicious file creation, modification, or deletion in stored data directories (e.g., `/var/lib/mysql/`, `/var/log/`, mail spools). Identify shell commands interacting di...]]
>     - Log Sources
>       - auditd:SYSCALL - open, unlink, rename: File creation or deletion involving critical stored data
>       - auditd:SYSCALL - write: Modification of structured stored data by suspicious processes
>     - Mutable Elements
>       - WatchedPaths - Environment-specific paths where business-critical stored data resides.
>       - CommandExclusions - Legitimate scripts/utilities excluded to minimize false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0576-analytic-0576|AN0576 - Cause→effect chain: (1) A user or service launches an indirection utility (e.g., forfiles.exe, pcalua.exe, wsl.exe, scriptrunner.exe, ssh.exe with -o ProxyCommand/LocalCommand)....]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - TimeWindow - Correlation window between indirect launcher and spawned child/network activity (e.g., 10–30 minutes).
>       - AllowedUtilities - Utilities permitted on admin/Jumphosts (forfiles, wsl, ssh) to reduce noise.
>       - HighRiskChildren - Child images that indicate abuse (powershell.exe, cmd.exe, rundll32.exe, regsvr32.exe, mshta.exe, msiexec.exe, curl.exe, bitsadmin.exe).
>       - UserContext - Raise severity when the actor is a standard/interactive user on a workstation rather than a server or CI agent.
>       - DestCIDRs - Known-good egress networks for SSH/WSL activity to suppress expected admin automations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0602-analytic-0602|AN0602 - High-frequency file write operations using uncommon extensions, followed by ransom note creation, registry tampering, or shadow copy deletion. Often uses CLI tools like vssadmin...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=2
>     - Mutable Elements
>       - FileExtension - Non-standard or randomly generated file extensions may indicate encrypted content.
>       - TargetFolder - Focus on user document folders, network shares, or system paths like %System32%.
>       - TimeWindow - Correlate rapid writes and renames within seconds across high file count.
>       - CommandLine - Flag common ransomware tools or functions (vssadmin delete shadows /all /quiet).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0614-analytic-0614|AN0614 - Detection of Windows container escape attempts by observing processes accessing host directories, symbolic link abuse, or privilege escalation attempts. Defenders may detect ano...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - RestrictedHostDirs - Critical system paths containers should not access (e.g., C:\Windows, C:\ProgramData).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0630-analytic-0630|AN0630 - Detects behavior where files with non-executable or misleading extensions (e.g., .jpg, .txt) are created or modified but subsequently executed as binaries based on internal file...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - benign_extensions - List of non-executable file types commonly used to mask payloads (.jpg, .txt, .gif)
>       - monitored_directories - Targeted directories for initial access and downloads (e.g., %TEMP%, Downloads, AppData)
>       - MagicByteMismatchThreshold - Detection tolerance for mismatches between extension and file signature (magic bytes)
>       - TimeWindow - Time range between file creation and first execution
>       - ParentProcessAnomalyScore - Anomaly score threshold for suspicious parent-child process combinations
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0645-analytic-0645|AN0645 - Detects adversarial abuse of systemd timers by correlating file creation/modification of .timer and .service units in system directories with the execution of abnormal child pro...]]
>     - Log Sources
>       - auditd:SYSCALL - creat, open, write on /etc/systemd/system and /usr/lib/systemd/system
>       - auditd:SYSCALL - execve logging for /usr/bin/systemctl and systemd-run
>       - linux:osquery - file_events
>     - Mutable Elements
>       - TimerIntervalThreshold - The interval threshold used to determine if a newly created timer is unusually frequent or immediate (e.g., < 5 minutes).
>       - ParentProcessID - Whether the child process has a parent PID of 1, indicating systemd as the invoker. Can be tuned to include known benign cases.
>       - UserContext - User under which the timer/service is created or executed (e.g., root vs. non-root).
>       - TimerCreationPath - The path where the timer or service file is created; system-wide vs. user space can be scoped.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0651-analytic-0651|AN0651 - Detect the creation or modification of common media file formats (e.g., .jpg, .png, .wav) following suspicious process activity like compression or encryption, especially when p...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - NSM:Flow - Session Transfer Content
>     - Mutable Elements
>       - FileExtensionFilter - Allows tuning of monitored file types (e.g., .jpg, .png, .docx).
>       - PayloadEntropyThreshold - Threshold for flagging potential hidden data in outbound payloads.
>       - ExecutionToExfilTimeWindow - Time window between media creation and network transmission.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0653-analytic-0653|AN0653 - Abnormal usage of Preview, ImageMagick, or binary editors to alter images/documents, followed by exfiltration or outbound connections with mismatched file MIME types or payload...]]
>     - Log Sources
>       - macos:unifiedlog - File creation
>       - macos:osquery - process_events
>       - NSM:Flow - C2 exfiltration
>     - Mutable Elements
>       - ParentProcessBaseline - Allow tuning based on expected apps calling image-editing tools.
>       - TimeDelta - Gap between file manipulation and outbound connection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0655-analytic-0655|AN0655 - Detection of spearphishing attachments by correlating suspicious email delivery with subsequent file creation and abnormal process execution (e.g., Office spawning PowerShell or...]]
>     - Log Sources
>       - m365:unified - Send/Receive: Inbound emails with attachments from suspicious or spoofed senders
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - AttachmentExtensions - List of high-risk extensions to monitor (e.g., .exe, .js, .vbs, .docm, .xlsm).
>       - SuspiciousParentChildPairs - Process lineage patterns considered malicious (e.g., winword.exe → powershell.exe).
>       - TimeWindow - Correlation window between email receipt, file creation, and process execution.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0657-analytic-0657|AN0657 - Phishing attachment detection on macOS through correlation of Mail app logs, file creation in user directories, and abnormal process execution (e.g., Preview.app or Mail.app spa...]]
>     - Log Sources
>       - macos:unifiedlog - Inbound messages with attachments from suspicious domains
>       - macos:unifiedlog - Execution of Terminal, osascript, or other interpreters originating from Mail or Preview
>       - macos:unifiedlog - Attachment files written to ~/Downloads or temporary folders
>     - Mutable Elements
>       - ExecutionDelayThreshold - Time delay between attachment download and execution considered suspicious.
>       - SuspiciousParentApps - Parent processes expected to rarely spawn child processes (e.g., Mail.app, Preview.app).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0659-analytic-0659|AN0659 - Detection of edits or additions to /etc/rc.common, /Library/StartupItems, or /System/Library/StartupItems and associated script execution during login or reboot.]]
>     - Log Sources
>       - macos:unifiedlog - process events
>       - fs:fsusage - file activity
>     - Mutable Elements
>       - script_name - Name of script or LaunchDaemon plist is tunable across environments
>       - event_interval - Time window between modification and reboot/login
>       - file_permission - Permissions on modified RC files can vary between systems
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0666-analytic-0666|AN0666 - Adversary uses compromised instance credentials or web application access to deface content hosted in S3 buckets, Azure Blob Storage, or GCP Buckets.]]
>     - Log Sources
>       - CloudTrail:PutObject - PutObject
>       - AWS:CloudTrail - GetObject, CopyObject
>     - Mutable Elements
>       - BucketNameRegex - Patterns of S3 or GCP buckets used for static website hosting may vary by organization.
>       - IAMRoleContext - Some uploads may appear benign unless enriched with user/role metadata.
>     - Data Components
>       - [[kb/mitre/data-components/DC0025-cloud-storage-access|Cloud Storage Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0676-analytic-0676|AN0676 - Unusual database command-line access (e.g., `psql`, `mysql`, `mongo`) from non-admin users, occurring outside typical automation windows or without known service context. Often...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of CLI tools like psql, mysql, mongo, sqlite3
>       - auditd:PATH - Creation of files with extensions .sql, .csv, .sqlite, especially in user directories
>       - NSM:Flow - http::post: Outbound HTTP POST from host shortly after DB export activity
>     - Mutable Elements
>       - AllowedDBClients - List of user or automation accounts expected to use database clients
>       - DumpFilePattern - Filename patterns used to identify data dumps (e.g., *.sql, backup_*.csv)
>       - TimeWindow - Time threshold for correlating execution, file write, and outbound transfer
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0677-analytic-0677|AN0677 - Database client execution (e.g., sqlcmd.exe, isql.exe) by users or from locations not tied to enterprise automation or backups. Often followed by creation of .sql/.bak/.csv file...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - KnownDBToolPaths - Directories where legitimate database tools are installed
>       - ExportExtensionPatterns - List of file extensions commonly used for DB exports
>       - MaxTransferVolume - Threshold for outbound data volume that may suggest large DB dumps
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0678-analytic-0678|AN0678 - Execution of Java-based or CLI database tools (e.g., DBeaver, Beekeeper, mysql, psql) from user profiles not tied to dev/admin roles, especially when followed by file writes and...]]
>     - Log Sources
>       - macos:unifiedlog - Process start of Java or native DB client tools
>       - macos:unifiedlog - Writes of .sql/.csv/.xlsx files to user documents/downloads
>       - NSM:Flow - HTTPS API requests to Dropbox, iCloud, Google Drive, OneDrive shortly after DB tool usage
>     - Mutable Elements
>       - CloudSyncDomainList - FQDNs of sync services used to detect likely outbound DB leakages
>       - UserPrivilegeLevel - Whether to treat low-privilege users accessing DB tools as higher risk
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0698-analytic-0698|AN0698 - User-initiated installation of Python (pip), NodeJS (npm), or other language libraries, followed by unexpected network connections, credential access, or startup file modificati...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of pip, npm, gem, or similar package managers
>       - auditd:PATH - New .py/.js/.sh files written to ~/.local/, ~/.cache/, or /tmp/ within 5 min of package install
>       - NSM:Flow - http::request: Network connection to package registry or C2 from interpreter shortly after install
>     - Mutable Elements
>       - PackageManagerList - Monitored package managers (e.g., pip, npm, gem, poetry, conda)
>       - InstallWritePaths - Directories to watch for post-install execution artifacts (e.g., ~/.local/, /usr/lib/python3.8/site-packages/)
>       - UserContextScope - Filter to focus on non-system accounts (e.g., interactive shell users)
>       - TimeWindow - Correlate install command to subsequent network/file activity (default: 5 min)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0699-analytic-0699|AN0699 - Execution of `pip.exe`, `npm.cmd`, or MSI installers within user context, followed by script interpreter startup (e.g., python.exe) or PowerShell with unusual child processes or...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - AllowedParentProcesses - Filter expected automation tools (e.g., enterprise installers, known IDEs)
>       - InstallPathsToWatch - Suspicious post-install write paths (e.g., %APPDATA%, %TEMP%)
>       - ExecutableEntropyThreshold - Used for evaluating if dropped files are packed/obfuscated
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0701-analytic-0701|AN0701 - Detects the creation or modification of `.service` unit files in system/user-level directories, combined with execution of `systemctl`, `service`, or dynamically created drop-in...]]
>     - Log Sources
>       - auditd:SYSCALL - write, open, or rename to /etc/systemd/system/*.service
>       - auditd:SYSCALL - modification of existing .service file
>       - auditd:SYSCALL - execution of systemctl or service with enable/start parameters
>       - auditd:SYSCALL - fork/exec of service via PID 1 (systemd)
>       - linux:osquery - newly registered unit file with ExecStart pointing to unknown binary
>     - Mutable Elements
>       - ServicePathRegex - Regex filters for systemd unit locations (e.g., `/etc/systemd/system/*.service`, `/lib/systemd/system/`)
>       - ExecStartPathAllowlist - Allowlist of trusted `ExecStart` binary paths (e.g., `/usr/bin/`, `/bin/`)
>       - UserContextFilter - List of usernames that are authorized to define user-level services
>       - FileEntropyThreshold - Entropy level of binaries referenced in `ExecStart` to detect packed or obfuscated payloads
>       - SystemctlOperationSet - Flags suspicious combinations such as `systemctl enable` + `systemctl start` within short interval
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0714-analytic-0714|AN0714 - Adversary installation or use of RMM software (e.g., TeamViewer, AnyDesk, ScreenConnect) followed by outbound beaconing or remote session establishment]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Microsoft-Windows-Windows Firewall With Advanced Security/Firewall - new rule allowing inbound or outbound connections for remote desktop software
>     - Mutable Elements
>       - Image - RMM software can vary; defenders should update rules to account for additional binaries (e.g., ConnectWise, Zoho Assist)
>       - DestinationPort - RMM software may use configurable or random high ports outside of standard (e.g., 7070, 5650)
>       - ParentImage - Expected parent process may vary in different enterprise contexts
>       - TimeWindow - Correlation window for install-to-beacon or process-to-network event should match operational environment
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0051-firewall-rule-modification|Firewall Rule Modification]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0765-analytic-0765|AN0765 - Correlates creation/modification of systemd service files or /etc/init.d scripts with outlier process behavior during boot]]
>     - Log Sources
>       - auditd:SYSCALL - creat
>       - auditd:SYSCALL - write
>       - auditd:SYSCALL - Execution of binaries located in /etc/init.d/ or systemd service paths
>     - Mutable Elements
>       - FilePath - Organizations may use different init systems or custom startup paths
>       - UserContext - Autostart scripts should run as root or system users; deviations are suspect
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0774-analytic-0774|AN0774 - Unusual modification of boot records (MBR, VBR) or EFI partitions not associated with legitimate patch cycles or OS upgrades. Registry or WMI events associated with firmware upd...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=9
>     - Mutable Elements
>       - AllowedFirmwareUpdateTools - Legitimate vendor tools or processes authorized to modify firmware or boot records.
>       - TimeWindow - Correlating boot-sector modification with subsequent reboot events.
>       - EntropyThreshold - Heuristic threshold for detecting obfuscated/packed boot code.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0054-drive-access|Drive Access]]
>   - [[kb/mitre/analytics/AN0782-analytic-0782|AN0782 - Monitors for compression tool usage (e.g., 7zip, WinRAR, MakeCab) that follows or precedes file modification, suspicious file types (e.g., .exe, .dll) being compressed, or dropp...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - CompressedFileType - Zip, .rar, .cab, .gz – tune based on expected legitimate use of compression in environment
>       - SFXExecutionDelay - Expected time between archive unpacking and first execution – short delays are suspicious
>       - UserContext - Restrict detection to non-admin or interactive users if excessive FPs from sys admin activity
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0797-analytic-0797|AN0797 - Cause→effect chain: (1) A client app (browser, Office, PDF/Flash/reader) experiences a crash/abnormal exit or loads from an unusual location, then (2) drops or modifies a file i...]]
>     - Log Sources
>       - WinEventLog:Application - EventCode=1000
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TimeWindow - Correlation window (e.g., 15m) between crash/write/child/network.
>       - HighRiskChildren - List of child processes that should rarely spawn from Office/browsers (powershell.exe, cmd.exe, wscript.exe, mshta.exe, rundll32.exe, regsvr32.exe, msiexec.exe, curl.exe).
>       - UserPaths - Writable paths to watch (Downloads, %TEMP%, %APPDATA%, OneDrive, Office startup folders).
>       - AllowedPlugins - Known add-ins/extensions and updater binaries to reduce noise.
>       - EgressAllowlist - Known update/CDN domains and proxy egress CIDRs for suppression.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0820-analytic-0820|AN0820 - User opens a downloaded document/installer leading to EndpointSecurity file create in ~/Downloads or ~/Library paths then an exec of a suspicious utility (osascript, bash/zsh, c...]]
>     - Log Sources
>       - macos:unifiedlog - process_exec: image in {/bin/bash,/bin/zsh,/usr/bin/osascript,/usr/bin/python*,/usr/bin/curl,/usr/bin/ssh,/usr/bin/open} AND parent in {Preview, TextEdit, Microsoft Word, Microsoft Excel, AdobeReader, Archive Utility, Finder}
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_CREATE: path under /Users/*/(Downloads|Desktop|Library/*/Containers|Library/Group Containers) AND extension in SuspiciousExtensions
>     - Mutable Elements
>       - TimeWindow - Correlation window between file create and exec (e.g., ≤10m).
>       - QuarantineRequired - Require com.apple.quarantine attribute present on the file for higher fidelity.
>       - ParentApps - Approved document viewers/editors to anchor lineage.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0821-analytic-0821|AN0821 - User or desktop application writes a new file to ~/Downloads, /tmp, or mounted removable media followed by execve of a risky interpreter/loader (bash, sh, python, perl, php, nod...]]
>     - Log Sources
>       - auditd:SYSCALL - open/create/rename: name in (/home/*/Downloads/*|/tmp/*|/run/user/*|/media/*) AND ext in SuspiciousExtensions
>       - auditd:SYSCALL - execve: exe in {/bin/bash,/bin/sh,/usr/bin/python*,/usr/bin/perl,/usr/bin/php,/usr/bin/node,/usr/bin/curl,/usr/bin/wget,/usr/bin/xdg-open,/usr/bin/ssh,/usr/bin/rundll32 (wine)} AND ppid process is a document viewer/browser
>     - Mutable Elements
>       - TimeWindow - Correlation window for audit events (e.g., ≤5m).
>       - DesktopParentMap - Map common desktop apps (libreoffice, evince, firefox, chromium) for lineage anchoring.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0832-analytic-0832|AN0832 - Detects execution of archiving utilities (tar, gzip, bzip2, xz, zip, openssl) followed by suspicious archive file creation. Correlates archive creation in temporary or staging d...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of tar, gzip, bzip2, xz, zip, or openssl with compression/encryption arguments
>       - auditd:FILE - create: Creation of archive files in /tmp, /var/tmp, or user home directories
>     - Mutable Elements
>       - ArchiveCommands - List of archiving utilities considered suspicious.
>       - MonitoredDirectories - Paths where archive creation is flagged as unusual (e.g., /tmp, /var/tmp).
>       - TimeWindow - Correlation window for linking utility execution with archive creation.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0833-analytic-0833|AN0833 - Detects invocation of macOS-native archiving utilities (zip, ditto, hdiutil) or openssl used for encryption. Correlates execution with archive or encrypted file creation (.zip,...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of zip, ditto, hdiutil, or openssl by processes not normally associated with archiving
>       - macos:unifiedlog - Creation of .zip, .dmg, .tar.gz files in /Users, /tmp, or application directories
>     - Mutable Elements
>       - AllowedArchivers - Business-approved applications permitted to create archives (e.g., backup agents).
>       - UserContext - Flag archiving under privileged or service accounts as higher risk.
>       - PayloadEntropyThreshold - Entropy threshold for detecting encrypted archives versus normal compression.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0854-analytic-0854|AN0854 - Adversary modifies GPO containers or files under SYSVOL using LDAP, ADSI, PowerShell (e.g., New-GPOImmediateTask) or GUI tools. This includes directory object changes (e.g., gPC...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=5136
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Security - EventCode=4704
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - ObjectDN - Focus detection on AD paths like CN=Policies,CN=System,DC=domain,DC=com.
>       - TargetFilename - Target specific files like ScheduledTasks.xml or GptTmpl.inf in SYSVOL.
>       - TimeWindow - Correlate GPO object change and SYSVOL file modification within N seconds.
>       - UserContext - Alert on unexpected modification by non-admins or uncommon accounts.
>       - CommandLine - Flag usage of GPO manipulation tools like Set-GPRegistryValue, New-GPOImmediateTask.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>   - [[kb/mitre/analytics/AN0856-analytic-0856|AN0856 - Correlated file access to insecure credential files (e.g., *.env, *.xml, *.ps1) followed by suspicious process execution or authentication using retrieved credentials. Detected...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4624, 4648
>     - Mutable Elements
>       - FileNamePattern - Patterns like *.env, *credential* can be tuned to reduce noise or catch custom implementations
>       - ProcessAccessScope - Defines scope of access (e.g., only untrusted parent processes or high-risk processes)
>       - TimeWindow - Time delta between credential file access and use in logon attempt
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0873-analytic-0873|AN0873 - Detection of browser-based downloads from HTML sources that trigger file creation in temp or user directories followed by execution of new files within short timeframes and susp...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:osquery - file_events
>     - Mutable Elements
>       - DownloadPathRegex - Regular expressions for common download paths (e.g., /tmp/, ~/Downloads/)
>       - ExecutableTriggerWindow - Tunable range for follow-up process execution from dropped file (e.g., 5–15 minutes)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0910-analytic-0910|AN0910 - Execution of QEMU, KVM, or VirtualBox processes with unusual flags (e.g., '-nographic', '-snapshot'). File creation of VM images in atypical directories. Defender view: monitori...]]
>     - Log Sources
>       - auditd:SYSCALL - execve calls for qemu-system*, kvm, or VBoxHeadless
>       - auditd:SYSCALL - File creations of *.qcow2, *.vdi, *.vmdk outside standard VM directories
>     - Mutable Elements
>       - ImageDirectoryWhitelist - Legitimate VM image storage paths to reduce false positives.
>       - UserContext - Correlate suspicious VM execution with non-admin or service accounts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0914-analytic-0914|AN0914 - Detects ELF binaries written to disk that demonstrate anomalous file size or entropy, quickly followed by execution or memory region writes into remote processes (e.g., using pt...]]
>     - Log Sources
>       - auditd:SYSCALL - write
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - SYSCALL ptrace/mprotect
>     - Mutable Elements
>       - BinarySizeThreshold - Used to flag binaries much larger than typical shell utilities or payloads
>       - MemoryWriteTargets - Which processes are allowed ptrace/mprotect – can limit to suspicious child-to-parent targeting
>       - ExecutionAfterWriteWindow - Temporal threshold for file write to execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0938-analytic-0938|AN0938 - Correlation of package install event with execution of postinstall scripts containing unknown binaries or abnormal CLI usage. Look for `/usr/sbin/installer` execution followed b...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of /usr/sbin/installer spawning child process from within /private/tmp or package contents
>       - macos:unifiedlog - Creation or modification of postinstall scripts within .pkg or .mpkg contents
>     - Mutable Elements
>       - ScriptLocation - Path to postinstall script varies depending on .pkg packaging and user temp directories.
>       - ParentProcessName - Installers may vary (e.g., /usr/sbin/installer, Jamf, Munki).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0939-analytic-0939|AN0939 - Detection of maintainer scripts (e.g., postinst, preinst) being modified or executed during dpkg or rpm operations. Watch for script content that spawns additional processes or...]]
>     - Log Sources
>       - auditd:SYSCALL - Execution of dpkg or rpm followed by fork/execve from within postinst, prerm, etc.
>       - auditd:SYSCALL - write
>     - Mutable Elements
>       - ScriptName - May be postinst, preinst, prerm, or postrm depending on packaging system
>       - PackageManager - Depends on system: dpkg, apt, rpm, yum, etc.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0940-analytic-0940|AN0940 - Detection of msiexec.exe running installer packages that result in anomalous process creation. Look for unexpected binaries executed by msiexec or custom action DLLs in the temp...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - InstallerParent - Could be msiexec.exe or third-party wrapper like setup.exe.
>       - ChildImagePath - Payload paths vary based on where installer extracts to (e.g., %TEMP%, C:\Users\Public).
>       - ExecutionTimeWindow - Threshold for how soon a payload must run after msiexec to be considered related.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0949-analytic-0949|AN0949 - Monitors for unexpected modifications of system or application binaries, particularly signed executables. Correlates file write events with subsequent unsigned or anomalously si...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=2
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - MonitoredPaths - Define critical directories (e.g., C:\Windows\System32, Program Files) for binary integrity checks
>       - SignatureValidation - Adjust enforcement level of digital signature verification based on enterprise risk appetite
>       - TimeWindow - Correlate file modification with subsequent process execution within a defined time window
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0962-analytic-0962|AN0962 - A user is socially engineered (web page, email, document) to open Run/PowerShell/CMD and paste an obfuscated one-liner. The chain is: (1) user context active in a browser/email/...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - NSM:Flow - HTTP(S) requests with User-Agents typical of PowerShell or curl from desktop; or URIs matching paste-inspired payload hosts
>     - Mutable Elements
>       - TimeWindow - Correlation horizon from parent app (browser/email/office) to interpreter spawn (e.g., 15 minutes).
>       - ParentProcessAllowList - Legitimate automation that spawns PowerShell/CMD from Office/Email/Browser.
>       - SuspiciousArgPatterns - List of command-line substrings indicating pasted one-liners (e.g., '-enc', 'FromBase64String', 'IEX(', 'DownloadString', 'Invoke-WebRequest', 'curl|wget.*\|\s*(sh|bash|powershell)').
>       - WritePaths - Directories treated as risky for first-stage drops (%TEMP%, %APPDATA%, %PUBLIC%).
>       - OutboundCIDRBlockList - Internet ranges/domains to alert on for first-run egress.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0963-analytic-0963|AN0963 - User pastes a multi-line or one-liner into a terminal (bash/zsh) that downloads/decodes and executes content. Chain: terminal exec of curl/wget/bash/sh with pipe to interpreter...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: exe in (/usr/bin/bash,/usr/bin/sh,/usr/bin/zsh,/usr/bin/python*) AND cmdline matches '(curl|wget).*(\||\|\s*sh|bash)|base64\s*-d|python\s*-c'
>       - auditd:SYSCALL - open: File creation under /tmp, /var/tmp, ~/.cache with executable bit or shell shebang
>       - NSM:Flow - New egress to Internet by the same UID/host shortly after terminal exec
>     - Mutable Elements
>       - TerminalProcessNames - Gui/tty terminals to monitor (gnome-terminal, konsole, iTerm2, tmux).
>       - RiskyFilePaths - Temp/cache paths to watch for first-stage drops.
>       - AnomalousUserSet - Users who should never run curl/wget or compilers.
>       - TimeWindow - Exec→file→egress correlation window (e.g., 10 minutes).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0964-analytic-0964|AN0964 - User pastes an obfuscated command into Terminal.app/iTerm2 that decodes or downloads code and executes. Detects Terminal/iTerm2 spawning bash/zsh/python with suspicious pipeline...]]
>     - Log Sources
>       - macos:unifiedlog - exec: ParentImage in (Terminal, iTerm2) AND Image in (/bin/zsh,/bin/bash,/usr/bin/python*) AND CommandLine matches '(curl|wget).*(\||\|\s*sh|bash)|base64 -D|python -c'
>       - macos:osquery - Interpreter exec with suspicious arguments as above
>       - macos:unifiedlog - create: New files in /tmp or ~/Library/Application Support/* with executable or script extensions
>       - NSM:Flow - Egress to non-approved networks from host after terminal exec
>     - Mutable Elements
>       - ParentAppScope - Terminal apps to treat as user-paste origins (Terminal, iTerm2, VSCode integrated terminal).
>       - CommandPatternList - macOS-specific one-liner traits (pbpaste|base64 -D|curl ... | sh).
>       - AllowListedDevUsers - Developers/automation accounts expected to run such commands.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0983-analytic-0983|AN0983 - Detects processes or binaries executed from trusted directories (e.g., System32) or using trusted names (e.g., svchost.exe) where the metadata, hash, or parent process does not...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - trusted_directory_list - Paths such as C:\Windows\System32 that adversaries may abuse
>       - process_baseline_age - Time window to determine process novelty (e.g., 30 days)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0992-analytic-0992|AN0992 - Detect suspicious file creations and process executions triggered by browser activity (e.g., injected payloads written to %AppData% or Temp directories, then executed). Correlat...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>       - NSM:Flow - Unexpected script or binary content returned in HTTP response body
>     - Mutable Elements
>       - MonitoredExtensions - File extensions to flag (exe, dll, js, vbs, sh, etc.).
>       - SuspiciousParentProcesses - Browser processes (chrome.exe, firefox.exe, edge.exe, etc.) monitored as possible parents for malicious activity.
>       - RedirectList - List of suspicious domains or URLs used for malicious redirects.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0993-analytic-0993|AN0993 - Detect curl/wget commands saving executable/script payloads to /tmp or /var/tmp followed by execution. Monitor packet captures or IDS/IPS alerts for injected responses or mismat...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of curl or wget writing files to /tmp/* followed by chmod or execution
>       - WinEventLog:Sysmon - File creation of suspicious scripts/binaries in temporary directories
>       - NSM:Flow - Injected content responses with unexpected script/malware signatures
>     - Mutable Elements
>       - TempDirectories - Directories such as /tmp and /var/tmp where injected files are often written.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0994-analytic-0994|AN0994 - Monitor unified logs for processes spawned from Safari or other browsers that immediately load scripts or executables. Detect file drops in ~/Library/Caches or ~/Downloads that...]]
>     - Log Sources
>       - macos:unifiedlog - Child processes of Safari, Chrome, or Firefox executing scripting interpreters
>       - macos:unifiedlog - File creation of unsigned binaries/scripts in user cache or download directories
>       - NSM:Flow - Content injection observed in HTTPS responses with mismatched certificates or altered payloads
>     - Mutable Elements
>       - MonitoredDirectories - macOS-specific directories where malicious payloads may be written.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1008-analytic-1008|AN1008 - Detect abnormally high volume of inbound email messages or repetitive attachments being delivered to a single mailbox within a short time window. Defenders should look for anoma...]]
>     - Log Sources
>       - m365:unified - Send/Receive: Unusual spikes in inbound messages to a single recipient
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - TimeWindow - Defines the aggregation interval (e.g., 5 minutes, 1 hour) for detecting spikes in inbound email traffic.
>       - RecipientThreshold - Defines maximum number of acceptable messages per user before triggering anomaly.
>       - AttachmentSizeThreshold - Defines the size threshold for repetitive attachments to be flagged.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1009-analytic-1009|AN1009 - Monitor mail server logs (e.g., Postfix, Sendmail) for excessive connections or inbound message counts targeting a single recipient. Correlate with repetitive attachment storage...]]
>     - Log Sources
>       - auditd:SYSCALL - File creation events in /var/mail or /var/spool/mail exceeding baseline thresholds
>       - Application:Mail - High-frequency inbound mail activity to a specific recipient address
>     - Mutable Elements
>       - MailVolumeThreshold - Tunable value for the maximum acceptable emails per minute per user.
>       - AttachmentPatternList - List of suspicious attachment extensions that may be abused for repetitive delivery.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1011-analytic-1011|AN1011 - Monitor unified logs and Mail.app activity for repetitive incoming messages with attachments. Defenders should look for large volumes of incoming mail stored under ~/Library/Mai...]]
>     - Log Sources
>       - macos:unifiedlog - Repetitive inbound email delivery activity logged within a short time window
>       - fs:fsusage - create: Attachment file creation in ~/Library/Mail directories
>     - Mutable Elements
>       - FileCountThreshold - Threshold for repetitive attachment files created within a defined interval.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN1033-analytic-1033|AN1033 - Detects adversary behavior where a file with a benign-looking first extension (e.g., .txt, .jpg) ends with a dangerous second extension (e.g., .exe, .scr), and is subsequently e...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - benign_extensions - List of extensions typically used to masquerade malicious files (.txt, .jpg, .doc, .pdf)
>       - dangerous_extensions - List of true executable extensions that may be abused (.exe, .scr, .hta, .lnk)
>       - monitored_paths - Specific directories to focus on (e.g., Downloads folder, %TEMP%, Desktop)
>       - TimeWindow - Duration between file creation and process execution to correlate activity
>       - UserContext - Whether the behavior occurs in a standard user session or elevated context
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1040-analytic-1040|AN1040 - Execution of file enumeration commands (e.g., 'dir', 'tree') from non-standard processes or unusual user contexts, followed by recursive directory traversal or access to sensiti...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - CommandLineRegex - Allows tuning based on tools/scripts used for enumeration (e.g., tree, dir /s /b)
>       - UserContext - Scoping for standard vs elevated or service accounts
>       - TimeWindow - Defines burst activity over short periods (e.g., >50 directory queries in 30s)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1061-analytic-1061|AN1061 - Unauthorized or anomalous loading of kernel-mode drivers or DLLs, concealed services, or abnormal modification of boot components indicative of rootkit activity.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=6
>       - WinEventLog:System - EventCode=7045
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - DriverSignatureStatus - Signed vs unsigned drivers; many environments restrict unsigned drivers, but some legacy systems allow them.
>       - TargetDirectory - Suspicious driver or DLL drop locations, e.g., \System32\Drivers\ or \Temp\
>       - UserContext - Rootkit installation via admin or SYSTEM account.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0079-driver-load|Driver Load]]
>   - [[kb/mitre/analytics/AN1064-analytic-1064|AN1064 - Correlates script execution or suspicious parent processes with creation or modification of encoded, compressed, or encrypted file formats (e.g., .zip, .7z, .enc) and abnormal c...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - PayloadEntropyThreshold - Tune entropy threshold to distinguish obfuscation from legitimate compression
>       - TimeWindow - Adjust correlation window between script execution and encoded file creation
>       - SuspiciousParentProcessList - Customize based on environment to include LOLBins or admin tools misused for obfuscation
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1066-analytic-1066|AN1066 - Monitors use of archive or encryption tools (zip, openssl) tied to user-scripted activity or binaries writing encoded payloads under /Users or /Volumes.]]
>     - Log Sources
>       - macos:unifiedlog - log stream --predicate 'processImagePath contains "zip" OR "base64"'
>       - macos:osquery - file_events
>     - Mutable Elements
>       - FilenameExtensionList - Tunable to identify uncommon or encrypted file formats (e.g., .enc, .b64, .xz)
>       - UserContext - Tune to prioritize unexpected file access by service accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1070-analytic-1070|AN1070 - Adversaries collecting local files via PowerShell, WMI, or direct file API calls often include recursive file listings, targeted file reads, and temporary file staging.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - TargetFilePathRegex - Allows tuning for file extensions or paths of sensitive data (e.g., *.xls, *.db, *.pdf).
>       - ParentProcessFilter - Used to scope monitoring to suspicious parent/child process trees like PowerShell or WMI spawning file reads.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN1108-analytic-1108|AN1108 - Unexpected file creation in web directories followed by web server processes (e.g., w3wp.exe) spawning command shells or script interpreters (e.g., cmd.exe, powershell.exe)]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4624, 4648
>       - NSM:Flow - Inbound HTTP POST with suspicious payload size or user-agent
>     - Mutable Elements
>       - WebRootPath - Custom web server directory depending on IIS or third-party hosting environment
>       - ParentProcess - Different server binaries (e.g., php-cgi.exe, apache.exe) that may launch scripts
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1109-analytic-1109|AN1109 - File creation of unauthorized script (e.g., .php, .sh) in /var/www/html followed by execution of unexpected system utilities (e.g., curl, bash, nc) by apache/nginx]]
>     - Log Sources
>       - auditd:SYSCALL - new file created in /var/www/html, /srv/http, or similar web root
>       - auditd:SYSCALL - apache2 or nginx spawning sh, bash, or python interpreter
>       - NSM:Flow - POST requests to .php, .jsp, .aspx files with high entropy body
>     - Mutable Elements
>       - WebRootPath - Web server root varies by distro and hosting configuration
>       - PayloadEntropyThreshold - Base64 or XOR encoded shells may exceed this value
>       - TimeWindow - Correlate file creation with process spawn within X seconds
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1126-analytic-1126|AN1126 - Creation or modification of `.plist` files in /Library/LaunchDaemons/, especially those with suspicious Program or ProgramArguments paths, combined with execution activity under...]]
>     - Log Sources
>       - macos:unifiedlog - launchd spawning processes tied to new or modified LaunchDaemon .plist entries
>       - fs:launchdaemons - file_create
>       - fs:launchdaemons - file_modify
>       - macos:unifiedlog - launchd loading new LaunchDaemon or changes to existing daemon configuration
>     - Mutable Elements
>       - ProgramPathRegex - Regex patterns to match anomalous executable paths or names in .plist files
>       - TimeWindow - Correlation window between file modification and launchd process execution
>       - UserContext - Admin or root context used during daemon installation
>       - UnsignedBinaryFlag - Whether the binary associated with the LaunchDaemon is signed or trusted
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1145-analytic-1145|AN1145 - Monitoring of file access to network shares (e.g., C$, Admin$) followed by unusual read or copy operations by processes not typically associated with such activity (e.g., PowerS...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=5145
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - ShareName - Organizations may use custom share paths outside of default C$, Admin$, etc.
>       - ProcessName - Common toolsets vary; defenders should tailor to unusual processes for their environment.
>       - TimeWindow - Time of day and access duration may need to be tuned to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0102-network-share-access|Network Share Access]]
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
>   - [[kb/mitre/analytics/AN1197-analytic-1197|AN1197 - Detects the modification or addition of Launch Agents or Startup Items to establish persistence. Adversaries may write plist or executable files to ~/Library/LaunchAgents/, /Lib...]]
>     - Log Sources
>       - macos:unifiedlog - launchservices or loginwindow events
>       - macos:fsevents - /Library/StartupItems/, ~/Library/LaunchAgents/
>     - Mutable Elements
>       - directory_path - Specific paths to monitor may differ across macOS versions or enterprise baselines.
>       - user_context - Different users may have unique LaunchAgents folders—tuning may be required.
>       - time_window - The correlation time between file creation and process execution may need to be adjusted for boot persistence.
>       - process_name - Specific startup binaries (e.g., bash, osascript) may vary across implementations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN1208-analytic-1208|AN1208 - Detects creation or modification of user-level Launch Agents in monitored directories using `.plist` files with suspicious `ProgramArguments` or `RunAtLoad` keys. Correlates fil...]]
>     - Log Sources
>       - macos:unifiedlog - launchctl load or boot-time plist registration
>       - fs:fsusage - write or chmod to ~/Library/LaunchAgents/*.plist
>       - fs:fsusage - modification of existing LaunchAgents plist
>       - macos:osquery - detection of new launch agents with suspicious paths or unsigned binaries
>     - Mutable Elements
>       - PlistDirectoryList - Monitored directories (e.g., `/Library/LaunchAgents`, `~/Library/LaunchAgents`) for plist drops
>       - PlistKeyMonitor - Monitored keys such as `RunAtLoad`, `KeepAlive`, or `ProgramArguments` for policy alignment
>       - ExecutablePathPattern - Patterns used to detect execution from non-standard or suspicious locations like `/tmp`, `/var`, or `/Users/Shared`
>       - UnsignedBinaryAlert - Raise alerts if the binary referenced in the Launch Agent is unsigned or unverified
>       - UserContextScope - List of users whose LaunchAgents are considered high-sensitivity (e.g., admins)
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1214-analytic-1214|AN1214 - Detects custom archive routines by correlating script execution (Python, Perl, Bash) with creation of high-entropy files in temporary or user directories. Flags processes perfor...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of interpreters creating archive-like outputs without calling tar/gzip
>       - auditd:FILE - create: Creation of files with anomalous headers and entropy levels in /tmp or user directories
>       - linux:osquery - Detection of bitwise operations or custom encryption functions in memory traces
>     - Mutable Elements
>       - ArchivePaths - Directories monitored for anomalous archive creation (e.g., /tmp, /home).
>       - EntropyThreshold - Entropy score to flag files lacking recognizable compression headers.
>       - ScriptAllowlist - Scripts/processes known to use custom compression methods.
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1215-analytic-1215|AN1215 - Detects custom archiving by monitoring execution of Swift/Objective-C apps or scripts producing high-entropy files with non-standard headers. Correlates unified logs of abnormal...]]
>     - Log Sources
>       - macos:unifiedlog - Suspicious Swift/Objective-C or scripting processes writing archive-like outputs
>       - macos:unifiedlog - Creation of files with anomalous headers and entropy values
>       - macos:unifiedlog - Abnormal memory operations (XOR/bitwise loops) during archive generation
>     - Mutable Elements
>       - UserContext - Flag if archiving occurs under privileged/system accounts.
>       - EntropyThreshold - Entropy score cutoff for identifying custom compressed or encrypted files.
>       - AllowedApps - Applications legitimately using custom archiving for business purposes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1216-analytic-1216|AN1216 - Detects the relocation of malicious executables via copy/move actions across suspicious folders (e.g., from Downloads to System32), followed by deletion of the original source o...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=23
>     - Mutable Elements
>       - SuspiciousTargetPathRegex - Patterns like \Windows\*, \System32\*, or temp+execution directories
>       - TimeWindow - Correlate copy+rename+delete chains within 5-minute window
>       - FileExtensionFilter - Limit to .exe, .dll, .js, .bat unless context suggests otherwise
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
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
>   - [[kb/mitre/analytics/AN1243-analytic-1243|AN1243 - Monitor kernel module load/unload activity via modprobe, insmod, rmmod, or direct manipulation of /lib/modules. Correlate with installation of kernel headers, compilation comman...]]
>     - Log Sources
>       - auditd:SYSCALL - Execution of insmod, modprobe, or rmmod commands by non-standard users or outside expected timeframes
>       - auditd:SYSCALL - Access or modification to /lib/modules or creation of .ko files
>       - linux:osquery - New or modified kernel object files (.ko) within /lib/modules directory
>     - Mutable Elements
>       - UserContext - Scope detection to non-root or unexpected users performing module-related activity
>       - TimeWindow - Limit alerts to module activity outside approved change windows
>       - FilePathRegex - Adjust regex pattern for directories to monitor depending on kernel version or distro
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1245-analytic-1245|AN1245 - Defenders can identify PowerShell profile-based persistence by correlating file creation or modification in known profile locations with subsequent PowerShell process launches t...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=2
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - Execution of PowerShell without -NoProfile flag
>     - Mutable Elements
>       - ProfilePathList - Custom PowerShell host profiles or redirection to alternate profile paths
>       - ExecutionContext - Whether profile execution occurs under elevated user (e.g., Administrator, SYSTEM)
>       - ModuleOrScriptName - Specific modules or external programs loaded within profile
>       - TimeWindow - Correlation time between profile modification and PowerShell process start
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1298-analytic-1298|AN1298 - Detects adversary tampering of shared directories via file drops (e.g., malicious LNK, EXE, VBS) followed by user execution or suspicious network activity.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=5145
>     - Mutable Elements
>       - SharedPathPrefix - Defines monitored shared directories (e.g., \\server\HR\).
>       - ExecutableExtensions - Monitored file types dropped in shared paths (e.g., .lnk, .exe, .vbs).
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0102-network-share-access|Network Share Access]]
>   - [[kb/mitre/analytics/AN1300-analytic-1300|AN1300 - Detects modification of shared network folders via .app bundles or scripting files with hidden extensions (e.g., double extensions like docx.app).]]
>     - Log Sources
>       - fs:fsevents - Directory events (kFSEventStreamEventFlagItemCreated)
>       - macos:unifiedlog - file writes
>     - Mutable Elements
>       - FileExtensionDeception - Monitors use of hidden extensions or double extensions.
>       - TargetSharedFolder - Defines sensitive shared folders (e.g., /Users/Shared/HR).
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1301-analytic-1301|AN1301 - Detects upload of malicious or unusual file types into cloud-shared folders, followed by user downloads or interactions.]]
>     - Log Sources
>       - gcp:workspaceaudit - drive.activity logs
>       - m365:unified - FileUploaded, FileAccessed
>     - Mutable Elements
>       - UserUploadRateThreshold - Abnormal upload patterns into shared drives.
>       - MaliciousFileIndicator - File hash or known-bad filename pattern matching.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0102-network-share-access|Network Share Access]]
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
>   - [[kb/mitre/analytics/AN1314-analytic-1314|AN1314 - Cause→effect chain: (1) User-facing app (Office/PDF/archiver/browser) records an open/click or abnormal event, then (2) a downloaded file is created in a user-writable path and/...]]
>     - Log Sources
>       - WinEventLog:Application - EventCode=1000
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TimeWindow - Correlation window (e.g., 15 minutes) from document open to child/egress.
>       - HighRiskParents - Apps that should rarely spawn OS utilities (winword.exe, excel.exe, powerpnt.exe, acrord32.exe, chrome/msedge/firefox, 7zFM.exe, winrar.exe, explorer.exe).
>       - HighRiskChildren - LOLBIN list: powershell.exe, cmd.exe, wscript.exe, cscript.exe, mshta.exe, rundll32.exe, regsvr32.exe, msiexec.exe, curl.exe, bitsadmin.exe, pcalua.exe, expand.exe, tar.exe.
>       - UserPaths - Writable paths to watch: %USERPROFILE%\Downloads, %TEMP%, %APPDATA%\*, OneDrive/Teams cache, Office startup folders.
>       - EgressAllowList - Corporate update/CDN domains and proxy egress CIDRs to suppress benign updater traffic.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1316-analytic-1316|AN1316 - Cause→effect chain: (1) unified logs show application open/click or crash for Safari/Chrome/Office/Preview/archiver, (2) file write/extraction into ~/Downloads, /private/var/fol...]]
>     - Log Sources
>       - macos:unifiedlog - opened document|clicked link|EXC_BAD_ACCESS|abort|LSQuarantine
>       - fs:fileevents - create/write/rename in user-writable paths
>       - macos:osquery - exec
>       - NSM:Flow - new outbound connection from exploited lineage
>     - Mutable Elements
>       - TimeWindow - 10–30 minute correlation window.
>       - HighRiskChildren - osascript, bash, zsh, curl, python, open -a Terminal, installer, tccutil misuse.
>       - QuarantineSignals - Flag new apps lacking com.apple.quarantine or with quarantine='0081' (downloaded then auto-opened).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN1321-analytic-1321|AN1321 - Detects tampering of IIS-based login pages (e.g., default.aspx, login.aspx) tied to VPN, OWA, or SharePoint via script injection or unexpected editor processes modifying web roots.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:iis - IIS Logs
>     - Mutable Elements
>       - FilePath - Define path to monitored IIS web root (e.g., C:\inetpub\wwwroot\login.aspx)
>       - ProcessName - Exclude legitimate updates (e.g., msdeploy.exe) and alert on suspicious editors (e.g., notepad.exe, certutil.exe)
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1367-analytic-1367|AN1367 - Sequence of RAT agent execution, systemd persistence, and long-lived external egress; optional interactive shells spawned from the agent.]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Agent/headless flags (listen/connect/reverse/tunnel) or remote-control binaries spawning shells
>       - auditd:PATH - WRITE: Drop of binaries/scripts in ~/.local, /tmp, or /opt tool dirs
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TimeWindow - Bind exec→service→egress events; extend for staged deployments.
>       - DaemonAllowlist - Approved .service names/paths to avoid flagging corporate agents.
>       - SuspiciousChildProcesses - Define shells/interpreters considered anomalous when spawned by GUI/agent parents.
>       - EgressHeuristics - Flow heuristics for long-lived, client-heavy connections post-install.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1368-analytic-1368|AN1368 - Electron/GUI or headless RAT execution followed by LaunchAgent/Daemon persistence and persistent external connections; interactive children (osascript/sh/curl) spawned by parent.]]
>     - Log Sources
>       - macos:unifiedlog - Process exec of remote-control apps or binaries with headless/connect flags
>       - macos:osquery - CREATE/MODIFY: Creation of LaunchAgents/Daemons plists in user/system locations
>       - macos:osquery - CONNECT: Long-lived connections from remote-control parents to external IPs/domains
>     - Mutable Elements
>       - AllowedAppBundlePaths - Legitimate remote-support apps under /Applications.
>       - LaunchdAllowlist - Known-good LaunchAgents/Daemons identifiers.
>       - TimeWindow - Window for correlating exec→launchd→egress events.
>       - EgressHeuristics - Duration/volume thresholds for persistent sessions.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1381-analytic-1381|AN1381 - Detects compilation activity using csc.exe, ilasm.exe, or msbuild.exe initiated by user-space processes outside typical development environments, followed by execution or networ...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - ParentProcessName - Filter for unexpected users (non-dev) launching compilers like csc.exe or msbuild.exe
>       - OutputDirectoryPath - Adjust paths for sensitive file write zones (e.g., `C:\Users\Public\`, `%TEMP%`, or Desktop)
>       - TimeWindow - Tune the correlation window between compilation and subsequent execution or C2
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1382-analytic-1382|AN1382 - Detects GCC or Clang invoked on suspicious file paths (e.g., /tmp/, ~/Downloads) with output to executable binaries, followed by execution or outbound traffic from these binaries.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - open,create
>       - NSM:Flow - conn.log
>     - Mutable Elements
>       - CompilerBinaryPath - Specify path and binaries for detection (e.g., `/usr/bin/gcc`, `/opt/mingw/bin/gcc`)
>       - FilePermissionProfile - Match uncommon chmod behavior post-compilation (e.g., +x in `/tmp` or home directories)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1383-analytic-1383|AN1383 - Detects non-standard compilation activity via Xcode CLI tools or bundled GCC/MONO packages writing new executable files and executing them outside dev environments (e.g., user D...]]
>     - Log Sources
>       - macos:unifiedlog - process activity, exec events
>       - macos:osquery - file_events
>       - macos:unifiedlog - networkd or socket
>     - Mutable Elements
>       - CompilerInvocationPattern - Detect calls to `xcodebuild`, `clang`, or `/Applications/Mono.app/...` from non-admin users
>       - OutputBinaryPath - Monitor for output files in user-writable paths (e.g., `~/Library/Caches`, `~/Downloads`)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1385-analytic-1385|AN1385 - Hidden file creation using leading '.' or file attribute changes with chattr (immutable/hidden flags). Defender view: detect execution of chattr, lsattr anomalies, and unusual h...]]
>     - Log Sources
>       - auditd:EXECVE - Execution of chattr to set +i or +a attributes
>       - auditd:FILE - Creation of hidden files (.*) in sensitive directories (/etc, /var, /usr/bin)
>     - Mutable Elements
>       - DirectoryScope - Restrict hidden file detection to privileged system directories.
>       - AttributeFlags - Tune for specific chattr flags (+i immutable, +a append-only) most abused for persistence.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1386-analytic-1386|AN1386 - Hidden files via 'chflags hidden' or Apple-specific attributes, LaunchAgents/LaunchDaemons placed in non-standard hidden directories. Defender view: detect command execution mod...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of chflags hidden or setfile -a V
>       - macos:unifiedlog - Creation of LaunchAgents/LaunchDaemons in hidden or non-standard directories
>     - Mutable Elements
>       - HiddenDirectories - List of directories monitored for hidden plist or agent placement.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1397-analytic-1397|AN1397 - Detection of mshta.exe execution where command-line arguments reference remote or local HTA/script content (VBScript/JScript) followed by subsequent file creation, network retri...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - CommandLinePattern - Regex patterns for mshta.exe arguments referencing remote HTA/script content; may need tuning to exclude known-good internal scripts.
>       - SuspiciousParentProcesses - List of parent processes considered suspicious when spawning mshta.exe (e.g., Office applications, script interpreters).
>       - AllowedHTASources - Whitelist of domains/paths from which legitimate HTAs are executed.
>       - TimeWindow - Time threshold for correlating mshta.exe execution with subsequent network connections or file creations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1407-analytic-1407|AN1407 - Detects suspicious SVG file creation or download events followed by script engine execution (e.g., wscript.exe, mshta.exe, rundll32.exe), network callbacks, or browser-based cre...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TimeWindow - Threshold between SVG file write and script execution (e.g., < 60s)
>       - ParentProcessWhitelist - Allowlisted script engines that may invoke browsers or JS in benign cases
>       - FileExtensionPattern - Regex or string match for .svg, .svgz, or embedded .svg inside HTML or PDF
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1459-analytic-1459|AN1459 - Detects adversarial archiving activity through invocation of utilities like tar, gzip, bzip2, or openssl used in non-administrative or unusual contexts. Correlates command execu...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of tar, gzip, bzip2, or openssl with output redirection
>       - auditd:FILE - create: Creation of files ending in .tar, .gz, .bz2, .zip in /tmp or /var/tmp
>     - Mutable Elements
>       - ArchiveCommands - List of archiving/encryption utilities considered sensitive in the monitored environment.
>       - SuspiciousDirectories - Paths where archive creation is suspicious (e.g., /tmp, user home directories).
>       - TimeWindow - Temporal window to correlate command execution with file creation events.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1460-analytic-1460|AN1460 - Detects use of macOS-native archiving or encryption tools (zip, ditto, hdiutil) for staging collected data. Identifies unexpected invocation of archive utilities by Office apps,...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of zip, ditto, hdiutil, or openssl by non-terminal parent processes
>       - macos:unifiedlog - Creation of .zip or .dmg files in user-accessible or temporary directories
>     - Mutable Elements
>       - AllowedArchiveUtilities - Business-approved applications (e.g., Time Machine, backup agents) that generate archives.
>       - UserContext - Threshold for flagging archive creation under privileged or service accounts.
>       - PayloadEntropyThreshold - Entropy threshold for detecting encrypted archives versus standard compressed files.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN1511-analytic-1511|AN1511 - Processes that normally do not initiate network communications suddenly making outbound HTTPS connections with high outbound-to-inbound data ratios. Defender view: correlation b...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - MonitoredServices - List of legitimate web services to baseline (Dropbox, OneDrive, Google Drive).
>       - ExfilVolumeThreshold - Outbound data threshold for flagging unusual activity, tunable by environment.
>       - TimeWindow - Aggregation period to calculate anomalies in outbound data volume.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1516-analytic-1516|AN1516 - A process (non-system or user-initiated) accesses private key files in user profile paths or system certificate stores followed by potential network connections or compression a...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=5145
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - FilePathRegex - Regex for matching key file extensions (.pem, .pfx, .ppk, etc.) or known certificate directories like C:\Users\*\.ssh\
>       - ParentProcessName - Set of known benign certificate management tools to exclude (e.g., certutil.exe, ssh.exe)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0102-network-share-access|Network Share Access]]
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
>   - [[kb/mitre/analytics/AN1530-analytic-1530|AN1530 - Monitors for anomalous binary files written to disk with padded size and subsequent execution by user or service context.]]
>     - Log Sources
>       - macos:unifiedlog - process:spawn
>       - fs:fsusage - file write
>     - Mutable Elements
>       - FileSizeThresholdMB - Padded binary threshold for file size
>       - TimeWindow - Detection correlation window for execution after file creation
>       - UserContext - Filters for specific users or groups such as admin or service accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1531-analytic-1531|AN1531 - Detection of non-interactive or suspicious processes accessing Bluetooth interfaces and transmitting outbound traffic following file access or staging activity.]]
>     - Log Sources
>       - WinEventLog:System - EventCode=8001
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TimeWindow - Defines how quickly a file access and Bluetooth activity must occur to be correlated.
>       - InterfaceType - May focus on Bluetooth-specific interfaces or drivers like 'bthport.sys'.
>       - FileSizeThreshold - Tune to trigger only on significant exfiltratable file reads.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1534-analytic-1534|AN1534 - Detection focuses on identifying unauthorized file creation or modification within `/etc/emond.d/rules/` or `/private/var/db/emondClients`, which indicate attempts to register a...]]
>     - Log Sources
>       - macos:unifiedlog - file create or modify in /etc/emond.d/rules or /private/var/db/emondClients
>       - macos:unifiedlog - execution of /sbin/emond with child processes launched
>       - macos:unifiedlog - rule definitions written to emond rule plists
>       - macos:unifiedlog - command execution triggered by emond (e.g., shell, curl, python)
>     - Mutable Elements
>       - PathPrefix - Paths such as `/etc/emond.d/rules/` and `/private/var/db/emondClients` may vary slightly or be symlinked in some setups
>       - TimeWindow - The time range for correlating rule file creation to emond execution may be tuned based on system performance and usage
>       - ParentProcessFilter - Defenders may wish to restrict alerts to emond processes not spawned from trusted system update or provisioning tools
>       - CommandPatternList - List of known suspicious commands or binaries used by adversaries (e.g., reverse shells, persistence scripts)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1548-analytic-1548|AN1548 - Adversary installs or side-loads an IDE extension (VS Code, IntelliJ/JetBrains, Eclipse) or enables IDE tunneling. Chain: (1) IDE binary starts on a non-developer endpoint or se...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - IDEList - Executable names/paths (e.g., code.exe, idea64.exe, eclipse.exe, jetbrains-gateway.exe) vary by version and packaging.
>       - SuspiciousCLI - Flags such as --install-extension, --force, --disable-extensions, --user-data-dir, --uninstall-extension, tunnel/remote flags are tunable.
>       - ServerZones - List of hosts where IDEs should never run (prod servers, DCs).
>       - AllowedHosts - Approved extension marketplaces/ide services; use to suppress benign traffic.
>       - TimeWindow - Correlation horizon (e.g., 15–30m) between process start, file writes, and outbound IDE/tunnel connections.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1549-analytic-1549|AN1549 - Adversary installs or abuses IDE extensions via CLI or direct write to profile directories and then communicates with marketplaces or remote tunnel services. Chain: auditd execv...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - open,creat,rename,write
>       - NSM:Flow - Connections from IDE hosts to marketplace/tunnel domains
>     - Mutable Elements
>       - IDEPaths - Per-distro/profile extension directories differ; tune for Chromium/JetBrains snap/flatpak paths.
>       - DomainAllowlist - Enterprise-approved repos and proxies to reduce FPs.
>       - UserRoleScope - Limit to non-developer users or production servers.
>       - TimeWindow - Join horizon across file, process, and network telemetry.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1550-analytic-1550|AN1550 - Adversary adds IDE extensions or plugins (VS Code, JetBrains Toolbox/EAP, Eclipse) via GUI or CLI, possibly via managed profiles. Chain: process start with install/update flags...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of Code.app, idea, JetBrainsToolbox, eclipse with install/extension flags
>       - macos:unifiedlog - Writes under ~/Library/Application Support/Code*/extensions or JetBrains plugins
>       - macos:unifiedlog - Outbound connections from IDE processes to marketplace/tunnel domains
>     - Mutable Elements
>       - PlistLocations - Per-app preference domains and plugin directories vary by version.
>       - MDMProfiles - If MDM installs extensions, allowlist those events to avoid FPs.
>       - TimeWindow - Correlation range between install and first beacon.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1611-analytic-1611|AN1611 - Detects credential dumping attempts targeting the NTDS.dit database by monitoring shadow copy creation, suspicious file access to %SystemRoot%\NTDS\ntds.dit, and the use of tool...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=2
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Microsoft-Windows-VSS - Volume Shadow Copy Creation
>     - Mutable Elements
>       - TargetFilePath - Tunable for NTDS file location or backup paths if organization uses custom domain controller storage structure.
>       - ParentProcessName - Can suppress backup-related parent processes to reduce false positives.
>       - TimeWindow - Temporal correlation between shadow copy creation and NTDS file access (e.g., 5 min window).
>       - UserContext - Tune based on expected privileged user/service account behavior.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0097-volume-creation|Volume Creation]]
>   - [[kb/mitre/analytics/AN1625-analytic-1625|AN1625 - Adversary modifies content in cloud-hosted websites (e.g., AWS S3-backed, Azure Blob-hosted sites) by gaining access to management consoles or APIs and uploading altered HTML/JS...]]
>     - Log Sources
>       - AWS:CloudTrail - PutObject
>       - AWS:CloudTrail - ListBuckets
>       - AWS:CloudTrail - GetObject, CopyObject
>     - Mutable Elements
>       - bucket_name - Website bucket name varies per org
>       - region - Adversary may target multi-region failover setups
>       - IAMRole - Attack may leverage stolen cross-account roles or elevated policies
>     - Data Components
>       - [[kb/mitre/data-components/DC0017-cloud-storage-enumeration|Cloud Storage Enumeration]]
>       - [[kb/mitre/data-components/DC0025-cloud-storage-access|Cloud Storage Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN2035-analytic-2035|AN2035 - Detects user execution of newly received content or instructions shortly after external communication, including script launches, Office child process spawning, browser-to-scrip...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - EmailToExecutionWindow - Time between message delivery and process launch
>       - OfficeChildProcessAllowlist - Approved Office child process patterns
>       - NewLogonWindow - Time after credential prompt to monitor new sessions
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
> - File - None
> - WinEventLog:Sysmon - EventCode=11
> - auditd:SYSCALL - creat
> - macos:unifiedlog - file write
> - macos:osquery - CREATE/MODIFY: Modification of app.asar inside .app bundle
> - auditd:FILE - File creation with name starting with '.'
> - macos:unifiedlog - Creation or modification of browser extension .plist files
> - auditd:SYSCALL - open or creat syscalls targeting excluded paths
> - macos:unifiedlog - file creation in AV exclusion directories
> - auditd:SYSCALL - file creation/modification
> - macos:unifiedlog - file write/create
> - esxi:vmkernel - file write
> - snmp:syslog - firmware write/log event
> - auditd:SYSCALL - open,creat,rename: Writes in $HOME/Downloads, /tmp, ~/.cache with exe/script/archive/office extensions
> - fs:fsevents - Create in /Users/*/Downloads or /private/var/folders/* with quarantine attribute
> - macos:unifiedlog - file events
> - esxi:vmkernel - VMFS file creation
> - auditd:SYSCALL - write/open, FIM audit
> - fs:fsusage - open/write/exec calls
> - macos:unifiedlog - Creation of .plist under /Library/Managed Preferences/
> - fs:fileevents - creat
> - fs:fsusage - disk activity on /Library/LaunchAgents or LaunchDaemons
> - macos:osquery - file_events
> - auditd:SYSCALL - open: Write to ~/.vscode-cli/code_tunnel.json
> - macos:unifiedlog - creation of ~/.vscode-cli/code_tunnel.json
> - macos:unifiedlog - create/modify dylib files in monitored directories
> - auditd:SYSCALL - write
> - linux:Sysmon - New files in /tmp, /var/tmp, $HOME/.cache, executed within TimeWindow after browser HTTP fetch
> - macos:unifiedlog - New files written to /var/folders, /tmp, ~/Library/Caches, or ~/Downloads by browser context or its children
> - auditd:FILE - create: New file created in system binaries or temp directories
> - macos:unifiedlog - File created in ~/Library/LaunchAgents or executable directories
> - auditd:SYSCALL - open, unlink, rename: File creation or deletion involving critical stored data
> - macos:unifiedlog - Process wrote large .mov/.mp4 in user temp/hidden dirs
> - macos:unifiedlog - logd:file write
> - fs:fsusage - File IO
> - auditd:SYSCALL - creat, open, write on /etc/systemd/system and /usr/lib/systemd/system
> - macos:unifiedlog - File creation
> - macos:unifiedlog - Attachment files written to ~/Downloads or temporary folders
> - fs:fsusage - file activity
> - CloudTrail:PutObject - PutObject
> - auditd:PATH - Creation of files with extensions .sql, .csv, .sqlite, especially in user directories
> - macos:unifiedlog - Writes of .sql/.csv/.xlsx files to user documents/downloads
> - auditd:PATH - New .py/.js/.sh files written to ~/.local/, ~/.cache/, or /tmp/ within 5 min of package install
> - auditd:SYSCALL - write, open, or rename to /etc/systemd/system/*.service
> - auditd:FILE - create: Creation of .zip, .gz, .bz2 files in /tmp, /var/tmp, or /home directories
> - macos:unifiedlog - Creation of .zip, .gz, .dmg archives in /Users, /tmp, or application directories
> - fs:fsusage - file open/write
> - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_CREATE: path under /Users/*/(Downloads|Desktop|Library/*/Containers|Library/Group Containers) AND extension in SuspiciousExtensions
> - auditd:SYSCALL - open/create/rename: name in (/home/*/Downloads/*|/tmp/*|/run/user/*|/media/*) AND ext in SuspiciousExtensions
> - auditd:FILE - create: Creation of archive files in /tmp, /var/tmp, or user home directories
> - macos:unifiedlog - Creation of .zip, .dmg, .tar.gz files in /Users, /tmp, or application directories
> - linux:osquery - file_events
> - macos:unifiedlog - File Events
> - auditd:SYSCALL - File creations of *.qcow2, *.vdi, *.vmdk outside standard VM directories
> - macos:unifiedlog - Creation or modification of postinstall scripts within .pkg or .mpkg contents
> - auditd:SYSCALL - open: File creation under /tmp, /var/tmp, ~/.cache with executable bit or shell shebang
> - macos:unifiedlog - create: New files in /tmp or ~/Library/Application Support/* with executable or script extensions
> - auditd:SYSCALL - open, write, unlink
> - WinEventLog:Sysmon - File creation of suspicious scripts/binaries in temporary directories
> - macos:unifiedlog - File creation of unsigned binaries/scripts in user cache or download directories
> - auditd:SYSCALL - File creation events in /var/mail or /var/spool/mail exceeding baseline thresholds
> - fs:fsusage - create: Attachment file creation in ~/Library/Mail directories
> - WinEventLog:Microsoft-Windows-Shell-Core - New startup folder shortcut or binary placed in Startup directory
> - auditd:SYSCALL - write or create file after .bash_history access
> - auditd:SYSCALL - new file created in /var/www/html, /srv/http, or similar web root
> - fs:launchdaemons - file_create
> - auditd:PATH - mount target path within /proc/*
> - macos:fsevents - /Library/StartupItems/, ~/Library/LaunchAgents/
> - fs:fsusage - write or chmod to ~/Library/LaunchAgents/*.plist
> - auditd:PATH - creation of .so files in non-standard directories (e.g., /tmp, /home/*)
> - auditd:FILE - create: Creation of files with anomalous headers and entropy levels in /tmp or user directories
> - macos:unifiedlog - Creation of files with anomalous headers and entropy values
> - auditd:SYSCALL - Access or modification to /lib/modules or creation of .ko files
> - fs:fsevents - Directory events (kFSEventStreamEventFlagItemCreated)
> - gcp:workspaceaudit - drive.activity logs
> - fs:fileevents - create/write/rename in user-writable paths
> - auditd:PATH - WRITE: Drop of binaries/scripts in ~/.local, /tmp, or /opt tool dirs
> - macos:osquery - CREATE/MODIFY: Creation of LaunchAgents/Daemons plists in user/system locations
> - auditd:SYSCALL - open,create
> - auditd:FILE - Creation of hidden files (.*) in sensitive directories (/etc, /var, /usr/bin)
> - macos:unifiedlog - Creation of LaunchAgents/LaunchDaemons in hidden or non-standard directories
> - auditd:FILE - create: Creation of files ending in .tar, .gz, .bz2, .zip in /tmp or /var/tmp
> - macos:unifiedlog - Creation of .zip or .dmg files in user-accessible or temporary directories
> - fs:fsusage - file write
> - macos:endpointsecurity - es_event_open
> - macos:unifiedlog - file create or modify in /etc/emond.d/rules or /private/var/db/emondClients
> - auditd:SYSCALL - open,creat,rename,write
> - macos:unifiedlog - Writes under ~/Library/Application Support/Code*/extensions or JetBrains plugins
> - AWS:CloudTrail - PutObject
> - android:logcat - App UID writes new file with suspicious extension/location (.tmp, .dat, .enc, /data/data/<pkg>/files/, /sdcard/Download/) and high estimated entropy
> - iOS:unifiedlog - NSFileHandle/NSFileManager writes creating high-entropy files within app container (/var/mobile/Containers/Data/Application/<GUID>/tmp|Library/Caches)
> - android:logcat - App UID writes edited media to container paths (e.g., /data/data/<pkg>/files/, .../cache/, /storage/emulated/0/Pictures/<pkg>/) with high delta in size vs. original and elevated estimated segment entropy  
> - android:logcat - Create/write of high-entropy files in /data/data/<pkg>/(files|cache)/ or /storage/emulated/0/<...> with .dex/.so/.jar/.tmp/.bin
> - iOS:unifiedlog - Create/write of high-entropy Mach-O/bundle or generic blob in /var/mobile/Containers/Data/Application/<GUID>/(tmp|Library/Caches)/
> - android:logcat - Create/write under /data/data/<pkg>/(files|cache)/ or /storage/emulated/0/ with extension .dex/.jar/.so/.zip/.tmp/.js and elevated entropy
> - iOS:unifiedlog - Create/write in /var/mobile/Containers/Data/Application/<GUID>/(tmp|Library/Caches)/ for .js/.bundle/.dylib/.zip with elevated entropy
> - android:logcat - CREATE/WRITE of archive or container (.zip/.gz/.7z/.db copy) that aggregates files pulled from other-package paths
> - iOS:unifiedlog - CREATE/WRITE of archive/container (.zip/.gz/.7z/.db export) aggregating recently read items
> - android:logcat - CREATE/WRITE to app-writable DB/file path indicating clipboard dump (e.g., clipboard.db, clip_*.txt)
> - iOS:unifiedlog - CREATE/WRITE of clipboard dump artifacts in container (clipboard.db, clip_*.txt, caches)
> - android:logcat - CREATE/WRITE paths like /data/data/<pkg>/files/(keys|inputs)/.*\\.db|\\.txt|\\.log
> - iOS:unifiedlog - CREATE/WRITE clipboard/keylog artifacts (clipboard.db, keys_*.txt) in container
> - android:logcat - CREATE/WRITE to /data/data/<pkg>/(files|databases)/(keys|inputs|clipboard).*\\.(db|sqlite|txt|log)
> - iOS:unifiedlog - CREATE/WRITE of keylog artifacts (keys_*.txt, inputs.db) within app/keyboard container
> - android:logcat - CREATE/WRITE to /data/data/<pkg>/(files|databases)/(creds|form|prompt).*\\.(db|sqlite|json|txt)
> - iOS:unifiedlog - CREATE/WRITE of form cache/credential-like artifacts (forms.db, creds.json) in container
> - android:logcat - CREATE/WRITE /data/data/<pkg>/(files|databases)/(app_inventory|pkg_list).*\\.(json|txt|db)
> - iOS:unifiedlog - CREATE/WRITE container paths like /Library/Caches/app_inventory.*\\.(json|plist|db)
> - android:logcat - CREATE/WRITE /data/data/<pkg>/(files|databases)/(security_inventory|policy_audit).*\\.(json|txt|db|plist)
> - iOS:unifiedlog - CREATE/WRITE of /Library/Caches/security_inventory.*\\.(json|plist|db)
> - MobileEDR:telemetry - Browser/WebView process creates downloaded payloads, temporary files, dropped archives, or unusual cached web artifacts shortly after visiting external content
> - MobileEDR:telemetry - File writes from removable-media or USB-associated paths into download, package staging, temp, or application-accessible storage shortly after USB connection
> - MobileEDR:telemetry - large file write originating from /mnt/usb or external mounted storage
> - MobileEDR:telemetry - Recently installed or updated trusted app writes staging, cache, buffer, or export artifacts inconsistent with its approved function, especially when temporally adjacent to sensitive resource access or outbound transfer
> - MobileEDR:telemetry - App stages, buffers, caches, or exports data locally immediately before communication with legitimate external web-service endpoints in a way inconsistent with normal sync or offline workflow
> - MobileEDR:telemetry - Burst write to cache, buffer, temp, staging, or export path occurred between inbound retrieval and outbound write to same public web-service class
> - MobileEDR:telemetry - Burst write to media, cache, temp, export, or staging path occurred during or immediately after camera session from same app identity
> - MobileEDR:telemetry - App writes encoded/encrypted blobs (high entropy data) to local storage or memory buffers prior to transmission
> - MobileEDR:telemetry - App writes high-entropy encrypted blobs to local storage or memory buffers prior to transmission
> - MobileEDR:telemetry - App writes asymmetric-encrypted blobs or encoded ciphertext to local buffers or files prior to transmission
> - MobileEDR:telemetry - Application reads multiple user-data files, media objects, message stores, or app-private records in burst sequence immediately before packaging or encryption activity
> - MobileEDR:telemetry - Application writes archive-like container or high-entropy packaged blob to app storage, cache, temp path, or shared external path after burst collection activity
> - MobileEDR:telemetry - Application writes new large container, temp package, or high-entropy blob after clustered local data access and before outbound communication
> - MobileEDR:telemetry - Application performs burst reads across local system paths, external storage, media directories, cache locations, or local database files within a short interval as the primary collection phase
> - MobileEDR:telemetry - Application writes newly retrieved binary, archive, script-like asset, overlay content, library, or opaque payload to app-private, cache, temp, or shared external path as the primary local effect of transfer
> - MobileEDR:telemetry - Managed app writes newly retrieved container-local asset, dylib-like resource, archive, or opaque payload shortly after remote retrieval as the strongest local effect
> - MobileEDR:telemetry - APK, DEX, native library, or package-associated executable content is written, expanded, or swapped in app package paths, staging paths, or installer cache immediately before or during application replacement
> - MobileEDR:telemetry - application modifies protected configuration, local control files, security settings, or tool-related data immediately before security service degradation or non-reporting state
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0039
