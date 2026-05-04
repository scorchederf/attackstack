---
aliases:
  - "DC0061"
  - "File Modification"
canonical_id: "mitre:data_component:DC0061"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0061"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0061"
generated: true
generated_at: "2026-05-04T08:12:46.337127+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0061-file-modification.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.273Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0061"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "None"
    name: "File"
  -
    channel: "open/write calls modifying ~/.bashrc, ~/.profile, or /etc/paths.d"
    name: "auditd:SYSCALL"
  -
    channel: "File modification in /etc/paths.d or user shell rc files"
    name: "macos:unifiedlog"
  -
    channel: "/var/log/quarantine.log"
    name: "fs:fileevents"
  -
    channel: "Modification of ~/Library/LaunchAgents or /Library/LaunchDaemons plist"
    name: "macos:unifiedlog"
  -
    channel: "open, write"
    name: "auditd:SYSCALL"
  -
    channel: "AUDIT_SYSCALL (open, write, rename, unlink)"
    name: "auditd:SYSCALL"
  -
    channel: "ES_EVENT_TYPE_NOTIFY_WRITE, targeting .zshrc, .zlogin, .zprofile"
    name: "macos:endpointsecurity"
  -
    channel: "/var/log/install.log"
    name: "fs:fileevents"
  -
    channel: "PATH"
    name: "auditd:SYSCALL"
  -
    channel: "file_events"
    name: "macos:osquery"
  -
    channel: "EventCode=2"
    name: "WinEventLog:Sysmon"
  -
    channel: "execve call for modification of /etc/sudoers or writing to /var/db/sudo"
    name: "auditd:SYSCALL"
  -
    channel: "open, write: File modifications under /etc/ssl/certs, /usr/local/share/ca-certificates, or /etc/pki/ca-trust/source/anchors"
    name: "auditd:SYSCALL"
  -
    channel: "query: Enumeration of root certificates showing unexpected additions"
    name: "macos:osquery"
  -
    channel: "open, unlink, rename: Suspicious file access, deletion, or modification of sensitive paths"
    name: "auditd:SYSCALL"
  -
    channel: "Anomalous plist modifications or sensitive file overwrites by non-standard processes"
    name: "macos:unifiedlog"
  -
    channel: "Modification or deletion of /etc/audit/audit.rules or /etc/audit/audit.conf"
    name: "auditd:FILE"
  -
    channel: "open/write of .service unit files"
    name: "auditd:SYSCALL"
  -
    channel: "open/write/unlink"
    name: "auditd:SYSCALL"
  -
    channel: "loginwindow or desktopservices modified settings or files"
    name: "macos:unifiedlog"
  -
    channel: "changes to /etc/motd or /etc/vmware/welcome"
    name: "ESXiLogs:messages"
  -
    channel: "write, rename"
    name: "auditd:SYSCALL"
  -
    channel: "file change monitoring within /etc/cron.*, /tmp, or mounted volumes"
    name: "containerd:runtime"
  -
    channel: "manual edits to /etc/rc.local.d/local.sh or cron.d"
    name: "esxi:cron"
  -
    channel: "/etc/passwd or /etc/group file write"
    name: "auditd:PATH"
  -
    channel: "write"
    name: "auditd:SYSCALL"
  -
    channel: "SecurityAgentPlugins modification"
    name: "macos:unifiedlog"
  -
    channel: "write: File modifications to *.plist within LaunchAgents, LaunchDaemons, Application Support, or Preferences directories"
    name: "macos:unifiedlog"
  -
    channel: "file_events"
    name: "linux:osquery"
  -
    channel: "boot"
    name: "esxi:hostd"
  -
    channel: "config"
    name: "networkdevice:syslog"
  -
    channel: "Modification of backgrounditems.btm or creation of LoginItems subdirectory in .app bundle"
    name: "macos:unifiedlog"
  -
    channel: "Modification or creation of files matching 'com.apple.loginwindow.*.plist' in ~/Library/Preferences/ByHost"
    name: "fs:filesystem"
  -
    channel: "write | PATH=/home/*/.ssh/authorized_keys"
    name: "auditd:SYSCALL"
  -
    channel: "~/.ssh/authorized_keys"
    name: "macos:auth"
  -
    channel: "compute.instances.setMetadata"
    name: "gcp:audit"
  -
    channel: "PATCH vm/authorized_keys"
    name: "azure:resource"
  -
    channel: "file write or edit"
    name: "esxi:shell"
  -
    channel: "rename"
    name: "linux:syslog"
  -
    channel: "file_write"
    name: "ebpf:syscalls"
  -
    channel: "Modification of plist with apple.awt.UIElement set to TRUE"
    name: "macos:unifiedlog"
  -
    channel: "unlink, write"
    name: "fs:fsusage"
  -
    channel: "open, write: Write operations targeting /dev/sda, /dev/nvme0n1, or EFI partition mounts"
    name: "auditd:SYSCALL"
  -
    channel: "write: Modification of /boot/grub/*, /boot/efi/EFI/*, or initramfs images"
    name: "auditd:PATH"
  -
    channel: "config-change: timezone or ntp server configuration change after a time query command"
    name: "networkdevice:config"
  -
    channel: "replace existing dylibs"
    name: "macos:unifiedlog"
  -
    channel: "Configuration changes to boot variables, startup image paths, or checksum verification failures"
    name: "networkdevice:config"
  -
    channel: "Unexpected or unscheduled firmware updates, image overwrites, or failed signature validation"
    name: "firmware:update"
  -
    channel: "Checksum or hash mismatch between running image and known-good vendor-provided image"
    name: "IntegrityCheck:ImageValidation"
  -
    channel: "File modifications in ~/Library/Preferences/"
    name: "macos:osquery"
  -
    channel: "open/write to /etc/pam.d/*"
    name: "auditd:SYSCALL"
  -
    channel: "Modification of /Library/Security/SecurityAgentPlugins"
    name: "macos:unifiedlog"
  -
    channel: "Modifications to Mail.app plist files controlling message rules"
    name: "macos:unifiedlog"
  -
    channel: "EventCode=4663, 4670, 4656"
    name: "WinEventLog:Security"
  -
    channel: "write: Modification of structured stored data by suspicious processes"
    name: "auditd:SYSCALL"
  -
    channel: "Unexpected log entries or malformed SQL operations in databases"
    name: "linux:syslog"
  -
    channel: "Unexpected creation or modification of stored data files in protected directories"
    name: "macos:unifiedlog"
  -
    channel: "openat, write, rename, unlink"
    name: "auditd:SYSCALL"
  -
    channel: "file encrypted|new file with .encrypted extension|disk write burst"
    name: "macos:unifiedlog"
  -
    channel: "rename .vmdk to .*.locked|datastore write spike"
    name: "esxi:vmkernel"
  -
    channel: "Mach-O binary modified or LC_LOAD_DYLIB segment inserted"
    name: "macos:unifiedlog"
  -
    channel: "open/write syscalls targeting /etc/ld.so.preload or binaries in /usr/bin"
    name: "auditd:SYSCALL"
  -
    channel: "Modified application plist or binary replacement in /Applications"
    name: "macos:unifiedlog"
  -
    channel: "admin command usage"
    name: "esxi:shell"
  -
    channel: "startup-config"
    name: "networkdevice:syslog"
  -
    channel: "File creation or overwrite in common web-hosting folders"
    name: "macos:unifiedlog"
  -
    channel: "Unauthorized file modifications within datastore volumes via shell access or vCLI"
    name: "esxi:vmkernel"
  -
    channel: "Configuration changes referencing 'crypto', 'key length', 'cipher', or downgrade of encryption settings"
    name: "networkdevice:config"
  -
    channel: "Unexpected firmware or image updates modifying cryptographic modules"
    name: "FirmwareLogs:Update"
  -
    channel: "/var/root/Library/Preferences/com.apple.loginwindow.plist"
    name: "fs:plist"
  -
    channel: "modification of existing .service file"
    name: "auditd:SYSCALL"
  -
    channel: "write or create events on *.pth, sitecustomize.py, usercustomize.py in site-packages or dist-packages"
    name: "auditd:PATH"
  -
    channel: "write of plist files in /Library/LaunchAgents or /Library/LaunchDaemons"
    name: "macos:unifiedlog"
  -
    channel: "Unexpected modification to lsass.exe or cryptdll.dll"
    name: "WinEventLog:System"
  -
    channel: "unexpected OS image file upload or modification events"
    name: "networkconfig"
  -
    channel: "checksum or runtime memory verification failures"
    name: "network:runtime"
  -
    channel: "write"
    name: "macos:unifiedlog"
  -
    channel: "open, write: Modification of /boot/grub/* or /boot/efi/*"
    name: "auditd:SYSCALL"
  -
    channel: "Modification of /System/Library/CoreServices/boot.efi"
    name: "macos:unifiedlog"
  -
    channel: "Modification of LaunchAgents or LaunchDaemons plist files"
    name: "macos:unifiedlog"
  -
    channel: "chmod"
    name: "auditd:SYSCALL"
  -
    channel: "rename,chmod"
    name: "auditd:SYSCALL"
  -
    channel: "create/write/rename under user-writable paths"
    name: "fs:fsevents"
  -
    channel: "Changes to LSFileQuarantineEnabled field in Info.plist"
    name: "macos:osquery"
  -
    channel: "file access to /usr/lib/cron/tabs/ and cron output files"
    name: "fs:fsusage"
  -
    channel: "modification of crontab or local.sh entries"
    name: "esxi:hostd"
  -
    channel: "Configuration file modified or replaced on network device"
    name: "networkdevice:config"
  -
    channel: "Plist modifications containing virtualization run configurations"
    name: "macos:unifiedlog"
  -
    channel: "file access to /usr/lib/cron/at and job execution path"
    name: "fs:fsusage"
  -
    channel: "binary modified or replaced"
    name: "macos:unifiedlog"
  -
    channel: "binary or module replacement event"
    name: "esxi:hostd"
  -
    channel: "Configuration change events referencing encryption, TLS/SSL, or IPSec settings"
    name: "networkdevice:config"
  -
    channel: "Unexpected firmware update or image modification affecting crypto modules"
    name: "networkdevice:firmware"
  -
    channel: "file system events indicating permission, ownership, or extended attribute changes on critical paths. File system modification events with kFSEventStreamEventFlagItemChangeOwner, kFSEventStreamEventFlagItemXattrMod flags"
    name: "fs:fsevents"
  -
    channel: "Modification of Display Manager configuration files (/etc/gdm3/*, /etc/lightdm/*)"
    name: "auditd:FILE"
  -
    channel: "Modification of /Library/Preferences/com.apple.loginwindow plist"
    name: "macos:unifiedlog"
  -
    channel: "Modification of user shell profile or trap registration via echo/redirection (e.g., echo \"trap 'malicious_cmd' INT\" >> ~/.bashrc)"
    name: "auditd:SYSCALL"
  -
    channel: "File write or append to .zshrc, .bash_profile, .zprofile, etc."
    name: "macos:unifiedlog"
  -
    channel: "chmod, write, create, open"
    name: "auditd:SYSCALL"
  -
    channel: "Extensions"
    name: "fs:fsevents"
  -
    channel: "open, write: File writes to application binaries or libraries at runtime"
    name: "auditd:SYSCALL"
  -
    channel: "CALCULATE: Mismatch in file integrity of critical macOS applications"
    name: "macos:osquery"
  -
    channel: "file write operations in /Library/WebServer/Documents"
    name: "auditd:SYSCALL"
  -
    channel: "file_modify"
    name: "fs:launchdaemons"
  -
    channel: "write: File modifications to /etc/systemd/sleep.conf or related power configuration files"
    name: "auditd:PATH"
  -
    channel: "write: File modification to com.apple.PowerManagement.plist or related system preference files"
    name: "macos:unifiedlog"
  -
    channel: "modification of existing LaunchAgents plist"
    name: "fs:fsusage"
  -
    channel: "create/modify dylib in monitored directories"
    name: "macos:unifiedlog"
  -
    channel: "EventCode=3033"
    name: "WinEventLog:CodeIntegrity"
  -
    channel: "write operation on /etc/passwd or /etc/shadow"
    name: "auditd:SYSCALL"
  -
    channel: "modification to /var/db/dslocal/nodes/Default/users/"
    name: "macos:unifiedlog"
  -
    channel: "New or modified kernel object files (.ko) within /lib/modules directory"
    name: "linux:osquery"
  -
    channel: "Modifications to /var/db/SystemPolicyConfiguration/KextPolicy or kext_policy table"
    name: "macos:osquery"
  -
    channel: "SNMP configuration changes, such as enabling read/write access or modifying community strings"
    name: "networkdevice:audit"
  -
    channel: "write"
    name: "macos:osquery"
  -
    channel: "mount or losetup commands creating hidden or encrypted FS"
    name: "auditd:SYSCALL"
  -
    channel: "Hidden volume attachment or modification events"
    name: "macos:unifiedlog"
  -
    channel: "Suspicious plist edits for volume mounting behavior"
    name: "macos:unifiedlog"
  -
    channel: "Configuration changes to startup image paths, boot loader parameters, or debug flags"
    name: "networkdevice:config"
  -
    channel: "Checksum/hash mismatch between device OS image and baseline known-good version"
    name: "networkdevice:syslog"
  -
    channel: "file writes"
    name: "macos:unifiedlog"
  -
    channel: "OfficeTelemetry or DLP"
    name: "m365:defender"
  -
    channel: "Filesystem Access Logging"
    name: "fs:fsusage"
  -
    channel: "Configuration changes referencing cryptographic hardware modules or disabling hardware acceleration"
    name: "networkdevice:config"
  -
    channel: "Unexpected firmware updates that alter encryption libraries or disable hardware crypto modules"
    name: "FirmwareLogs:Update"
  -
    channel: "Anomalous editing of invoice or payment document templates"
    name: "m365:office"
  -
    channel: "truncate, unlink, write"
    name: "fs:fsusage"
  -
    channel: "Modification or replacement of /Library/Application Support/com.apple.TCC/TCC.db or ~/Library/Application Support/com.apple.TCC/TCC.db"
    name: "macos:unifiedlog"
  -
    channel: "Changes to /etc/rc.local.d/local.sh or creation of unexpected startup files in persistent partitions (/etc/init.d, /store, /locker)"
    name: "linux:fim"
  -
    channel: "write, rename"
    name: "macos:endpointsecurity"
  -
    channel: "open/write to /proc/*/mem or /proc/*/maps"
    name: "auditd:SYSCALL"
  -
    channel: "evt.type=write"
    name: "sysdig:file"
  -
    channel: "rule definitions written to emond rule plists"
    name: "macos:unifiedlog"
  -
    channel: "Configuration changes referencing older image versions or unexpected boot parameters"
    name: "networkdevice:config"
  -
    channel: "Hash/checksum mismatch against baseline vendor-provided OS image versions"
    name: "FileIntegrity:ImageValidation"
  -
    channel: "write or rename to /etc/systemd/system or /etc/init.d"
    name: "auditd:SYSCALL"
  -
    channel: "file write to launchd plist paths"
    name: "fs:fsusage"
  -
    channel: "modification of entrypoint scripts or init containers"
    name: "auditd:SYSCALL"
  -
    channel: "/Users/*/Library/Mail/V*/MailData/RulesActiveState.plist"
    name: "fs:plist_monitoring"
  -
    channel: "chmod/chown to /etc/passwd or /etc/shadow"
    name: "auditd:SYSCALL"
  -
    channel: "open/write syscalls targeting web directory files"
    name: "auditd:SYSCALL"
  -
    channel: "Terminal/Editor processes modifying web folder"
    name: "macos:unifiedlog"
  -
    channel: "/var/log/vmkernel.log"
    name: "esxi:vmkernel"
  -
    channel: "Modification to /system/etc/init/ or /vendor/etc/init/ boot-time scripts"
    name: "AndroidLogs:FileSystem"
  -
    channel: "Creation or modification of LaunchDaemon or LaunchAgent plist in /System/Library/LaunchDaemons, /Library/LaunchDaemons, or /Library/LaunchAgents"
    name: "iOS:unifiedlog"
  -
    channel: "INSERT or UPDATE of image/*, audio/*, video/* via ContentResolver with same URI re-written within short window; abnormal MIME/container change"
    name: "android:logcat"
  -
    channel: "Application inserts, updates, deletes, hides, or marks message records in SMS store or messaging database immediately after SMS receive or send event"
    name: "MobileEDR:telemetry"
  -
    channel: "Application inserts, updates, deletes, or rewrites call-log records immediately after call-control action to conceal, alter, or synthesize call history"
    name: "MobileEDR:telemetry"
  -
    channel: "odification of ~/.ssh/authorized_keys or credential files"
    name: "auditd:PATH"
mitre_mitigations: []
mitre_modified: "2026-04-16T16:41:53.549Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--84572de3-9583-4c73-aabd-06ea88123dd8"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0061"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0010"
  - "mitre:analytic:AN0011"
  - "mitre:analytic:AN0013"
  - "mitre:analytic:AN0026"
  - "mitre:analytic:AN0056"
  - "mitre:analytic:AN0059"
  - "mitre:analytic:AN0060"
  - "mitre:analytic:AN0065"
  - "mitre:analytic:AN0090"
  - "mitre:analytic:AN0134"
  - "mitre:analytic:AN0135"
  - "mitre:analytic:AN0137"
  - "mitre:analytic:AN0142"
  - "mitre:analytic:AN0154"
  - "mitre:analytic:AN0155"
  - "mitre:analytic:AN0162"
  - "mitre:analytic:AN0163"
  - "mitre:analytic:AN0164"
  - "mitre:analytic:AN0171"
  - "mitre:analytic:AN0184"
  - "mitre:analytic:AN0200"
  - "mitre:analytic:AN0229"
  - "mitre:analytic:AN0230"
  - "mitre:analytic:AN0231"
  - "mitre:analytic:AN0232"
  - "mitre:analytic:AN0235"
  - "mitre:analytic:AN0258"
  - "mitre:analytic:AN0259"
  - "mitre:analytic:AN0261"
  - "mitre:analytic:AN0262"
  - "mitre:analytic:AN0266"
  - "mitre:analytic:AN0283"
  - "mitre:analytic:AN0288"
  - "mitre:analytic:AN0289"
  - "mitre:analytic:AN0306"
  - "mitre:analytic:AN0312"
  - "mitre:analytic:AN0314"
  - "mitre:analytic:AN0315"
  - "mitre:analytic:AN0340"
  - "mitre:analytic:AN0349"
  - "mitre:analytic:AN0350"
  - "mitre:analytic:AN0351"
  - "mitre:analytic:AN0352"
  - "mitre:analytic:AN0353"
  - "mitre:analytic:AN0356"
  - "mitre:analytic:AN0358"
  - "mitre:analytic:AN0362"
  - "mitre:analytic:AN0368"
  - "mitre:analytic:AN0394"
  - "mitre:analytic:AN0429"
  - "mitre:analytic:AN0434"
  - "mitre:analytic:AN0435"
  - "mitre:analytic:AN0468"
  - "mitre:analytic:AN0469"
  - "mitre:analytic:AN0473"
  - "mitre:analytic:AN0482"
  - "mitre:analytic:AN0510"
  - "mitre:analytic:AN0522"
  - "mitre:analytic:AN0546"
  - "mitre:analytic:AN0547"
  - "mitre:analytic:AN0552"
  - "mitre:analytic:AN0555"
  - "mitre:analytic:AN0556"
  - "mitre:analytic:AN0557"
  - "mitre:analytic:AN0600"
  - "mitre:analytic:AN0602"
  - "mitre:analytic:AN0603"
  - "mitre:analytic:AN0604"
  - "mitre:analytic:AN0605"
  - "mitre:analytic:AN0607"
  - "mitre:analytic:AN0610"
  - "mitre:analytic:AN0611"
  - "mitre:analytic:AN0629"
  - "mitre:analytic:AN0660"
  - "mitre:analytic:AN0661"
  - "mitre:analytic:AN0662"
  - "mitre:analytic:AN0663"
  - "mitre:analytic:AN0664"
  - "mitre:analytic:AN0665"
  - "mitre:analytic:AN0681"
  - "mitre:analytic:AN0682"
  - "mitre:analytic:AN0701"
  - "mitre:analytic:AN0713"
  - "mitre:analytic:AN0736"
  - "mitre:analytic:AN0737"
  - "mitre:analytic:AN0755"
  - "mitre:analytic:AN0757"
  - "mitre:analytic:AN0758"
  - "mitre:analytic:AN0765"
  - "mitre:analytic:AN0766"
  - "mitre:analytic:AN0775"
  - "mitre:analytic:AN0776"
  - "mitre:analytic:AN0779"
  - "mitre:analytic:AN0780"
  - "mitre:analytic:AN0783"
  - "mitre:analytic:AN0798"
  - "mitre:analytic:AN0799"
  - "mitre:analytic:AN0800"
  - "mitre:analytic:AN0805"
  - "mitre:analytic:AN0806"
  - "mitre:analytic:AN0807"
  - "mitre:analytic:AN0824"
  - "mitre:analytic:AN0826"
  - "mitre:analytic:AN0854"
  - "mitre:analytic:AN0911"
  - "mitre:analytic:AN0920"
  - "mitre:analytic:AN0944"
  - "mitre:analytic:AN0945"
  - "mitre:analytic:AN0949"
  - "mitre:analytic:AN0950"
  - "mitre:analytic:AN0951"
  - "mitre:analytic:AN0952"
  - "mitre:analytic:AN0961"
  - "mitre:analytic:AN0999"
  - "mitre:analytic:AN1002"
  - "mitre:analytic:AN1003"
  - "mitre:analytic:AN1038"
  - "mitre:analytic:AN1039"
  - "mitre:analytic:AN1056"
  - "mitre:analytic:AN1062"
  - "mitre:analytic:AN1063"
  - "mitre:analytic:AN1065"
  - "mitre:analytic:AN1098"
  - "mitre:analytic:AN1099"
  - "mitre:analytic:AN1110"
  - "mitre:analytic:AN1126"
  - "mitre:analytic:AN1175"
  - "mitre:analytic:AN1176"
  - "mitre:analytic:AN1208"
  - "mitre:analytic:AN1210"
  - "mitre:analytic:AN1212"
  - "mitre:analytic:AN1217"
  - "mitre:analytic:AN1218"
  - "mitre:analytic:AN1222"
  - "mitre:analytic:AN1236"
  - "mitre:analytic:AN1237"
  - "mitre:analytic:AN1243"
  - "mitre:analytic:AN1244"
  - "mitre:analytic:AN1245"
  - "mitre:analytic:AN1249"
  - "mitre:analytic:AN1250"
  - "mitre:analytic:AN1251"
  - "mitre:analytic:AN1271"
  - "mitre:analytic:AN1272"
  - "mitre:analytic:AN1273"
  - "mitre:analytic:AN1293"
  - "mitre:analytic:AN1299"
  - "mitre:analytic:AN1300"
  - "mitre:analytic:AN1302"
  - "mitre:analytic:AN1315"
  - "mitre:analytic:AN1320"
  - "mitre:analytic:AN1322"
  - "mitre:analytic:AN1360"
  - "mitre:analytic:AN1365"
  - "mitre:analytic:AN1402"
  - "mitre:analytic:AN1405"
  - "mitre:analytic:AN1408"
  - "mitre:analytic:AN1439"
  - "mitre:analytic:AN1474"
  - "mitre:analytic:AN1475"
  - "mitre:analytic:AN1482"
  - "mitre:analytic:AN1494"
  - "mitre:analytic:AN1534"
  - "mitre:analytic:AN1570"
  - "mitre:analytic:AN1576"
  - "mitre:analytic:AN1577"
  - "mitre:analytic:AN1578"
  - "mitre:analytic:AN1590"
  - "mitre:analytic:AN1592"
  - "mitre:analytic:AN1605"
  - "mitre:analytic:AN1606"
  - "mitre:analytic:AN1611"
  - "mitre:analytic:AN1622"
  - "mitre:analytic:AN1623"
  - "mitre:analytic:AN1624"
  - "mitre:analytic:AN1629"
  - "mitre:analytic:AN1631"
  - "mitre:analytic:AN2030"
  - "mitre:analytic:AN2037"
  - "mitre:data_component:DC0061"
related_mitre_ids:
  - "DC0061"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T08:12:44.163959+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0061"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "File Modification"
unsafe_content_notes: []
unsafe_content_removed: false
version: "3.0"
ws_path: "ws/mitre/data-components/DC0061-file-modification.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Changes made to a file, including updates to its contents, metadata, access permissions, or attributes. These modifications may indicate legitimate activity (e.g., software updates) or unauthorized changes (e.g., tampering, ransomware, or adversarial modifications). Examples: 
>
> - Content Modifications: Changes to the content of a configuration file, such as modifying `/etc/ssh/sshd_config` on Linux or `C:\Windows\System32\drivers\etc\hosts` on Windows.
> - Permission Changes: Altering file permissions to allow broader access, such as changing a file from `644` to `777` on Linux or modifying NTFS permissions on Windows.
> - Attribute Modifications: Changing a file's attributes to hidden, read-only, or system on Windows.
> - Timestamp Manipulation: Adjusting a file's creation or modification timestamp using tools like `touch` in Linux or timestomping tools on Windows.
> - Software or System File Changes: Modifying system files such as `boot.ini`, kernel modules, or application binaries.

![[ws/mitre/data-components/DC0061-file-modification]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0010-analytic-0010|AN0010 - User modification of the $PATH environment variable in shell configuration files or direct runtime PATH changes, followed by execution of binaries from user-controlled directori...]]
>     - Log Sources
>       - auditd:SYSCALL - open/write calls modifying ~/.bashrc, ~/.profile, or /etc/paths.d
>       - linux:osquery - Execution of binary resolved from $PATH not located in /usr/bin or /bin
>     - Mutable Elements
>       - MonitoredShellConfigs - Set of shell startup files where PATH changes should be flagged.
>       - AllowedUserBins - Directories (e.g., /usr/local/bin) considered safe to avoid FP.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0011-analytic-0011|AN0011 - Modification of PATH or HOME environment variables through shell config files, launchctl, or /etc/paths.d entries, combined with process execution from attacker-controlled direc...]]
>     - Log Sources
>       - macos:unifiedlog - File modification in /etc/paths.d or user shell rc files
>       - macos:unifiedlog - Process execution path inconsistent with baseline PATH directories
>     - Mutable Elements
>       - WatchedPathsDirs - Monitor /etc/paths.d and $HOME for unauthorized entries.
>       - TrustedExecutables - Baseline applications expected in user PATH directories.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0026-analytic-0026|AN0026 - Correlates launchd plist modifications with subsequent unauthorized script execution or anomalous parent-child process trees involving user agents.]]
>     - Log Sources
>       - macos:unifiedlog - Modification of ~/Library/LaunchAgents or /Library/LaunchDaemons plist
>       - macos:unifiedlog - Execution of launchctl with suspicious arguments
>     - Mutable Elements
>       - PlistNamePattern - Regex pattern matching known rogue or unrecognized launchd plist names
>       - ParentProcessBaseline - Expected parent-child relationships during plist-triggered execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0059-analytic-0059|AN0059 - Detects modification of shell startup/logout scripts such as ~/.bashrc, ~/.bash_profile, or /etc/profile, followed by anomalous process execution or network connections upon int...]]
>     - Log Sources
>       - auditd:SYSCALL - AUDIT_SYSCALL (open, write, rename, unlink)
>       - auditd:EXECVE - execution of unexpected binaries during user shell startup
>       - NSM:Flow - unexpected network activity initiated shortly after shell session starts
>     - Mutable Elements
>       - TimeWindow - Defines how soon after shell startup process execution or network activity is considered suspicious.
>       - TargetUser - Limits detection to specific user accounts or roles such as root or service accounts.
>       - FilePathRegex - Defines what shell configuration paths are considered relevant (e.g., .bashrc, .bash_logout, etc.)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0060-analytic-0060|AN0060 - Correlates zsh shell configuration file changes (e.g., ~/.zshrc, ~/.zlogin, /etc/zprofile) with execution of unauthorized binaries or unexpected network activity triggered on Te...]]
>     - Log Sources
>       - macos:unifiedlog - launch of Terminal.app or shell with non-standard environment setup
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_WRITE, targeting .zshrc, .zlogin, .zprofile
>     - Mutable Elements
>       - FileTargetList - Customizable list of shell config files considered sensitive for detection.
>       - PayloadEntropyThreshold - Used to distinguish benign from potentially obfuscated commands written to config files.
>       - UserContext - Scoping based on user login class, e.g., administrative vs standard users.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0134-analytic-0134|AN0134 - Detects deletion or overwriting of logs/configs that store SSH or proxy activity, such as /var/log/auth.log or custom .bash_history clearing tied to SSH sessions or firewall rul...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - PATH
>     - Mutable Elements
>       - CommandMatchPattern - Commands like `> /var/log/auth.log`, `rm ~/.bash_history`, `iptables -F`
>       - LogPathFilter - Focus on /var/log/auth.log, /etc/ssh/, ~/.bash_history
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0135-analytic-0135|AN0135 - Detects removal of Remote Login or Screen Sharing logs in Unified Logging, deletion of `com.apple.UTun`, or suspicious Terminal use of `rm`, `sudo pfctl -F all` to clear network...]]
>     - Log Sources
>       - macos:unifiedlog - log stream --predicate 'eventMessage contains "loginwindow" or "pfctl"'
>       - macos:osquery - file_events
>     - Mutable Elements
>       - FilenameMatch - e.g., *com.apple.UTun*, *RemoteManagement* log files
>       - TimeDeltaFromLogin - Correlate deletion with recent SSH or GUI remote login session
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0154-analytic-0154|AN0154 - Detection of unexpected additions or modifications to system-wide certificate stores or execution of commands adding certificates to trusted stores.]]
>     - Log Sources
>       - auditd:SYSCALL - open, write: File modifications under /etc/ssl/certs, /usr/local/share/ca-certificates, or /etc/pki/ca-trust/source/anchors
>       - auditd:EXECVE - execve: Execution of update-ca-certificates or trust anchor modification commands
>     - Mutable Elements
>       - CertificatePaths - Paths monitored for certificate modifications; can be tuned depending on Linux distribution.
>       - AdminAccounts - Expected user accounts with privileges to install root certificates; anomalies outside this context are suspicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0155-analytic-0155|AN0155 - Detection of malicious certificate installation via monitoring execution of the `security add-trusted-cert` command and modifications to system keychains.]]
>     - Log Sources
>       - macos:unifiedlog - Execution of /usr/bin/security add-trusted-cert or keychain modifications to System.keychain
>       - macos:osquery - query: Enumeration of root certificates showing unexpected additions
>     - Mutable Elements
>       - MonitoredCommands - Commands related to certificate management (e.g., security, profiles) that can be tuned per environment.
>       - KeychainBaseline - Baseline of expected certificates in System.keychain to reduce false positives from legitimate enterprise certificates.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0163-analytic-0163|AN0163 - Detect unauthorized manipulation of log files, database entries, or system configuration files through auditd and syslog. Correlate shell commands that alter HISTFILE or data-re...]]
>     - Log Sources
>       - auditd:SYSCALL - open, unlink, rename: Suspicious file access, deletion, or modification of sensitive paths
>       - linux:syslog - Unexpected SQL or application log entries showing tampered or malformed data
>     - Mutable Elements
>       - WatchedDirectories - Specific log or data directories critical to integrity; tune per organization.
>       - CommandExclusions - Legitimate scripts/tools excluded from data manipulation monitoring.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0164-analytic-0164|AN0164 - Detect manipulation of system or application files in `/Library`, `/System`, or user data directories using FSEvents and Unified Logs. Identify anomalous process execution modif...]]
>     - Log Sources
>       - macos:unifiedlog - Anomalous plist modifications or sensitive file overwrites by non-standard processes
>       - macos:osquery - open, execve: Unexpected processes accessing or modifying critical files
>     - Mutable Elements
>       - AllowedPlistEditors - Whitelisted processes authorized to modify plist or configuration files.
>       - FileIntegrityBaseline - Baseline hash values for key files to support integrity validation.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0171-analytic-0171|AN0171 - Disabling or modifying the Linux Audit system through process termination (auditd killed), service management (systemctl stop auditd), or tampering with rule/configuration files...]]
>     - Log Sources
>       - auditd:EXECVE - Execution of auditctl, systemctl stop auditd, or kill -9 auditd
>       - auditd:SYSCALL - kill syscalls targeting auditd process
>       - auditd:FILE - Modification or deletion of /etc/audit/audit.rules or /etc/audit/audit.conf
>       - linux:syslog - auditd service stopped or disabled
>     - Mutable Elements
>       - ServiceWhitelist - Exclude legitimate administrative service stops during system maintenance.
>       - FilePathScope - Specify monitored paths (/etc/audit/audit.rules, audit.conf) to avoid false positives from unrelated file writes.
>       - TimeWindow - Correlate suspicious commands, file modifications, and audit log gaps in short succession.
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0200-analytic-0200|AN0200 - Abuse of systemctl to execute commands or manage systemd services. Defender perspective: correlate suspicious service creation or modification with execution of systemctl subcom...]]
>     - Log Sources
>       - auditd:EXECVE - execution of systemctl with subcommands start, stop, enable, disable
>       - auditd:SYSCALL - open/write of .service unit files
>       - auditd:EXECVE - systemctl spawning managed processes
>       - auditd:CONFIG_CHANGE - creation or modification of systemd services
>     - Mutable Elements
>       - MonitoredPaths - Paths to monitor for service unit files, typically /etc/systemd/system and /usr/lib/systemd/system. Adversaries may use uncommon locations such as /tmp.
>       - SuspiciousSubcommands - Focus on systemctl subcommands start, enable, or daemon-reload when used outside expected change windows.
>       - CorrelationWindow - Time window to correlate service file modification with subsequent systemctl execution.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0230-analytic-0230|AN0230 - Adversary leverages root or sudo access to alter system banners, web content directories (e.g., /var/www/html), or login configurations (/etc/issue). File creation or overwrites...]]
>     - Log Sources
>       - auditd:SYSCALL - open/write/unlink
>       - auditd:SYSCALL - execve
>       - linux:syslog - sudo or su access prior to content change
>     - Mutable Elements
>       - TargetDirectories - Paths like /var/www/html, /etc/issue, or /etc/motd may vary across distros
>       - UserContext - Non-web-admin users modifying site content or banners should be rare
>       - TimeWindow - Defacement often happens outside normal maintenance hours
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0232-analytic-0232|AN0232 - Adversary modifies ESXi host login banner or MOTD file (/etc/motd), either through SSH or host console access. May involve configuration file overwrite or API calls from comprom...]]
>     - Log Sources
>       - ESXiLogs:messages - changes to /etc/motd or /etc/vmware/welcome
>       - esxi:hostd - modification of config files or shell command execution
>     - Mutable Elements
>       - LoginBannerFilePath - Target file paths (e.g., /etc/motd) may be changed via symbolic link or override
>       - AccessOrigin - ESXi hostd vs. SSH-based defacement origin may affect visibility
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0258-analytic-0258|AN0258 - Detects creation or modification of scheduled tasks using schtasks.exe, at.exe, or COM objects followed by execution of outlier processes tied to the scheduled job.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4698
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=2
>     - Mutable Elements
>       - TaskAuthor - Unexpected user or account context initiating the task.
>       - CommandLineRegex - Suspicious binaries or script usage tied to scheduled tasks.
>       - ExecutionWindow - Lookback window to correlate process execution after task registration.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0259-analytic-0259|AN0259 - Detects creation or modification of cron jobs via crontab, /etc/cron.* directories, or systemd timer units with execution by unusual users or non-standard intervals.]]
>     - Log Sources
>       - auditd:SYSCALL - write, rename
>       - auditd:SYSCALL - execve
>       - linux:osquery - crontab, systemd_timers
>     - Mutable Elements
>       - CronSchedulePattern - Look for high-frequency or off-hour scheduling patterns.
>       - ServiceUser - Unusual users scheduling jobs (e.g., www-data, nobody).
>       - BinaryEntropy - Abnormal scripts or binaries tied to the scheduled job.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0261-analytic-0261|AN0261 - Detects unusual use of `cron` or `sleep` loops inside containers executing unfamiliar scripts or binaries repeatedly.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - containerd:runtime - file change monitoring within /etc/cron.*, /tmp, or mounted volumes
>     - Mutable Elements
>       - ContainerLabel - Labels or tags indicating dev/test containers executing scheduled tasks.
>       - ScriptFrequency - Repetitive invocation pattern within short container lifespan.
>       - ImageSource - Unexpected container image sources creating cron entries.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0262-analytic-0262|AN0262 - Detects modification of ESXi cron jobs, local.sh scripts, or scheduled API calls to persist custom binaries or shell scripts.]]
>     - Log Sources
>       - esxi:vmkernel - Startup script and task execution logs
>       - esxi:hostd - shell access or job registration
>       - esxi:cron - manual edits to /etc/rc.local.d/local.sh or cron.d
>     - Mutable Elements
>       - StartupScriptName - Filename not matching expected initialization scripts.
>       - ExecutionContext - Commands run from unexpected SSH sessions or elevated shells.
>       - PersistenceInterval - Rare scheduling triggers (e.g., @reboot + hourly repetition).
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0266-analytic-0266|AN0266 - Use of native tools or scripting (e.g., `usermod`, `passwd`, `groupmod`) to escalate permissions or persist access on existing users, correlated with login or process events.]]
>     - Log Sources
>       - auditd:SYSCALL - usermod, groupmod, passwd
>       - auditd:PATH - /etc/passwd or /etc/group file write
>     - Mutable Elements
>       - SudoPath - Common sudo or privilege escalation paths (e.g., `/usr/bin/passwd`).
>       - ModifiedShellList - Detect if user shell is changed to unusual one (e.g., /bin/sh -> /bin/bash).
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0288-analytic-0288|AN0288 - Detects modification of PAM configuration files, unauthorized new PAM modules, and suspicious process execution accessing PAM-related binaries. Correlates file modification even...]]
>     - Log Sources
>       - auditd:SYSCALL - open, write
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - WatchedPaths - Critical PAM directories and configuration files monitored for modification.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0289-analytic-0289|AN0289 - Detects unauthorized additions or changes to /Library/Security/SecurityAgentPlugins and suspicious process activity attempting to hook authentication APIs. Correlates file modif...]]
>     - Log Sources
>       - macos:unifiedlog - SecurityAgentPlugins modification
>       - macos:osquery - process_open
>     - Mutable Elements
>       - PluginPaths - List of approved authentication plugin directories to baseline.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0306-analytic-0306|AN0306 - Monitor for unexpected modifications of plist files in persistence or configuration directories (e.g., ~/Library/LaunchAgents, ~/Library/Preferences, /Library/LaunchDaemons). De...]]
>     - Log Sources
>       - macos:unifiedlog - write: File modifications to *.plist within LaunchAgents, LaunchDaemons, Application Support, or Preferences directories
>       - macos:unifiedlog - exec: Execution of defaults, plutil, or common editors (vim/nano) targeting plist files
>       - macos:unifiedlog - exec: Invocation of /usr/bin/defaults write or /usr/bin/plutil modifying plist keys
>     - Mutable Elements
>       - MonitoredDirectories - Set of directories where plist modifications are considered suspicious (e.g., ~/Library/LaunchAgents, /Library/LaunchDaemons)
>       - SuspiciousKeys - List of plist keys associated with evasion or persistence (e.g., LSUIElement, LSEnvironment, ProgramArguments)
>       - TimeWindow - Temporal correlation window to link plist file modifications with subsequent suspicious process launches
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0315-analytic-0315|AN0315 - Detection of changes to device startup-config files that include boot scripts or scheduled execution routines.]]
>     - Log Sources
>       - networkdevice:syslog - config
>     - Mutable Elements
>       - Interface - Affected interface or subsystem; varies per device.
>       - CommandPattern - Patterns of authorized config changes differ by vendor or policy.
>     - Data Components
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
>   - [[kb/mitre/analytics/AN0350-analytic-0350|AN0350 - Adversary attempts to gain persistence by modifying ~/.ssh/authorized_keys via shell, text editor, echo or redirected output.]]
>     - Log Sources
>       - auditd:SYSCALL - write | PATH=/home/*/.ssh/authorized_keys
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - TimeWindow - Temporal window to correlate file writes and suspicious process launches (e.g., <60s)
>       - UserContext - Expected user-to-process correlation (e.g., root writing to non-root authorized_keys)
>       - TargetPath - Custom SSH path or user home variation (e.g., /etc/skel/.ssh/)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0351-analytic-0351|AN0351 - Insertion of public keys into authorized_keys using bash/zsh or editor tools, correlated with suspicious process ancestry.]]
>     - Log Sources
>       - macos:unifiedlog - process: exec + filewrite: ~/.ssh/authorized_keys
>       - macos:auth - ~/.ssh/authorized_keys
>     - Mutable Elements
>       - ParentProcess - Track unusual parent process writing to SSH config (e.g., curl -> bash)
>       - InteractiveSessionFlag - Flag whether shell session was interactive (normal) or spawned remotely (potential abuse)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0352-analytic-0352|AN0352 - Abuse of cloud metadata APIs or CLI to push SSH public keys to authorized_keys of virtual machines.]]
>     - Log Sources
>       - gcp:audit - compute.instances.setMetadata
>     - Mutable Elements
>       - MetadataFieldName - Custom metadata field (e.g., ssh-keys or custom-key)
>       - AccountType - Was it an admin, service principal, or automation user initiating?
>       - TargetRoleEscalation - Privilege level of the VM account receiving the key
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0353-analytic-0353|AN0353 - Direct modification of /etc/ssh/keys-<user>/authorized_keys or enabling SSH in sshd_config to support public key auth.]]
>     - Log Sources
>       - esxi:shell - file write or edit
>     - Mutable Elements
>       - SSHConfigPath - Could be modified SSH path in hypervisor
>       - ESXiShellActivity - Whether shell was enabled beforehand via DCUI or API
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0358-analytic-0358|AN0358 - Adversary uses renamed container images, injects files into containers with misleading names or metadata (e.g., renamed system binaries), and executes them during startup or sch...]]
>     - Log Sources
>       - containerd:runtime - /var/log/containers/*.log
>       - docker:events - docker.events.json
>       - ebpf:syscalls - file_write
>     - Mutable Elements
>       - ImageLabelMismatch - Tune detection based on mismatch between image name and labels
>       - StartupScriptLocation - Detect binaries added or modified in startup path (e.g., /entrypoint.sh)
>       - ProcessNamePattern - Allow tuning based on suspicious binary naming inside containers
>     - Data Components
>       - [[kb/mitre/data-components/DC0028-image-metadata|Image Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0362-analytic-0362|AN0362 - Modification of plist files to set apple.awt.UIElement or similar flags hiding app icons and windows, and dscl/command-line activity that suppresses visibility. Defender view: c...]]
>     - Log Sources
>       - macos:unifiedlog - Modification of plist with apple.awt.UIElement set to TRUE
>       - macos:unifiedlog - Execution of Java apps or other processes with hidden window attributes
>     - Mutable Elements
>       - PlistScope - Restrict detection to application plists where UIElement flag is unexpected.
>       - UserContext - Correlate plist modifications with the creating/modifying user to tune results.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0394-analytic-0394|AN0394 - Detects removal of adversary artifacts via `rm`, `unlink`, or secure tools, with focus on shell sessions, temp files, and modified LaunchAgents or system directories.]]
>     - Log Sources
>       - fs:fsusage - unlink, write
>       - macos:unifiedlog - process
>     - Mutable Elements
>       - FilePathRegex - Focus on LaunchAgents, /tmp/, or user folders.
>       - ToolUsageAnomaly - Detecting use of unfamiliar tools by common users.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0429-analytic-0429|AN0429 - Detection of suspicious write operations to block devices, modifications of bootloader files (GRUB, initrd, vmlinuz), and unexpected changes within the EFI System Partition. Mon...]]
>     - Log Sources
>       - auditd:SYSCALL - open, write: Write operations targeting /dev/sda, /dev/nvme0n1, or EFI partition mounts
>       - linux:syslog - Block device write errors or unusual bootloader activity
>     - Mutable Elements
>       - BootloaderHashBaseline - Baseline checksums of GRUB, kernel, and initramfs images
>       - EFIFileAllowlist - Trusted EFI executables for Linux environments
>       - AlertThresholds - Tunable thresholds for triggering alerts on repeated EFI/bootloader writes
>     - Data Components
>       - [[kb/mitre/data-components/DC0046-drive-modification|Drive Modification]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0434-analytic-0434|AN0434 - Non-standard or rare users/locations issue CLI commands like "show clock detail" or "show timezone"; optionally followed by configuration of time/timezone or NTP sources. AAA/TA...]]
>     - Log Sources
>       - networkdevice:syslog - command-exec: CLI commands containing "show clock", "show clock detail", "show timezone" executed by suspicious user/source
>       - networkdevice:config - config-change: timezone or ntp server configuration change after a time query command
>     - Mutable Elements
>       - AllowedAdminSubnets - Only alert on access from outside the NOC/management subnets.
>       - KnownMaintenanceUsers - Whitelist known automation/orchestration accounts.
>       - TimeWindow - Correlation window between time query and config change.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0468-analytic-0468|AN0468 - Detects adversary clearing shell history using `history -c` or deleting/altering ~/.zsh_history or ~/.bash_history. Focus on sessions with missing or wiped history.]]
>     - Log Sources
>       - macos:unifiedlog - process
>       - fs:fsusage - unlink, write
>     - Mutable Elements
>       - TimeWindow - Duration after terminal usage where deletion or modification is considered suspicious.
>       - UserContext - Flag unexpected user activity, especially from users who normally don’t use terminal.
>       - HistoryFilePath - Zsh or Bash history files under the user's home directory.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0469-analytic-0469|AN0469 - Detects PowerShell `Clear-History` invocation or deletion of `ConsoleHost_history.txt` to erase past PowerShell session history.]]
>     - Log Sources
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=23
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>     - Mutable Elements
>       - HistoryFilePath - Path to PSReadLine file, typically in APPDATA.
>       - UserContext - User account or role performing deletion (e.g., low-priv user deleting history).
>       - CommandPattern - Support detection of `Clear-History` and variations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0482-analytic-0482|AN0482 - Defenders may observe adversary attempts to alter or replace a network device’s operating system image through anomalous CLI commands, unexpected firmware updates, integrity che...]]
>     - Log Sources
>       - networkdevice:cli - Execution of commands to load, copy, or replace system images (e.g., 'copy tftp flash', 'boot system')
>       - networkdevice:config - Configuration changes to boot variables, startup image paths, or checksum verification failures
>     - Mutable Elements
>       - AuthorizedAdminAccounts - Defines trusted administrator accounts allowed to modify system images; deviations indicate possible malicious modification.
>       - ApprovedFirmwareVersions - Whitelist of validated vendor OS images; unexpected versions may suggest adversarial tampering.
>       - TimeWindow - Correlation window for detecting config changes followed by firmware updates or reboots.
>       - ChecksumBaseline - Baseline cryptographic hashes of approved system images; deviations may indicate compromise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0522-analytic-0522|AN0522 - Detects clearing of unified logs, deletion of plist files tied to persistence, and manipulation of Terminal history after initial execution.]]
>     - Log Sources
>       - macos:unifiedlog - log stream cleared or truncated
>       - fs:fsusage - unlink, fs_delete
>       - macos:osquery - File modifications in ~/Library/Preferences/
>     - Mutable Elements
>       - PlistTargetPaths - Define which plist paths relate to LaunchAgents or LaunchDaemons
>       - ExecutionChainDepth - Allow tuning for multi-process persistence chains
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0546-analytic-0546|AN0546 - Detects PAM module modifications or removal of MFA hooks in /etc/pam.d/ configurations, correlated with successful authentications lacking MFA prompts.]]
>     - Log Sources
>       - auditd:SYSCALL - open/write to /etc/pam.d/*
>       - NSM:Connections - Successful login without expected MFA challenge
>     - Mutable Elements
>       - MFAHooks - Paths to organization-specific PAM modules enforcing MFA.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0547-analytic-0547|AN0547 - Detects modifications to authorization plugins responsible for MFA enforcement and correlates with suspicious login sessions missing MFA prompts.]]
>     - Log Sources
>       - macos:unifiedlog - Modification of /Library/Security/SecurityAgentPlugins
>       - macos:unifiedlog - Login success without MFA step
>     - Mutable Elements
>       - WatchedPluginPaths - Paths to organization-deployed MFA authorization plugins.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0552-analytic-0552|AN0552 - Alterations to plist configuration files (RulesActiveState.plist, SyncedRules.plist, UnsyncedRules.plist, MessageRules.plist) that define email hiding or filtering rules. Defend...]]
>     - Log Sources
>       - macos:unifiedlog - Modifications to Mail.app plist files controlling message rules
>       - macos:unifiedlog - Mail.app executing with parameters updating rules state
>     - Mutable Elements
>       - WatchedPlistFiles - Adjust to monitor only rule-related plist files relevant to the environment.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0557-analytic-0557|AN0557 - Monitor sensitive data files such as plist-based storage, mail archives, or Office files for unexpected modifications. Detect anomalous processes modifying stored data outside e...]]
>     - Log Sources
>       - macos:unifiedlog - Unexpected creation or modification of stored data files in protected directories
>       - macos:osquery - CREATE, DELETE, WRITE: Stored data manipulation attempts by unauthorized processes
>     - Mutable Elements
>       - FileIntegrityBaseline - Baseline hash values or metadata for stored data files to detect manipulation.
>       - AllowedEditors - Whitelisted applications permitted to update stored data (e.g., Outlook, MySQL).
>     - Data Components
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0603-analytic-0603|AN0603 - Encryption via custom or open-source tools (e.g., openssl, gpg, aescrypt) recursively targeting user or system directories. Also includes overwrite of existing data and ransom n...]]
>     - Log Sources
>       - auditd:SYSCALL - openat, write, rename, unlink
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - FilenamePattern - Look for creation of ransom note files (e.g., READ_ME.txt, HELP_DECRYPT.html).
>       - SyscallBurstRate - High write/open/unlink activity in short intervals indicates encryption attempts.
>       - DirectoryTargeted - Correlate activity in /home, /etc, /opt, or mounted volumes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0604-analytic-0604|AN0604 - Userland or kernel-level ransomware encrypting user files (Documents, Desktop) using `srm`, `gpg`, or compiled payloads. Often correlated with ransom note creation in multiple d...]]
>     - Log Sources
>       - macos:unifiedlog - file encrypted|new file with .encrypted extension|disk write burst
>       - macos:unifiedlog - exec srm|exec openssl|exec gpg
>     - Mutable Elements
>       - ExtensionPattern - Encrypted files may use .locked, .enc, or ransom-specific extensions.
>       - VolumeTargeted - Detect activity targeting mounted external or backup volumes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0605-analytic-0605|AN0605 - Ransomware encrypts .vmdk, .vmx, .log, or VM config files in VMFS datastores. May rename to .locked or delete/overwrite with encrypted versions. Often correlates with shell comm...]]
>     - Log Sources
>       - esxi:vmkernel - rename .vmdk to .*.locked|datastore write spike
>       - esxi:shell - openssl|tar|dd
>     - Mutable Elements
>       - FileType - Detect renames or write patterns involving .vmdk, .vmx, .nvram.
>       - UserContext - Identify shell sessions opened by root or unexpected users outside maintenance window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0610-analytic-0610|AN0610 - Adversary manipulation of shared library paths, environment variables, or replacement of service binaries. Defender observes suspicious modifications in /etc/ld.so.preload, serv...]]
>     - Log Sources
>       - auditd:SYSCALL - open/write syscalls targeting /etc/ld.so.preload or binaries in /usr/bin
>       - linux:syslog - Service restart with modified executable path
>       - linux:osquery - Process execution with LD_PRELOAD or modified library path
>     - Mutable Elements
>       - MonitoredDirectories - Directories where binary replacement should trigger alerts.
>       - EnvVarMonitors - Environment variables like LD_PRELOAD or PATH to monitor.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0660-analytic-0660|AN0660 - Detection of changes to /etc/rc.local.d/local.sh or rc.local during post-boot script execution with abnormal commands or additions.]]
>     - Log Sources
>       - esxi:syslog - boot logs
>       - esxi:shell - admin command usage
>     - Mutable Elements
>       - script_section - Tunable script section edited by adversary (beginning, end, inline)
>       - command_type - Nature of embedded command or payload affects detection scope
>       - execution_trigger - Boot vs. manual script re-invocation
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0661-analytic-0661|AN0661 - Detection of modified boot-time configuration scripts that persist malicious CLI commands across reboots.]]
>     - Log Sources
>       - networkdevice:syslog - startup-config
>       - networkdevice:syslog - system boot logs
>     - Mutable Elements
>       - firmware_family - Device type or OS determines specific init script location
>       - config_line_pattern - Regex or pattern matching approach to detect suspicious CLI
>       - reboot_time_window - Time window between config change and first boot post-modification
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0662-analytic-0662|AN0662 - Adversary modifies website or application-hosted content via unauthorized file changes or script injections, often by exploiting web servers or CMS access.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Application - Unexpected web application errors or CMS logs showing modification to index.html, default.aspx, or other public-facing files
>     - Mutable Elements
>       - target_filenames - Environment-specific naming of defacement-prone files like 'index.html', 'main.css', 'app.js'.
>       - TimeWindow - Detection based on rapid sequence of file writes and script injections within short time intervals.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0663-analytic-0663|AN0663 - Adversary gains shell access or uploads a malicious script to deface hosted web content in Nginx, Apache, or other services.]]
>     - Log Sources
>       - auditd:SYSCALL - write
>       - apache:access_log - Unusual HTTP POST or PUT requests to paths such as '/uploads/', '/admin/', or CMS plugin folders
>       - linux:syslog - Unauthorized sudo or shell access, especially leading to file changes in /var/www or /srv/http
>     - Mutable Elements
>       - UploadPathRegex - Regex for CMS-specific upload directories subject to defacement (e.g., wp-content/uploads).
>       - FileExtensionScope - Types of files to monitor for defacement (e.g., .html, .php, .jsp).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0664-analytic-0664|AN0664 - Adversary modifies internal or external site content through manipulated application bundles, hosted content, or web server configs.]]
>     - Log Sources
>       - macos:unifiedlog - Execution of unexpected terminal or web scripts modifying /Library/WebServer/Documents
>       - macos:unifiedlog - File creation or overwrite in common web-hosting folders
>     - Mutable Elements
>       - TargetDirectoryPath - Web root folders will vary depending on how services are configured on macOS (e.g., /Library/WebServer/Documents).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0665-analytic-0665|AN0665 - Adversary defaces internal VM-hosted portals or web UIs by modifying static content on datastore-mounted paths.]]
>     - Log Sources
>       - esxi:vmkernel - Unauthorized file modifications within datastore volumes via shell access or vCLI
>     - Mutable Elements
>       - DatastoreVolumeName - Each environment’s VMFS/volume mounts will vary in name and path.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0681-analytic-0681|AN0681 - Defenders may observe attempts to alter cryptographic settings on network devices that reduce key strength or allowable cipher suites. Suspicious indicators include configuratio...]]
>     - Log Sources
>       - networkdevice:config - Configuration changes referencing 'crypto', 'key length', 'cipher', or downgrade of encryption settings
>       - networkdevice:cli - Execution of CLI commands altering crypto parameters (e.g., 'crypto key generate rsa modulus 512')
>       - NSM:Flow - Observed downgrade in negotiated cipher suites or TLS/SSH versions across sessions
>     - Mutable Elements
>       - AllowedKeyLengths - Defines the minimum acceptable encryption key sizes; tunable to organizational policy.
>       - CipherSuiteBaseline - Baseline list of approved cipher suites for network sessions; deviations may indicate tampering.
>       - AuthorizedAdminAccounts - Whitelisted accounts for executing crypto configuration changes; ensures alerts only trigger on unauthorized actions.
>       - TimeWindow - Time correlation period between configuration change and anomalous traffic downgrade; adjustable to reduce noise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0682-analytic-0682|AN0682 - Detection of persistent login hooks configured via defaults or plist modifications that result in execution of scripts or binaries at user login, breaking expected parent-child...]]
>     - Log Sources
>       - macos:unifiedlog - loginwindow or tccd-related entries
>       - fs:plist - /var/root/Library/Preferences/com.apple.loginwindow.plist
>     - Mutable Elements
>       - login_hook_path - Path of script or binary assigned to login hook; may vary by environment
>       - user_context - Login hook may be applied to specific user accounts; tune by privilege level
>       - time_window - Correlate plist file modification to execution within a short timeframe
>       - parent_process_name - Expected parent process (e.g., loginwindow); anomalies can indicate masquerading
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0736-analytic-0736|AN0736 - Abuse of launchctl to execute or manage Launch Agents and Daemons. Defender perspective: correlation of suspicious plist file creation or modification in LaunchAgents/LaunchDaem...]]
>     - Log Sources
>       - macos:unifiedlog - execution of launchctl load/unload/start commands
>       - macos:unifiedlog - write of plist files in /Library/LaunchAgents or /Library/LaunchDaemons
>       - macos:unifiedlog - launchctl spawning new processes
>       - macos:unifiedlog - creation or loading of new launchd services
>     - Mutable Elements
>       - MonitoredPaths - Paths to monitor for suspicious plist files, such as /Library/LaunchAgents, /Library/LaunchDaemons, ~/Library/LaunchAgents.
>       - SuspiciousExecPaths - Uncommon executable paths (e.g., /tmp, /Shared) that should raise alerts when associated with launchctl services.
>       - TimeWindow - Correlation window for detecting plist file creation and subsequent launchctl execution.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0737-analytic-0737|AN0737 - Detects mailbox manipulation or deletion via PowerShell (e.g., Remove-MailboxExportRequest), file deletion from Outlook data stores (Unistore.db), or tampering with quarantined...]]
>     - Log Sources
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=23
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - m365:exchange - Transport Rule Modification
>     - Mutable Elements
>       - MailstorePath - Outlook files in AppData\Local\Comms\Unistore\data
>       - TransportRuleNames - Target suspicious rule changes (e.g., header removal)
>       - PowerShellCommandMatch - Regex match on `Remove-MailboxExportRequest` and similar Exchange cmdlets
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0755-analytic-0755|AN0755 - Adversary modifies Group Policy Objects (GPOs), domain trust, or directory service objects via GUI, CLI, or programmatic APIs. Behavior includes creation/modification of GPOs, d...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=5136
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - ObjectDN - Filter to specific AD containers (e.g., CN=Policies,CN=System,DC=domain,DC=com) for GPOs.
>       - AttributeModified - Focus on high-risk attributes such as gPCFileSysPath, ntSecurityDescriptor.
>       - TimeWindow - Correlate changes with suspicious process creation or privileged user logon.
>       - UserContext - Alert on unexpected user or service account modifying domain policy.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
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
>   - [[kb/mitre/analytics/AN0758-analytic-0758|AN0758 - Detects unauthorized modification of network device authentication by correlating OS image file changes, checksum mismatches, or memory verification failures with anomalous auth...]]
>     - Log Sources
>       - networkconfig - unexpected OS image file upload or modification events
>       - network:auth - repeated successful authentications with previously unknown accounts or anomalous password acceptance
>     - Mutable Elements
>       - BaselineChecksums - Trusted baseline cryptographic hashes for OS images, used to detect unauthorized modifications.
>       - AuthFailureThreshold - Threshold for correlating unusual authentication successes following failed attempts or unknown account use.
>       - VerificationInterval - Frequency of runtime OS image and memory integrity checks.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0766-analytic-0766|AN0766 - Observes creation or modification of LaunchAgent/LaunchDaemon property list files combined with anomalous plist payload execution after user logon]]
>     - Log Sources
>       - macos:unifiedlog - Observed loading of new LaunchAgent or LaunchDaemon plist
>       - macos:unifiedlog - write
>       - macos:unifiedlog - Execution of binary listed in newly modified LaunchAgent plist
>     - Mutable Elements
>       - PlistKey - Organizations may use specific keys or additional payload parameters
>       - TimeWindow - Tunable based on expected delay between plist write and execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0775-analytic-0775|AN0775 - Detection of writes to /boot or EFI directories outside of expected package manager updates. Monitoring kernel log and auditd events for attempts to overwrite bootloader binarie...]]
>     - Log Sources
>       - auditd:SYSCALL - open, write: Modification of /boot/grub/* or /boot/efi/*
>       - auditd:EXECVE - exec: Execution of dd, efibootmgr, or flashrom modifying firmware/boot partitions
>     - Mutable Elements
>       - PackageManagerUpdateWhitelist - Allowlist of legitimate grub/shim updates via apt, yum, or rpm.
>       - FilesystemPaths - Directories (e.g., /boot/efi, /boot/grub) monitored for unauthorized modification.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0776-analytic-0776|AN0776 - Abnormal modification of EFI firmware binaries in /System/Library/CoreServices/ or NVRAM parameters not associated with OS updates. Unified logs capturing calls to bless or nvra...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of bless or nvram modifying boot parameters
>       - macos:unifiedlog - Modification of /System/Library/CoreServices/boot.efi
>     - Mutable Elements
>       - AllowedBootUtilities - Known Apple-signed processes responsible for firmware updates.
>       - BootParamBaseline - Baseline set of allowed NVRAM boot parameters for anomaly detection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0779-analytic-0779|AN0779 - Detect unusual invocations of systemctl, service, or init scripts creating or modifying daemons. Monitor audit logs for execution of binaries from unexpected paths linked to ser...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:syslog - systemctl start/enable with uncommon binary paths
>       - auditd:SYSCALL - write
>     - Mutable Elements
>       - ServiceBinaryPaths - Valid directories for service binaries to filter out benign changes
>       - UserContext - Expected accounts performing service management (e.g., root/admin)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0780-analytic-0780|AN0780 - Monitor launchd service definitions and property list (.plist) modifications for non-standard executables. Detect unauthorized processes registered as launch daemons or agents.]]
>     - Log Sources
>       - macos:unifiedlog - Unexpected processes registered with launchd
>       - macos:unifiedlog - Modification of LaunchAgents or LaunchDaemons plist files
>     - Mutable Elements
>       - PlistAllowlist - Known launch agents/daemons expected to be modified by updates or IT tools
>       - PayloadEntropyThreshold - Entropy level for detecting suspicious binary payloads in launchd services
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0799-analytic-0799|AN0799 - Cause→effect chain: (1) App crash/abnormal termination in unified logs for Safari/Chrome/Office/Preview, (2) new files/scripts in ~/Library, ~/Downloads, /private/var/folders/*,...]]
>     - Log Sources
>       - macos:unifiedlog - process crash, abort, code signing violations
>       - fs:fsevents - create/write/rename under user-writable paths
>       - macos:osquery - exec
>       - NSM:Connections - new connections from exploited lineage
>     - Mutable Elements
>       - TimeWindow - 10–30m correlation window.
>       - HighRiskChildren - osascript, bash, zsh, curl, python, pbpaste/pbcopy, open -a Terminal.
>       - UserPaths - ~/Library/LaunchAgents, ~/Library/Containers/*/Data, /private/var/folders/*.
>       - QuarantineBypass - Flag files with missing com.apple.quarantine extended attribute when sourced from internet.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0805-analytic-0805|AN0805 - Detects creation or modification of crontab entries by non-root users or from abnormal parent processes, followed by the execution of uncommon binaries at scheduled intervals.]]
>     - Log Sources
>       - auditd:SYSCALL - write
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - CronFilePath - System-specific crontab paths may vary across distros or deployments.
>       - RunUser - Define if only root or specific admin users are allowed to schedule jobs.
>       - ExecutionFrequency - Threshold for suspicious repetition (e.g., every minute jobs).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0806-analytic-0806|AN0806 - Detects crontab job additions or modifications via `crontab` utility or direct edits, especially those created by interactive users executing hidden or renamed scripts.]]
>     - Log Sources
>       - macos:unifiedlog - process: crontab edits, launch of cron job
>       - fs:fsusage - file access to /usr/lib/cron/tabs/ and cron output files
>     - Mutable Elements
>       - ScriptPath - Match scheduled binary path to trusted directory baseline.
>       - CronScheduleSyntax - Flags excessive frequency or wildcard-heavy cron expressions.
>       - InteractiveUserContext - Limit cron job writes from interactive shells.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0807-analytic-0807|AN0807 - Detects direct modification of crontab entries in /var/spool/cron/crontabs/root or /etc/rc.local.d/local.sh followed by execution of scripts linked to lateral movement or malwar...]]
>     - Log Sources
>       - esxi:hostd - modification of crontab or local.sh entries
>       - esxi:cron - execution of scheduled job
>       - esxi:vmkernel - spawned shell or execution environment activity
>     - Mutable Elements
>       - CrontabFileMonitored - Admins may customize paths in hardened deployments.
>       - ShellCommandPayload - Flag shell-based persistence indicators in local.sh or cron payloads.
>       - JobInterval - Time interval of task repetition for outlier identification.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0824-analytic-0824|AN0824 - Detects unauthorized edits to /etc/hosts, /etc/resolv.conf, or suspicious ARP broadcasts. Correlates file modifications with subsequent unexpected network sessions or service cr...]]
>     - Log Sources
>       - auditd:SYSCALL - open, write
>       - NSM:Flow - Unexpected ARP replies or DNS responses inconsistent with authoritative servers
>     - Mutable Elements
>       - MonitoredFiles - List of system files shaping traffic flow (hosts, resolv.conf, PAM modules).
>       - ARPThreshold - Rate/volume thresholds for ARP/DNS anomalies tuned per subnet.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0826-analytic-0826|AN0826 - Detects unauthorized firmware or configuration changes enabling adversary-in-the-middle positioning (e.g., route injection, DNS spoofing, SSL downgrade). Behavioral analytics fo...]]
>     - Log Sources
>       - NSM:Flow - Unexpected route changes or duplicate gateway advertisements
>       - networkdevice:config - Configuration file modified or replaced on network device
>     - Mutable Elements
>       - RoutingPolicyBaseline - Expected routing and BGP/OSPF paths for validation.
>       - FirmwareChecksum - Baseline image checksum per device type used to detect tampering.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0911-analytic-0911|AN0911 - Execution of virtualization binaries (Parallels, VMware Fusion, VirtualBox) with arguments to hide UI. File monitoring for plist modifications indicating hidden virtualization b...]]
>     - Log Sources
>       - macos:unifiedlog - Process execution for VBoxHeadless, prl_vm_app, vmware-vmx
>       - macos:unifiedlog - Plist modifications containing virtualization run configurations
>     - Mutable Elements
>       - PlistKeyScope - Focus monitoring on UI suppression or VM auto-run keys.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0944-analytic-0944|AN0944 - Detects usage of `at` command to schedule jobs, followed by job execution and modification of job files under /var/spool/cron/atjobs.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - write
>     - Mutable Elements
>       - AtJobPath - Monitoring additional paths (e.g., tmp-mounted spool dirs) for modified at jobs.
>       - ScheduleLatency - Expected delay between at job creation and execution.
>       - JobScriptEntropy - High entropy or obfuscation in at job payloads.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0945-analytic-0945|AN0945 - Detects user or root invocation of `at` command to schedule a job, followed by job execution using LaunchServices and activity in /usr/lib/cron/at.]]
>     - Log Sources
>       - macos:unifiedlog - process: at, job runner
>       - fs:fsusage - file access to /usr/lib/cron/at and job execution path
>       - macos:osquery - process_events
>     - Mutable Elements
>       - AtPermissions - Whether `at.allow` and `at.deny` are properly configured.
>       - ExecutionCommand - Target binary executed via the at job.
>       - RunUser - Detection of root user scheduling job with unusual command.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0950-analytic-0950|AN0950 - Detects modification of system or application binaries by monitoring /usr/bin, /bin, and other privileged directories. Correlates file integrity monitoring (FIM) events with une...]]
>     - Log Sources
>       - auditd:SYSCALL - open, write
>       - auditd:EXECVE - execve
>     - Mutable Elements
>       - WatchedDirectories - Customize monitored directories (e.g., /usr/bin, /usr/sbin, /opt/apps) for binary tampering
>       - BaselineHashes - Maintain golden file hashes for integrity validation
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0951-analytic-0951|AN0951 - Monitors binary modification in /Applications and system library paths. Detects unsigned or improperly signed binaries executed after modification. Tracks Gatekeeper or notariza...]]
>     - Log Sources
>       - macos:unifiedlog - binary modified or replaced
>       - macos:unifiedlog - execution of modified binary without valid signature
>     - Mutable Elements
>       - ApplicationPaths - Tune which application and library directories are monitored for tampering
>       - SignatureVerificationDepth - Define strictness of code-signing validation checks
>     - Data Components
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
>   - [[kb/mitre/analytics/AN1002-analytic-1002|AN1002 - Use of gsettings or direct Display Manager modifications to hide users from greeter login screen. Defender view: anomalous command execution modifying org.gnome.login-screen or...]]
>     - Log Sources
>       - auditd:EXECVE - Execution of gsettings set org.gnome.login-screen disable-user-list true
>       - auditd:FILE - Modification of Display Manager configuration files (/etc/gdm3/*, /etc/lightdm/*)
>     - Mutable Elements
>       - DisplayManagerScope - Specify which Display Managers are in use to minimize noise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1003-analytic-1003|AN1003 - User creation or modification via dscl with IsHidden=1, UID<500, or plist edits to com.apple.loginwindow Hide500Users flag. Defender view: correlation of hidden account attribut...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of dscl . create with IsHidden=1
>       - macos:unifiedlog - Modification of /Library/Preferences/com.apple.loginwindow plist
>       - macos:unifiedlog - Creation of user account with UID <500
>     - Mutable Elements
>       - UIDThreshold - Tune detection based on acceptable UID ranges for hidden/system accounts.
>       - PlistScope - Restrict plist monitoring to com.apple.loginwindow to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1039-analytic-1039|AN1039 - Detect unauthorized `trap` command registrations in shell startup files (e.g., .zprofile, .bash_profile, .zshrc) followed by execution chains during user terminal interaction. U...]]
>     - Log Sources
>       - macos:unifiedlog - Command line containing `trap` or `echo 'trap` written to login shell files
>       - macos:unifiedlog - File write or append to .zshrc, .bash_profile, .zprofile, etc.
>     - Mutable Elements
>       - LoginShellConfigPaths - Startup files vary by shell (.bash_profile, .zshrc, etc.)
>       - TrapCommandLengthThreshold - Short benign traps may differ from longer/multi-command malicious traps
>       - ParentProcessAnomalyThreshold - Score or detect if new child process deviates from shell’s typical behavior
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1056-analytic-1056|AN1056 - Monitor for creation or modification of udev rules files in key directories (/etc/udev/rules.d/, /lib/udev/rules.d/, /usr/lib/udev/rules.d/). Look for RUN+= or IMPORT keys invok...]]
>     - Log Sources
>       - auditd:SYSCALL - chmod, write, create, open
>       - auditd:SYSCALL - execve
>       - auditd:CONFIG_CHANGE - udev rule reload or trigger command executed
>     - Mutable Elements
>       - UdevRulePath - Path to udev rules (may vary by distro or user configuration)
>       - SuspiciousRunPattern - Regex or string pattern to flag suspicious command executions in RUN+=
>       - TimeWindow - Max interval between rule change and execution to correlate activity
>       - ParentProcess - Expected parent of RUN-invoked commands (e.g., systemd-udevd)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1065-analytic-1065|AN1065 - Detects use of gzip, base64, tar, or openssl in scripts or commands that encode/encrypt files after file staging or system enumeration.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - open, write
>       - linux:cli - Shell history logs
>     - Mutable Elements
>       - CommandRegex - Customize for tools seen in environment (e.g., gzip, bzip2, xz)
>       - SensitivePathList - Specify file paths likely targeted for obfuscation (e.g., /etc/, /home/)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1098-analytic-1098|AN1098 - Detect runtime manipulation by monitoring system calls for modifications to shared libraries, ELF binaries, or environment variables that affect how data is displayed. Look for...]]
>     - Log Sources
>       - auditd:SYSCALL - open, write: File writes to application binaries or libraries at runtime
>       - linux:syslog - Execution of modified binaries or abnormal library load sequences
>     - Mutable Elements
>       - WatchedBinaries - Specific critical application binaries or libraries to monitor for unauthorized changes.
>       - IntegrityCheckFrequency - Interval for verifying hashes of executables and libraries.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1110-analytic-1110|AN1110 - Web servers (e.g., httpd) spawning abnormal processes post file upload into /Library/WebServer/Documents or /usr/local/var/www]]
>     - Log Sources
>       - macos:unifiedlog - httpd spawning bash, zsh, python, or osascript
>       - auditd:SYSCALL - file write operations in /Library/WebServer/Documents
>     - Mutable Elements
>       - InterpreterName - Adversary may use different scripting environments
>       - ExecutionParent - Not all web servers are named httpd; may differ in custom deployments
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1175-analytic-1175|AN1175 - Detect execution of system utilities (systemctl, systemd-inhibit, systemdsleep) modifying sleep or hibernate behavior. Abnormal edits to system configuration files (e.g., /etc/s...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of systemctl, loginctl, or systemd-inhibit commands related to sleep/hibernate
>       - auditd:PATH - write: File modifications to /etc/systemd/sleep.conf or related power configuration files
>     - Mutable Elements
>       - KnownMaintenanceWindows - Filter benign modifications during patching or system maintenance intervals.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1176-analytic-1176|AN1176 - Monitor pmset command executions altering sleep/hibernate/standby parameters. Unexpected modifications to /Library/Preferences/SystemConfiguration/com.apple.PowerManagement.plis...]]
>     - Log Sources
>       - macos:unifiedlog - Process creation events where command line = pmset with arguments affecting sleep, hibernatemode, displaysleep
>       - macos:unifiedlog - write: File modification to com.apple.PowerManagement.plist or related system preference files
>     - Mutable Elements
>       - AdminWhitelists - Allowlist expected pmset invocations by IT administrators for power policy enforcement.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1217-analytic-1217|AN1217 - Detects binary movement or copying between untrusted and trusted paths (e.g., /tmp/ → /usr/bin/ or /etc/init.d/) that may indicate persistence attempts or cleanup of origin traces.]]
>     - Log Sources
>       - auditd:SYSCALL - PATH
>     - Mutable Elements
>       - RelocationPathPatterns - Match movement into known persistence or exclusion directories
>       - BinaryEntropyThreshold - Apply threshold to detect high-entropy relocations (e.g., packed malware)
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1218-analytic-1218|AN1218 - Detects movement of binaries to `~/Library/`, `/System/`, or app bundle locations, especially after initial execution or download from Safari or Mail.]]
>     - Log Sources
>       - macos:unifiedlog - log stream
>       - macos:osquery - file_events
>     - Mutable Elements
>       - TargetBundlePathPattern - Monitor relocation to .app/Contents/MacOS/ or ~/Library/Launch*
>       - QuarantineFlagCheck - Check for disappearance of com.apple.quarantine attribute post-move
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1236-analytic-1236|AN1236 - Local user accounts are created via binaries like 'useradd', 'adduser', or by editing passwd/shadow. Behavior chain includes execution of user management binaries or modificatio...]]
>     - Log Sources
>       - auditd:SYSCALL - useradd or adduser executed
>       - auditd:SYSCALL - write operation on /etc/passwd or /etc/shadow
>     - Mutable Elements
>       - BinaryPath - Account creation may be scripted via shell scripts, cron jobs, or remote shells
>       - ExecutionSource - Flag if commands are issued from remote sessions (e.g., sshd)
>     - Data Components
>       - [[kb/mitre/data-components/DC0014-user-account-creation|User Account Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1237-analytic-1237|AN1237 - Account creation using 'dscl -create' or via GUI tools. Detection involves command execution and file changes to the local directory services database.]]
>     - Log Sources
>       - macos:unifiedlog - dscl -create
>       - macos:unifiedlog - modification to /var/db/dslocal/nodes/Default/users/
>     - Mutable Elements
>       - UsernamePattern - Accounts like 'svc*', 'backup*' may blend into legit naming patterns
>       - SessionOrigin - Identify if dscl was run locally, via ARD, or Terminal.app
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1244-analytic-1244|AN1244 - Detect user-initiated kextload commands or modifications to /Library/Extensions. Correlate with changes to KextPolicy database or unauthorized developer signing identities. Aler...]]
>     - Log Sources
>       - macos:unifiedlog - kextload execution from Terminal or suspicious paths
>       - macos:osquery - Processes executing kextload, spctl, or modifying kernel extension directories
>       - macos:osquery - New kext entries not signed by Apple or outside standard identifier prefix
>       - macos:osquery - Modifications to /var/db/SystemPolicyConfiguration/KextPolicy or kext_policy table
>     - Mutable Elements
>       - DeveloperIDAllowlist - Approved developer IDs whose kexts should not trigger alerts
>       - KextLoadTimeWindow - Threshold for detecting kext loads outside standard install/update operations
>       - SignatureCheckFlag - Flag to enforce strict signing checks depending on SIP status
>     - Data Components
>       - [[kb/mitre/data-components/DC0031-kernel-module-load|Kernel Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN1249-analytic-1249|AN1249 - Defenders may observe suspicious SNMP MIB enumeration through abnormal queries for large sets of OIDs, repeated SNMP GETBULK/GETNEXT requests, or queries originating from non-ad...]]
>     - Log Sources
>       - networkdevice:syslog - Authentication failures, unexpected community string usage, or unauthorized SNMPv1/v2 requests
>       - NSM:Flow - High-volume or repeated SNMP GETBULK/GETNEXT queries from untrusted or external IPs
>       - networkdevice:audit - SNMP configuration changes, such as enabling read/write access or modifying community strings
>     - Mutable Elements
>       - AuthorizedAdminIPs - Expected IP ranges allowed to query SNMP. Deviation indicates possible misuse.
>       - NormalSNMPQueryRate - Baseline frequency and volume of SNMP queries; anomalies above threshold may indicate dumping.
>       - CommunityStringPatterns - Expected community strings (e.g., hashed or custom values). Unrecognized strings may signal abuse.
>       - TimeWindow - Time periods during which SNMP queries are authorized. Queries outside these hours may be malicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1250-analytic-1250|AN1250 - Detects unauthorized modifications to PAM configuration files or shared object modules. Correlates file modification events under /etc/pam.d/ or /lib/security/ with unusual auth...]]
>     - Log Sources
>       - auditd:SYSCALL - open, write
>       - auditd:SYSCALL - execve
>       - NSM:Connections - simultaneous or anomalous logon sessions across multiple systems
>     - Mutable Elements
>       - MonitoredPaths - List of PAM configuration and module directories monitored (e.g., /etc/pam.d/, /lib/security/).
>       - TimeWindow - Timeframe for correlating suspicious file modifications with anomalous login events.
>       - BaselineAccounts - Expected login frequency and systems per user account; deviations may indicate compromise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN1251-analytic-1251|AN1251 - Detects suspicious changes to macOS authorization and PAM plugin files. Correlates file modifications under /etc/pam.d/ or /Library/Security/SecurityAgentPlugins with unexpected...]]
>     - Log Sources
>       - macos:unifiedlog - authentication plugin load or modification events
>       - macos:osquery - write
>     - Mutable Elements
>       - WatchedPlugins - Expected set of PAM and authorization plugins; unknown additions may indicate malicious insertion.
>       - CorrelatedSources - Cross-correlation with VPN/physical access logs to identify impossible or anomalous login patterns.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN1272-analytic-1272|AN1272 - Unusual mounting of loopback or pseudo file systems not aligned with legitimate administrative activity. Defender view: monitoring auditd and syslog for mount commands involving...]]
>     - Log Sources
>       - auditd:SYSCALL - mount or losetup commands creating hidden or encrypted FS
>       - linux:syslog - Sudo or root escalation followed by filesystem mount commands
>     - Mutable Elements
>       - AllowedMountPoints - Whitelist standard mount points to reduce false positives.
>       - UserContext - Flag root escalation during mount operations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1273-analytic-1273|AN1273 - Hidden file system use through APFS containers or custom plist configuration. Defender view: anomalous use of hdiutil or diskutil to attach hidden partitions, modification of pl...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of diskutil or hdiutil attaching hidden partitions
>       - macos:unifiedlog - Hidden volume attachment or modification events
>     - Mutable Elements
>       - MonitoredPlistPaths - Adjust to target only relevant plist files linked to volume mounting.
>       - ProcessScope - Restrict monitoring to sensitive processes like diskutil and hdiutil.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1293-analytic-1293|AN1293 - Defenders may observe adversary attempts to patch system images by monitoring for anomalous file transfers (TFTP, SCP, FTP) of image files, unauthorized CLI commands altering bo...]]
>     - Log Sources
>       - networkdevice:cli - Execution of privileged commands such as 'copy tftp flash', 'boot system', or 'debug memory'
>       - networkdevice:config - Configuration changes to startup image paths, boot loader parameters, or debug flags
>       - firmware:runtime - Debug or memory access commands indicating attempts to alter OS instructions in memory
>     - Mutable Elements
>       - ApprovedFirmwareVersions - Whitelist of validated vendor OS versions; deviations may indicate tampering.
>       - AuthorizedAdminAccounts - Trusted admin accounts permitted to update images; anomalies suggest compromise.
>       - ChecksumBaseline - Baseline hash of approved images; used for detecting file tampering.
>       - TimeWindow - Correlation period for detecting chained behaviors (file upload → boot config change → reboot).
>     - Data Components
>       - [[kb/mitre/data-components/DC0004-firmware-modification|Firmware Modification]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1299-analytic-1299|AN1299 - Detects script or binary modification within shared NFS/SMB directories followed by process execution from those paths.]]
>     - Log Sources
>       - auditd:SYSCALL - write
>       - NSM:Flow - smb_files.log
>     - Mutable Elements
>       - MountPath - Mount path of monitored shared volumes (e.g., /mnt/shared).
>       - FilenamePattern - Pattern matching of abnormal or disguised filenames.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1302-analytic-1302|AN1302 - Detects embedded macros or scripts added to shared documents or use of external references to execute code.]]
>     - Log Sources
>       - m365:defender - OfficeTelemetry or DLP
>     - Mutable Elements
>       - MacroExecutionPolicy - Controls macro execution based on user or group policy.
>       - SuspiciousKeywordMatch - Regex match on suspicious VBA function names or calls.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1320-analytic-1320|AN1320 - Detects unauthorized modifications to login-facing web server files (e.g., index.php, login.js) typically tied to VPN, SSO, or intranet portals. Correlates suspicious file chang...]]
>     - Log Sources
>       - auditd:SYSCALL - write
>       - NSM:Flow - HTTP Request Logging
>     - Mutable Elements
>       - MonitoredFilePaths - Target login-related files (e.g., /var/www/html/login.php) for integrity monitoring
>       - TimeWindow - Tune detection to correlate file edits and web access within a short duration
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1322-analytic-1322|AN1322 - Detects unauthorized changes to locally hosted login pages on macOS (common in developer VPN environments) and links file edits to cron jobs, background scripts, or SUID binaries.]]
>     - Log Sources
>       - fs:fsusage - Filesystem Access Logging
>       - macos:unifiedlog - subsystem=com.apple.WebKit
>     - Mutable Elements
>       - WebRootPath - Specify custom web service directories (e.g., /Library/WebServer/Documents/)
>       - AnomalousProcess - Alert on web root changes from non-web processes or scripts
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1360-analytic-1360|AN1360 - Defenders may observe attempts to disable dedicated crypto hardware on network devices, often visible through anomalous CLI commands, unexpected firmware or configuration update...]]
>     - Log Sources
>       - networkdevice:cli - Execution of commands disabling crypto hardware acceleration (e.g., 'no crypto engine enable')
>       - networkdevice:config - Configuration changes referencing cryptographic hardware modules or disabling hardware acceleration
>       - NSM:Flow - Degraded encryption throughput or switch to weaker cipher suites compared to historical baselines
>     - Mutable Elements
>       - AuthorizedAdminAccounts - Defines trusted administrator accounts allowed to modify encryption hardware settings; deviations trigger alerts.
>       - BaselineThroughput - Expected performance metrics with hardware acceleration enabled; drops may indicate tampering.
>       - ApprovedFirmwareVersions - Whitelist of vendor-signed firmware versions; unexpected updates could signal malicious modification.
>       - TimeWindow - Period of correlation between configuration change and observed traffic downgrade; tunable to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1365-analytic-1365|AN1365 - Monitor email and document management systems for fraudulent invoices, impersonation of vendors, or BEC-style payment redirections. Detect abnormal editing of invoice templates,...]]
>     - Log Sources
>       - m365:unified - MailSend: Outlook messages with suspicious subject/body terms (e.g., urgent payment, wire transfer) targeting finance teams
>       - m365:office - Anomalous editing of invoice or payment document templates
>     - Mutable Elements
>       - FraudTerms - Adjustable keyword list for email and document fraud detection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1405-analytic-1405|AN1405 - Detects automation macros or VBA scripts in documents that access browser file paths, read cookie data, or attempt to exfiltrate browser session tokens over HTTP.]]
>     - Log Sources
>       - m365:unified - RunMacro
>       - WinEventLog:Sysmon - EventCode=2
>     - Mutable Elements
>       - MacroTargetPath - Files or directories macros are attempting to access
>       - HTTPDestinationIPList - List of IPs or domains that are uncommon for macro-based HTTP POSTs
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1408-analytic-1408|AN1408 - Detects downloaded SVG files followed by execution of browser processes or tools like xdg-open, and rapid follow-on network connections or process spawns to interpreters like py...]]
>     - Log Sources
>       - auditd:SYSCALL - open, write
>       - auditd:SYSCALL - execve
>       - NSM:Flow - Outbound HTTP/S
>     - Mutable Elements
>       - TargetPaths - Suspicious write locations such as /tmp/, ~/Downloads/
>       - ExecutionContext - Processes spawned by browsers or svg-viewing apps that invoke interpreters
>       - NetworkDestinations - URLs/IPs contacted post-SVG access – may reflect initial C2
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1439-analytic-1439|AN1439 - Detects adversary clearing log files on macOS by correlating calls to shell utilities (e.g., echo >, rm, truncate) targeting files in /var/log/ with unusual context (non-adminis...]]
>     - Log Sources
>       - macos:unifiedlog - process
>       - fs:fsusage - truncate, unlink, write
>     - Mutable Elements
>       - TimeWindow - Duration in which process activity and file I/O should be temporally linked.
>       - LogFilePathPattern - Tunable path filter for macOS logs such as /var/log/system.log or /var/log/asl.log.
>       - UserContext - Detects higher risk when log deletion is performed by unusual users (e.g., interactive vs. system users).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1474-analytic-1474|AN1474 - Unauthorized modification of TCC.db followed by elevated process execution under a trusted parent (e.g., Finder, SystemUIServer) or via launchctl environment override. Also incl...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of binaries with TCC protected access under unexpected parent processes such as Finder.app, SystemUIServer, or nsurlsessiond
>       - macos:unifiedlog - Modification or replacement of /Library/Application Support/com.apple.TCC/TCC.db or ~/Library/Application Support/com.apple.TCC/TCC.db
>       - macos:unifiedlog - Execution of launchctl with setenv or bootout targeting TCC.db or AppleScript under Finder context
>       - macos:unifiedlog - System Integrity Protection (SIP) state reported as disabled
>     - Mutable Elements
>       - ParentProcessName - May vary across macOS versions and user contexts; defenders can tune for known benign cases.
>       - TCCModificationPath - Custom user paths or redirected SQLite DBs may require alternate matching logic.
>       - TimeWindow - Temporal proximity between launchctl setenv and subsequent privileged access can be tuned.
>       - SIPStateCheckInterval - Frequency of SIP integrity checks may vary based on system hardening policies.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1475-analytic-1475|AN1475 - Malicious VIB installation for persistence via `esxcli software vib install` using `--force` or `--no-sig-check`, enabling custom startup scripts or firewall rules. Behavior cha...]]
>     - Log Sources
>       - esxi:esxupdate - /var/log/esxupdate.log contains VIB installed with `--force` or `--no-sig-check` and non-standard acceptance levels
>       - esxi:shell - `esxcli software vib install` with `--force` or `--no-sig-check` from shell history or `shell.log`
>       - linux:fim - Changes to /etc/rc.local.d/local.sh or creation of unexpected startup files in persistent partitions (/etc/init.d, /store, /locker)
>     - Mutable Elements
>       - AcceptanceLevel - Some environments may intentionally permit CommunitySupported or unsigned VIBs—filter by known allowed publishers.
>       - InstallCommandThreshold - Set alerting thresholds for frequency of VIB install attempts per host/user/time window.
>       - StartupPathRegex - Tune regex for monitoring startup file locations based on ESXi image customization.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1576-analytic-1576|AN1576 - Detects creation or modification of `systemd` service units, addition of cron jobs that invoke binaries on boot, or suspicious writes to `/etc/init.d/`. Monitors `chmod +x` and...]]
>     - Log Sources
>       - auditd:SYSCALL - write or rename to /etc/systemd/system or /etc/init.d
>       - auditd:SYSCALL - execution of systemctl or service with enable/start/modify
>     - Mutable Elements
>       - ServicePathRegex - Path-based filters to identify service unit files or init scripts
>       - UserContextList - List of expected user contexts that normally perform service changes
>       - CommandNameList - Binaries used to register/modify services
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1577-analytic-1577|AN1577 - Detects creation or modification of `LaunchDaemon` or `LaunchAgent` plist files under `/Library/LaunchDaemons/`, `~/Library/LaunchAgents/`, or similar. Monitors execution of `la...]]
>     - Log Sources
>       - macos:unifiedlog - launchctl load/unload or plist file modification
>       - fs:fsusage - file write to launchd plist paths
>     - Mutable Elements
>       - PlistPathList - Watched directories for LaunchDaemons and LaunchAgents
>       - PlistKeyMonitor - Monitored keys such as `RunAtLoad`, `KeepAlive`, or `ProgramArguments`
>       - UnsignedBinaryAlert - Flag execution of unsigned or non-Apple-signed binaries within plist
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1578-analytic-1578|AN1578 - Detects creation of new container system processes via `docker run --restart`, `kubectl exec` to init containers, or modification of container init specs. Flags container images...]]
>     - Log Sources
>       - docker:events - docker run with restart=always or modifying init
>       - auditd:SYSCALL - modification of entrypoint scripts or init containers
>     - Mutable Elements
>       - EntrypointOverridePattern - Patterns used to detect modified container start scripts
>       - RestartPolicyMatch - Policy values triggering alert (e.g., always, on-failure)
>       - KubeInitModPath - Path filters for `/etc/init.d/`-like behaviors inside containers
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0072-container-creation|Container Creation]]
>   - [[kb/mitre/analytics/AN1590-analytic-1590|AN1590 - Creation or modification of Apple Mail rules by accessing plist files or GUI automation (AppleScript).]]
>     - Log Sources
>       - macos:unifiedlog - log stream --predicate
>       - fs:plist_monitoring - /Users/*/Library/Mail/V*/MailData/RulesActiveState.plist
>     - Mutable Elements
>       - RuleFilePath - Different Mail versions store rules in slightly different locations.
>       - ScriptTrigger - AppleScript usage for GUI automation may be common in automation workflows.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1592-analytic-1592|AN1592 - Modification of Thunderbird message filters file or execution of CLI tools (e.g., formail/procmail) that alter .forward behavior.]]
>     - Log Sources
>       - auditd:SYSCALL - write
>       - linux:cli - /home/*/.bash_history
>     - Mutable Elements
>       - .forwardPath - User-based home directories; tune for specific user patterns.
>       - ExecContext - Expected email client behavior may trigger similar file edits.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1605-analytic-1605|AN1605 - Adversary invokes 'useradd', 'adduser', or equivalent system commands or scripts to create local users. Detection focuses on command execution and audit trail of passwd/shadow f...]]
>     - Log Sources
>       - auditd:SYSCALL - useradd or adduser executed
>       - auditd:SYSCALL - chmod/chown to /etc/passwd or /etc/shadow
>     - Mutable Elements
>       - BinaryPath - Custom scripts or renamed binaries may evade simple path-based detection
>       - ExecutionTime - Account creation outside maintenance windows may indicate compromise
>     - Data Components
>       - [[kb/mitre/data-components/DC0014-user-account-creation|User Account Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1606-analytic-1606|AN1606 - Adversary creates new users using 'dscl' commands, GUI tools, or by modifying user plist files. Detection includes monitoring dscl invocation and user-related plist changes.]]
>     - Log Sources
>       - macos:unifiedlog - dscl . -create
>       - macos:unifiedlog - modification to /var/db/dslocal/nodes/Default/users/
>     - Mutable Elements
>       - UsernamePattern - Attackers may use service-like names to hide malicious accounts
>       - ExecutionSource - Accounts created via Terminal vs GUI vs remote session can affect confidence
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1622-analytic-1622|AN1622 - Adversary modifies externally-facing web content by accessing and overwriting hosted HTML/JS/CSS files, typically following web shell deployment, credential abuse, or exploitati...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - NSM:Connections - Unusual POST requests to admin or upload endpoints
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - target_directory - Web root folder varies by environment, e.g., C:\inetpub\wwwroot
>       - UserContext - May vary based on which service account hosts the website
>       - TimeWindow - Time between webshell upload and file overwrite may vary
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1623-analytic-1623|AN1623 - Adversary compromises a Linux-based web server and modifies hosted web files by exploiting upload vulnerabilities, remote code execution, or replacing index.html via SSH/webshell.]]
>     - Log Sources
>       - auditd:SYSCALL - open/write syscalls targeting web directory files
>       - NSM:Connections - Successful sudo or ssh from unknown IPs
>       - NSM:Flow - Suspicious POSTs to upload endpoints
>     - Mutable Elements
>       - web_root - May differ (e.g., /var/www/html, /srv/http, etc.)
>       - payload_hash - Adversary content hash may change across campaigns
>       - UserContext - Can range from apache/nginx user to root if escalated
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1624-analytic-1624|AN1624 - Adversary modifies web-facing content on macOS via web development environments like MAMP or misconfigured Apache instances, typically with access to the hosting user account or...]]
>     - Log Sources
>       - macos:unifiedlog - Terminal/Editor processes modifying web folder
>       - macos:unifiedlog - loginwindow or sshd events with external IP
>     - Mutable Elements
>       - web_root_dir - May include ~/Sites or custom Apache paths
>       - editor_name - Text editor or script modifying the files may vary (e.g., nano, VS Code)
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1629-analytic-1629|AN1629 - Detects abuse of busybox commands (e.g., `touch`) or log timestamp tampering during backdoor persistence or evasion.]]
>     - Log Sources
>       - esxi:vmkernel - /var/log/vmkernel.log
>     - Mutable Elements
>       - TimestampAgeComparison - Unusual backdating to match legit files
>       - PersistenceOverlap - Overlap with known persistence paths
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN2030-analytic-2030|AN2030 - A process with no prior history or outside of known whitelisted tools initiates file or registry modifications to configure exclusion rules for antivirus, backup, or file-handli...]]
>     - Log Sources
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>     - Mutable Elements
>       - TimeWindow - Correlate multiply discovery activities and file enumeration activities.
>       - DiscoveryActivityThreshold - Minimum number of different discovery techniques within time window to trigger detection - balance between false positives and coverage (default: 4 activities)
>       - ExclusionTargetList - List of extensions or folders considered suspicious when excluded (e.g., .dll, .exe, C:\\Program Files\\)
>       - AuthorizedExclusionModifiers - Whitelist of known system management tools/processes allowed to modify exclusion settings
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN2037-analytic-2037|AN2037 - Detects users executing commands copied from chats, tickets, or emails, including curl|bash patterns, shell script launches from temp directories, credential changes, or SSH key...]]
>     - Log Sources
>       - NSM:Connections - Outbound connection after script or installer launch
>       - auditd:EXECVE - execve of curl,wget,bash,sh,python with piped or remote content
>       - auditd:PATH - odification of ~/.ssh/authorized_keys or credential files
>     - Mutable Elements
>       - RemoteScriptExecutionPatterns - Organization-specific admin automation patterns to exclude
>       - TicketToExecutionWindow - Time from help desk/chat event to command execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - File - None
> - auditd:SYSCALL - open/write calls modifying ~/.bashrc, ~/.profile, or /etc/paths.d
> - macos:unifiedlog - File modification in /etc/paths.d or user shell rc files
> - fs:fileevents - /var/log/quarantine.log
> - macos:unifiedlog - Modification of ~/Library/LaunchAgents or /Library/LaunchDaemons plist
> - auditd:SYSCALL - open, write
> - auditd:SYSCALL - AUDIT_SYSCALL (open, write, rename, unlink)
> - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_WRITE, targeting .zshrc, .zlogin, .zprofile
> - fs:fileevents - /var/log/install.log
> - auditd:SYSCALL - PATH
> - macos:osquery - file_events
> - WinEventLog:Sysmon - EventCode=2
> - auditd:SYSCALL - execve call for modification of /etc/sudoers or writing to /var/db/sudo
> - auditd:SYSCALL - open, write: File modifications under /etc/ssl/certs, /usr/local/share/ca-certificates, or /etc/pki/ca-trust/source/anchors
> - macos:osquery - query: Enumeration of root certificates showing unexpected additions
> - auditd:SYSCALL - open, unlink, rename: Suspicious file access, deletion, or modification of sensitive paths
> - macos:unifiedlog - Anomalous plist modifications or sensitive file overwrites by non-standard processes
> - auditd:FILE - Modification or deletion of /etc/audit/audit.rules or /etc/audit/audit.conf
> - auditd:SYSCALL - open/write of .service unit files
> - auditd:SYSCALL - open/write/unlink
> - macos:unifiedlog - loginwindow or desktopservices modified settings or files
> - ESXiLogs:messages - changes to /etc/motd or /etc/vmware/welcome
> - auditd:SYSCALL - write, rename
> - containerd:runtime - file change monitoring within /etc/cron.*, /tmp, or mounted volumes
> - esxi:cron - manual edits to /etc/rc.local.d/local.sh or cron.d
> - auditd:PATH - /etc/passwd or /etc/group file write
> - auditd:SYSCALL - write
> - macos:unifiedlog - SecurityAgentPlugins modification
> - macos:unifiedlog - write: File modifications to *.plist within LaunchAgents, LaunchDaemons, Application Support, or Preferences directories
> - linux:osquery - file_events
> - esxi:hostd - boot
> - networkdevice:syslog - config
> - macos:unifiedlog - Modification of backgrounditems.btm or creation of LoginItems subdirectory in .app bundle
> - fs:filesystem - Modification or creation of files matching 'com.apple.loginwindow.*.plist' in ~/Library/Preferences/ByHost
> - auditd:SYSCALL - write | PATH=/home/*/.ssh/authorized_keys
> - macos:auth - ~/.ssh/authorized_keys
> - gcp:audit - compute.instances.setMetadata
> - azure:resource - PATCH vm/authorized_keys
> - esxi:shell - file write or edit
> - linux:syslog - rename
> - ebpf:syscalls - file_write
> - macos:unifiedlog - Modification of plist with apple.awt.UIElement set to TRUE
> - fs:fsusage - unlink, write
> - auditd:SYSCALL - open, write: Write operations targeting /dev/sda, /dev/nvme0n1, or EFI partition mounts
> - auditd:PATH - write: Modification of /boot/grub/*, /boot/efi/EFI/*, or initramfs images
> - networkdevice:config - config-change: timezone or ntp server configuration change after a time query command
> - macos:unifiedlog - replace existing dylibs
> - networkdevice:config - Configuration changes to boot variables, startup image paths, or checksum verification failures
> - firmware:update - Unexpected or unscheduled firmware updates, image overwrites, or failed signature validation
> - IntegrityCheck:ImageValidation - Checksum or hash mismatch between running image and known-good vendor-provided image
> - macos:osquery - File modifications in ~/Library/Preferences/
> - auditd:SYSCALL - open/write to /etc/pam.d/*
> - macos:unifiedlog - Modification of /Library/Security/SecurityAgentPlugins
> - macos:unifiedlog - Modifications to Mail.app plist files controlling message rules
> - WinEventLog:Security - EventCode=4663, 4670, 4656
> - auditd:SYSCALL - write: Modification of structured stored data by suspicious processes
> - linux:syslog - Unexpected log entries or malformed SQL operations in databases
> - macos:unifiedlog - Unexpected creation or modification of stored data files in protected directories
> - auditd:SYSCALL - openat, write, rename, unlink
> - macos:unifiedlog - file encrypted|new file with .encrypted extension|disk write burst
> - esxi:vmkernel - rename .vmdk to .*.locked|datastore write spike
> - macos:unifiedlog - Mach-O binary modified or LC_LOAD_DYLIB segment inserted
> - auditd:SYSCALL - open/write syscalls targeting /etc/ld.so.preload or binaries in /usr/bin
> - macos:unifiedlog - Modified application plist or binary replacement in /Applications
> - esxi:shell - admin command usage
> - networkdevice:syslog - startup-config
> - macos:unifiedlog - File creation or overwrite in common web-hosting folders
> - esxi:vmkernel - Unauthorized file modifications within datastore volumes via shell access or vCLI
> - networkdevice:config - Configuration changes referencing 'crypto', 'key length', 'cipher', or downgrade of encryption settings
> - FirmwareLogs:Update - Unexpected firmware or image updates modifying cryptographic modules
> - fs:plist - /var/root/Library/Preferences/com.apple.loginwindow.plist
> - auditd:SYSCALL - modification of existing .service file
> - auditd:PATH - write or create events on *.pth, sitecustomize.py, usercustomize.py in site-packages or dist-packages
> - macos:unifiedlog - write of plist files in /Library/LaunchAgents or /Library/LaunchDaemons
> - WinEventLog:System - Unexpected modification to lsass.exe or cryptdll.dll
> - networkconfig - unexpected OS image file upload or modification events
> - network:runtime - checksum or runtime memory verification failures
> - macos:unifiedlog - write
> - auditd:SYSCALL - open, write: Modification of /boot/grub/* or /boot/efi/*
> - macos:unifiedlog - Modification of /System/Library/CoreServices/boot.efi
> - macos:unifiedlog - Modification of LaunchAgents or LaunchDaemons plist files
> - auditd:SYSCALL - chmod
> - auditd:SYSCALL - rename,chmod
> - fs:fsevents - create/write/rename under user-writable paths
> - macos:osquery - Changes to LSFileQuarantineEnabled field in Info.plist
> - fs:fsusage - file access to /usr/lib/cron/tabs/ and cron output files
> - esxi:hostd - modification of crontab or local.sh entries
> - networkdevice:config - Configuration file modified or replaced on network device
> - macos:unifiedlog - Plist modifications containing virtualization run configurations
> - fs:fsusage - file access to /usr/lib/cron/at and job execution path
> - macos:unifiedlog - binary modified or replaced
> - esxi:hostd - binary or module replacement event
> - networkdevice:config - Configuration change events referencing encryption, TLS/SSL, or IPSec settings
> - networkdevice:firmware - Unexpected firmware update or image modification affecting crypto modules
> - fs:fsevents - file system events indicating permission, ownership, or extended attribute changes on critical paths. File system modification events with kFSEventStreamEventFlagItemChangeOwner, kFSEventStreamEventFlagItemXattrMod flags
> - auditd:FILE - Modification of Display Manager configuration files (/etc/gdm3/*, /etc/lightdm/*)
> - macos:unifiedlog - Modification of /Library/Preferences/com.apple.loginwindow plist
> - auditd:SYSCALL - Modification of user shell profile or trap registration via echo/redirection (e.g., echo "trap 'malicious_cmd' INT" >> ~/.bashrc)
> - macos:unifiedlog - File write or append to .zshrc, .bash_profile, .zprofile, etc.
> - auditd:SYSCALL - chmod, write, create, open
> - fs:fsevents - Extensions
> - auditd:SYSCALL - open, write: File writes to application binaries or libraries at runtime
> - macos:osquery - CALCULATE: Mismatch in file integrity of critical macOS applications
> - auditd:SYSCALL - file write operations in /Library/WebServer/Documents
> - fs:launchdaemons - file_modify
> - auditd:PATH - write: File modifications to /etc/systemd/sleep.conf or related power configuration files
> - macos:unifiedlog - write: File modification to com.apple.PowerManagement.plist or related system preference files
> - fs:fsusage - modification of existing LaunchAgents plist
> - macos:unifiedlog - create/modify dylib in monitored directories
> - WinEventLog:CodeIntegrity - EventCode=3033
> - auditd:SYSCALL - write operation on /etc/passwd or /etc/shadow
> - macos:unifiedlog - modification to /var/db/dslocal/nodes/Default/users/
> - linux:osquery - New or modified kernel object files (.ko) within /lib/modules directory
> - macos:osquery - Modifications to /var/db/SystemPolicyConfiguration/KextPolicy or kext_policy table
> - networkdevice:audit - SNMP configuration changes, such as enabling read/write access or modifying community strings
> - macos:osquery - write
> - auditd:SYSCALL - mount or losetup commands creating hidden or encrypted FS
> - macos:unifiedlog - Hidden volume attachment or modification events
> - macos:unifiedlog - Suspicious plist edits for volume mounting behavior
> - networkdevice:config - Configuration changes to startup image paths, boot loader parameters, or debug flags
> - networkdevice:syslog - Checksum/hash mismatch between device OS image and baseline known-good version
> - macos:unifiedlog - file writes
> - m365:defender - OfficeTelemetry or DLP
> - fs:fsusage - Filesystem Access Logging
> - networkdevice:config - Configuration changes referencing cryptographic hardware modules or disabling hardware acceleration
> - FirmwareLogs:Update - Unexpected firmware updates that alter encryption libraries or disable hardware crypto modules
> - m365:office - Anomalous editing of invoice or payment document templates
> - fs:fsusage - truncate, unlink, write
> - macos:unifiedlog - Modification or replacement of /Library/Application Support/com.apple.TCC/TCC.db or ~/Library/Application Support/com.apple.TCC/TCC.db
> - linux:fim - Changes to /etc/rc.local.d/local.sh or creation of unexpected startup files in persistent partitions (/etc/init.d, /store, /locker)
> - macos:endpointsecurity - write, rename
> - auditd:SYSCALL - open/write to /proc/*/mem or /proc/*/maps
> - sysdig:file - evt.type=write
> - macos:unifiedlog - rule definitions written to emond rule plists
> - networkdevice:config - Configuration changes referencing older image versions or unexpected boot parameters
> - FileIntegrity:ImageValidation - Hash/checksum mismatch against baseline vendor-provided OS image versions
> - auditd:SYSCALL - write or rename to /etc/systemd/system or /etc/init.d
> - fs:fsusage - file write to launchd plist paths
> - auditd:SYSCALL - modification of entrypoint scripts or init containers
> - fs:plist_monitoring - /Users/*/Library/Mail/V*/MailData/RulesActiveState.plist
> - auditd:SYSCALL - chmod/chown to /etc/passwd or /etc/shadow
> - auditd:SYSCALL - open/write syscalls targeting web directory files
> - macos:unifiedlog - Terminal/Editor processes modifying web folder
> - esxi:vmkernel - /var/log/vmkernel.log
> - AndroidLogs:FileSystem - Modification to /system/etc/init/ or /vendor/etc/init/ boot-time scripts
> - iOS:unifiedlog - Creation or modification of LaunchDaemon or LaunchAgent plist in /System/Library/LaunchDaemons, /Library/LaunchDaemons, or /Library/LaunchAgents
> - android:logcat - INSERT or UPDATE of image/*, audio/*, video/* via ContentResolver with same URI re-written within short window; abnormal MIME/container change
> - MobileEDR:telemetry - Application inserts, updates, deletes, hides, or marks message records in SMS store or messaging database immediately after SMS receive or send event
> - MobileEDR:telemetry - Application inserts, updates, deletes, or rewrites call-log records immediately after call-control action to conceal, alter, or synthesize call history
> - auditd:PATH - odification of ~/.ssh/authorized_keys or credential files
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0061
