---
aliases:
  - "DC0032"
  - "Process Creation"
canonical_id: "mitre:data_component:DC0032"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0032"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/data-components/DC0032"
generated: true
generated_at: "2026-05-04T11:23:39.013318+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0032-process-creation.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.272Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0032"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "None"
    name: "Process"
  -
    channel: "execve"
    name: "auditd:SYSCALL"
  -
    channel: "log stream 'eventMessage contains pubsub or broker'"
    name: "macos:unifiedlog"
  -
    channel: "EventCode=1"
    name: "WinEventLog:Sysmon"
  -
    channel: "Execution of binary resolved from $PATH not located in /usr/bin or /bin"
    name: "linux:osquery"
  -
    channel: "Process execution path inconsistent with baseline PATH directories"
    name: "macos:unifiedlog"
  -
    channel: "ES_EVENT_TYPE_NOTIFY_EXEC"
    name: "macos:endpointsecurity"
  -
    channel: "EventCode=4688"
    name: "WinEventLog:Security"
  -
    channel: "process_events"
    name: "linux:osquery"
  -
    channel: "exec"
    name: "macos:endpointsecurity"
  -
    channel: "processes"
    name: "macos:osquery"
  -
    channel: "Execution of launchctl with suspicious arguments"
    name: "macos:unifiedlog"
  -
    channel: "execve network tools"
    name: "auditd:SYSCALL"
  -
    channel: "process_events"
    name: "macos:osquery"
  -
    channel: "execve calls to soffice.bin with suspicious macro execution flags"
    name: "auditd:SYSCALL"
  -
    channel: "Process execution of Microsoft Word, Excel, PowerPoint with macro execution attempts"
    name: "macos:unifiedlog"
  -
    channel: "process reading browser configuration paths"
    name: "macos:osquery"
  -
    channel: "exec logs"
    name: "macos:unifiedlog"
  -
    channel: "execve: Processes launched with LD_PRELOAD/LD_LIBRARY_PATH pointing to non-system dirs"
    name: "auditd:EXECVE"
  -
    channel: "exec: Process execution context for loaders calling dlopen/dlsym"
    name: "macos:endpointsecurity"
  -
    channel: "EXECVE"
    name: "auditd:EXECVE"
  -
    channel: "execution of unexpected binaries during user shell startup"
    name: "auditd:EXECVE"
  -
    channel: "launch of Terminal.app or shell with non-standard environment setup"
    name: "macos:unifiedlog"
  -
    channel: "ES_EVENT_TYPE_NOTIFY_EXEC with unusual parent-child process relationships from zsh"
    name: "macos:endpointsecurity"
  -
    channel: "execve of systemctl or service stop"
    name: "auditd:SYSCALL"
  -
    channel: "execve of launchctl or pkill"
    name: "auditd:SYSCALL"
  -
    channel: "process::exec"
    name: "macos:unifiedlog"
  -
    channel: "execve: Execution of klist, kinit, or tools interacting with ccache outside normal user context"
    name: "auditd:SYSCALL"
  -
    channel: "Execution of non-standard binaries accessing Kerberos APIs"
    name: "macos:osquery"
  -
    channel: "execve: Electron-based binary spawning shell or script interpreter"
    name: "auditd:SYSCALL"
  -
    channel: "Electron app spawning unexpected child process"
    name: "macos:unifiedlog"
  -
    channel: "/root/.ash_history or /etc/init.d/*"
    name: "esxi:shell"
  -
    channel: "execve calls with high-frequency or known bandwidth-intensive tools"
    name: "auditd:SYSCALL"
  -
    channel: "exec or spawn calls to proxy tools or torrent clients"
    name: "macos:unifiedlog"
  -
    channel: "bandwidth-intensive command execution from within a container namespace"
    name: "containers:osquery"
  -
    channel: "process launch"
    name: "macos:unifiedlog"
  -
    channel: "log stream --info --predicate 'subsystem == \"com.apple.cfprefsd\"'"
    name: "macos:unifiedlog"
  -
    channel: "execution of security, sqlite3, or unauthorized binaries"
    name: "macos:unifiedlog"
  -
    channel: "Unexpected applications generating outbound DNS queries"
    name: "macos:unifiedlog"
  -
    channel: "EventCode=1"
    name: "linux:Sysmon"
  -
    channel: "execve"
    name: "macos:osquery"
  -
    channel: "Unexpected child process of Safari or Chrome"
    name: "macos:unifiedlog"
  -
    channel: "execve or syscall invoking vm artifact check commands (e.g., dmidecode, lspci, dmesg)"
    name: "auditd:SYSCALL"
  -
    channel: "execution of system_profiler, ioreg, kextstat with argument patterns related to VM/sandbox checks"
    name: "macos:unifiedlog"
  -
    channel: "process writes or modifies files in excluded paths"
    name: "macos:unifiedlog"
  -
    channel: "process"
    name: "macos:unifiedlog"
  -
    channel: "com.apple.mail.* exec.*"
    name: "macos:unifiedlog"
  -
    channel: "execution of memory inspection tools (lldb, gdb, osqueryi)"
    name: "macos:unifiedlog"
  -
    channel: "/var/log/vobd.log"
    name: "esxi:vobd"
  -
    channel: "kubectl exec or kubelet API calls targeting running pods"
    name: "kubernetes:apiserver"
  -
    channel: "Process execution events within container namespace context"
    name: "docker:audit"
  -
    channel: "process persists beyond parent shell termination"
    name: "auditd:SYSCALL"
  -
    channel: "background process persists beyond user logout"
    name: "macos:unifiedlog"
  -
    channel: "execve: Execution of scripts or binaries sourced from mail directories (/var/mail, ~/Maildir)"
    name: "auditd:SYSCALL"
  -
    channel: "Preview.app, Safari.app, or Mail.app spawning new processes outside normal patterns"
    name: "macos:unifiedlog"
  -
    channel: "process execution across cloud VM"
    name: "esxi:hostd"
  -
    channel: "systemctl spawning managed processes"
    name: "auditd:EXECVE"
  -
    channel: "None"
    name: "macos:unifiedlog"
  -
    channel: "/var/log/shell.log"
    name: "esxi:shell"
  -
    channel: "Execution of processes linked to hijacked sessions (e.g., anomalous parent-child process lineage)"
    name: "macos:unifiedlog"
  -
    channel: "exec events where web process starts a shell/tooling"
    name: "macos:unifiedlog"
  -
    channel: "Docker/Kubernetes audit of exec/attach (kubectl exec) or unexpected child processes inside container"
    name: "docker:events"
  -
    channel: "exec of osascript, bash, curl with suspicious parameters"
    name: "macos:unifiedlog"
  -
    channel: "execve: Execution of container management CLIs (docker, crictl, kubectl) or interpreted shells (sh, bash, python) within container context"
    name: "auditd:SYSCALL"
  -
    channel: "es_event_exec"
    name: "macos:endpointsecurity"
  -
    channel: "execve: Execution of discovery commands targeting backup binaries, processes, or config paths"
    name: "auditd:SYSCALL"
  -
    channel: "Process execution logs showing discovery commands like mdfind, system_profiler, or launchctl list"
    name: "macos:unifiedlog"
  -
    channel: "process_events OR launchd"
    name: "macos:osquery"
  -
    channel: "execve"
    name: "auditd:EXECVE"
  -
    channel: "launchd or process_events"
    name: "macos:osquery"
  -
    channel: "process and file events via log stream"
    name: "macos:unifiedlog"
  -
    channel: "execve: Execution of scripts or binaries spawned from browser processes"
    name: "auditd:SYSCALL"
  -
    channel: "Browser processes launching unexpected interpreters (osascript, bash)"
    name: "macos:unifiedlog"
  -
    channel: "exec: Execution of defaults, plutil, or common editors (vim/nano) targeting plist files"
    name: "macos:unifiedlog"
  -
    channel: "EXECVE"
    name: "auditd:SYSCALL"
  -
    channel: "process:exec"
    name: "macos:unifiedlog"
  -
    channel: "execve: Execution of bash, python, or perl processes spawned by browser/email client"
    name: "auditd:SYSCALL"
  -
    channel: "Execution of osascript, bash, or Terminal initiated from Mail.app or Safari"
    name: "macos:unifiedlog"
  -
    channel: "execve of /bin/sh,/bin/bash,/usr/bin/curl,/usr/bin/python by service accounts (e.g., apache, mysql, nobody) immediately after inbound network activity."
    name: "auditd:SYSCALL"
  -
    channel: "parent_name in ('sshd','httpd','screensharingd') spawning shells or scripting runtimes."
    name: "macos:osquery"
  -
    channel: "process activity stream"
    name: "macos:unifiedlog"
  -
    channel: "SYSCALL record where exe contains passwd/userdel/chage and auid != root"
    name: "auditd:SYSCALL"
  -
    channel: "Post-login execution of unrecognized child process from launchd or loginwindow"
    name: "macos:unifiedlog"
  -
    channel: "execve of base64|openssl|xxd|python|perl with arguments matching Base64 flags"
    name: "auditd:SYSCALL"
  -
    channel: "process command line contains base64, -enc, openssl enc -base64"
    name: "macos:unifiedlog"
  -
    channel: "exec: arguments contain Base64-like strings"
    name: "macos:endpointsecurity"
  -
    channel: "commands containing base64, openssl enc -base64, xxd -p"
    name: "esxi:shell"
  -
    channel: "Execution of process launched via loginwindow session restore"
    name: "macos:unifiedlog"
  -
    channel: "process: exec + filewrite: ~/.ssh/authorized_keys"
    name: "macos:unifiedlog"
  -
    channel: "/var/log/containers/*.log"
    name: "containerd:runtime"
  -
    channel: "Execution of Java apps or other processes with hidden window attributes"
    name: "macos:unifiedlog"
  -
    channel: "Process Execution"
    name: "macos:unifiedlog"
  -
    channel: "execve on code or jetbrains-gateway with remote flags"
    name: "auditd:SYSCALL"
  -
    channel: "process: code or jetbrains-gateway launching with --tunnel or --remote"
    name: "macos:unifiedlog"
  -
    channel: "log stream --predicate 'processImagePath CONTAINS \"curl\" OR \"osascript\"'"
    name: "macos:unifiedlog"
  -
    channel: "Execution of dd, shred, wipe targeting block devices"
    name: "auditd:EXECVE"
  -
    channel: "execve of sleep or ping command within script interpreted by bash/python"
    name: "auditd:SYSCALL"
  -
    channel: "execve or socket/connect system calls from processes using crypto libraries"
    name: "auditd:SYSCALL"
  -
    channel: "Process using AES/RC4 routines unexpectedly"
    name: "macos:unifiedlog"
  -
    channel: "execution of known firewall binaries"
    name: "linux:osquery"
  -
    channel: "type=EXECVE or SYSCALL for /bin/date, /usr/bin/timedatectl, /sbin/hwclock, /bin/cat /etc/timezone, /bin/cat /proc/uptime"
    name: "auditd:SYSCALL"
  -
    channel: "execve: command like 'date', 'timedatectl', 'hwclock', 'cat /etc/timezone'"
    name: "linux:osquery"
  -
    channel: "process exec events of systemsetup, date, ioreg with command_line parameters indicating time discovery"
    name: "macos:unifiedlog"
  -
    channel: "exec: binary == \"/usr/sbin/systemsetup\" and args contains \"-gettimezone\""
    name: "macos:endpointsecurity"
  -
    channel: "execve: command LIKE '%systemsetup -gettimezone%' OR '%date%'"
    name: "macos:osquery"
  -
    channel: "execution of osascript, curl, or unexpected automation"
    name: "macos:unifiedlog"
  -
    channel: "exec /usr/bin/pwpolicy"
    name: "macos:unifiedlog"
  -
    channel: "socket(AF_PACKET|AF_INET, SOCK_RAW, *), setsockopt(… SO_ATTACH_FILTER|SO_ATTACH_BPF …), bpf(cmd=BPF_PROG_LOAD), open/openat path=\"/dev/bpf*\" (BSD/macOS-like) or setcap cap_net_raw."
    name: "auditd:SYSCALL"
  -
    channel: "KERN messages about eBPF program load/verify or LSM denials related to bpf."
    name: "linux:syslog"
  -
    channel: "open/openat of /dev/bpf*; ioctl BIOCSETF-like operations."
    name: "OpenBSM:AuditTrail"
  -
    channel: "Exec of tcpdump, rvictl, custom tools linked to libpcap.A.dylib; sysextd/systemextensionsctl events for NetworkExtension content filters."
    name: "macos:unifiedlog"
  -
    channel: "/usr/sbin/postfix, /usr/sbin/exim, /usr/sbin/sendmail"
    name: "auditd:EXECVE"
  -
    channel: "execution of known flash tools (e.g., flashrom, fwupd)"
    name: "auditd:SYSCALL"
  -
    channel: "com.apple.firmwareupdater activity or update-firmware binary invoked"
    name: "macos:unifiedlog"
  -
    channel: "execve of system tools like dmidecode, lspci, lscpu, dmesg, systemd-detect-virt"
    name: "auditd:SYSCALL"
  -
    channel: "exec or spawn of 'system_profiler', 'ioreg', 'kextstat', 'sysctl', or calls to sysctl API"
    name: "macos:unifiedlog"
  -
    channel: "ES_EVENT_TYPE_NOTIFY_EXEC"
    name: "macos:endpointSecurity"
  -
    channel: "execve: Suspicious binaries or scripts interacting with authentication binaries (sshd, gdm, login)"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Processes unexpectedly invoking Keychain or authentication APIs"
    name: "macos:osquery"
  -
    channel: "execve: execve calls where a browser/webview process is parent and child is interpreter (python, sh, ruby) or downloader (curl, wget)"
    name: "auditd:SYSCALL"
  -
    channel: "process_create: Process creation where parent is Safari/Google Chrome and child is script interpreter or signed-but-unusual helper binary"
    name: "macos:unifiedlog"
  -
    channel: "None"
    name: "auditd:EXECVE"
  -
    channel: "process:launch"
    name: "macos:unifiedlog"
  -
    channel: "Shell commands invoked by SQL process such as postgres, mysqld, or mariadbd"
    name: "auditd:EXECVE"
  -
    channel: "execve of smbclient, smbmap, rpcclient, nmblookup, crackmapexec smb"
    name: "auditd:SYSCALL"
  -
    channel: "ES_EVENT_TYPE_NOTIFY_EXEC: Process execution of \"sharing -l\", \"smbutil view\", \"mount_smbfs\""
    name: "macos:endpointsecurity"
  -
    channel: "Execution of scp, rsync, curl with remote destination"
    name: "macos:unifiedlog"
  -
    channel: "logMessage contains pbpaste or osascript"
    name: "macos:unifiedlog"
  -
    channel: "execve call with argv matching known disk enumeration commands (lsblk, parted, fdisk)"
    name: "auditd:SYSCALL"
  -
    channel: "process launch of diskutil or system_profiler with SPStorageDataType"
    name: "macos:unifiedlog"
  -
    channel: "execution of esxcli with args matching 'storage', 'filesystem', 'core device list'"
    name: "esxi:hostd"
  -
    channel: "Mail.app executing with parameters updating rules state"
    name: "macos:unifiedlog"
  -
    channel: "/var/log/vmkernel.log, /var/log/vmkwarning.log"
    name: "esxi:shell"
  -
    channel: "exec: Exec of ffmpeg, avfoundation-based binaries, or custom signed apps accessing camera"
    name: "macos:endpointsecurity"
  -
    channel: "exec into pod followed by secret retrieval via API"
    name: "kubernetes:apiserver"
  -
    channel: "process_name IN (\"VBoxManage\", \"prlctl\") AND command CONTAINS (\"list\", \"show\")"
    name: "macos:unifiedlog"
  -
    channel: "exec srm|exec openssl|exec gpg"
    name: "macos:unifiedlog"
  -
    channel: "Process execution with LD_PRELOAD or modified library path"
    name: "linux:osquery"
  -
    channel: "Execution of process with DYLD_INSERT_LIBRARIES set"
    name: "macos:unifiedlog"
  -
    channel: "process creation events linked to container namespaces executing host-level binaries"
    name: "linux:Sysmon"
  -
    channel: "process and signing chain events"
    name: "macos:unifiedlog"
  -
    channel: "launchservices events for misleading extensions"
    name: "macos:unifiedlog"
  -
    channel: "Execution of disguised binaries"
    name: "fs:fsusage"
  -
    channel: "process listening or connecting on non-standard ports"
    name: "linux:osquery"
  -
    channel: "launchd services binding to non-standard ports"
    name: "macos:unifiedlog"
  -
    channel: "execve, connect"
    name: "auditd:SYSCALL"
  -
    channel: "process or cron activity"
    name: "esxi:cron"
  -
    channel: "Execution of binaries with unsigned or anomalously signed certificates"
    name: "macos:unifiedlog"
  -
    channel: "execve logging for /usr/bin/systemctl and systemd-run"
    name: "auditd:SYSCALL"
  -
    channel: "Invocation of osascript or dylib injection"
    name: "macos:osquery"
  -
    channel: "execve: Execution of files saved in mail or download directories"
    name: "auditd:SYSCALL"
  -
    channel: "Execution of Terminal, osascript, or other interpreters originating from Mail or Preview"
    name: "macos:unifiedlog"
  -
    channel: "process events"
    name: "macos:unifiedlog"
  -
    channel: "Unauthorized sudo or shell access, especially leading to file changes in /var/www or /srv/http"
    name: "linux:syslog"
  -
    channel: "Execution of unexpected terminal or web scripts modifying /Library/WebServer/Documents"
    name: "macos:unifiedlog"
  -
    channel: "execve: Execution of CLI tools like psql, mysql, mongo, sqlite3"
    name: "auditd:SYSCALL"
  -
    channel: "Process start of Java or native DB client tools"
    name: "macos:unifiedlog"
  -
    channel: "loginwindow or tccd-related entries"
    name: "macos:unifiedlog"
  -
    channel: "query: process_events, launchd, and tcc.db access"
    name: "macos:osquery"
  -
    channel: "process execution or network connect from just-created container PID namespace"
    name: "ebpf:syscalls"
  -
    channel: "execve: Execution of pip, npm, gem, or similar package managers"
    name: "auditd:SYSCALL"
  -
    channel: "Command line invocation of pip3, brew install, npm install from interactive Terminal"
    name: "macos:unifiedlog"
  -
    channel: "fork/exec of service via PID 1 (systemd)"
    name: "auditd:SYSCALL"
  -
    channel: "Execution of ssh/scp/sftp without corresponding authentication log"
    name: "auditd:EXECVE"
  -
    channel: "Execution of ssh or sftp without corresponding login event"
    name: "macos:unifiedlog"
  -
    channel: "execve: execve where exe=/usr/bin/python3 or similar interpreter"
    name: "auditd:SYSCALL"
  -
    channel: "launch of remote desktop app or helper binary"
    name: "macos:unifiedlog"
  -
    channel: "Unexpected processes making network calls based on DNS-derived ports"
    name: "macos:unifiedlog"
  -
    channel: "launchctl spawning new processes"
    name: "macos:unifiedlog"
  -
    channel: "launchctl activity and process creation"
    name: "macos:unifiedlog"
  -
    channel: "New container with suspicious image name or high resource usage"
    name: "containerd:events"
  -
    channel: "Execution of Python, Swift, or other binaries invoking archiving libraries"
    name: "macos:unifiedlog"
  -
    channel: "Processes linked with libssl or crypto libraries making outbound connections"
    name: "linux:osquery"
  -
    channel: "Process invoking SSL routines from Security framework"
    name: "macos:unifiedlog"
  -
    channel: "Execution of binaries located in /etc/init.d/ or systemd service paths"
    name: "auditd:SYSCALL"
  -
    channel: "Execution of binary listed in newly modified LaunchAgent plist"
    name: "macos:unifiedlog"
  -
    channel: "Execution of bless or nvram modifying boot parameters"
    name: "macos:unifiedlog"
  -
    channel: "Unexpected processes registered with launchd"
    name: "macos:unifiedlog"
  -
    channel: "Process launch"
    name: "macos:unifiedlog"
  -
    channel: "execution of curl, osascript, or unexpected Office processes"
    name: "macos:unifiedlog"
  -
    channel: "exec"
    name: "macos:osquery"
  -
    channel: "Trust validation failures or bypass attempts during notarization and code signing checks"
    name: "macos:unifiedlog"
  -
    channel: "spawned shell or execution environment activity"
    name: "esxi:vmkernel"
  -
    channel: "process_exec: image in {/bin/bash,/bin/zsh,/usr/bin/osascript,/usr/bin/python*,/usr/bin/curl,/usr/bin/ssh,/usr/bin/open} AND parent in {Preview, TextEdit, Microsoft Word, Microsoft Excel, AdobeReader, Archive Utility, Finder}"
    name: "macos:unifiedlog"
  -
    channel: "execve: exe in {/bin/bash,/bin/sh,/usr/bin/python*,/usr/bin/perl,/usr/bin/php,/usr/bin/node,/usr/bin/curl,/usr/bin/wget,/usr/bin/xdg-open,/usr/bin/ssh,/usr/bin/rundll32 (wine)} AND ppid process is a document viewer/browser"
    name: "auditd:SYSCALL"
  -
    channel: "Execution of dd/sgdisk with arguments writing to sector 0 or partition table"
    name: "auditd:EXECVE"
  -
    channel: "Execution of zip, ditto, hdiutil, or openssl by processes not normally associated with archiving"
    name: "macos:unifiedlog"
  -
    channel: "process execution events for chmod, chown, chflags with unusual parameters or targets"
    name: "macos:unifiedlog"
  -
    channel: "AdvancedHunting(DeviceEvents, ProcessCreate, ImageLoad, AMSI/ETW derived signals)"
    name: "m365:defender"
  -
    channel: "execve or dylib load from memory without backing file"
    name: "macos:unifiedlog"
  -
    channel: "execve: Commands that alter firewall or start listeners: iptables|nft|ufw|firewall-cmd|pfctl|systemctl start sshd/telnet/dropbear; raw-socket/libpcap tools (tcpdump, tshark, nmap --raw)."
    name: "auditd:SYSCALL"
  -
    channel: "exec: Execution of pfctl, socketfilterfw, launchctl start ssh/telnet, libpcap consumers."
    name: "macos:unifiedlog"
  -
    channel: "Shell Execution"
    name: "esxi:shell"
  -
    channel: "Unusual child process tree indicating attempted recovery after crash"
    name: "macos:unifiedlog"
  -
    channel: "execve: Execution of binaries/scripts presenting false health messages for security daemons"
    name: "auditd:SYSCALL"
  -
    channel: "Execution of processes mimicking Apple Security & Privacy GUIs"
    name: "macos:unifiedlog"
  -
    channel: "execve, setifflags"
    name: "auditd:SYSCALL"
  -
    channel: "process_events where path like '%tcpdump%'"
    name: "macos:osquery"
  -
    channel: "Execution of dd, shred, or wipe with arguments targeting block devices"
    name: "auditd:EXECVE"
  -
    channel: "systemctl stop auditd, kill -9 <pid>, or modifications to /etc/selinux/config"
    name: "auditd:EXECVE"
  -
    channel: "execution of curl, git, or Office processes with network connections"
    name: "macos:unifiedlog"
  -
    channel: "log stream - process subsystem"
    name: "macos:unifiedlog"
  -
    channel: "execve calls for qemu-system*, kvm, or VBoxHeadless"
    name: "auditd:SYSCALL"
  -
    channel: "Process execution for VBoxHeadless, prl_vm_app, vmware-vmx"
    name: "macos:unifiedlog"
  -
    channel: "process logs"
    name: "macos:unifiedlog"
  -
    channel: "None"
    name: "esxi:shell"
  -
    channel: "execve of interpreters (python, perl), custom binaries, or shell utilities with long arguments containing non-standard tokens"
    name: "auditd:SYSCALL"
  -
    channel: "ES_EVENT_TYPE_NOTIFY_EXEC: arguments contain long, non-standard tokens / custom alphabets"
    name: "macos:endpointsecurity"
  -
    channel: "command line or log output shows non-standard encoding routines"
    name: "macos:unifiedlog"
  -
    channel: "commands containing long non-standard tokens or custom lookup tables"
    name: "esxi:shell"
  -
    channel: "Execution of /usr/sbin/installer spawning child process from within /private/tmp or package contents"
    name: "macos:unifiedlog"
  -
    channel: "Execution of dpkg or rpm followed by fork/execve from within postinst, prerm, etc."
    name: "auditd:SYSCALL"
  -
    channel: "execve: Helper tools invoked through XPC executing unexpected binaries"
    name: "macos:unifiedlog"
  -
    channel: "execution of modified binary without valid signature"
    name: "macos:unifiedlog"
  -
    channel: "execve: exe in (/usr/bin/bash,/usr/bin/sh,/usr/bin/zsh,/usr/bin/python*) AND cmdline matches '(curl|wget).*(\\||\\|\\s*sh|bash)|base64\\s*-d|python\\s*-c'"
    name: "auditd:SYSCALL"
  -
    channel: "exec: ParentImage in (Terminal, iTerm2) AND Image in (/bin/zsh,/bin/bash,/usr/bin/python*) AND CommandLine matches '(curl|wget).*(\\||\\|\\s*sh|bash)|base64 -D|python -c'"
    name: "macos:unifiedlog"
  -
    channel: "process created with repeated ICMP or UDP flood behavior"
    name: "macos:unifiedlog"
  -
    channel: "binary execution of security_authtrampoline"
    name: "fs:fsusage"
  -
    channel: "process: exec"
    name: "macos:unifiedlog"
  -
    channel: "Exec"
    name: "esxi:vmkernel"
  -
    channel: "Child processes of Safari, Chrome, or Firefox executing scripting interpreters"
    name: "macos:unifiedlog"
  -
    channel: "Execution of older or non-standard interpreters"
    name: "macos:unifiedlog"
  -
    channel: "process execution events for permission modification utilities with command-line analysis"
    name: "linux:osquery"
  -
    channel: "process execution events for chmod, chown, chflags with parameter analysis and target path examination"
    name: "macos:unifiedlog"
  -
    channel: "process execution monitoring for permission modification utilities with command-line argument analysis"
    name: "macos:osquery"
  -
    channel: "Invocation of packet generation tools (e.g., hping3, nping) or fork bombs"
    name: "auditd:SYSCALL"
  -
    channel: "Execution of flooding tools or compiled packet generators"
    name: "macos:osquery"
  -
    channel: "process"
    name: "esxi:hostd"
  -
    channel: "execve for proxy tools"
    name: "auditd:SYSCALL"
  -
    channel: "process, socket, and DNS logs"
    name: "macos:unifiedlog"
  -
    channel: "process_events table"
    name: "macos:osquery"
  -
    channel: "Command line containing `trap` or `echo 'trap` written to login shell files"
    name: "macos:unifiedlog"
  -
    channel: "log collect --predicate"
    name: "macos:unifiedlog"
  -
    channel: "execve or nanosleep with no stdout/stderr I/O"
    name: "auditd:SYSCALL"
  -
    channel: "launchd or osascript spawns process with delay command"
    name: "macos:unifiedlog"
  -
    channel: "systemd-udevd spawning user-defined action from RUN+="
    name: "linux:syslog"
  -
    channel: "execve"
    name: "ebpf:syscalls"
  -
    channel: "process:spawn"
    name: "macos:unifiedlog"
  -
    channel: "log stream --predicate 'eventMessage contains \"exec\"'"
    name: "macos:unifiedlog"
  -
    channel: "cat|less|grep accessing .bash_history from a non-shell process"
    name: "auditd:EXECVE"
  -
    channel: "Process execution via .desktop Exec path from /etc/xdg/autostart or ~/.config/autostart"
    name: "auditd:EXECVE"
  -
    channel: "Execution of dpkg, rpm, or other package manager with list flag"
    name: "auditd:SYSCALL"
  -
    channel: "Execution of system_profiler or osascript invoking enumeration"
    name: "macos:unifiedlog"
  -
    channel: "apache2 or nginx spawning sh, bash, or python interpreter"
    name: "auditd:SYSCALL"
  -
    channel: "httpd spawning bash, zsh, python, or osascript"
    name: "macos:unifiedlog"
  -
    channel: "Execution of /usr/libexec/security_authtrampoline or child processes originating from non-trusted binaries triggering credential prompts"
    name: "macos:unifiedlog"
  -
    channel: "execution of security or osascript"
    name: "macos:unifiedlog"
  -
    channel: "launchd spawning processes tied to new or modified LaunchDaemon .plist entries"
    name: "macos:unifiedlog"
  -
    channel: "Execution of ping, nping, or crafted network packets via bash or python to reflection services"
    name: "macos:unifiedlog"
  -
    channel: "execve: Execution of commands modifying iptables/nftables to block selective IPs"
    name: "auditd:SYSCALL"
  -
    channel: "System process modifications altering DNS/proxy settings"
    name: "macos:unifiedlog"
  -
    channel: "unusual process spawned from container image context"
    name: "containerd:Events"
  -
    channel: "curl, python scripts, rsync with internal share URLs"
    name: "macos:osquery"
  -
    channel: "process: spawn, exec"
    name: "macos:unifiedlog"
  -
    channel: "Rapid spawning of resource-heavy applications (e.g., Preview, Safari, Office)"
    name: "macos:osquery"
  -
    channel: "Process creation events where command line = pmset with arguments affecting sleep, hibernatemode, displaysleep"
    name: "macos:unifiedlog"
  -
    channel: "Unexpected apps performing repeated DNS lookups"
    name: "macos:unifiedlog"
  -
    channel: "launchservices or loginwindow events"
    name: "macos:unifiedlog"
  -
    channel: "execve with LD_PRELOAD or linker-related environment variables set"
    name: "auditd:SYSCALL"
  -
    channel: "execution of process with DYLD_INSERT_LIBRARIES set"
    name: "macos:unifiedlog"
  -
    channel: "Suspicious Swift/Objective-C or scripting processes writing archive-like outputs"
    name: "macos:unifiedlog"
  -
    channel: "execve of re-parented process"
    name: "auditd:SYSCALL"
  -
    channel: "Anomalous parent PID change"
    name: "linux:osquery"
  -
    channel: "Process creation with parent PID of 1 (launchd)"
    name: "macos:unifiedlog"
  -
    channel: "child process invoking dynamic linker post-ptrace"
    name: "linux:osquery"
  -
    channel: "Processes executing kextload, spctl, or modifying kernel extension directories"
    name: "macos:osquery"
  -
    channel: "Unsigned or ad-hoc signed process executions in user contexts"
    name: "macos:osquery"
  -
    channel: "Execution of diskutil or hdiutil attaching hidden partitions"
    name: "macos:unifiedlog"
  -
    channel: "process execution events for discovery utilities (system_profiler, sw_vers, dscl, networksetup) with command-line parameter analysis"
    name: "macos:unifiedlog"
  -
    channel: "process event monitoring with focus on discovery utilities and cryptographic framework usage correlation"
    name: "macos:osquery"
  -
    channel: "Unexpected apps generating frequent DNS queries"
    name: "macos:unifiedlog"
  -
    channel: "process exec"
    name: "macos:unifiedlog"
  -
    channel: "socket: Suspicious creation of AF_UNIX sockets outside expected daemons"
    name: "auditd:SYSCALL"
  -
    channel: "Non-standard processes invoking financial applications or payment APIs"
    name: "macos:unifiedlog"
  -
    channel: "execve: Agent/headless flags (listen/connect/reverse/tunnel) or remote-control binaries spawning shells"
    name: "auditd:SYSCALL"
  -
    channel: "systemctl enable/start: Creation/enablement of custom .service units in /etc/systemd/system"
    name: "auditd:SYSCALL"
  -
    channel: "Process exec of remote-control apps or binaries with headless/connect flags"
    name: "macos:unifiedlog"
  -
    channel: "execve: systemctl stop, service stop, or kill -9 on security daemons (e.g., falcon-sensor, auditd)"
    name: "auditd:SYSCALL"
  -
    channel: "Execution of launchctl unload, kill, or removal of security agent daemons"
    name: "macos:unifiedlog"
  -
    channel: "process activity, exec events"
    name: "macos:unifiedlog"
  -
    channel: "log stream process subsystem"
    name: "macos:unifiedlog"
  -
    channel: "process:exec and kext load events"
    name: "macos:unifiedlog"
  -
    channel: "log stream --info --predicate 'eventMessage CONTAINS \"exec\"'"
    name: "macos:unifiedlog"
  -
    channel: "Unexpected AppDomain creation events or anomalous AppDomainManager assembly load behavior"
    name: "WinEventLog:Microsoft-Windows-DotNETRuntime"
  -
    channel: "Execution of network stress tools or anomalies in socket/syscall behavior"
    name: "auditd:SYSCALL"
  -
    channel: "Unsigned binary execution following SIP change"
    name: "macos:unifiedlog"
  -
    channel: "execve: Commands altering firewall or enabling listeners (iptables, nft, ufw, firewall-cmd, systemctl start *ssh*/*telnet*, ip route add, tcpdump, tshark)"
    name: "auditd:SYSCALL"
  -
    channel: "exec: Execution of /sbin/pfctl, /usr/libexec/ApplicationFirewall/socketfilterfw, ifconfig, tcpdump, npcap/libpcap consumers"
    name: "macos:unifiedlog"
  -
    channel: "Execution of zip, ditto, hdiutil, or openssl by non-terminal parent processes"
    name: "macos:unifiedlog"
  -
    channel: "Execution of binaries with TCC protected access under unexpected parent processes such as Finder.app, SystemUIServer, or nsurlsessiond"
    name: "macos:unifiedlog"
  -
    channel: "EventCode=8003, 8004"
    name: "WinEventLog:AppLocker"
  -
    channel: "execve, unlink"
    name: "auditd:SYSCALL"
  -
    channel: "launchd, processes"
    name: "macos:osquery"
  -
    channel: "socat, ssh, or nc processes opening unexpected ports"
    name: "linux:osquery"
  -
    channel: "process execution of ssh with -L/-R forwarding flags"
    name: "macos:unifiedlog"
  -
    channel: "launchd or cron spawning mining binaries"
    name: "macos:unifiedlog"
  -
    channel: "execve or socket/connect system calls for processes using RSA handshake"
    name: "auditd:SYSCALL"
  -
    channel: "Process invoking SecKeyCreateRandomKey or asymmetric crypto APIs"
    name: "macos:unifiedlog"
  -
    channel: "Unexpected execution of cloud agent processes (e.g., WindowsAzureGuestAgent.exe, ssm-agent) followed by arbitrary script or binary execution"
    name: "azure:vmguest"
  -
    channel: "Script interpreter invoked by nginx/apache worker process"
    name: "macos:unifiedlog"
  -
    channel: "execution of Office binaries with network activity"
    name: "macos:unifiedlog"
  -
    channel: "launch of bash/zsh/python/osascript targeting key file locations"
    name: "macos:unifiedlog"
  -
    channel: "execution of /sbin/emond with child processes launched"
    name: "macos:unifiedlog"
  -
    channel: "provider: ETW CreateProcess events linking msbuild.exe to suspicious children where standard logs are incomplete"
    name: "etw:Microsoft-Windows-Kernel-Process"
  -
    channel: "shutdown -h now or reboot"
    name: "macos:unifiedlog"
  -
    channel: "Execution of Code.app, idea, JetBrainsToolbox, eclipse with install/extension flags"
    name: "macos:unifiedlog"
  -
    channel: "process execution events for system discovery utilities (system_profiler, sysctl, networksetup, ioreg) with parameter analysis"
    name: "macos:unifiedlog"
  -
    channel: "BSM audit events for process execution and system call monitoring during reconnaissance"
    name: "OpenBSM:AuditTrail"
  -
    channel: "host daemon events related to VM operations and configuration queries during reconnaissance"
    name: "esxi:hostd"
  -
    channel: "VMware kernel events for hardware and system configuration access during environmental validation"
    name: "esxi:vmkernel"
  -
    channel: "processes modifying environment variables related to history logging"
    name: "linux:osquery"
  -
    channel: "execve: parent process is usb/hid device handler, child process bash/python invoked"
    name: "auditd:SYSCALL"
  -
    channel: "execution of curl, rclone, or Office apps invoking network sessions"
    name: "macos:unifiedlog"
  -
    channel: "exec: Execution of kextstat, kextfind, or ioreg targeting driver information"
    name: "macos:unifiedlog"
  -
    channel: "exec events"
    name: "macos:endpointsecurity"
  -
    channel: "Process creation involving binaries interacting with resource fork data"
    name: "macos:unifiedlog"
  -
    channel: "process event"
    name: "macos:unifiedlog"
  -
    channel: "execve: Execution of suspicious exploit binaries targeting security daemons"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Unsigned or unnotarized processes launched with high privileges"
    name: "macos:osquery"
  -
    channel: "security OR injection attempts into 1Password OR LastPass"
    name: "macos:unifiedlog"
  -
    channel: "init or zygote process executing scripts or binaries from non-standard data or sdcard locations during early boot"
    name: "AndroidLogs:Kernel"
  -
    channel: "launchd invocation of binary from non-Apple, non-AppStore, or sideloaded location during boot or shortly after unlock"
    name: "iOS:unifiedlog"
  -
    channel: "Creation of a new process running as system or root UID whose executable path resides under an app container path (for example, /data/app or /data/user/0/<pkg>), or whose parent process originates from an app sandbox"
    name: "AndroidLogs:Framework"
  -
    channel: "Creation of a new process with elevated UID or sensitive entitlements whose binary path is associated with an app container or whose parent/caller is a low-privileged app/webcontent process"
    name: "iOS:unifiedlog"
  -
    channel: "dlopen of a recently created .so OR short-lived child (/system/bin/sh,toybox,linker) spawned by app_process"
    name: "android:logcat"
  -
    channel: "startActivity on top of <target_pkg> (launchMode/singleTop), task switch immediately after focus"
    name: "android:logcat"
  -
    channel: "unexpected spikes in fork/exec/app process start events for helper utilities used for enumeration (ps, toybox/toolbox variants) from same UID"
    name: "android:logcat"
  -
    channel: "Application writes audio buffer or recorded audio file into application storage directories"
    name: "MobileEDR:telemetry"
  -
    channel: "Browser or WebView-hosting application brought to foreground and navigates to external content, followed by abnormal state transition, crash, restart, or process spawn behavior"
    name: "MobileEDR:telemetry"
  -
    channel: "application installed from adb, sideload, or unknown USB source"
    name: "MobileEDR:telemetry"
  -
    channel: "Application invokes Runtime.exec, ProcessBuilder, JNI-backed command launcher, or equivalent command-execution bridge immediately before shell or command process creation"
    name: "MobileEDR:telemetry"
  -
    channel: "Managed app invokes lower-level OS process-launch or command-execution behavior before file or network effects, including interpreter-like execution flow where visible to sensor"
    name: "MobileEDR:telemetry"
  -
    channel: "application execution triggered with unexpected parent context or via indirect invocation (intent redirection or component hijack)"
    name: "MobileEDR:telemetry"
mitre_mitigations: []
mitre_modified: "2026-04-13T15:49:16.424Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--3d20385b-24ef-40e1-9f56-f39750379077"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/data-components/DC0032"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0003"
  - "mitre:analytic:AN0004"
  - "mitre:analytic:AN0006"
  - "mitre:analytic:AN0009"
  - "mitre:analytic:AN0010"
  - "mitre:analytic:AN0011"
  - "mitre:analytic:AN0012"
  - "mitre:analytic:AN0013"
  - "mitre:analytic:AN0014"
  - "mitre:analytic:AN0016"
  - "mitre:analytic:AN0021"
  - "mitre:analytic:AN0022"
  - "mitre:analytic:AN0023"
  - "mitre:analytic:AN0024"
  - "mitre:analytic:AN0026"
  - "mitre:analytic:AN0031"
  - "mitre:analytic:AN0032"
  - "mitre:analytic:AN0034"
  - "mitre:analytic:AN0035"
  - "mitre:analytic:AN0036"
  - "mitre:analytic:AN0037"
  - "mitre:analytic:AN0039"
  - "mitre:analytic:AN0040"
  - "mitre:analytic:AN0041"
  - "mitre:analytic:AN0042"
  - "mitre:analytic:AN0045"
  - "mitre:analytic:AN0048"
  - "mitre:analytic:AN0049"
  - "mitre:analytic:AN0050"
  - "mitre:analytic:AN0051"
  - "mitre:analytic:AN0052"
  - "mitre:analytic:AN0053"
  - "mitre:analytic:AN0054"
  - "mitre:analytic:AN0055"
  - "mitre:analytic:AN0056"
  - "mitre:analytic:AN0057"
  - "mitre:analytic:AN0059"
  - "mitre:analytic:AN0060"
  - "mitre:analytic:AN0061"
  - "mitre:analytic:AN0062"
  - "mitre:analytic:AN0063"
  - "mitre:analytic:AN0066"
  - "mitre:analytic:AN0067"
  - "mitre:analytic:AN0068"
  - "mitre:analytic:AN0069"
  - "mitre:analytic:AN0070"
  - "mitre:analytic:AN0071"
  - "mitre:analytic:AN0072"
  - "mitre:analytic:AN0073"
  - "mitre:analytic:AN0076"
  - "mitre:analytic:AN0078"
  - "mitre:analytic:AN0080"
  - "mitre:analytic:AN0081"
  - "mitre:analytic:AN0082"
  - "mitre:analytic:AN0083"
  - "mitre:analytic:AN0085"
  - "mitre:analytic:AN0089"
  - "mitre:analytic:AN0090"
  - "mitre:analytic:AN0091"
  - "mitre:analytic:AN0094"
  - "mitre:analytic:AN0095"
  - "mitre:analytic:AN0096"
  - "mitre:analytic:AN0097"
  - "mitre:analytic:AN0100"
  - "mitre:analytic:AN0101"
  - "mitre:analytic:AN0102"
  - "mitre:analytic:AN0105"
  - "mitre:analytic:AN0107"
  - "mitre:analytic:AN0108"
  - "mitre:analytic:AN0109"
  - "mitre:analytic:AN0111"
  - "mitre:analytic:AN0113"
  - "mitre:analytic:AN0114"
  - "mitre:analytic:AN0118"
  - "mitre:analytic:AN0119"
  - "mitre:analytic:AN0120"
  - "mitre:analytic:AN0121"
  - "mitre:analytic:AN0123"
  - "mitre:analytic:AN0124"
  - "mitre:analytic:AN0125"
  - "mitre:analytic:AN0126"
  - "mitre:analytic:AN0127"
  - "mitre:analytic:AN0128"
  - "mitre:analytic:AN0129"
  - "mitre:analytic:AN0130"
  - "mitre:analytic:AN0133"
  - "mitre:analytic:AN0134"
  - "mitre:analytic:AN0137"
  - "mitre:analytic:AN0141"
  - "mitre:analytic:AN0146"
  - "mitre:analytic:AN0147"
  - "mitre:analytic:AN0148"
  - "mitre:analytic:AN0149"
  - "mitre:analytic:AN0152"
  - "mitre:analytic:AN0153"
  - "mitre:analytic:AN0156"
  - "mitre:analytic:AN0165"
  - "mitre:analytic:AN0167"
  - "mitre:analytic:AN0170"
  - "mitre:analytic:AN0172"
  - "mitre:analytic:AN0173"
  - "mitre:analytic:AN0174"
  - "mitre:analytic:AN0175"
  - "mitre:analytic:AN0176"
  - "mitre:analytic:AN0177"
  - "mitre:analytic:AN0178"
  - "mitre:analytic:AN0181"
  - "mitre:analytic:AN0182"
  - "mitre:analytic:AN0183"
  - "mitre:analytic:AN0184"
  - "mitre:analytic:AN0185"
  - "mitre:analytic:AN0188"
  - "mitre:analytic:AN0189"
  - "mitre:analytic:AN0190"
  - "mitre:analytic:AN0191"
  - "mitre:analytic:AN0195"
  - "mitre:analytic:AN0196"
  - "mitre:analytic:AN0198"
  - "mitre:analytic:AN0199"
  - "mitre:analytic:AN0200"
  - "mitre:analytic:AN0204"
  - "mitre:analytic:AN0205"
  - "mitre:analytic:AN0206"
  - "mitre:analytic:AN0207"
  - "mitre:analytic:AN0209"
  - "mitre:analytic:AN0210"
  - "mitre:analytic:AN0211"
  - "mitre:analytic:AN0214"
  - "mitre:analytic:AN0216"
  - "mitre:analytic:AN0218"
  - "mitre:analytic:AN0219"
  - "mitre:analytic:AN0220"
  - "mitre:analytic:AN0221"
  - "mitre:analytic:AN0222"
  - "mitre:analytic:AN0226"
  - "mitre:analytic:AN0227"
  - "mitre:analytic:AN0228"
  - "mitre:analytic:AN0229"
  - "mitre:analytic:AN0230"
  - "mitre:analytic:AN0233"
  - "mitre:analytic:AN0235"
  - "mitre:analytic:AN0236"
  - "mitre:analytic:AN0237"
  - "mitre:analytic:AN0238"
  - "mitre:analytic:AN0239"
  - "mitre:analytic:AN0240"
  - "mitre:analytic:AN0241"
  - "mitre:analytic:AN0242"
  - "mitre:analytic:AN0245"
  - "mitre:analytic:AN0247"
  - "mitre:analytic:AN0250"
  - "mitre:analytic:AN0251"
  - "mitre:analytic:AN0253"
  - "mitre:analytic:AN0254"
  - "mitre:analytic:AN0255"
  - "mitre:analytic:AN0256"
  - "mitre:analytic:AN0258"
  - "mitre:analytic:AN0259"
  - "mitre:analytic:AN0260"
  - "mitre:analytic:AN0261"
  - "mitre:analytic:AN0263"
  - "mitre:analytic:AN0265"
  - "mitre:analytic:AN0272"
  - "mitre:analytic:AN0273"
  - "mitre:analytic:AN0274"
  - "mitre:analytic:AN0275"
  - "mitre:analytic:AN0277"
  - "mitre:analytic:AN0278"
  - "mitre:analytic:AN0279"
  - "mitre:analytic:AN0284"
  - "mitre:analytic:AN0286"
  - "mitre:analytic:AN0288"
  - "mitre:analytic:AN0292"
  - "mitre:analytic:AN0293"
  - "mitre:analytic:AN0294"
  - "mitre:analytic:AN0297"
  - "mitre:analytic:AN0298"
  - "mitre:analytic:AN0299"
  - "mitre:analytic:AN0300"
  - "mitre:analytic:AN0302"
  - "mitre:analytic:AN0303"
  - "mitre:analytic:AN0306"
  - "mitre:analytic:AN0307"
  - "mitre:analytic:AN0311"
  - "mitre:analytic:AN0312"
  - "mitre:analytic:AN0316"
  - "mitre:analytic:AN0317"
  - "mitre:analytic:AN0318"
  - "mitre:analytic:AN0319"
  - "mitre:analytic:AN0320"
  - "mitre:analytic:AN0321"
  - "mitre:analytic:AN0322"
  - "mitre:analytic:AN0323"
  - "mitre:analytic:AN0324"
  - "mitre:analytic:AN0326"
  - "mitre:analytic:AN0327"
  - "mitre:analytic:AN0328"
  - "mitre:analytic:AN0330"
  - "mitre:analytic:AN0331"
  - "mitre:analytic:AN0332"
  - "mitre:analytic:AN0333"
  - "mitre:analytic:AN0334"
  - "mitre:analytic:AN0335"
  - "mitre:analytic:AN0340"
  - "mitre:analytic:AN0341"
  - "mitre:analytic:AN0342"
  - "mitre:analytic:AN0345"
  - "mitre:analytic:AN0346"
  - "mitre:analytic:AN0347"
  - "mitre:analytic:AN0348"
  - "mitre:analytic:AN0349"
  - "mitre:analytic:AN0350"
  - "mitre:analytic:AN0351"
  - "mitre:analytic:AN0355"
  - "mitre:analytic:AN0356"
  - "mitre:analytic:AN0357"
  - "mitre:analytic:AN0358"
  - "mitre:analytic:AN0360"
  - "mitre:analytic:AN0362"
  - "mitre:analytic:AN0363"
  - "mitre:analytic:AN0364"
  - "mitre:analytic:AN0365"
  - "mitre:analytic:AN0367"
  - "mitre:analytic:AN0368"
  - "mitre:analytic:AN0369"
  - "mitre:analytic:AN0372"
  - "mitre:analytic:AN0375"
  - "mitre:analytic:AN0376"
  - "mitre:analytic:AN0377"
  - "mitre:analytic:AN0378"
  - "mitre:analytic:AN0379"
  - "mitre:analytic:AN0380"
  - "mitre:analytic:AN0381"
  - "mitre:analytic:AN0385"
  - "mitre:analytic:AN0388"
  - "mitre:analytic:AN0390"
  - "mitre:analytic:AN0393"
  - "mitre:analytic:AN0394"
  - "mitre:analytic:AN0396"
  - "mitre:analytic:AN0397"
  - "mitre:analytic:AN0398"
  - "mitre:analytic:AN0401"
  - "mitre:analytic:AN0402"
  - "mitre:analytic:AN0406"
  - "mitre:analytic:AN0407"
  - "mitre:analytic:AN0411"
  - "mitre:analytic:AN0412"
  - "mitre:analytic:AN0423"
  - "mitre:analytic:AN0424"
  - "mitre:analytic:AN0425"
  - "mitre:analytic:AN0430"
  - "mitre:analytic:AN0431"
  - "mitre:analytic:AN0432"
  - "mitre:analytic:AN0436"
  - "mitre:analytic:AN0438"
  - "mitre:analytic:AN0441"
  - "mitre:analytic:AN0445"
  - "mitre:analytic:AN0455"
  - "mitre:analytic:AN0456"
  - "mitre:analytic:AN0457"
  - "mitre:analytic:AN0462"
  - "mitre:analytic:AN0463"
  - "mitre:analytic:AN0464"
  - "mitre:analytic:AN0467"
  - "mitre:analytic:AN0468"
  - "mitre:analytic:AN0472"
  - "mitre:analytic:AN0473"
  - "mitre:analytic:AN0474"
  - "mitre:analytic:AN0475"
  - "mitre:analytic:AN0476"
  - "mitre:analytic:AN0478"
  - "mitre:analytic:AN0479"
  - "mitre:analytic:AN0480"
  - "mitre:analytic:AN0488"
  - "mitre:analytic:AN0494"
  - "mitre:analytic:AN0495"
  - "mitre:analytic:AN0498"
  - "mitre:analytic:AN0499"
  - "mitre:analytic:AN0500"
  - "mitre:analytic:AN0502"
  - "mitre:analytic:AN0504"
  - "mitre:analytic:AN0505"
  - "mitre:analytic:AN0506"
  - "mitre:analytic:AN0507"
  - "mitre:analytic:AN0508"
  - "mitre:analytic:AN0509"
  - "mitre:analytic:AN0510"
  - "mitre:analytic:AN0511"
  - "mitre:analytic:AN0512"
  - "mitre:analytic:AN0513"
  - "mitre:analytic:AN0514"
  - "mitre:analytic:AN0515"
  - "mitre:analytic:AN0516"
  - "mitre:analytic:AN0518"
  - "mitre:analytic:AN0531"
  - "mitre:analytic:AN0532"
  - "mitre:analytic:AN0533"
  - "mitre:analytic:AN0535"
  - "mitre:analytic:AN0536"
  - "mitre:analytic:AN0537"
  - "mitre:analytic:AN0538"
  - "mitre:analytic:AN0539"
  - "mitre:analytic:AN0540"
  - "mitre:analytic:AN0541"
  - "mitre:analytic:AN0550"
  - "mitre:analytic:AN0552"
  - "mitre:analytic:AN0558"
  - "mitre:analytic:AN0559"
  - "mitre:analytic:AN0560"
  - "mitre:analytic:AN0561"
  - "mitre:analytic:AN0565"
  - "mitre:analytic:AN0566"
  - "mitre:analytic:AN0567"
  - "mitre:analytic:AN0568"
  - "mitre:analytic:AN0570"
  - "mitre:analytic:AN0571"
  - "mitre:analytic:AN0574"
  - "mitre:analytic:AN0575"
  - "mitre:analytic:AN0576"
  - "mitre:analytic:AN0577"
  - "mitre:analytic:AN0578"
  - "mitre:analytic:AN0579"
  - "mitre:analytic:AN0580"
  - "mitre:analytic:AN0581"
  - "mitre:analytic:AN0584"
  - "mitre:analytic:AN0585"
  - "mitre:analytic:AN0589"
  - "mitre:analytic:AN0590"
  - "mitre:analytic:AN0594"
  - "mitre:analytic:AN0595"
  - "mitre:analytic:AN0599"
  - "mitre:analytic:AN0601"
  - "mitre:analytic:AN0602"
  - "mitre:analytic:AN0603"
  - "mitre:analytic:AN0604"
  - "mitre:analytic:AN0608"
  - "mitre:analytic:AN0609"
  - "mitre:analytic:AN0610"
  - "mitre:analytic:AN0611"
  - "mitre:analytic:AN0613"
  - "mitre:analytic:AN0614"
  - "mitre:analytic:AN0616"
  - "mitre:analytic:AN0618"
  - "mitre:analytic:AN0619"
  - "mitre:analytic:AN0620"
  - "mitre:analytic:AN0622"
  - "mitre:analytic:AN0623"
  - "mitre:analytic:AN0624"
  - "mitre:analytic:AN0625"
  - "mitre:analytic:AN0628"
  - "mitre:analytic:AN0630"
  - "mitre:analytic:AN0631"
  - "mitre:analytic:AN0632"
  - "mitre:analytic:AN0633"
  - "mitre:analytic:AN0634"
  - "mitre:analytic:AN0635"
  - "mitre:analytic:AN0637"
  - "mitre:analytic:AN0638"
  - "mitre:analytic:AN0639"
  - "mitre:analytic:AN0640"
  - "mitre:analytic:AN0641"
  - "mitre:analytic:AN0643"
  - "mitre:analytic:AN0644"
  - "mitre:analytic:AN0645"
  - "mitre:analytic:AN0648"
  - "mitre:analytic:AN0649"
  - "mitre:analytic:AN0650"
  - "mitre:analytic:AN0651"
  - "mitre:analytic:AN0652"
  - "mitre:analytic:AN0653"
  - "mitre:analytic:AN0655"
  - "mitre:analytic:AN0656"
  - "mitre:analytic:AN0657"
  - "mitre:analytic:AN0658"
  - "mitre:analytic:AN0659"
  - "mitre:analytic:AN0662"
  - "mitre:analytic:AN0663"
  - "mitre:analytic:AN0664"
  - "mitre:analytic:AN0676"
  - "mitre:analytic:AN0677"
  - "mitre:analytic:AN0678"
  - "mitre:analytic:AN0682"
  - "mitre:analytic:AN0689"
  - "mitre:analytic:AN0692"
  - "mitre:analytic:AN0693"
  - "mitre:analytic:AN0694"
  - "mitre:analytic:AN0698"
  - "mitre:analytic:AN0699"
  - "mitre:analytic:AN0700"
  - "mitre:analytic:AN0701"
  - "mitre:analytic:AN0705"
  - "mitre:analytic:AN0710"
  - "mitre:analytic:AN0711"
  - "mitre:analytic:AN0713"
  - "mitre:analytic:AN0715"
  - "mitre:analytic:AN0716"
  - "mitre:analytic:AN0724"
  - "mitre:analytic:AN0725"
  - "mitre:analytic:AN0726"
  - "mitre:analytic:AN0728"
  - "mitre:analytic:AN0730"
  - "mitre:analytic:AN0733"
  - "mitre:analytic:AN0734"
  - "mitre:analytic:AN0735"
  - "mitre:analytic:AN0736"
  - "mitre:analytic:AN0738"
  - "mitre:analytic:AN0741"
  - "mitre:analytic:AN0742"
  - "mitre:analytic:AN0743"
  - "mitre:analytic:AN0745"
  - "mitre:analytic:AN0747"
  - "mitre:analytic:AN0749"
  - "mitre:analytic:AN0750"
  - "mitre:analytic:AN0752"
  - "mitre:analytic:AN0755"
  - "mitre:analytic:AN0760"
  - "mitre:analytic:AN0761"
  - "mitre:analytic:AN0764"
  - "mitre:analytic:AN0765"
  - "mitre:analytic:AN0766"
  - "mitre:analytic:AN0767"
  - "mitre:analytic:AN0774"
  - "mitre:analytic:AN0776"
  - "mitre:analytic:AN0778"
  - "mitre:analytic:AN0779"
  - "mitre:analytic:AN0780"
  - "mitre:analytic:AN0781"
  - "mitre:analytic:AN0782"
  - "mitre:analytic:AN0783"
  - "mitre:analytic:AN0784"
  - "mitre:analytic:AN0785"
  - "mitre:analytic:AN0786"
  - "mitre:analytic:AN0787"
  - "mitre:analytic:AN0789"
  - "mitre:analytic:AN0791"
  - "mitre:analytic:AN0797"
  - "mitre:analytic:AN0798"
  - "mitre:analytic:AN0799"
  - "mitre:analytic:AN0800"
  - "mitre:analytic:AN0805"
  - "mitre:analytic:AN0807"
  - "mitre:analytic:AN0812"
  - "mitre:analytic:AN0813"
  - "mitre:analytic:AN0819"
  - "mitre:analytic:AN0820"
  - "mitre:analytic:AN0821"
  - "mitre:analytic:AN0822"
  - "mitre:analytic:AN0828"
  - "mitre:analytic:AN0831"
  - "mitre:analytic:AN0833"
  - "mitre:analytic:AN0834"
  - "mitre:analytic:AN0836"
  - "mitre:analytic:AN0838"
  - "mitre:analytic:AN0839"
  - "mitre:analytic:AN0840"
  - "mitre:analytic:AN0841"
  - "mitre:analytic:AN0842"
  - "mitre:analytic:AN0843"
  - "mitre:analytic:AN0844"
  - "mitre:analytic:AN0846"
  - "mitre:analytic:AN0847"
  - "mitre:analytic:AN0848"
  - "mitre:analytic:AN0849"
  - "mitre:analytic:AN0850"
  - "mitre:analytic:AN0852"
  - "mitre:analytic:AN0854"
  - "mitre:analytic:AN0856"
  - "mitre:analytic:AN0862"
  - "mitre:analytic:AN0863"
  - "mitre:analytic:AN0864"
  - "mitre:analytic:AN0868"
  - "mitre:analytic:AN0869"
  - "mitre:analytic:AN0870"
  - "mitre:analytic:AN0871"
  - "mitre:analytic:AN0872"
  - "mitre:analytic:AN0873"
  - "mitre:analytic:AN0874"
  - "mitre:analytic:AN0875"
  - "mitre:analytic:AN0876"
  - "mitre:analytic:AN0877"
  - "mitre:analytic:AN0880"
  - "mitre:analytic:AN0883"
  - "mitre:analytic:AN0886"
  - "mitre:analytic:AN0887"
  - "mitre:analytic:AN0895"
  - "mitre:analytic:AN0897"
  - "mitre:analytic:AN0903"
  - "mitre:analytic:AN0904"
  - "mitre:analytic:AN0905"
  - "mitre:analytic:AN0909"
  - "mitre:analytic:AN0910"
  - "mitre:analytic:AN0911"
  - "mitre:analytic:AN0913"
  - "mitre:analytic:AN0914"
  - "mitre:analytic:AN0915"
  - "mitre:analytic:AN0919"
  - "mitre:analytic:AN0920"
  - "mitre:analytic:AN0921"
  - "mitre:analytic:AN0922"
  - "mitre:analytic:AN0923"
  - "mitre:analytic:AN0924"
  - "mitre:analytic:AN0925"
  - "mitre:analytic:AN0927"
  - "mitre:analytic:AN0928"
  - "mitre:analytic:AN0929"
  - "mitre:analytic:AN0930"
  - "mitre:analytic:AN0931"
  - "mitre:analytic:AN0932"
  - "mitre:analytic:AN0933"
  - "mitre:analytic:AN0938"
  - "mitre:analytic:AN0939"
  - "mitre:analytic:AN0940"
  - "mitre:analytic:AN0941"
  - "mitre:analytic:AN0942"
  - "mitre:analytic:AN0943"
  - "mitre:analytic:AN0944"
  - "mitre:analytic:AN0945"
  - "mitre:analytic:AN0948"
  - "mitre:analytic:AN0949"
  - "mitre:analytic:AN0950"
  - "mitre:analytic:AN0951"
  - "mitre:analytic:AN0954"
  - "mitre:analytic:AN0962"
  - "mitre:analytic:AN0963"
  - "mitre:analytic:AN0964"
  - "mitre:analytic:AN0965"
  - "mitre:analytic:AN0966"
  - "mitre:analytic:AN0967"
  - "mitre:analytic:AN0968"
  - "mitre:analytic:AN0969"
  - "mitre:analytic:AN0970"
  - "mitre:analytic:AN0971"
  - "mitre:analytic:AN0975"
  - "mitre:analytic:AN0977"
  - "mitre:analytic:AN0980"
  - "mitre:analytic:AN0981"
  - "mitre:analytic:AN0982"
  - "mitre:analytic:AN0983"
  - "mitre:analytic:AN0984"
  - "mitre:analytic:AN0987"
  - "mitre:analytic:AN0988"
  - "mitre:analytic:AN0989"
  - "mitre:analytic:AN0990"
  - "mitre:analytic:AN0992"
  - "mitre:analytic:AN0994"
  - "mitre:analytic:AN0995"
  - "mitre:analytic:AN0997"
  - "mitre:analytic:AN0998"
  - "mitre:analytic:AN0999"
  - "mitre:analytic:AN1012"
  - "mitre:analytic:AN1013"
  - "mitre:analytic:AN1014"
  - "mitre:analytic:AN1015"
  - "mitre:analytic:AN1016"
  - "mitre:analytic:AN1017"
  - "mitre:analytic:AN1018"
  - "mitre:analytic:AN1020"
  - "mitre:analytic:AN1021"
  - "mitre:analytic:AN1022"
  - "mitre:analytic:AN1025"
  - "mitre:analytic:AN1026"
  - "mitre:analytic:AN1027"
  - "mitre:analytic:AN1028"
  - "mitre:analytic:AN1029"
  - "mitre:analytic:AN1030"
  - "mitre:analytic:AN1031"
  - "mitre:analytic:AN1032"
  - "mitre:analytic:AN1033"
  - "mitre:analytic:AN1034"
  - "mitre:analytic:AN1038"
  - "mitre:analytic:AN1039"
  - "mitre:analytic:AN1040"
  - "mitre:analytic:AN1041"
  - "mitre:analytic:AN1042"
  - "mitre:analytic:AN1045"
  - "mitre:analytic:AN1048"
  - "mitre:analytic:AN1049"
  - "mitre:analytic:AN1050"
  - "mitre:analytic:AN1052"
  - "mitre:analytic:AN1056"
  - "mitre:analytic:AN1057"
  - "mitre:analytic:AN1058"
  - "mitre:analytic:AN1059"
  - "mitre:analytic:AN1060"
  - "mitre:analytic:AN1062"
  - "mitre:analytic:AN1064"
  - "mitre:analytic:AN1065"
  - "mitre:analytic:AN1070"
  - "mitre:analytic:AN1071"
  - "mitre:analytic:AN1072"
  - "mitre:analytic:AN1075"
  - "mitre:analytic:AN1076"
  - "mitre:analytic:AN1081"
  - "mitre:analytic:AN1082"
  - "mitre:analytic:AN1085"
  - "mitre:analytic:AN1094"
  - "mitre:analytic:AN1095"
  - "mitre:analytic:AN1096"
  - "mitre:analytic:AN1100"
  - "mitre:analytic:AN1101"
  - "mitre:analytic:AN1102"
  - "mitre:analytic:AN1108"
  - "mitre:analytic:AN1109"
  - "mitre:analytic:AN1110"
  - "mitre:analytic:AN1111"
  - "mitre:analytic:AN1112"
  - "mitre:analytic:AN1113"
  - "mitre:analytic:AN1114"
  - "mitre:analytic:AN1115"
  - "mitre:analytic:AN1116"
  - "mitre:analytic:AN1118"
  - "mitre:analytic:AN1119"
  - "mitre:analytic:AN1120"
  - "mitre:analytic:AN1122"
  - "mitre:analytic:AN1126"
  - "mitre:analytic:AN1133"
  - "mitre:analytic:AN1134"
  - "mitre:analytic:AN1142"
  - "mitre:analytic:AN1144"
  - "mitre:analytic:AN1149"
  - "mitre:analytic:AN1150"
  - "mitre:analytic:AN1153"
  - "mitre:analytic:AN1158"
  - "mitre:analytic:AN1163"
  - "mitre:analytic:AN1164"
  - "mitre:analytic:AN1165"
  - "mitre:analytic:AN1166"
  - "mitre:analytic:AN1167"
  - "mitre:analytic:AN1169"
  - "mitre:analytic:AN1170"
  - "mitre:analytic:AN1174"
  - "mitre:analytic:AN1176"
  - "mitre:analytic:AN1177"
  - "mitre:analytic:AN1178"
  - "mitre:analytic:AN1180"
  - "mitre:analytic:AN1182"
  - "mitre:analytic:AN1185"
  - "mitre:analytic:AN1186"
  - "mitre:analytic:AN1193"
  - "mitre:analytic:AN1195"
  - "mitre:analytic:AN1197"
  - "mitre:analytic:AN1198"
  - "mitre:analytic:AN1199"
  - "mitre:analytic:AN1200"
  - "mitre:analytic:AN1206"
  - "mitre:analytic:AN1207"
  - "mitre:analytic:AN1209"
  - "mitre:analytic:AN1210"
  - "mitre:analytic:AN1211"
  - "mitre:analytic:AN1212"
  - "mitre:analytic:AN1213"
  - "mitre:analytic:AN1215"
  - "mitre:analytic:AN1220"
  - "mitre:analytic:AN1221"
  - "mitre:analytic:AN1223"
  - "mitre:analytic:AN1224"
  - "mitre:analytic:AN1226"
  - "mitre:analytic:AN1229"
  - "mitre:analytic:AN1230"
  - "mitre:analytic:AN1231"
  - "mitre:analytic:AN1234"
  - "mitre:analytic:AN1235"
  - "mitre:analytic:AN1241"
  - "mitre:analytic:AN1244"
  - "mitre:analytic:AN1245"
  - "mitre:analytic:AN1246"
  - "mitre:analytic:AN1248"
  - "mitre:analytic:AN1250"
  - "mitre:analytic:AN1252"
  - "mitre:analytic:AN1253"
  - "mitre:analytic:AN1259"
  - "mitre:analytic:AN1273"
  - "mitre:analytic:AN1280"
  - "mitre:analytic:AN1281"
  - "mitre:analytic:AN1282"
  - "mitre:analytic:AN1288"
  - "mitre:analytic:AN1295"
  - "mitre:analytic:AN1304"
  - "mitre:analytic:AN1305"
  - "mitre:analytic:AN1306"
  - "mitre:analytic:AN1307"
  - "mitre:analytic:AN1308"
  - "mitre:analytic:AN1310"
  - "mitre:analytic:AN1313"
  - "mitre:analytic:AN1314"
  - "mitre:analytic:AN1315"
  - "mitre:analytic:AN1316"
  - "mitre:analytic:AN1319"
  - "mitre:analytic:AN1323"
  - "mitre:analytic:AN1324"
  - "mitre:analytic:AN1325"
  - "mitre:analytic:AN1326"
  - "mitre:analytic:AN1327"
  - "mitre:analytic:AN1331"
  - "mitre:analytic:AN1333"
  - "mitre:analytic:AN1335"
  - "mitre:analytic:AN1351"
  - "mitre:analytic:AN1353"
  - "mitre:analytic:AN1354"
  - "mitre:analytic:AN1355"
  - "mitre:analytic:AN1358"
  - "mitre:analytic:AN1361"
  - "mitre:analytic:AN1363"
  - "mitre:analytic:AN1366"
  - "mitre:analytic:AN1367"
  - "mitre:analytic:AN1368"
  - "mitre:analytic:AN1370"
  - "mitre:analytic:AN1371"
  - "mitre:analytic:AN1375"
  - "mitre:analytic:AN1381"
  - "mitre:analytic:AN1382"
  - "mitre:analytic:AN1383"
  - "mitre:analytic:AN1384"
  - "mitre:analytic:AN1389"
  - "mitre:analytic:AN1390"
  - "mitre:analytic:AN1391"
  - "mitre:analytic:AN1393"
  - "mitre:analytic:AN1394"
  - "mitre:analytic:AN1395"
  - "mitre:analytic:AN1396"
  - "mitre:analytic:AN1397"
  - "mitre:analytic:AN1399"
  - "mitre:analytic:AN1402"
  - "mitre:analytic:AN1407"
  - "mitre:analytic:AN1408"
  - "mitre:analytic:AN1409"
  - "mitre:analytic:AN1410"
  - "mitre:analytic:AN1411"
  - "mitre:analytic:AN1412"
  - "mitre:analytic:AN1413"
  - "mitre:analytic:AN1414"
  - "mitre:analytic:AN1415"
  - "mitre:analytic:AN1417"
  - "mitre:analytic:AN1418"
  - "mitre:analytic:AN1419"
  - "mitre:analytic:AN1420"
  - "mitre:analytic:AN1421"
  - "mitre:analytic:AN1428"
  - "mitre:analytic:AN1429"
  - "mitre:analytic:AN1430"
  - "mitre:analytic:AN1433"
  - "mitre:analytic:AN1434"
  - "mitre:analytic:AN1435"
  - "mitre:analytic:AN1436"
  - "mitre:analytic:AN1438"
  - "mitre:analytic:AN1439"
  - "mitre:analytic:AN1440"
  - "mitre:analytic:AN1441"
  - "mitre:analytic:AN1442"
  - "mitre:analytic:AN1446"
  - "mitre:analytic:AN1447"
  - "mitre:analytic:AN1448"
  - "mitre:analytic:AN1449"
  - "mitre:analytic:AN1450"
  - "mitre:analytic:AN1452"
  - "mitre:analytic:AN1453"
  - "mitre:analytic:AN1458"
  - "mitre:analytic:AN1460"
  - "mitre:analytic:AN1461"
  - "mitre:analytic:AN1462"
  - "mitre:analytic:AN1463"
  - "mitre:analytic:AN1464"
  - "mitre:analytic:AN1465"
  - "mitre:analytic:AN1467"
  - "mitre:analytic:AN1468"
  - "mitre:analytic:AN1472"
  - "mitre:analytic:AN1474"
  - "mitre:analytic:AN1480"
  - "mitre:analytic:AN1481"
  - "mitre:analytic:AN1482"
  - "mitre:analytic:AN1483"
  - "mitre:analytic:AN1484"
  - "mitre:analytic:AN1485"
  - "mitre:analytic:AN1489"
  - "mitre:analytic:AN1490"
  - "mitre:analytic:AN1491"
  - "mitre:analytic:AN1492"
  - "mitre:analytic:AN1495"
  - "mitre:analytic:AN1497"
  - "mitre:analytic:AN1498"
  - "mitre:analytic:AN1501"
  - "mitre:analytic:AN1502"
  - "mitre:analytic:AN1507"
  - "mitre:analytic:AN1508"
  - "mitre:analytic:AN1509"
  - "mitre:analytic:AN1511"
  - "mitre:analytic:AN1513"
  - "mitre:analytic:AN1516"
  - "mitre:analytic:AN1517"
  - "mitre:analytic:AN1518"
  - "mitre:analytic:AN1527"
  - "mitre:analytic:AN1528"
  - "mitre:analytic:AN1529"
  - "mitre:analytic:AN1530"
  - "mitre:analytic:AN1531"
  - "mitre:analytic:AN1534"
  - "mitre:analytic:AN1535"
  - "mitre:analytic:AN1536"
  - "mitre:analytic:AN1538"
  - "mitre:analytic:AN1540"
  - "mitre:analytic:AN1543"
  - "mitre:analytic:AN1544"
  - "mitre:analytic:AN1545"
  - "mitre:analytic:AN1548"
  - "mitre:analytic:AN1549"
  - "mitre:analytic:AN1550"
  - "mitre:analytic:AN1551"
  - "mitre:analytic:AN1552"
  - "mitre:analytic:AN1553"
  - "mitre:analytic:AN1554"
  - "mitre:analytic:AN1555"
  - "mitre:analytic:AN1557"
  - "mitre:analytic:AN1560"
  - "mitre:analytic:AN1561"
  - "mitre:analytic:AN1562"
  - "mitre:analytic:AN1563"
  - "mitre:analytic:AN1564"
  - "mitre:analytic:AN1567"
  - "mitre:analytic:AN1568"
  - "mitre:analytic:AN1571"
  - "mitre:analytic:AN1573"
  - "mitre:analytic:AN1575"
  - "mitre:analytic:AN1583"
  - "mitre:analytic:AN1584"
  - "mitre:analytic:AN1585"
  - "mitre:analytic:AN1588"
  - "mitre:analytic:AN1589"
  - "mitre:analytic:AN1593"
  - "mitre:analytic:AN1595"
  - "mitre:analytic:AN1597"
  - "mitre:analytic:AN1600"
  - "mitre:analytic:AN1601"
  - "mitre:analytic:AN1604"
  - "mitre:analytic:AN1609"
  - "mitre:analytic:AN1610"
  - "mitre:analytic:AN1611"
  - "mitre:analytic:AN1612"
  - "mitre:analytic:AN1613"
  - "mitre:analytic:AN1614"
  - "mitre:analytic:AN1620"
  - "mitre:analytic:AN1621"
  - "mitre:analytic:AN1622"
  - "mitre:analytic:AN1627"
  - "mitre:analytic:AN1631"
  - "mitre:analytic:AN1633"
  - "mitre:analytic:AN1634"
  - "mitre:analytic:AN1635"
  - "mitre:analytic:AN1638"
  - "mitre:analytic:AN1639"
  - "mitre:analytic:AN1641"
  - "mitre:analytic:AN1643"
  - "mitre:analytic:AN2030"
  - "mitre:analytic:AN2031"
  - "mitre:analytic:AN2032"
  - "mitre:analytic:AN2035"
  - "mitre:analytic:AN2038"
  - "mitre:analytic:AN2043"
  - "mitre:analytic:AN2063"
  - "mitre:data_component:DC0032"
related_mitre_ids:
  - "DC0032"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T11:23:30.103481+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/data-components/DC0032"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Process Creation"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.1"
ws_path: "ws/mitre/data-components/DC0032-process-creation.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Refers to the event in which a new process (executable) is initialized by an operating system. This can involve parent-child process relationships, process arguments, and environmental variables. Monitoring process creation is crucial for detecting malicious behaviors, such as execution of unauthorized binaries, scripting abuse, or privilege escalation attempts..

![[ws/mitre/data-components/DC0032-process-creation]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0003-analytic-0003|AN0003 - Detects CLI tools (e.g., mosquitto_pub, nc, python scripts) interacting with pub/sub brokers using unusual topic names, high-frequency publication rates, or obfuscated payloads...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Flow - mqtt.log or AMQP custom log
>     - Mutable Elements
>       - BrokerAllowList - Known-good brokers used by approved apps and daemons
>       - TopicAnomalyScore - Payload length, entropy, or topic name patterns
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0004-analytic-0004|AN0004 - Detects osascript, curl, or custom binaries interacting with XMPP/MQTT brokers in unapproved destinations with encrypted payloads or frequent POST-like requests to broker URIs.]]
>     - Log Sources
>       - macos:unifiedlog - log stream 'eventMessage contains pubsub or broker'
>       - macos:osquery - socket_events
>     - Mutable Elements
>       - AppContextFilter - Applications not known to use pub/sub protocols
>       - URIPathRegex - Custom path patterns to message brokers over HTTPS
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0006-analytic-0006|AN0006 - Adversary uses built-in tools such as 'net user /add /domain' or PowerShell to create a domain user account. The behavior chain includes: (1) suspicious process execution on a d...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4720
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TimeWindow - Detection triggers when Event ID 4720 follows a suspicious process within 2 minutes.
>       - ParentProcessName - Allow filtering of known admin tools vs adversarial misuse (e.g., net.exe, powershell.exe).
>       - UserContext - Filter accounts with domain admin privileges creating new users vs standard helpdesk roles.
>       - HostRole - Restrict to only domain controller hosts to reduce noise from workstations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0014-user-account-creation|User Account Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0031-analytic-0031|AN0031 - Outbound traffic with anomalous payload sizes and patterns from non-networking processes, often observed via packet inspection or connection logs.]]
>     - Log Sources
>       - auditd:SYSCALL - execve network tools
>       - NSM:Flow - TCP session tracking
>     - Mutable Elements
>       - EntropyScore - Adjust based on expected entropy of typical outbound data.
>       - ProcessWhitelist - Exclude known good binaries that generate high network output.
>       - DataRatioThreshold - Minimum ratio of bytes_sent to bytes_received.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0032-analytic-0032|AN0032 - Previously unseen applications generating outbound connections with atypical data flow characteristics, such as excessive data with no return response.]]
>     - Log Sources
>       - macos:unifiedlog - connection attempts
>       - macos:osquery - process_events
>       - NSM:Flow - session behavior
>     - Mutable Elements
>       - ParentProcessCheck - Allow filtering based on parent-child relationship for benign services.
>       - HostWhitelist - Known legitimate C2-like patterns (e.g., Apple telemetry).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0045-analytic-0045|AN0045 - Detects unusual command executions and service modifications that indicate self-patching or disabling of vulnerable services post-compromise. Defenders should monitor for servic...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=5
>     - Mutable Elements
>       - ServiceList - Tunable list of critical or vulnerable services that defenders want to monitor for unexpected disabling.
>       - TimeWindow - Defines correlation window (e.g., 5–15 minutes) between suspicious command execution and subsequent process termination.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0033-process-termination|Process Termination]]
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
>   - [[kb/mitre/analytics/AN0049-analytic-0049|AN0049 - Adversary runs discovery commands such as `ps aux`, `systemctl status`, or `cat /etc/init.d/` to enumerate security software or services. Often occurs alongside privilege escala...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - ExecutableName - Adjust for custom script names or wrappers used in the environment
>       - TimeWindow - Tuning threshold for multiple enumeration commands within short duration
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0050-analytic-0050|AN0050 - Adversary attempts to detect monitoring agents such as Little Snitch, KnockKnock, or other system daemons via process listing (`ps -e`), application folder checks, and system ex...]]
>     - Log Sources
>       - macos:unifiedlog - execution of security-agent detection or enumeration commands
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - ToolNameMatch - Adversary may search for specific software names; defenders can tune based on local deployments
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0061-analytic-0061|AN0061 - Adversary disables or stops critical services (e.g., Exchange, SQL, AV, endpoint monitoring) using native utilities or API calls, often preceding destructive actions (T1485, T14...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4672
>       - WinEventLog:System - EventCode=7036
>       - WinEventLog:Sysmon - EventCode=4
>     - Mutable Elements
>       - TimeWindow - Time span between elevated privilege use and critical service stop
>       - ServiceName - Service names of interest (e.g., MSExchangeIS, SQLSERVERAGENT)
>       - ParentProcess - Upstream process lineage leading to service stop
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0062-analytic-0062|AN0062 - Adversary executes systemctl or service stop targeting high-value services (e.g., mysql, sshd), possibly followed by rm or shred against data stores. Behavioral chain: sudo/su u...]]
>     - Log Sources
>       - auditd:SYSCALL - execve of systemctl or service stop
>       - auditd:SYSCALL - unlink/unlinkat on service binaries or data targets
>       - linux:syslog - service stopped messages
>     - Mutable Elements
>       - TimeWindow - Window between service stop and suspicious file deletion
>       - ExecUser - Username or UID executing service stop command
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>   - [[kb/mitre/analytics/AN0063-analytic-0063|AN0063 - Use of launchctl to stop services or kill critical background processes (e.g., securityd, com.apple.*), typically followed by command-line tools like rm or diskutil. Behavioral...]]
>     - Log Sources
>       - macos:unifiedlog - launchctl disable or bootout calls
>       - auditd:SYSCALL - execve of launchctl or pkill
>     - Mutable Elements
>       - ServiceLabel - Launch daemon label or name targeted by command
>       - LaunchType - Whether the command disables or boots out the service
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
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
>   - [[kb/mitre/analytics/AN0067-analytic-0067|AN0067 - Correlates ELF file execution with high-entropy writable memory segments and self-modifying code patterns.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - mprotect
>     - Mutable Elements
>       - EntropyThreshold - Useful for tuning unpacked sections containing high entropy indicative of compression or encryption.
>       - TimeWindow - Can be tuned to correlate file writes to execution within a set timeframe.
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0068-analytic-0068|AN0068 - Detection of packed Mach-O binaries unpacking into memory and transferring control to dynamically modified code segments.]]
>     - Log Sources
>       - macos:unifiedlog - process::exec
>       - macos:endpointsecurity - ES_EVENT_MMAP
>     - Mutable Elements
>       - SignedBinaryContext - Helps to distinguish between signed/unsigned packed binaries (common in legitimate vs. malicious cases).
>       - UserContext - Can be used to scope to specific users or service accounts targeted in attacks.
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0076-analytic-0076|AN0076 - Detects curl, wget, Python requests, or custom HTTP clients communicating over non-standard ports, with repetitive or beacon-like patterns or POST-heavy behavior to rare domains.]]
>     - Log Sources
>       - NSM:Flow - http.log, conn.log
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - CommandLinePatternMatch - curl or wget in scripts with suspicious domains or silent flags
>       - BeaconIntervalWindow - Fixed-timed HTTP callbacks with 60±5s jitter
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0078-analytic-0078|AN0078 - Detects HTTP or HTTPS communication initiated by shell-based scripts or management daemons, especially those reaching public IPs over ports 80/443 using embedded curl or wget.]]
>     - Log Sources
>       - NSM:Flow - SPAN or port-mirrored HTTP/S
>       - esxi:shell - /root/.ash_history or /etc/init.d/*
>     - Mutable Elements
>       - ShellScriptMatch - Match on commands like `wget https://*`, `curl -s`
>       - ExternalConnectionFilter - Public IPs or external DNS hostnames
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0080-analytic-0080|AN0080 - Processes invoking network-intensive child processes or uploading large data volumes, often from non-standard user or system contexts, with evidence of long-duration TCP/UDP ses...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TimeWindow - Bandwidth anomalies should be assessed over 5-15 min or hourly windows depending on environment size.
>       - DestinationCountry - Some organizations whitelist traffic to countries based on geolocation.
>       - ProcessName - Legitimate processes using high bandwidth (e.g., backup tools) must be excluded.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0081-analytic-0081|AN0081 - User-initiated processes generating sustained outbound traffic over common or non-standard ports, often outside business hours, potentially linked to scanning or proxyjacking. I...]]
>     - Log Sources
>       - auditd:SYSCALL - execve calls with high-frequency or known bandwidth-intensive tools
>       - NSM:Flow - large outbound data flows or long-duration connections
>     - Mutable Elements
>       - ToolPattern - Can be tuned for specific bandwidth abuse tools (e.g., proxychains, 3proxy).
>       - TrafficRateThreshold - Baseline deviation thresholds must be environment-specific.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0082-analytic-0082|AN0082 - Suspicious long-lived or high-throughput connections by non-Apple signed apps or processes not commonly associated with network uploads. Detect background processes using open s...]]
>     - Log Sources
>       - macos:unifiedlog - process + network metrics correlation for bandwidth saturation
>       - macos:unifiedlog - exec or spawn calls to proxy tools or torrent clients
>     - Mutable Elements
>       - ProcessSignedStatus - Non-signed or non-Apple signed binaries can raise confidence levels.
>       - DataRateThreshold - Observed data rate per process over time (e.g., MB/s).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0083-analytic-0083|AN0083 - Containerized apps or sidecar containers generating excessive outbound traffic or being leveraged for proxy networks. Includes sudden increases in network interface stats, espec...]]
>     - Log Sources
>       - containers:osquery - bandwidth-intensive command execution from within a container namespace
>       - docker:stats - unusual network TX/RX byte deltas
>     - Mutable Elements
>       - ContainerBaselineNetworkUsage - Baseline per container must be defined by app purpose and normal traffic.
>       - ImageName - Certain image names or registries may be prone to abuse (e.g., public image hosting mining or proxyware).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0097-analytic-0097|AN0097 - Monitors execution of ps, top, or launchctl with unusual parent processes or from terminal scripts. Also detects AppleScript-based process listing or `system_profiler SPApplicat...]]
>     - Log Sources
>       - macos:unifiedlog - process launch
>       - macos:osquery - Process Context
>     - Mutable Elements
>       - ParentApp - Tunable to detect discovery from non-UI tools or script-based execution (osascript, zsh, cron)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>   - [[kb/mitre/analytics/AN0100-analytic-0100|AN0100 - Suspicious processes initiating encrypted HTTPS connections to common web service domains, followed by abnormal data upload behavior or automated posting behavior indicative of...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>       - etw:Microsoft-Windows-WinINet - HTTPS Inspection
>     - Mutable Elements
>       - TimeWindow - Timeframe for evaluating multiple network connections tied to the same process
>       - DomainPattern - Regex or string patterns used to identify common Web service infrastructure (e.g., *.googleapis.com)
>       - PayloadSizeThreshold - Minimum data upload size before flagging anomaly
>       - ProcessNameExclusionList - Known benign updaters or service processes to reduce false positives
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0101-analytic-0101|AN0101 - Non-interactive system processes making encrypted HTTPS connections to well-known web services followed by high outbound traffic volume or scripted upload patterns.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Flow - conn.log
>       - NSM:Flow - ssl.log
>     - Mutable Elements
>       - UploadDirectionality - Bias detection toward sessions with larger upload vs download volume
>       - HostnameRegexList - List of known public Web services used for dead drops or C2 (e.g., GitHub, Twitter)
>       - ScriptParentName - Shell interpreter or automated job parent used for filtering (e.g., /usr/bin/python)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0102-analytic-0102|AN0102 - Scripting engines (e.g., osascript, Python) initiating HTTPS requests to social media or content-sharing platforms, paired with automated response handling indicative of two-way...]]
>     - Log Sources
>       - macos:unifiedlog - log stream --info --predicate 'subsystem == "com.apple.cfprefsd"'
>       - NSM:Connections - web domain alerts
>     - Mutable Elements
>       - ScriptEngineList - Scripting interpreters to monitor for unusual HTTP traffic (e.g., osascript, ruby, bash)
>       - SocialMediaDomainPatterns - Patterns or domains used for C2 dead drops and responses (e.g., pastebin.com, twitter.com)
>       - BurstConnectionRate - Threshold for number of short-lived HTTPS connections in a short window
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0109-analytic-0109|AN0109 - Correlate high-frequency or anomalous DNS query activity with processes that do not normally generate network requests (e.g., Office apps, system utilities). Detect pseudo-rando...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - EntropyThreshold - Adjust based on environment to differentiate DGAs from legitimate CDNs
>       - TimeWindow - Interval for correlating bursts of DNS queries from the same process
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0111-analytic-0111|AN0111 - Inspect unified logs for anomalous DNS resolutions triggered by non-network applications. Flag repeated connections to newly registered or algorithmically generated domains. Cor...]]
>     - Log Sources
>       - macos:unifiedlog - DNS query with pseudo-random subdomain patterns
>       - macos:unifiedlog - Unexpected applications generating outbound DNS queries
>     - Mutable Elements
>       - NewDomainThreshold - Age of domain registration considered suspicious (e.g., < 30 days)
>       - DNSQueryVolume - Number of queries per process per time window
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0114-analytic-0114|AN0114 - Detects removal of persistence artifacts such as crontab entries, systemd service units, and malicious user accounts through commands like `crontab -r`, `rm /etc/systemd/system/...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - file deletion
>     - Mutable Elements
>       - ServicePathMatch - Targets suspicious or orphaned unit files in /etc/systemd/system/
>       - CronUserScope - Focus on crontab activity from root or uncommon users
>       - UserDeletionActivity - Looks for userdel or passwd deletion
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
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
>   - [[kb/mitre/analytics/AN0119-analytic-0119|AN0119 - Unusual process or API usage attempting to query system locale, timezone, or keyboard layout (e.g., calls to GetLocaleInfoW, GetTimeZoneInformation). Detection can be enhanced b...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - etw:Microsoft-Windows-Kernel-Base - GetLocaleInfoW, GetTimeZoneInformation API calls
>     - Mutable Elements
>       - ParentProcessAllowList - Defines trusted processes expected to call locale APIs. Deviations may indicate adversarial activity.
>       - TimeWindow - Specifies correlation window for API calls and suspicious process execution (e.g., 2m).
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0120-analytic-0120|AN0120 - Detection of commands accessing locale, timezone, or language settings such as 'locale', 'timedatectl', or parsing /etc/timezone. Anomalous execution by unusual users or automat...]]
>     - Log Sources
>       - auditd:SYSCALL - execve calls to locale, timedatectl, or cat /etc/timezone
>       - linux:Sysmon - EventCode=1
>     - Mutable Elements
>       - UserContext - Unexpected users running location discovery commands may indicate malicious behavior.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0121-analytic-0121|AN0121 - Detection of system calls or commands accessing system locale (e.g., 'defaults read -g AppleLocale', 'systemsetup -gettimezone'). Correlate with unusual parent processes or exec...]]
>     - Log Sources
>       - macos:unifiedlog - defaults read -g AppleLocale, systemsetup -gettimezone
>       - macos:osquery - execve
>     - Mutable Elements
>       - ExecutionPath - Restrict known binaries allowed to query system locale on macOS.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0128-analytic-0128|AN0128 - Execution of commands to enumerate virtualization-related files or processes (e.g., '/sys/class/dmi/id/product_name', dmesg, lscpu, lspci), or querying hypervisor interfaces pri...]]
>     - Log Sources
>       - auditd:SYSCALL - execve or syscall invoking vm artifact check commands (e.g., dmidecode, lspci, dmesg)
>       - auditd:SYSCALL - sleep function usage or loops (nanosleep, usleep) in scripts
>     - Mutable Elements
>       - TimeWindow - Duration between VM discovery commands and payload execution
>       - CommandArtifactMatchList - Command-line regex patterns indicative of sandbox evasion (e.g., grep QEMU, strings vmware)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0146-analytic-0146|AN0146 - Flags unexpected user applications initiating long-lived HTTP(S) sessions with irregular traffic patterns.]]
>     - Log Sources
>       - macos:unifiedlog - network flow
>       - macos:unifiedlog - process
>     - Mutable Elements
>       - SessionDuration - Session length that exceeds average per-user expectations
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0147-analytic-0147|AN0147 - Sequence of internal email sent from a recently compromised user account (preceded by abnormal logon or device activity), with attachments or links leading to execution or crede...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Security - EventCode=4625
>       - WinEventLog:Security - EventCode=4672
>       - m365:unified - SendOnBehalf, MessageSend, ClickThrough, MailItemsAccessed
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TimeWindow - Expected time between internal email and link execution or file dropper
>       - UserContext - Baseline logon locations and device usage for sender accounts
>       - AttachmentEntropyThreshold - Entropy value over which attachment is considered suspicious
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0148-analytic-0148|AN0148 - Delivery of suspicious internal communication (e.g., Thunderbird, Evolution) using compromised internal accounts. Sequence of: unexpected user activity + mail transfer logs + do...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - Application:Mail - smtpd$.*$: .*from=[.*@internaldomain.com](mailto:.*@internaldomain.com) to=[.*@internaldomain.com](mailto:.*@internaldomain.com)
>       - linux:syslog - curl|wget|python .*http
>     - Mutable Elements
>       - SubjectLineAnomaly - Deviation from typical internal email subjects
>       - AttachmentType - Executable types allowed or flagged by mail relay
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0149-analytic-0149|AN0149 - Abnormal Apple Mail use, including internal email relays followed by file execution or script events (e.g., attachments launched via Preview, terminal triggered from Mail.app)]]
>     - Log Sources
>       - macos:unifiedlog - com.apple.mail.* exec.*
>       - macos:unifiedlog - curl|osascript.*open location
>     - Mutable Elements
>       - ExecutionChainDepth - Number of child processes stemming from Mail.app
>       - MailScriptFlag - Toggle on scripting detection within mail context
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0152-analytic-0152|AN0152 - Detection of adversary attempts to enumerate Group Policy settings through suspicious command execution (gpresult), PowerShell enumeration (Get-DomainGPO, Get-DomainGPOLocalGrou...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4661
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - NSM:Flow - query: High-volume LDAP traffic with filters targeting groupPolicyContainer attributes
>     - Mutable Elements
>       - TimeWindow - Defines the correlation window to link suspicious PowerShell activity, gpresult execution, and LDAP enumeration.
>       - UserContext - Identifies accounts expected to perform GPO enumeration (administrators vs. standard users).
>       - CommandLinePatterns - Patterns for detecting suspicious gpresult or PowerShell cmdlets; tunable to reduce noise in environments where these tools are common.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0071-active-directory-object-access|Active Directory Object Access]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0172-analytic-0172|AN0172 - Detects Python execution via python.exe or py.exe with anomalous parent lineage (e.g., Office macros, LOLBAS), execution from unusual directories, or chained network/PowerShell/...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - EDR:hunting - Advanced Hunting: DeviceProcessEvents + DeviceNetworkEvents
>     - Mutable Elements
>       - ParentProcess - Non-standard processes spawning python.exe (e.g., winword.exe, mshta.exe).
>       - ScriptPath - Execution of .py from temp directories or user profile paths.
>       - TimeWindow - Execution outside maintenance or patch windows.
>       - UserContext - Execution by low-privileged or service accounts.
>       - ChildProcess - Python spawning suspicious binaries or scripts (e.g., PowerShell, certutil).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0175-analytic-0175|AN0175 - Detects Python script or interpreter execution on ESXi hosts via embedded BusyBox shells, nested installations, or dropped files via SSH or datastore mount. Flags unusual script...]]
>     - Log Sources
>       - esxi:vobd - /var/log/vobd.log
>       - esxi:hostd - /var/log/hostd.log
>     - Mutable Elements
>       - ExecutionSource - Script loaded from mounted datastore, SSH upload, or dropped via guest-to-host tools.
>       - HostUser - Python launched under root or unknown user.
>       - InstallPath - Custom Python binaries or packages in non-default paths (/tmp/python/bin/python3).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0177-analytic-0177|AN0177 - Defenders may detect abuse of container administration commands by observing anomalous use of management utilities (`docker exec`, `kubectl exec`, or API calls to kubelet) corre...]]
>     - Log Sources
>       - docker:daemon - docker exec or docker run with unexpected command/entrypoint
>       - kubernetes:apiserver - kubectl exec or kubelet API calls targeting running pods
>     - Mutable Elements
>       - AuthorizedAdminUsers - Expected admin accounts allowed to use exec commands; anomalies outside this list indicate possible abuse.
>       - ExecFrequencyThreshold - Defines how often `docker exec` or `kubectl exec` is normally observed; sudden spikes may indicate adversary behavior.
>       - SourceIPRange - Expected IP ranges for management actions (e.g., cluster control plane). Requests from external/unexpected ranges may indicate compromise.
>       - NamespaceScope - Defines which namespaces typically allow exec operations; anomalous activity outside these may indicate lateral movement.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0181-analytic-0181|AN0181 - Execution of processes using nohup or shell redirection to ignore SIGHUP and continue running after session termination. Defender perspective: correlation between commands inclu...]]
>     - Log Sources
>       - auditd:SYSCALL - execve call including 'nohup' or trailing '&'
>       - auditd:SYSCALL - process persists beyond parent shell termination
>     - Mutable Elements
>       - IgnoredSignals - Specific signals to monitor (e.g., SIGHUP, SIGINT) depending on environment baseline.
>       - ProcessLifetimeThreshold - Duration a process continues running after session logout, adjustable to reduce noise from benign long-lived jobs.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0182-analytic-0182|AN0182 - PowerShell or script execution with parameters that suppress errors or ignore user interrupts, such as `-ErrorAction SilentlyContinue`. Defender perspective: detecting discrepan...]]
>     - Log Sources
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - MonitoredCmdlets - List of PowerShell cmdlets where suppressed error handling is suspicious (e.g., Invoke-Expression, Invoke-WebRequest).
>       - ErrorActionThreshold - Frequency of suppressed error actions within time window that should trigger detection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0183-analytic-0183|AN0183 - Use of nohup, disown, or AppleScript constructs to suppress process interrupts. Defender perspective: commands containing nohup or hidden background tasks (`osascript` with pers...]]
>     - Log Sources
>       - macos:unifiedlog - nohup, disown, or osascript execution patterns
>       - macos:unifiedlog - background process persists beyond user logout
>     - Mutable Elements
>       - WatchedShells - Shells or interpreters where nohup/disown usage is suspicious, configurable to environment.
>       - PersistenceCorrelationWindow - Time window to correlate process continuation after logout with suspicious commands.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0189-analytic-0189|AN0189 - Monitor for malicious payload delivery through phishing where attachments or URLs in email clients (e.g., Thunderbird, mutt) result in unusual file creation or outbound network...]]
>     - Log Sources
>       - Application:Mail - Inbound messages with anomalous headers, spoofed SPF/DKIM failures
>       - auditd:SYSCALL - execve: Execution of scripts or binaries sourced from mail directories (/var/mail, ~/Maildir)
>     - Mutable Elements
>       - MonitoredMailPaths - System or user directories where emails/attachments are stored.
>       - AttachmentHashBaseline - Known good hashes for common business document templates.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0190-analytic-0190|AN0190 - Detection of phishing through anomalous Mail app activity, such as attachments saved to disk and immediately executed, or Safari/Preview launching URLs and files linked from ema...]]
>     - Log Sources
>       - macos:unifiedlog - Inbound email activity with suspicious domains or mismatched sender information
>       - macos:unifiedlog - Preview.app, Safari.app, or Mail.app spawning new processes outside normal patterns
>     - Mutable Elements
>       - SuspiciousDomains - List of domains known for phishing activity or suspicious sender infrastructure.
>       - ExecutionDelayWindow - Time threshold between file save and execution considered suspicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0191-analytic-0191|AN0191 - Phishing via Office documents containing embedded macros or links that spawn processes. Detection relies on correlating Office application logs with suspicious child process exe...]]
>     - Log Sources
>       - m365:unified - FileAccessed: Access of email attachments by Office applications
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - ParentProcessList - Parent processes expected to execute child processes (e.g., Office apps).
>       - MacroExecutionThreshold - Threshold for number of macros executed before raising alerts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0198-analytic-0198|AN0198 - Detects remote write activity across cloud VMs or object storage buckets within the same region/account that correlate with data aggregation across hosts.]]
>     - Log Sources
>       - AWS:CloudTrail - GetObject, CopyObject
>       - AWS:VPCFlowLogs - Traffic between instances
>       - esxi:hostd - process execution across cloud VM
>     - Mutable Elements
>       - BucketNamePatterns - Destination naming convention used for staging (e.g., temp-store)
>       - IAMContext - IAM role or user performing multi-host write ops
>       - TransferWindow - Burst of high-volume inter-VM transfers indicating staging
>     - Data Components
>       - [[kb/mitre/data-components/DC0025-cloud-storage-access|Cloud Storage Access]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0204-analytic-0204|AN0204 - Anomalous process (e.g., `rundll32`, `svchost`, `cmd`) initiates connections to internal peer hosts not seen in typical communication baselines, used to proxy or forward traffic...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>       - Windows Firewall Log - SMB over high port
>     - Mutable Elements
>       - InternalConnectionPattern - Tune based on known host-to-host communications that are rare (e.g., workstation-to-workstation).
>       - DestinationPort - Focus on unusual internal traffic on ports like 1080, 8080, 4444, or SMB over non-standard ports.
>       - TimeWindow - Correlate unusual traffic bursts with new process execution.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0205-analytic-0205|AN0205 - `socat`, `ssh`, `iptables`, or `ncat` invoked from user space or cron jobs to create port forwarding, reverse shells, or inter-host tunnels between compromised Linux systems. Be...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Connections - Internal connection logging
>       - NSM:Flow - conn.log
>     - Mutable Elements
>       - UserContext - Alert on unexpected users executing inter-host relay tools (e.g., `www-data`, `backup`).
>       - PortRange - Adjust to watch for commonly misused internal TCP/UDP ports.
>       - ProcessPattern - Shell pipelines or wrapped invocations like `bash -c 'socat ...'`
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0206-analytic-0206|AN0206 - Execution of AppleScript or Automator services launching `ssh -L`, `socat`, or `launchctl` items that dynamically reroute traffic from one Mac endpoint to another. LaunchAgents...]]
>     - Log Sources
>       - macos:unifiedlog - None
>       - NSM:Flow - pf firewall logs
>       - macos:osquery - Process Events and Launch Daemons
>     - Mutable Elements
>       - LaunchAgentPath - Directory where proxying LaunchDaemons may be dropped, e.g., `/Library/LaunchDaemons/`.
>       - PortBindings - Dynamic port forwards often use ephemeral or non-standard service ports.
>       - AppleScriptUsage - May trigger on less common scripting interfaces for traffic redirection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0207-analytic-0207|AN0207 - ESXi shell execution of tools/scripts (`nc`, `socat`, `perl`) relaying network traffic to other internal hosts, especially when initiated by unauthorized users or VMs.]]
>     - Log Sources
>       - esxi:shell - /var/log/shell.log
>       - esxi:vmkernel - /var/log/vmkernel.log
>       - NSM:Flow - conn.log
>     - Mutable Elements
>       - CLICommandPattern - Watch for chained shell commands building local-to-local connections.
>       - VMInitiator - Correlate to which VM initiated the traffic tunnel; unexpected VM behavior may be suspicious.
>       - ConnectionDirectionality - Unusual east-west communication patterns among VMs.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0214-analytic-0214|AN0214 - AppleScript or system calls to activate WiFi/Bluetooth interfaces (`networksetup`, `blueutil`), followed by exfiltration via AirDrop, cloud sync, or network socket.]]
>     - Log Sources
>       - macos:unifiedlog - None
>       - macos:osquery - process_events
>       - macos:osquery - interface_details 
>     - Mutable Elements
>       - Protocol - Protocol used for exfil (e.g., AirDrop, mDNS, Apple File Service).
>       - InterfaceActivityWindow - Time period between interface activation and transfer.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0216-analytic-0216|AN0216 - Detection of anomalous RDP or remote service session activity where a logon session is hijacked rather than newly created. Indicators include mismatched user credentials vs. act...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - ExpectedUserSessionMap - Mapping of users to hosts they are expected to access; deviations indicate possible hijacking.
>       - TimeWindow - Threshold for detecting rapid pivoting via hijacked sessions.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0218-analytic-0218|AN0218 - Detection of hijacked VNC or SSH sessions on macOS where adversaries take over an existing session rather than authenticating directly. Indicators include process execution from...]]
>     - Log Sources
>       - macos:unifiedlog - Authentication inconsistencies where commands are executed without corresponding login events
>       - macos:unifiedlog - Execution of processes linked to hijacked sessions (e.g., anomalous parent-child process lineage)
>       - NSM:Flow - Suspicious long-lived or reattached remote desktop sessions from unexpected IPs
>     - Mutable Elements
>       - SessionIdleThreshold - Time threshold for inactive sessions flagged as suspicious when commands suddenly resume.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0220-analytic-0220|AN0220 - Adversary exploits Apache/Nginx/app servers. Chain: (1) suspicious requests in access logs → (2) spike of 5xx or WAF blocks → (3) web server or interpreter (apache2/nginx/php-fp...]]
>     - Log Sources
>       - ApplicationLog:WebServer - /var/log/httpd/access_log, /var/log/apache2/access.log, /var/log/nginx/access.log with exploit indicators and burst errors
>       - auditd:SYSCALL - execve
>       - NSM:Flow - HTTP payloads with SQLi/LFI/JNDI/deserialization indicators
>     - Mutable Elements
>       - WebProcList - server/interpreter names to watch (apache2, httpd, nginx, php-fpm, uwsgi, gunicorn, node).
>       - ChildToolList - post-exploitation binaries (sh, bash, curl, wget, python, perl, socat, nc).
>       - BurstThreshold - Rate of errors/requests per src_ip/uri to flag reconnaissance/exploit spray.
>       - TimeWindow - Exec/network correlation window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0221-analytic-0221|AN0221 - Adversary targets macOS-hosted public services (e.g., nginx, node). Chain: suspicious inbound request → service crash/5xx → service spawns shell or writes file → new outbound co...]]
>     - Log Sources
>       - macos:unifiedlog - App/web server logs ingested via unified logging or filebeat (nginx/apache/node).
>       - macos:unifiedlog - exec events where web process starts a shell/tooling
>       - NSM:Flow - outbound egress from web host after suspicious request
>     - Mutable Elements
>       - ServiceList - Names/paths of public daemons on macOS (httpd, nginx, node, java).
>       - TimeWindow - Correlation window for request → exec → egress.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0222-analytic-0222|AN0222 - Adversary exploits containerized app via ingress or service. Chain: (1) suspicious request in ingress/app logs → (2) container process spawns a shell/exec/sidecar (kubectl exec/...]]
>     - Log Sources
>       - ApplicationLog:Ingress - Kubernetes NGINX/Envoy ingress controller logs with anomalous payloads and 5xx spikes
>       - docker:events - Docker/Kubernetes audit of exec/attach (kubectl exec) or unexpected child processes inside container
>       - NSM:Flow - Requests towards cloud metadata or command & control from pod IPs
>     - Mutable Elements
>       - IngressNamespaces - Namespaces that are Internet-facing.
>       - MetadataEndpoints - Cloud metadata IPs/hostnames for exfil of credentials.
>       - TimeWindow - Join period between ingress request and pod exec/egress.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0227-analytic-0227|AN0227 - Execution of trusted system binaries (e.g., `split`, `tee`, `bash`, `env`) used in uncommon sequences or chained behaviors to execute malicious payloads or perform actions incon...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - connect
>     - Mutable Elements
>       - TrustedBinaryList - Binaries like `split`, `tee`, `env`, `awk`, `gzip`, often used in benign scripts
>       - AnomalyScore - Outlier model for process tree and command arguments
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0228-analytic-0228|AN0228 - Use of system binaries such as `osascript`, `bash`, or `curl` to download or execute unsigned code or files in conjunction with application proxying.]]
>     - Log Sources
>       - macos:unifiedlog - exec of osascript, bash, curl with suspicious parameters
>       - macos:osquery - execution of trusted tools interacting with external endpoints
>     - Mutable Elements
>       - TrustedUtilityList - macOS binary whitelist including `/usr/bin/osascript`, `/bin/bash`, `/usr/bin/curl`
>       - SignedToUnsignedTransition - Used to detect proxy execution from signed binary to unsigned payload
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0233-analytic-0233|AN0233 - Execution of container orchestration commands (e.g., `docker exec`, `kubectl exec`) or API-driven interactions with running containers from unauthorized hosts or non-standard us...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of container management CLIs (docker, crictl, kubectl) or interpreted shells (sh, bash, python) within container context
>       - docker:events - exec_create: docker exec events targeting running containers from non-CI sources
>       - kubernetes:apiserver - create/exec: Kubernetes API calls to exec into containers or create pods from curl, kubectl, or SDK clients
>       - AWS:CloudTrail - CreatePod: Programmatic creation of new pod resources using container images not seen before in the environment
>       - kubernetes:audit - Shell process (e.g., /bin/sh, /bin/bash) spawned in a container without an interactive session attached (i.e., automation anomaly)
>     - Mutable Elements
>       - AuthorizedUserAgents - List of CI/CD pipeline runners, SRE tools, or cluster mgmt agents allowed to invoke API/CLI commands in containers.
>       - NewImageThreshold - Threshold for alerting on unseen container images pulled and executed. Adjust to reduce noise from frequent deploys.
>       - TimeWindow - Temporal window to correlate container exec with shell spawn and network activity (default: 2 minutes).
>       - InteractiveSessionExpectation - Set whether shell spawns without TTY or PTY should be flagged — based on org deployment model.
>     - Data Components
>       - [[kb/mitre/data-components/DC0019-pod-creation|Pod Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0072-container-creation|Container Creation]]
>       - [[kb/mitre/data-components/DC0077-container-start|Container Start]]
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
>   - [[kb/mitre/analytics/AN0238-analytic-0238|AN0238 - Detection of suspicious use of shell utilities or scripts that decode or decrypt a payload and execute it without writing to disk.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - UserContext - Normal usage of `base64`, `openssl`, or `gpg` varies by user/role.
>       - ProcessLineage - Parent-child process chains may differ across deployments.
>       - TimeWindow - Time between decode and execution is implementation-specific.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0239-analytic-0239|AN0239 - Detection of encoded payloads being decoded and executed in-memory using scripting tools or third-party decoders.]]
>     - Log Sources
>       - macos:unifiedlog - log stream
>       - macos:endpointsecurity - es_event_exec
>       - macos:unifiedlog - memory mapping
>     - Mutable Elements
>       - ScriptContent - Encoded payload content varies across adversaries.
>       - ExecutionChain - Sequence of tools or scripts executed can differ.
>       - UserContext - May depend on whether user is admin, daemon, or system account.
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0254-analytic-0254|AN0254 - Adversary launches built-in system tools (e.g., whoami, query user, net user) or scripts that enumerate user account information via local execution or remote API queries (e.g.,...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - ParentProcessContext - Identify if enumeration originates from non-interactive shell or system service
>       - TimeWindow - Tune temporal grouping of enumeration + lateral movement attempts
>       - UserContext - Flag unexpected users issuing enumeration commands (e.g., service accounts)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0255-analytic-0255|AN0255 - Adversary runs commands like `whoami`, `id`, `w`, or `cat /etc/passwd` from non-interactive or scripting contexts to enumerate system user details.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - CommandLineRegex - Tune detection based on argument presence (e.g., `cat /etc/passwd` vs. `cat` alone)
>       - ShellContext - Identify if command issued via cron, systemd, or reverse shell
>       - AccessFrequency - Define how often user/account commands are expected on endpoint
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0256-analytic-0256|AN0256 - Adversary uses `dscl`, `who`, or environment variables like `$USER` to identify accounts or sessions via Terminal or malicious LaunchAgents.]]
>     - Log Sources
>       - macos:unifiedlog - subsystem:com.apple.Terminal
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>     - Mutable Elements
>       - LaunchAgentPersistence - Correlate dscl usage with known persistence vectors
>       - CommandExecutionPath - Distinguish between user-initiated terminal vs. script execution
>       - UsernameEnumerationPattern - Regex-based pattern tuning for `dscl . -list /Users` + grep filters
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0265-analytic-0265|AN0265 - Account attribute changes (e.g., password set, group membership, servicePrincipalName, logon hours) correlated with unusual process lineage or timing, indicating privilege escal...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4738, 4728, 4670
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TimeWindow - Time between suspicious process and account change (e.g., 5m).
>       - HighPrivilegeGroupList - Customize group list (e.g., Domain Admins, Enterprise Admins) to monitor.
>       - SubjectTargetMismatch - Flag if account modifier != modified user (potential hijack).
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0272-analytic-0272|AN0272 - Scripted or binary usage of X11 utilities (e.g., xdotool, wmctrl) or direct /proc/*/window mappings to discover open GUI windows and active desktops.]]
>     - Log Sources
>       - auditd:EXECVE - execve
>       - linus:syslog - None
>     - Mutable Elements
>       - ExecutableName - Common window management utilities can be tuned to reduce noise (e.g., xprop, xwininfo).
>       - DisplayContext - Restrict detection to processes executing under graphical sessions (e.g., DISPLAY=:0).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0273-analytic-0273|AN0273 - Processes that utilize AppleScript, `CGWindowListCopyWindowInfo`, or `NSRunningApplication` APIs to list active application windows and foreground processes.]]
>     - Log Sources
>       - macos:unifiedlog - None
>       - macos:osquery - process_events
>     - Mutable Elements
>       - AppleScriptTarget - Tunable to ignore benign scripting like automation by known apps.
>       - ParentProcess - Useful to suppress expected automation processes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0274-analytic-0274|AN0274 - Behavioral chain: (1) An actor creates or modifies a BITS job via bitsadmin.exe, PowerShell BITS cmdlets, or COM; (2) the job performs HTTP(S)/SMB network transfers while the ow...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:System - EventCode=7036
>     - Mutable Elements
>       - TimeWindow - Correlation window linking job creation, transfer, and notify execution (e.g., 30m–24h depending on environment and BITS retry behavior).
>       - ExpectedUpdateHosts - Allow-list of corporate update/CDN endpoints that legitimately use BITS (WSUS, MEMCM, vendor updaters).
>       - SuspiciousCliSwitches - BITSAdmin flags of interest (/transfer, /addfile, /SetNotifyCmdLine, /resume, /setcustomheaders, /setminretrydelay).
>       - NotifyCmdBlockList - Known risky binaries or folders (e.g., %TEMP%\*.exe, powershell.exe, cmd.exe) used as BITS notify commands.
>       - UserContext - Scope by interactive users, service accounts, or high-value targets (admins/servers) to reduce benign noise.
>       - ExternalNetCIDRs - Definition of external/non-corp destinations for network correlation.
>       - JobLifetimeThreshold - Maximum age or retry count for benign jobs before flagging persistence (e.g., >3 days or retry>20).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0286-analytic-0286|AN0286 - Detects network share disconnection attempts using command-line tools like `net use /delete`, PowerShell `Remove-SmbMapping`, and correlation with process lineage and SMB sessio...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - NSM:Flow - SMB2_LOGOFF/SMB_TREE_DISCONNECT
>     - Mutable Elements
>       - TimeWindow - Adjustable window to correlate CLI disconnection command with SMB session teardown (e.g., 5 mins)
>       - UserContext - Used to filter on non-interactive users or highly privileged accounts
>       - ProcessCommandLineRegex - Patterns to match `net use \\host\share /delete`, `Remove-SmbMapping`, or suspicious batched disconnections
>       - NetworkShareNamePattern - Tunable list of shares likely targeted (e.g., ADMIN$, C$, IPC$)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0288-analytic-0288|AN0288 - Detects modification of PAM configuration files, unauthorized new PAM modules, and suspicious process execution accessing PAM-related binaries. Correlates file modification even...]]
>     - Log Sources
>       - auditd:SYSCALL - open, write
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - WatchedPaths - Critical PAM directories and configuration files monitored for modification.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0294-analytic-0294|AN0294 - Unsigned or scripting-based processes invoking password cracking binaries or accessing hashed credential artifacts post-login]]
>     - Log Sources
>       - macos:unifiedlog - process and file events via log stream
>     - Mutable Elements
>       - UnsignedBinaryPath - Path to untrusted binaries launched by user
>       - UserPrivilegeLevel - Helps distinguish between system and user-launched activity
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0298-analytic-0298|AN0298 - Correlation of inbound emails with embedded links followed by user-driven browser navigation to suspicious or obfuscated domains. Detection chain includes malicious URL in email...]]
>     - Log Sources
>       - m365:unified - Send/Receive: Inbound emails containing embedded or shortened URLs
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - SuspiciousTLDs - List of monitored top-level domains commonly abused in phishing (e.g., .xyz, .top, .tk).
>       - URLShortenerDomains - Domains like bit.ly, tinyurl.com flagged for deeper expansion/inspection.
>       - ClickToExecutionWindow - Time threshold between URL click and suspicious process execution.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0299-analytic-0299|AN0299 - Detection of spearphishing links through mail logs and browser activity. Behavior includes email with suspicious URLs → user click recorded in mail/web proxy logs → shell or int...]]
>     - Log Sources
>       - Application:Mail - Inbound emails containing hyperlinks from suspicious sources
>       - auditd:SYSCALL - execve: Execution of scripts or binaries spawned from browser processes
>       - NSM:Flow - Outbound requests to domains not previously resolved or associated with phishing campaigns
>     - Mutable Elements
>       - MonitoredBrowsers - List of browser processes to monitor (e.g., firefox, chrome, chromium).
>       - PhishingIndicators - Custom regex patterns for detecting obfuscated or IDN homograph URLs.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0300-analytic-0300|AN0300 - Correlation of Mail.app logs with Safari/Chrome activity. Suspicious behavior includes email links → Safari/Chrome accessing newly registered or lookalike domains → osascript or...]]
>     - Log Sources
>       - macos:unifiedlog - Received messages with embedded or shortened URLs
>       - macos:unifiedlog - Browser processes launching unexpected interpreters (osascript, bash)
>       - macos:unifiedlog - Connections to suspicious domains with mismatched certificate or unusual patterns
>     - Mutable Elements
>       - CertificateAnomalies - Flag self-signed or mismatched TLS certificates from spearphishing domains.
>       - ExecutionDelayThreshold - Suspicious delay between URL click and malicious process spawn.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0302-analytic-0302|AN0302 - Atypical processes (e.g., powershell.exe, regsvr32.exe) encode large outbound traffic using Base64 or other character encodings; this traffic is sent over uncommon ports or embe...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>       - NSM:Flow - Unusual Base64-encoded content in URI, headers, or POST body
>     - Mutable Elements
>       - PayloadEntropyThreshold - Adjust to accommodate legitimate compression or encryption patterns in normal web traffic
>       - ProcessAllowlist - Define expected processes initiating outbound traffic to reduce false positives
>       - AnomalyScoreThreshold - Set threshold for how far traffic deviates from baseline protocol structure or size
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0303-analytic-0303|AN0303 - Custom scripts or processes encode outbound traffic using gzip, Base64, or hex prior to exfiltration via curl, wget, or custom sockets. Encoding typically occurs before or durin...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Flow - Base64 strings or gzip in URI, headers, or POST body
>       - linux:syslog - Unusual outbound transfers from CLI tools like base64, gzip, or netcat
>     - Mutable Elements
>       - TimeWindow - Tune duration of multi-stage encoding + transfer operations to account for script variability
>       - UserContext - Apply user allow/block list depending on which users normally perform CLI encoding
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0307-analytic-0307|AN0307 - Correlation of chmod operations setting setuid/setgid bits followed by privileged process execution (EUID != UID), especially from user-writable or abnormal paths.]]
>     - Log Sources
>       - auditd:SYSCALL - chmod, execve
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - UserContext - Track execution of setuid binaries where UID != EUID or executed from unexpected user context
>       - FilePathScope - Restrict detection to non-standard locations (e.g., /tmp, /home/*, /var/tmp)
>       - TimeWindow - Time delta between chmod setting setuid/gid and process execution to define a suspicious window
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0316-analytic-0316|AN0316 - Detects AS-REP roasting attempts by monitoring for Kerberos AS-REQ/AS-REP authentication patterns where preauthentication is disabled (Event ID 4768 with Pre-Auth Type 0). Corre...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4768
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - PreAuthDisabledAccountsBaseline - Baseline of accounts legitimately configured without Kerberos preauthentication; deviations may indicate adversary enumeration.
>       - TGTRequestThreshold - Number of AS-REQ/AS-REP exchanges per account within a short timeframe; higher counts may indicate AS-REP roasting.
>       - AllowedEncryptionTypes - Permitted Kerberos encryption algorithms; RC4 usage (etype 0x17) should be closely monitored.
>       - TimeWindow - Correlation window for linking AS-REQs, AS-REPs, and subsequent service ticket requests.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0084-active-directory-credential-request|Active Directory Credential Request]]
>   - [[kb/mitre/analytics/AN0317-analytic-0317|AN0317 - Detects attempts to enumerate local groups via Net.exe, PowerShell, or native API calls that precede lateral movement or privilege abuse.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - TimeWindow - Time window between group enumeration and lateral movement or privilege escalation activity.
>       - UserContext - Whether the process was executed by a privileged or low-privilege account.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0318-analytic-0318|AN0318 - Detects enumeration of local groups using common binaries (groups, getent, cat /etc/group) or scripting with suspicious lineage.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - ProcessName - Detection tuning for binaries like `groups`, `getent`, `awk`, or `cut` that may be used in pipelines.
>       - ParentProcess - Used to determine whether enumeration was triggered by a script or terminal.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0319-analytic-0319|AN0319 - Detects use of dscl or id/group commands to enumerate local system groups, often by post-exploitation tools or persistence checks.]]
>     - Log Sources
>       - macos:unifiedlog - process:exec
>     - Mutable Elements
>       - CommandLineContains - Match on specific dscl paths like '/Groups' or known enumeration options.
>       - InteractiveSession - Used to scope out enumeration from user terminals versus background utilities.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0321-analytic-0321|AN0321 - Use of non-enterprise email or messaging services in Thunderbird, Evolution, or browsers leading to suspicious file downloads and subsequent execution. Defender view includes br...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of bash, python, or perl processes spawned by browser/email client
>       - linux:syslog - Inbound messages from webmail services containing attachments or URLs
>       - NSM:Flow - Outbound traffic to domains/IPs not previously resolved, occurring shortly after attachment download or link click
>     - Mutable Elements
>       - BrowserProcesses - Configured list of browsers or email clients to monitor (e.g., firefox, chromium, thunderbird).
>       - PhishingIndicators - Custom regex rules for suspicious URL patterns, file extensions, or encoded links.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0322-analytic-0322|AN0322 - Phishing attempts via iCloud Mail, Gmail, or social media apps accessed on macOS systems. Defender view includes Mail.app or Safari downloads of files followed by osascript, Ter...]]
>     - Log Sources
>       - macos:unifiedlog - Received messages containing embedded links or attachments from non-enterprise services
>       - macos:unifiedlog - Execution of osascript, bash, or Terminal initiated from Mail.app or Safari
>       - macos:unifiedlog - Suspicious outbound HTTPS requests to domains flagged as newly registered or untrusted after spearphishing message interaction
>     - Mutable Elements
>       - CertificateChecks - Flagging mismatched or self-signed certificates during outbound connections initiated after spearphishing messages.
>       - ExecutionDelay - Window of time between attachment download and subsequent suspicious execution.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0324-analytic-0324|AN0324 - Creation or modification of Windows services or scheduled tasks with names or descriptions mimicking legitimate entries, followed by anomalous execution of untrusted binaries or...]]
>     - Log Sources
>       - WinEventLog:System - EventCode=7045
>       - WinEventLog:Security - EventCode=4698
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TaskNameSimilarityThreshold - Similarity threshold for comparing new task/service names to known legitimate names (e.g., Levenshtein distance)
>       - BinaryReputationScore - Confidence level required for allowing a binary, often from unsigned or untrusted source
>       - ExecutionContext - Whether the execution came from SYSTEM, service accounts, or user contexts
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>   - [[kb/mitre/analytics/AN0326-analytic-0326|AN0326 - Creation of LaunchAgents or LaunchDaemons with names resembling known system services but executing non-Apple signed code or scripts.]]
>     - Log Sources
>       - fs:fileevents - /Library/LaunchDaemons/*.plist, ~/Library/LaunchAgents/*.plist
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>       - macos:unifiedlog - subsystem=com.apple.launchservices
>     - Mutable Elements
>       - PlistLabelSimilarity - Detect plists with labels that closely resemble legitimate ones (e.g., `com.apple.updates.plist`)
>       - UnsignedBinaryExecution - Toggle sensitivity for unsigned binaries or scripts launched by daemons
>       - UserContext - Scope detection based on whether LaunchAgent ran in user or system context
>     - Data Components
>       - [[kb/mitre/data-components/DC0005-scheduled-job-metadata|Scheduled Job Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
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
>   - [[kb/mitre/analytics/AN0328-analytic-0328|AN0328 - Links inbound network access to SSHD/SMB/NFS/Databases or custom daemons with subsequent daemon crash/restart, core dump, or spawning of shells/reverse shells from the service c...]]
>     - Log Sources
>       - linux:syslog - kernel|systemd messages indicating 'segmentation fault'|'core dumped'|'service terminated unexpectedly' for sshd, smbd, vsftpd, mysqld, httpd, etc.
>       - auditd:SYSCALL - execve of /bin/sh,/bin/bash,/usr/bin/curl,/usr/bin/python by service accounts (e.g., apache, mysql, nobody) immediately after inbound network activity.
>       - NSM:Flow - Inbound connections to monitored service ports from external or unusual internal sources; rapid follow-on lateral connections from the same host.
>     - Mutable Elements
>       - ServiceNames - Linux daemons to watch (sshd, smbd, nfsd, httpd/nginx, mysqld, postgres, redis).
>       - CoreDumpPaths - Paths indicating crash artifacts (/var/crash, /var/lib/systemd/coredump).
>       - ShellSpawnAllowlist - Paths/users allowed to spawn shells from services (default: empty).
>       - TimeWindow - Correlation window (default 10m).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0330-analytic-0330|AN0330 - Ties inbound access to exposed services (ARD/VNC 5900, SSH 22, ScreenSharing, web services) with process crashes in unified logs and abnormal child processes spawned under those...]]
>     - Log Sources
>       - macos:unifiedlog - process 'crashed'|'EXC_BAD_ACCESS' for sshd, screensharingd, httpd; launchd restarts of these daemons.
>       - macos:osquery - parent_name in ('sshd','httpd','screensharingd') spawning shells or scripting runtimes.
>       - NSM:Flow - Inbound to 22/5900/8080 and follow-on internal connections.
>     - Mutable Elements
>       - ServicePortSet - 22, 5900, 8080/8443 by default.
>       - AllowedAdmins - MDM/jump-host IPs allowed to manage endpoints.
>       - TimeWindow - Default: 10 minutes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0334-analytic-0334|AN0334 - Correlated user account modification (reset, disable, deletion) events with anomalous process lineage (e.g., PowerShell or net.exe from an interactive session), especially outsi...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4723, 4724, 4740
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - UserContext - Account performing the operation (e.g., Domain Admins vs. local users)
>       - TimeWindow - Alert only on actions outside of maintenance windows
>       - ParentProcessName - Detect suspicious process lineage (e.g., powershell.exe launching net.exe)
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0335-analytic-0335|AN0335 - Password changes or account deletions via 'passwd', 'userdel', or 'chage' preceded by interactive shell or remote command execution from non-privileged accounts.]]
>     - Log Sources
>       - auditd:SYSCALL - SYSCALL record where exe contains passwd/userdel/chage and auid != root
>       - NSM:Connections - Accepted password or publickey for user from remote IP
>     - Mutable Elements
>       - ExecPath - Binary path for passwd or userdel, which may vary by distro
>       - NonRootUIDThreshold - Alert only if auid != root or expected service account
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0346-analytic-0346|AN0346 - Shell/utility (base64, xxd -p, od, openssl enc -base64, python/perl base64 libraries) encodes data → subsequent outbound connections (curl/wget/bash TCP, socat, python requests)...]]
>     - Log Sources
>       - auditd:SYSCALL - execve of base64|openssl|xxd|python|perl with arguments matching Base64 flags
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - NSM:Flow - http: HTTP body or headers contain long Base64 sections; gzip/deflate + Base64
>     - Mutable Elements
>       - EncodingToolsAllowList - Build/backup jobs that legitimately call base64/openssl.
>       - EntropyThreshold - Shannon entropy for payloads (e.g., >4.5).
>       - TimeWindow - Join window between exec and egress (default 10m).
>       - OutInRatio - Bytes_out / bytes_in threshold (default 4).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0347-analytic-0347|AN0347 - Processes use base64/xxd/openssl/python Objective‑C APIs to encode data (seen in EndpointSecurity exec events or Unified Logs) → quick outbound connections with large bytes_out...]]
>     - Log Sources
>       - macos:unifiedlog - process command line contains base64, -enc, openssl enc -base64
>       - PF:Logs - outbound flows with bytes_out >> bytes_in
>       - NSM:Flow - http: HTTP body contains long Base64 sections
>     - Mutable Elements
>       - AllowedDeveloperIDs - Signed/allowed developer binaries routinely using encoding.
>       - EntropyThreshold - Payload entropy cutoff.
>       - TimeWindow - Exec → egress window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0348-analytic-0348|AN0348 - ESXi shell (BusyBox) or VMware utilities (openssl, python if present) used to Base64/hex encode data from datastore or config files → followed by abnormal egress from the host (...]]
>     - Log Sources
>       - esxi:shell - commands containing base64, openssl enc -base64, xxd -p
>       - esxi:hostd - unexpected script/command invocations via hostd
>       - NSX:FlowLogs - network_flow: bytes_out >> bytes_in to external
>       - NSM:Flow - http: Base64/MIME looking payloads from ESXi host IP
>     - Mutable Elements
>       - MgmtCIDRs - CIDRs for legitimate vCenter/NSX/backup endpoints.
>       - BytesRatio - Out:In ratio deemed suspicious (e.g., ≥3 on ESXi).
>       - TimeWindow - Correlation window between shell command and egress.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0355-analytic-0355|AN0355 - Adversary renames LOLBINs or deploys binaries with spoofed file names, internal PE metadata, or misleading icons to appear legitimate. File creation is followed by execution or...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:System - EventCode=7045
>     - Mutable Elements
>       - OriginalFilenameMismatch - Compare executable file name with PE metadata OriginalFilename field
>       - KnownSystemUtilityPaths - Tune based on expected installation directories for signed binaries
>       - TimeWindow - Correlation window between file creation and service/process execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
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
>   - [[kb/mitre/analytics/AN0363-analytic-0363|AN0363 - Adversary enumeration of domain accounts using net.exe, PowerShell, WMI, or LDAP queries from non-domain controllers or non-admin endpoints.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - NSM:Flow - LDAP Bind/Search
>     - Mutable Elements
>       - CommandLinePattern - Detect variations of 'net user /domain', 'Get-ADUser', 'Get-ADGroupMember'.
>       - TimeWindow - Tune detection for bursts of enumeration commands or search queries.
>       - SourceHost - Restrict detection to non-DC or non-admin systems where such commands are unexpected.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0364-analytic-0364|AN0364 - Domain account enumeration using ldapsearch, samba tools (e.g., 'wbinfo -u'), or winbindd lookups.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linuxsyslog - nslcd or winbind logs
>       - NSM:Flow - LDAP Query
>     - Mutable Elements
>       - ProcessName - Detect suspicious use of ldapsearch, wbinfo, getent passwd, or samba enumeration tools.
>       - LDAPSearchFilter - Tune for high-volume or broad-scope LDAP queries.
>       - UserContext - Apply filters for unexpected users or service accounts executing the behavior.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0365-analytic-0365|AN0365 - Domain group and user enumeration via dscl or dscacheutil, or queries to directory services from non-admin endpoints.]]
>     - Log Sources
>       - macos:unifiedlog - Process Execution
>       - macos:unifiedlog - DS daemon log entries
>     - Mutable Elements
>       - CommandPattern - Match patterns such as 'dscl /Active\ Directory/All\ Domains -list /Users'.
>       - EndpointRole - Flag this activity only on non-directory hosts or non-admin accounts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0379-analytic-0379|AN0379 - Detects unauthorized use of SMTP/IMAP/POP3 by suspicious binaries (e.g., PowerShell, rundll32) to exfiltrate data or beacon via email, often bypassing proxy or content filters.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>       - NSM:Flow - smtp.log
>     - Mutable Elements
>       - ProcessImageName - Limit to uncommon clients (e.g., scripts or CLI tools using .NET SMTP libraries)
>       - DestPortFilter - Typically 25, 587, 993, 995, or 465 – flag anomalies
>       - AttachmentType - Flag suspicious attachments (e.g., .zip, .7z, .bin)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0380-analytic-0380|AN0380 - Detects non-interactive or script-driven email transmission using tools like `sendmail`, `mailx`, or custom SMTP scripts by background processes, especially when sending attachm...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Flow - smtp.log, conn.log
>     - Mutable Elements
>       - TransferSizeThreshold - Bytes transferred via SMTP session
>       - ScriptNameFilter - e.g., base64 encoded mailer scripts or one-liners in cron
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0381-analytic-0381|AN0381 - Detects email-sending behavior via Terminal, AppleScript, or Automator that interfaces with SMTP or IMAP, typically using curl or mail-related APIs in unsanctioned contexts.]]
>     - Log Sources
>       - macos:unifiedlog - log stream --predicate 'processImagePath CONTAINS "curl" OR "osascript"'
>       - macos:osquery - socket_events
>     - Mutable Elements
>       - UserContext - Monitor non-mail client users initiating SMTP/IMAP
>       - TimeWindow - Look for execution of mail commands during off-hours
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0385-analytic-0385|AN0385 - Processes invoking destructive commands (dd, shred, wipe) with raw device targets (e.g., /dev/sda, /dev/nvme0n1). Detect direct writes to disk partitions and abnormal superblock...]]
>     - Log Sources
>       - auditd:SYSCALL - open/write syscalls on /dev/sd* or /dev/nvme*
>       - auditd:EXECVE - Execution of dd, shred, wipe targeting block devices
>     - Mutable Elements
>       - TargetDevices - Tune to exclude removable drives or test partitions commonly written by administrators.
>       - EntropyThreshold - Detects large blocks of pseudorandom data being written; may need tuning for backup/crypto workloads.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0054-drive-access|Drive Access]]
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
>   - [[kb/mitre/analytics/AN0393-analytic-0393|AN0393 - Detects deletion of suspicious files (e.g., payloads, temp exes, scripts) via `rm`, `unlink`, or secure deletion tools like `shred`, especially when performed by unexpected user...]]
>     - Log Sources
>       - auditd:SYSCALL - PATH
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - PathRegex - Pattern matching known attacker staging directories or hidden file paths.
>       - TimeWindow - Deletion shortly after process execution or privilege escalation.
>       - SecureDeletionTool - Uncommon presence or use of `shred`, `wipe`, or `srm`.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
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
>   - [[kb/mitre/analytics/AN0398-analytic-0398|AN0398 - Use of `usleep`, `nanosleep`, or `NSTimer` calls in executables or binaries with no GUI interaction, especially followed by disk/network activity.]]
>     - Log Sources
>       - macos:unifiedlog - application logs referencing NSTimer, sleep, or launchd delays
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - AppBundleIdentifier - Correlate with known/expected signed apps vs. unsigned binaries to reduce noise.
>       - TimeToNextEvent - Minimum time expected between process start and observable I/O for normal apps.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0402-analytic-0402|AN0402 - Launchd jobs or user processes invoking symmetric crypto APIs from the Security framework and generating outbound connections carrying randomized payloads inconsistent with norm...]]
>     - Log Sources
>       - macos:unifiedlog - Process using AES/RC4 routines unexpectedly
>       - macos:unifiedlog - Encrypted connection with anomalous payload entropy
>     - Mutable Elements
>       - DoHResolvers - Legitimate DNS-over-HTTPS endpoints to avoid FP.
>       - PayloadEntropyThreshold - Define entropy level at which traffic should be flagged.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0407-analytic-0407|AN0407 - Detection of iptables, nftables, or firewalld rule modifications. Correlation of sudden drops in active firewall rules with suspicious processes suggests adversarial evasion.]]
>     - Log Sources
>       - auditd:SYSCALL - execve: iptables, nft, firewall-cmd modifications
>       - linux:osquery - execution of known firewall binaries
>     - Mutable Elements
>       - AllowedScripts - Baseline admin scripts allowed to make firewall modifications.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0412-analytic-0412|AN0412 - Massive recursive deletions or overwrites via `rm -rf`, `shred`, `dd`, or wiper binaries. May include unlink syscalls, deletion of known config/data paths, or sequential overwri...]]
>     - Log Sources
>       - auditd:SYSCALL - unlink, unlinkat, openat, write
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - ExecutablePath - Focus on binaries like shred, dd, wipe, custom wipers, or bash execution chains.
>       - DeletedPathPattern - Tune for critical mount points or home/data directories.
>       - SyscallBurstRate - Rate of unlink/unlinkat syscalls to indicate mass deletion in a short period.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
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
>   - [[kb/mitre/analytics/AN0424-analytic-0424|AN0424 - Detects file access or compression utilities followed by outbound connections using curl, wget, ftp, or custom binaries communicating over unencrypted protocols.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - connect
>       - NSM:Flow - http.log, ftp.log
>       - NSM:Flow - flow records
>     - Mutable Elements
>       - SensitiveDirectoryWatchlist - Flag access to paths known to store sensitive or regulated data.
>       - ProcessBaseline - Define which binaries are allowed to communicate externally using HTTP/FTP.
>       - TimeWindow - Correlates process/file/network within a defined time window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0431-analytic-0431|AN0431 - A process (often spawned by a shell, interpreter, or malware implant) executes time discovery via commands (date, timedatectl, hwclock, cat /etc/timezone, /proc/uptime) or direc...]]
>     - Log Sources
>       - auditd:SYSCALL - type=EXECVE or SYSCALL for /bin/date, /usr/bin/timedatectl, /sbin/hwclock, /bin/cat /etc/timezone, /bin/cat /proc/uptime
>       - auditd:SYSCALL - Rules capturing clock_gettime, time, gettimeofday syscalls when enabled
>       - linux:syslog - sudo/date/timedatectl execution by non-standard users
>       - linux:cron - cron activity
>     - Mutable Elements
>       - AuditRulesSyscalls - Scope of syscalls (time, clock_gettime, gettimeofday) monitored; may be performance-sensitive.
>       - AllowedBinaries - List of legitimate automation/orchestration tools frequently querying time.
>       - TimeWindow - Correlation window (e.g., 5–20 minutes) to link time discovery to follow-on cron/at changes.
>       - UserContextScope - Ignore root-owned maintenance agents if desired; focus on interactive or newly created users.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0005-scheduled-job-metadata|Scheduled Job Metadata]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0432-analytic-0432|AN0432 - Process/script execution of systemsetup -gettimezone, date, ioreg, or API usage (timeIntervalSinceNow, gettimeofday) followed by time-based scheduling (launchd plist modificatio...]]
>     - Log Sources
>       - macos:unifiedlog - process exec events of systemsetup, date, ioreg with command_line parameters indicating time discovery
>       - macos:unifiedlog - New/modified launchd plist (persistence/scheduling) within TimeWindow after time query
>     - Mutable Elements
>       - LaunchdPaths - Organization-specific list of allowed launchd write locations to filter benign agents.
>       - TimeWindow - Correlation window to link time discovery to launchd persistence/scheduling.
>       - AllowedCallers - Known management agents (e.g., JAMF) that legitimately call systemsetup/date.
>     - Data Components
>       - [[kb/mitre/data-components/DC0005-scheduled-job-metadata|Scheduled Job Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0455-analytic-0455|AN0455 - Cause→effect chain: (1) a user or service spawns a shell/PowerShell that queries local/domain password policy via commands/cmdlets (e.g., `net accounts`, `Get-ADDefaultDomainPas...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Security - EventCode=4662
>     - Mutable Elements
>       - TimeWindow - Correlation window between policy query and adjacent suspicious activity (e.g., 15–30 minutes).
>       - PrivilegedUserAllowList - Accounts (e.g., Helpdesk) allowed to run policy queries routinely.
>       - HostRoleScope - Limit alerts on DCs/management servers; raise on user workstations/VDI.
>       - PS_ScriptBlockPatterns - Cmdlet/function names to treat as high-signal in your environment.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0071-active-directory-object-access|Active Directory Object Access]]
>   - [[kb/mitre/analytics/AN0456-analytic-0456|AN0456 - Chain: (1) interactive/non-interactive `chage -l`, `grep`/`cat` of PAM config (e.g., `/etc/pam.d/common-password`, `/etc/security/pwquality.conf`); (2) optional reads of `/etc/l...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - open,openat,read
>       - linux:syslog - sudo chage|grep pam_pwquality|cat /etc/login.defs
>     - Mutable Elements
>       - MonitoredPaths - Exact PAM/QoP config files used by your distro (Debian vs. RHEL paths differ).
>       - ServiceAccountsExclude - System daemons that legitimately parse policies on boot.
>       - TerminalType - TTY vs. non-interactive—raise risk for non-interactive remote execution.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0457-analytic-0457|AN0457 - Chain: (1) execution of `pwpolicy` or MDM/DirectoryService reads of account policies; (2) optional read of `/Library/Preferences/com.apple.loginwindow` or config profiles; (3) f...]]
>     - Log Sources
>       - macos:unifiedlog - pwpolicy|PasswordPolicy
>       - macos:unifiedlog - exec /usr/bin/pwpolicy
>       - macos:MDM - profiles -P|getaccountpolicies
>     - Mutable Elements
>       - MDMProfileIDs - Approved profiles reading/updating auth policies.
>       - AdminConsoleHosts - Jamf or management hosts where queries are expected.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0463-analytic-0463|AN0463 - Process creates a raw/packet socket and attaches a (e)BPF filter (setsockopt SO_ATTACH_FILTER/ATTACH_BPF or bpf(BPF_PROG_LOAD)). Immediately after a matching inbound packet, the...]]
>     - Log Sources
>       - auditd:SYSCALL - socket(AF_PACKET|AF_INET, SOCK_RAW, *), setsockopt(… SO_ATTACH_FILTER|SO_ATTACH_BPF …), bpf(cmd=BPF_PROG_LOAD), open/openat path="/dev/bpf*" (BSD/macOS-like) or setcap cap_net_raw.
>       - linux:osquery - family=AF_PACKET or protocol raw; process name not in allowlist.
>       - NSM:Flow - Rare inbound packet characteristics (ICMP/UDP/TCP to uncommon port) from src_ip followed ≤TimeWindow by outbound SF from same host to src_ip.
>     - Mutable Elements
>       - UserContext - Flag raw-socket activity outside privileged daemons (root-only by default).
>       - MinPayloadEntropy - If using packet content (Zeek), treat high-entropy single-packet triggers as suspicious.
>       - AFPacketAllowList - System services allowed to open AF_PACKET (dhclient, keepalived, LLDP, monitoring agents).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0464-analytic-0464|AN0464 - Process opens /dev/bpf* (libpcap) or loads NetworkExtension filter, then after a crafted inbound packet the same process initiates an outbound connection to the trigger origin.]]
>     - Log Sources
>       - OpenBSM:AuditTrail - open/openat of /dev/bpf*; ioctl BIOCSETF-like operations.
>       - macos:unifiedlog - First outbound connection from the same PID/user shortly after an inbound trigger.
>       - NSM:Flow - Inbound one-off packet to uncommon port → outbound SF to same src_ip within TimeWindow.
>     - Mutable Elements
>       - BPFDevicePath - Alternate BPF device paths if customized (default /dev/bpf*).
>       - DeveloperMode - Relax thresholds on known developer tooling hosts (Xcode, instrumenting tools).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0467-analytic-0467|AN0467 - Detects adversary behavior clearing command history via `history -c`, deletion or modification of ~/.bash_history, or manipulation of the HISTFILE environment variable post-login.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - PATH
>     - Mutable Elements
>       - TimeWindow - Detect shell history clearing shortly after login or command execution.
>       - UserContext - Elevated shell sessions (e.g., root or sudo) without command history may be more suspicious.
>       - HistoryFilePath - Bash/Zsh history file paths (e.g., ~/.bash_history, ~/.zsh_history).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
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
>   - [[kb/mitre/analytics/AN0474-analytic-0474|AN0474 - Firmware flash utility invoked with elevated privileges followed by raw access to firmware device path or changes to boot configuration.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=6
>       - WinEventLog:Microsoft-Windows-Kernel-Boot - Firmware integrity validation failed or boot configuration tampered
>     - Mutable Elements
>       - ParentImage - Common legitimate flash tool chains can be allowlisted
>       - CommandLine - Flags indicating silent or forced flash may vary
>     - Data Components
>       - [[kb/mitre/data-components/DC0004-firmware-modification|Firmware Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0079-driver-load|Driver Load]]
>   - [[kb/mitre/analytics/AN0475-analytic-0475|AN0475 - Direct write access to /dev/mem or /sys/firmware combined with usage of firmware flashing utilities (e.g., flashrom).]]
>     - Log Sources
>       - auditd:SYSCALL - write access to /dev/mem or /sys/firmware/efi/efivars
>       - auditd:SYSCALL - execution of known flash tools (e.g., flashrom, fwupd)
>     - Mutable Elements
>       - ToolName - Custom or renamed firmware tools may require pattern matching
>     - Data Components
>       - [[kb/mitre/data-components/DC0004-firmware-modification|Firmware Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0476-analytic-0476|AN0476 - EFI updates executed via system processes or binaries outside of expected patch windows or using unsigned firmware packages.]]
>     - Log Sources
>       - macos:unifiedlog - com.apple.firmwareupdater activity or update-firmware binary invoked
>       - macos:unifiedlog - boot failure events or SMC validation errors
>     - Mutable Elements
>       - UpdateTimeWindow - Firmware updates usually occur after OS update; out-of-band patterns may indicate compromise
>     - Data Components
>       - [[kb/mitre/data-components/DC0004-firmware-modification|Firmware Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0479-analytic-0479|AN0479 - Shell script or binary uses multiple system commands (e.g., dmidecode, lscpu, lspci) in quick succession to detect virtualization environment]]
>     - Log Sources
>       - auditd:SYSCALL - execve of system tools like dmidecode, lspci, lscpu, dmesg, systemd-detect-virt
>     - Mutable Elements
>       - TimeWindow - Burst of system info commands within X seconds
>       - CommandPattern - Regex or substring matching virtualization artifact checks
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0480-analytic-0480|AN0480 - Bash, Swift, or Objective-C programs enumerate system profile, I/O registry, or inspect kernel extensions to identify VM artifacts]]
>     - Log Sources
>       - macos:unifiedlog - exec or spawn of 'system_profiler', 'ioreg', 'kextstat', 'sysctl', or calls to sysctl API
>     - Mutable Elements
>       - ExecutionBurst - Threshold of sequential system checks or tools used in a short time
>       - ToolName - Specific tools used for querying device and system metadata
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0494-analytic-0494|AN0494 - Detects exploitation of authentication daemons or PAM modules. Defender perspective includes failed or anomalous PAM authentications, abnormal segfaults in authentication servic...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Suspicious binaries or scripts interacting with authentication binaries (sshd, gdm, login)
>       - NSM:Connections - Repeated failed authentication attempts or replay patterns
>     - Mutable Elements
>       - AuthServiceList - List of monitored authentication services (e.g., sshd, gdm, PAM modules).
>       - FailureThreshold - Number of failed authentications within a window before escalating to replay suspicion.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0495-analytic-0495|AN0495 - Detects exploitation attempts against macOS authentication frameworks such as OpenDirectory or Keychain. Defender perspective includes abnormal crashes in opendirectoryd, unauth...]]
>     - Log Sources
>       - macos:unifiedlog - opendirectoryd crashes or abnormal authentication errors
>       - macos:osquery - execve: Processes unexpectedly invoking Keychain or authentication APIs
>     - Mutable Elements
>       - WatchedAPIs - List of authentication and Keychain-related APIs to monitor for unauthorized access.
>       - CrashCorrelationWindow - Time window for correlating authentication service crashes with subsequent suspicious access.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0504-analytic-0504|AN0504 - Detection of VNC service or executable starting unexpectedly, followed by user session creation and interactive desktop activity (mouse/keyboard simulation).]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4624, 4648
>       - NSM:Flow - port 5900 inbound
>     - Mutable Elements
>       - TimeWindow - Correlate VNC process with user logon activity within defined time span
>       - VNCBinaryList - Trackable VNC executable names (e.g., vncserver.exe, winvnc.exe)
>       - LogonType - Limit detection to interactive logons (type 10)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0505-analytic-0505|AN0505 - Spawning of VNC-related processes (e.g., `x11vnc`, `vncserver`) coupled with authentication logs and port listening behavior on TCP 5900.]]
>     - Log Sources
>       - auditd:EXECVE - None
>       - linux:syslog - None
>       - NSM:Flow - TCP port 5900 open
>     - Mutable Elements
>       - ListeningPort - Default VNC port (5900) but may vary in config
>       - ProcessNameFilter - Filter specific VNC binaries in process execution logs
>       - UserContext - Scope detection to non-service or high-privilege accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0506-analytic-0506|AN0506 - Detection of VNC-based remote control via `screensharingd` activity in Unified Logs along with concurrent remote login activity or suspicious user interaction.]]
>     - Log Sources
>       - macos:unifiedlog - authentication
>       - macos:osquery - process_events
>       - NSM:firewall - inbound connection to port 5900
>     - Mutable Elements
>       - AuthenticationPredicate - Unified log predicate to refine suspicious screensharing access
>       - TimeWindow - Time between VNC connection and follow-on activity (e.g., 30s)
>       - UserActivitySpike - Mouse/keyboard interaction spike immediately post-VNC login
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0507-analytic-0507|AN0507 - Detection of adversary enumeration of domain or local group memberships via native tools such as net.exe, PowerShell, or WMI. This activity may precede lateral movement or privi...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - CommandLineRegex - Regex filters for matching suspicious group enumeration commands (e.g., 'net group', 'Get-ADGroupMember').
>       - TimeWindow - Time threshold for correlating group discovery with subsequent suspicious activity (e.g., lateral movement).
>       - UserContext - Whether the user performing discovery is in a sensitive group or running under unusual context (e.g., non-admin querying Domain Admins).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0508-analytic-0508|AN0508 - Detection of group enumeration using commands like 'id', 'groups', or 'getent group', often followed by privilege escalation or SSH lateral movement.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - CommandLine - Variations of enumeration commands tailored to different Linux distros (e.g., 'getent group', 'cut -d' in /etc/group parsing).
>       - TTYSession - TTY context or source terminal (remote shell vs local login) to reduce noise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0509-analytic-0509|AN0509 - Group membership checks via 'dscl', 'dscacheutil', or 'id', typically executed via terminal or automation scripts.]]
>     - Log Sources
>       - macos:unifiedlog - process:launch
>     - Mutable Elements
>       - CommandLine - Filters for suspicious execution of 'dscl . -read /Groups', etc.
>       - ParentProcess - Flag group enumeration from automation tools (e.g., LaunchAgents or suspicious apps).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0513-analytic-0513|AN0513 - Process or script enumerates network shares via CLI (net view/net share, PowerShell Get-SmbShare/WMI) or OS APIs (NetShareEnum/ srvsvc.NetShareEnumAll RPC) → bursts of outbound...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=17
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - etw:Microsoft-Windows-RPC - rpc_call: srvsvc.NetShareEnum / NetShareEnumAll from non-admin or unusual processes
>     - Mutable Elements
>       - BurstHostThreshold - Minimum number of unique destination hosts over SMB within TimeWindow to treat as scanning (e.g., ≥5).
>       - TimeWindow - Correlation window between the discovery process start and SMB fan-out (default 10m).
>       - AllowedDiscoveryAccounts - Service/admin accounts legitimately running inventory scripts.
>       - PipeNameAllowList - Pipes (e.g., \PIPE\spoolss) normally accessed by management agents; exclude from alerts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0048-named-pipe-metadata|Named Pipe Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0514-analytic-0514|AN0514 - CLI tools (smbclient -L, smbmap, rpcclient, nmblookup) or custom scripts enumerate SMB shares on many internal hosts → corresponding SMB connections (445/139) captured by Zeek/N...]]
>     - Log Sources
>       - auditd:SYSCALL - execve of smbclient, smbmap, rpcclient, nmblookup, crackmapexec smb
>       - NSM:Flow - connection: TCP connections to ports 139/445 to multiple hosts
>       - NSM:Flow - smb_command: TreeConnectAndX to \\*\IPC$ / srvsvc or Trans2/NT_CREATE for listing shares
>     - Mutable Elements
>       - BurstHostThreshold - Minimum unique hosts to flag (e.g., ≥5).
>       - TimeWindow - Correlation window between tool exec and SMB fan-out (default 10m).
>       - ApprovedInventoryHosts - IPs of vulnerability scanners or config mgmt systems.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0515-analytic-0515|AN0515 - Use of native/mac tools (sharing -l, smbutil view, mount_smbfs) or scripts to enumerate SMB shares across many hosts, followed by outbound SMB connections observed in PF/Zeek logs.]]
>     - Log Sources
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC: Process execution of "sharing -l", "smbutil view", "mount_smbfs"
>       - macos:unifiedlog - Command line contains smbutil view //, mount_smbfs //
>       - NSM:Firewall - Outbound connections to 139/445 to multiple destinations
>       - NSM:Flow - connection: SMB connections to multiple internal hosts
>     - Mutable Elements
>       - BurstHostThreshold - Minimum unique SMB destinations (e.g., ≥3–5 in smaller mac fleets).
>       - TimeWindow - Correlation window between exec and SMB connections (default 10m).
>       - AllowedMgmtTools - Jamf/IT scripts legitimately running smbutil/mount_smbfs.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0536-analytic-0536|AN0536 - Drive enumeration using PowerShell (`Get-PSDrive`), `wmic logicaldisk`, or Win32 API indicative of local volume enumeration by non-admin users or executed outside of baseline sy...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - user_context - Non-system accounts performing drive enumeration may be higher fidelity indicators
>       - parent_process_name - Baseline parent-child process lineage can help distinguish admin tools from malicious scripts
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0537-analytic-0537|AN0537 - Abnormal use of `lsblk`, `fdisk -l`, `lshw -class disk`, or `parted` by non-admin users or within non-interactive shells suggests suspicious disk enumeration activity.]]
>     - Log Sources
>       - auditd:SYSCALL - execve call with argv matching known disk enumeration commands (lsblk, parted, fdisk)
>       - auditd:EXECVE - command line arguments containing lsblk, fdisk, parted
>     - Mutable Elements
>       - TTY_type - Detection can exclude interactive TTY sessions to reduce false positives from admin usage
>       - shell_parent - Differentiate between interactive user shells vs. script-based execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0538-analytic-0538|AN0538 - Disk enumeration via `diskutil list` or `system_profiler SPStorageDataType` run outside of user login or not associated with system inventory tools]]
>     - Log Sources
>       - macos:unifiedlog - process launch of diskutil or system_profiler with SPStorageDataType
>       - macos:unifiedlog - log messages related to disk enumeration context or Terminal session
>     - Mutable Elements
>       - launch_agent_context - Unexpected use of disk enumeration tools from GUI apps or LaunchAgents may indicate abuse
>       - volume_name_filter - Filter known baseline volume names or identifiers used by common device configurations
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0539-analytic-0539|AN0539 - Use of `esxcli storage` or `vim-cmd vmsvc/getallvms` by unusual sessions or through interactive shells unrelated to administrative maintenance tasks.]]
>     - Log Sources
>       - esxi:hostd - execution of esxcli with args matching 'storage', 'filesystem', 'core device list'
>       - esxi:auth - interactive shell or SSH access preceding storage enumeration
>     - Mutable Elements
>       - ssh_source_ip - Restrict alerts to unexpected remote sessions accessing host storage commands
>       - esxcli_command_scope - Tailor detection based on subcommands more likely to be abused
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0552-analytic-0552|AN0552 - Alterations to plist configuration files (RulesActiveState.plist, SyncedRules.plist, UnsyncedRules.plist, MessageRules.plist) that define email hiding or filtering rules. Defend...]]
>     - Log Sources
>       - macos:unifiedlog - Modifications to Mail.app plist files controlling message rules
>       - macos:unifiedlog - Mail.app executing with parameters updating rules state
>     - Mutable Elements
>       - WatchedPlistFiles - Adjust to monitor only rule-related plist files relevant to the environment.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0559-analytic-0559|AN0559 - Execution of built-in tools (e.g., ipconfig, route, netsh) or PowerShell/WMI queries to enumerate IP, MAC, interface status, or routing configuration.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - ParentProcess - Filter known/legit CLI chains (e.g., explorer.exe → cmd.exe) to reduce FP
>       - UserContext - Target executions by non-admin or unexpected users
>       - TimeWindow - Cluster enumeration commands within short time windows
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0560-analytic-0560|AN0560 - Execution of `ifconfig`, `ip a`, or access to `/proc/net/` indicating collection of local interface and route configuration.]]
>     - Log Sources
>       - auditd:EXECVE - execve
>     - Mutable Elements
>       - CommandLinePattern - Match regex for variations in enumeration syntax (e.g., `ip -4 addr show`)
>       - InteractiveShellIndicator - Differentiate scripted versus interactive sessions
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0561-analytic-0561|AN0561 - Execution of `ifconfig`, `networksetup`, or `system_profiler` to query IP/MAC/interface configuration and status.]]
>     - Log Sources
>       - macos:unifiedlog - process
>     - Mutable Elements
>       - ScriptedContext - Scripted tools (e.g., bash calling `ifconfig`) vs GUI-initiated inspection
>       - ExecutionFrequency - Enumerations executed frequently or across multiple interfaces may indicate enumeration loops
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0565-analytic-0565|AN0565 - Applications such as `curl`, `wget`, or custom binaries initiate HTTPS connections where the TLS SNI is mismatched or absent while HTTP Host targets CDN-available C2 endpoints.]]
>     - Log Sources
>       - NSM:Flow - ssl.log + http.log
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - SNIFieldAbsent - Detect TLS sessions where SNI is empty—'domainless' fronting.
>       - AllowedTools - Environmental tuning for known binaries using alternate SNI for testing (e.g., API tests).
>       - ProcessContext - Enrich command-line arguments or parent-child lineage to detect abuse.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0566-analytic-0566|AN0566 - Unsigned or user-space apps initiate TLS connections with one hostname and HTTP headers requesting a different domain, commonly abused in CDN-resident domain fronting techniques.]]
>     - Log Sources
>       - macos:unifiedlog - network, socket, and http logs
>       - macos:osquery - process_events
>     - Mutable Elements
>       - UnsignedBinary - Helps tune detection when unsigned apps initiate fronted sessions.
>       - HostHeaderMatch - Threshold to flag inconsistent domain targeting in encrypted sessions.
>       - SOCKSPortAnomaly - Alert on unusual ports used in HTTPS+SOCKS activity patterns.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0567-analytic-0567|AN0567 - Traffic originating from ESXi hosts or management interfaces displays SNI-to-Host mismatch behavior, particularly anomalous given typical infrastructure communication patterns.]]
>     - Log Sources
>       - NSM:Firewall - TLS/HTTP inspection
>       - esxi:shell - /var/log/vmkernel.log, /var/log/vmkwarning.log
>     - Mutable Elements
>       - AdminPortAccess - ESXi hosts should rarely initiate external HTTPS—threshold to alert.
>       - TLSHandshakeOutliers - Define entropy or timing anomalies for TLS handshake.
>       - DomainMismatchThreshold - SNI/Host mismatch occurrence tolerance.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0571-analytic-0571|AN0571 - Detection correlates anomalous Docker or Kubernetes API requests with access to logs, secrets, or service accounts. Observes unauthorized use of `docker logs`, `kubectl get secr...]]
>     - Log Sources
>       - docker:api - docker logs access or container inspect commands from non-administrative users
>       - kubernetes:apiserver - get/list requests to /api/v1/secrets or /api/v1/namespaces/*/serviceaccounts
>       - kubernetes:apiserver - exec into pod followed by secret retrieval via API
>       - kubernetes:orchestrator - Access to orchestrator logs containing credentials (Docker/Kubernetes logs)
>     - Mutable Elements
>       - UserContext - Tune to exclude known orchestrator admin service accounts or CI/CD pipelines that legitimately access secrets
>       - NamespaceScope - Restrict detection to sensitive namespaces (e.g., kube-system, production apps)
>       - TimeWindow - Adjust correlation timing between pod execution and subsequent API secret retrieval
>       - SourceIP - Filter based on allowed internal API calls vs anomalous external or cross-cluster access
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0574-analytic-0574|AN0574 - Detects enumeration of VMs using PowerShell (`Get-VM`), VMware Workstation (`vmrun.exe`), or Hyper-V (`VBoxManage.exe`). Defender observes suspicious command lines executed by u...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - ExpectedAdminAccounts - Defines which accounts are authorized to execute VM discovery commands.
>       - RoutineScripts - Whitelist of approved administrative scripts that legitimately invoke VM enumeration.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0575-analytic-0575|AN0575 - Detects VM enumeration attempts using virtualization utilities such as VirtualBox (`VBoxManage`) or Parallels CLI. Defender observes abnormal invocation of VM listing commands c...]]
>     - Log Sources
>       - macos:unifiedlog - process_name IN ("VBoxManage", "prlctl") AND command CONTAINS ("list", "show")
>     - Mutable Elements
>       - UserContext - Adjust sensitivity depending on whether the command is executed by admin or non-admin users.
>       - ExecutionTimeWindow - Restrict alerts to unusual times when VM management is not expected.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0584-analytic-0584|AN0584 - Excessive resource exhaustion or service crash induced by processes launched by users or scripts that rapidly consume CPU/memory or attempt malformed service interactions.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Application - Service crash, unhandled exception, or application hang warnings for critical services (e.g., IIS, DNS, SQL Server)
>       - WinEventLog:System - System shutdowns due to bugcheck (Event ID 1001) or watchdog timer expirations
>     - Mutable Elements
>       - TimeWindow - Number of service crashes or high-CPU events within a defined time period
>       - ServiceTarget - Specific service name or executable targeted for DoS (e.g., svchost.exe, w3wp.exe)
>       - CPUThresholdPercent - CPU usage percent considered anomalous over duration
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0585-analytic-0585|AN0585 - Malicious script or binary causes repeated kernel panics, OOM kills, or systemd service restarts targeting services like nginx, httpd, sshd.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:syslog - Out of memory killer invoked or kernel panic entries
>       - journald:systemd - Repeated service restart attempts or unit failures
>     - Mutable Elements
>       - ServiceName - Targeted daemon/service such as sshd, nginx, mysql
>       - RestartThreshold - Number of restarts in short succession to trigger alert
>       - OOMKillCount - Count of OOM kills over a time window
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0590-analytic-0590|AN0590 - Detection of suspicious logon behavior using valid domain accounts across multiple hosts, off-hours, or simultaneous sessions from geographically distant locations.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4625, 4768, 4769
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TimeWindow - Tune for detection of off-hours or abnormal logon spikes.
>       - UserContext - Scope to sensitive domain accounts (e.g., Domain Admins).
>       - LogonType - Distinguish between interactive, service, and network logons.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0594-analytic-0594|AN0594 - Direct login to cloud-hosted virtual machines via cloud-native access methods (e.g., EC2 Instance Connect, Azure Serial Console, SSM), followed by command execution or privilege...]]
>     - Log Sources
>       - AWS:CloudTrail - SendSSHPublicKey, StartSession (SSM), EC2InstanceConnect
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TimeWindow - Correlates cloud login to host activity within a reasonable time span (e.g., < 60 seconds)
>       - CloudAuthMethod - Filters based on access vector: SSH key, SSM session, or Console connect
>       - SessionOriginRegion - Identifies sessions from out-of-region or untrusted networks
>       - TargetInstanceTags - Filters sensitive systems or production assets for alert tuning
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0613-analytic-0613|AN0613 - Detection of Linux container escape attempts via syscalls (`unshare`, `keyctl`, `mount`) or process execution outside container namespaces. Defenders may correlate unusual syste...]]
>     - Log Sources
>       - auditd:SYSCALL - unshare, mount, keyctl, setns syscalls executed by containerized processes
>       - linux:Sysmon - process creation events linked to container namespaces executing host-level binaries
>     - Mutable Elements
>       - SyscallWhitelist - Expected syscalls by containerized workloads. Deviations may signal an escape attempt.
>       - TimeWindow - Defines correlation window (e.g., 60s) between suspicious syscalls and follow-on host process activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0623-analytic-0623|AN0623 - Detects SCCM, Intune, or remote push execution spawning scripts or binaries from SYSTEM context or unusual consoles (e.g., cmtrace.exe launching PowerShell or cmd.exe).]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Application - SCCM, Intune logs
>     - Mutable Elements
>       - ParentImageList - Allowlist of known SCCM-related binary spawners (e.g., 'CCMExec.exe')
>       - UserContext - Expected deployment activity from scheduled system accounts
>       - TimeWindow - Unusual deployment timing outside standard maintenance hours
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0624-analytic-0624|AN0624 - Detects remote scripts or binaries deployed via Puppet, Chef, Ansible, or shell scripts from orchestration servers executing outside maintenance windows or in unmanaged nodes.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - DeployingHostAllowList - Approved orchestration or jump box IPs
>       - ScriptExecutionBaseline - Expected scripts, interpreters, or package managers used
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0625-analytic-0625|AN0625 - Detects script or binary execution initiated via JAMF, Munki, or custom MDM agents outside of baseline, or JAMF launching new Terminal or osascript processes from remote command...]]
>     - Log Sources
>       - macos:unifiedlog - process and signing chain events
>       - macos:jamf - RemoteCommandExecution
>     - Mutable Elements
>       - SigningAuthorityList - Expected signing authorities for JAMF and MDM scripts
>       - RemoteCommandInterval - Frequency of remote execution from MDM servers
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0632-analytic-0632|AN0632 - Detects binaries disguised as media or document types through extension-only masquerading or by modifying the file signature. Observes execution of files whose extension is not...]]
>     - Log Sources
>       - macos:unifiedlog - launchservices events for misleading extensions
>     - Mutable Elements
>       - LaunchAgentScope - Scope of services monitored for unusual launches (e.g., Finder, Terminal, Preview)
>       - SignatureEnforcementLevel - How strictly the detection checks header validity vs. file extension
>       - TimeWindow - Time range for linking file modification and execution events
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0633-analytic-0633|AN0633 - Processes initiating outbound connections on uncommon ports or using protocols inconsistent with the assigned port. Correlating process creation with subsequent network connecti...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=5156, 5157
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - PortThresholds - Define what constitutes a 'non-standard port' based on organizational baselines (e.g., allow 443/80/22 but flag 8088/587/3389 changes).
>       - ProcessAllowList - Processes normally allowed to use non-standard ports (e.g., custom apps).
>       - TimeWindow - Correlate process creation and network activity within N seconds.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0634-analytic-0634|AN0634 - Unusual daemons or user processes binding/listening on ports outside of standard ranges, or initiating client connections using mismatched protocol/port pairings.]]
>     - Log Sources
>       - auditd:SYSCALL - socket/connect syscalls
>       - linux:syslog - processes binding to non-standard ports or sshd configured on unexpected port
>       - linux:osquery - process listening or connecting on non-standard ports
>     - Mutable Elements
>       - AllowedServices - Exclude ports intentionally configured for enterprise apps.
>       - PayloadEntropyThreshold - Define thresholds for anomalous payload entropy to catch tunneled traffic.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0635-analytic-0635|AN0635 - Applications making outbound connections on non-standard ports or launchd services bound to ports inconsistent with system baselines.]]
>     - Log Sources
>       - macos:unifiedlog - outbound TCP/UDP traffic over unexpected port
>       - macos:unifiedlog - launchd services binding to non-standard ports
>     - Mutable Elements
>       - BaselinePortProfiles - Define expected macOS service port usage (e.g., AirDrop, Bonjour).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0637-analytic-0637|AN0637 - Initial process initiates outbound connection to first-stage C2, receives payloads or commands, then spawns or injects into a second process that establishes a new outbound conn...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TimeWindow - Correlate two-stage behavior occurring within a short window (e.g., 1-5 minutes)
>       - ParentProcess - Tune to exclude known legitimate updaters and management agents
>       - DestinationHostname - May be customized to exclude known corporate domains and CDNs
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0638-analytic-0638|AN0638 - Shell script or binary initiates curl/wget request to staging domain, writes output to disk or memory, and shortly afterward launches another process that establishes new outbou...]]
>     - Log Sources
>       - auditd:SYSCALL - execve, connect
>       - iptables:LOG - OUTBOUND
>     - Mutable Elements
>       - BinaryPath - Tune for suspicious binaries like curl, wget, python, netcat
>       - IPDistance - Detect multiple different external IPs contacted within short timeframe
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0639-analytic-0639|AN0639 - Initial process using NSURLSession or similar APIs reaches out to known staging domains, followed by creation of a reverse shell or RAT connecting to a second unrelated server.]]
>     - Log Sources
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>       - macos:unifiedlog - tcp/udp
>     - Mutable Elements
>       - UserContext - Detect activity outside normal user behavior (e.g., automation or daemon context)
>       - EntropyScore - Optional for detecting encoded payloads delivered via stage 1
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0640-analytic-0640|AN0640 - CLI-based or API-based network call from the hypervisor to external staging host, shortly followed by a connection to a second external IP by a spawned process or scheduled task.]]
>     - Log Sources
>       - esxi:hostd - CLI network calls
>       - esxi:cron - process or cron activity
>     - Mutable Elements
>       - ScheduledTaskName - Detect unknown or obfuscated task names launching follow-up stages
>       - DestinationIP - Scope multiple IP destinations outside corporate ranges in short sequence
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0641-analytic-0641|AN0641 - Enumeration of global address lists or email account metadata via PowerShell cmdlets (e.g., Get-GlobalAddressList) or MAPI/RPC from non-admin, non-mailserver systems.]]
>     - Log Sources
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - CommandLinePattern - Match variations of Get-GlobalAddressList, Get-Recipient, and related cmdlets.
>       - HostRole - Suppress expected usage on Exchange servers or known IT admin consoles.
>       - TimeWindow - Detect bulk execution patterns in short intervals, often used during recon.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0656-analytic-0656|AN0656 - Phishing attachments executed on Linux systems are detected by linking email logs to file creation in mail directories and subsequent suspicious process execution. Look for unex...]]
>     - Log Sources
>       - Application:Mail - Inbound email attachments logged from MTAs with suspicious metadata
>       - auditd:SYSCALL - execve: Execution of files saved in mail or download directories
>       - NSM:Flow - Outbound traffic from suspicious new processes post-attachment execution
>     - Mutable Elements
>       - AttachmentStoragePaths - Monitored directories for email attachments (e.g., /var/mail, ~/Maildir, ~/Downloads).
>       - ScriptInterpreters - List of interpreters to monitor when spawned by mail clients (e.g., bash, python, perl).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0689-analytic-0689|AN0689 - Processes accessing TCC-protected input APIs or polling HID services without user interaction, or dynamically loaded keylogging frameworks using accessibility privileges]]
>     - Log Sources
>       - macos:unifiedlog - com.apple.securityd, com.apple.tccd
>       - macos:osquery - query: process_events, launchd, and tcc.db access
>     - Mutable Elements
>       - AccessibilityAPIUsage - Detection of programs requesting access to input monitoring (e.g., CGEventTap)
>       - TCCBypassAttempt - Alert if TCC settings are altered or bypassed
>       - SignedBinaryCheck - Tunable based on developer signing status (legitimate software vs unsigned)
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0692-analytic-0692|AN0692 - IAAS (Cloud images/VMs): A new VM/instance is launched from a non-approved or newly-seen image (AMI/GCP Image/Azure Image). On first boot, cloud-init/user-data or embedded agent...]]
>     - Log Sources
>       - AWS:CloudTrail - RunInstances
>       - azure:activity - Microsoft.Compute/virtualMachines/write: imageReference publisher NOT IN allowlist OR plan is new/unknown
>       - WinEventLog:Sysmon - EventCode=1
>       - NSM:Flow - New VM egress to crypto-mining pools or non-approved Internet ranges within minutes of boot
>     - Mutable Elements
>       - ApprovedImageCatalog - Set of golden images/owners and digest/IDs allowed to launch.
>       - UserDataInspection - Whether to alert when userData/cloud-init contains exec or download directives.
>       - FirstBootWindow - Time after start considered first-boot (e.g., ≤30m) for correlation.
>       - VMTagScope - Restrict detection to prod or internet-facing subnets to reduce noise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0076-instance-creation|Instance Creation]]
>       - [[kb/mitre/data-components/DC0080-instance-start|Instance Start]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0693-analytic-0693|AN0693 - Remote/API driven creation **and** start of a container whose image is not on an allow‑list (or is tagged `latest`), executed by a non-admin principal, and/or started with risky...]]
>     - Log Sources
>       - docker:daemon - container_create,container_start
>       - containerd:runtime - CRI CreateContainer/StartContainer with privileged=true OR added capabilities OR host* namespaces
>       - ebpf:syscalls - process execution or network connect from just-created container PID namespace
>       - docker:events - remote API calls to /containers/create or /containers/{id}/start
>     - Mutable Elements
>       - known_images - Environment-specific allow-list of approved images (with digests).
>       - known_admins - Service accounts or CI/CD users permitted to deploy containers.
>       - TimeWindow - Max time between create, start, and first activity to consider events causally linked (default 5m).
>       - RiskThreshold - Minimum number of risky attributes (e.g., unknown image + privileged) to alert.
>       - PrivilegedFlags - Set of runtime flags considered high risk (e.g., --privileged, --cap-add=SYS_ADMIN, hostPID, hostNetwork, /var/run/docker.sock mount).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0077-container-start|Container Start]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0710-analytic-0710|AN0710 - Suspicious reuse of SSH agent sockets across multiple users or processes, anomalous access to ~/.ssh/ or /tmp/ssh-* sockets, and abnormal patterns of lateral movement via SSH wi...]]
>     - Log Sources
>       - auditd:SYSCALL - open or connect syscalls on /tmp/ssh-* or $SSH_AUTH_SOCK
>       - auditd:EXECVE - Execution of ssh/scp/sftp without corresponding authentication log
>       - NSM:Connections - Missing new login event but session activity continues
>     - Mutable Elements
>       - UserContext - Tune alerts for cross-user access to SSH agent sockets.
>       - TimeWindow - Correlate lack of authentication with lateral SSH activity within a short timeframe.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0715-analytic-0715|AN0715 - Execution of known or custom VNC/remote desktop daemons or tunneling agents that initiate external communication after launch]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Flow - outbound connections to RMM services or to unusual destination ports
>     - Mutable Elements
>       - binary_name - Custom-compiled or renamed VNC servers (e.g., x11vnc, tightvncserver) may require local tuning
>       - OutboundIPRange - Destination IP or ASN may shift depending on geolocation of cloud-hosted RMM backends
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0716-analytic-0716|AN0716 - Initiation of remote desktop sessions via AnyDesk, TeamViewer, or Chrome Remote Desktop accompanied by unexpected user logins or system modifications]]
>     - Log Sources
>       - macos:unifiedlog - launch of remote desktop app or helper binary
>       - macos:unifiedlog - network sessions initiated by remote desktop apps
>     - Mutable Elements
>       - process_signature - App may be notarized and signed differently depending on distribution method (App Store vs .pkg)
>       - sandbox_exception - If the remote desktop tool circumvents sandbox, it may produce additional telemetry in local TCC logs
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0728-analytic-0728|AN0728 - Monitor DNS query results where subsequent connections use derived or unusual port numbers not explicitly resolved, especially when tied to suspicious processes. Correlate Sysmo...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - PortDeviationThreshold - Deviation from common service ports (e.g., >1024 when DNS resolved service expects 80/443)
>       - TimeWindow - Correlation window between DNS response and network connection (e.g., 5 minutes)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0730-analytic-0730|AN0730 - Use unified logs to detect unusual DNS responses correlated with subsequent connections to calculated or non-standard ports. Monitor non-browser apps making repeated outbound co...]]
>     - Log Sources
>       - macos:unifiedlog - DNS responses followed by connections to ports outside standard ranges
>       - macos:unifiedlog - Unexpected processes making network calls based on DNS-derived ports
>     - Mutable Elements
>       - ProcessAllowlist - Expected processes allowed to open non-standard ports (e.g., developer tools)
>       - ConnectionVolumeThreshold - Volume of unusual connections needed before flagging as suspicious
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0738-analytic-0738|AN0738 - Detects the use of mail utilities like `mail` or `mailx` to delete mailbox content, or file-level deletion of inbox files from `/var/spool/mail/` or `/var/mail/` following suspi...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - unlink/unlinkat
>     - Mutable Elements
>       - MailFolderPath - Common inbox file locations like /var/spool/mail/, /var/mail/
>       - CommandPattern - Usage of mailx or echo piped to mail followed by deletion
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>   - [[kb/mitre/analytics/AN0741-analytic-0741|AN0741 - Persistent high CPU utilization combined with suspicious command-line execution (e.g., mining tools or obfuscated scripts) and outbound connections to mining/proxy networks.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - Windows:perfmon - High sustained CPU usage by a single process
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TimeWindow - Duration threshold for sustained CPU activity (e.g., >15 minutes)
>       - DestinationIPList - Known mining pool IPs or proxy service endpoints
>       - ExecutableNamePatterns - Regex list of suspicious or known mining tools
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0742-analytic-0742|AN0742 - Abnormal CPU/memory usage by unauthorized processes with outbound connections to known mining pools or using cron jobs/scripts to maintain persistence.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:procfs - Sustained high /proc/[pid]/stat usage
>       - NSM:Flow - Outbound traffic to mining pools or proxies
>     - Mutable Elements
>       - ProcessPath - Location of resource-heavy binaries (e.g., /tmp/.xmr)
>       - CPUThreshold - Acceptable baseline for CPU overuse
>       - KnownMiningDomains - List of domains/IPs for known cryptomining services
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0743-analytic-0743|AN0743 - Background launch agents/daemons with high CPU use and network access to external mining services.]]
>     - Log Sources
>       - macos:unifiedlog - launchctl activity and process creation
>       - macos:unifiedlog - Persistent outbound traffic to mining domains
>     - Mutable Elements
>       - launchdLabel - Suspicious or unknown launch agents
>       - TrafficVolumeThreshold - Outbound bandwidth usage thresholds
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0745-analytic-0745|AN0745 - High CPU usage by unauthorized containers running mining binaries or public proxy tools.]]
>     - Log Sources
>       - containerd:events - New container with suspicious image name or high resource usage
>       - prometheus:metrics - Container CPU/Memory usage exceeding threshold
>       - container:cni - Outbound network traffic to mining proxies
>     - Mutable Elements
>       - ImageName - Suspicious or unknown container image used
>       - CPUQuotaThreshold - Container-level resource limits
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0750-analytic-0750|AN0750 - Logon via RDP or WMI by a user account followed by uncommon command execution, file manipulation, or lateral network connections.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TimeWindow - Correlation window between remote login and post-access activity
>       - LogonUser - Limit to service accounts or privileged users for higher fidelity
>       - RemoteHostList - Allowlisting known admin jumpboxes or deployment tools
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0752-analytic-0752|AN0752 - Remote login via ARD or SSH followed by screensharingd process activity or modification of TCC-protected files.]]
>     - Log Sources
>       - macos:unifiedlog - eventMessage CONTAINS 'screensharingd' or 'AuthorizationRefCreate'
>       - macos:osquery - process_events
>     - Mutable Elements
>       - RemoteService - Differentiate ARD vs SSH access patterns
>       - TargetedPath - Tunable list of sensitive directories or TCC targets
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0760-analytic-0760|AN0760 - Processes like curl, wget, python, socat, or custom binaries initiating TLS/SSL sessions to non-standard destinations. Defender sees abnormal syscalls for connect(), loading of...]]
>     - Log Sources
>       - auditd:SYSCALL - socket/connect with TLS context by unexpected process
>       - linux:syslog - system daemons initiating TLS sessions outside expected services
>       - linux:osquery - Processes linked with libssl or crypto libraries making outbound connections
>     - Mutable Elements
>       - WhitelistedDaemons - Legitimate system services expected to use TLS (e.g., package updates).
>       - CertificateAuthorities - Trusted CAs; flag self-signed or unrecognized certs.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0761-analytic-0761|AN0761 - Applications or launchd jobs initiating encrypted TLS traffic to rare external hosts. Defender observes unified logs showing ssl/TLS API calls by processes not baseline-approved...]]
>     - Log Sources
>       - macos:unifiedlog - Encrypted session initiation by unexpected binary
>       - macos:unifiedlog - Process invoking SSL routines from Security framework
>     - Mutable Elements
>       - DoHResolvers - Known legitimate DoH endpoints to reduce false positives.
>       - PayloadEntropyThreshold - High-entropy traffic deviations used to detect concealed channels.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0828-analytic-0828|AN0828 - Execution of utilities (dd, hdparm, sgdisk) or custom binaries attempting to overwrite disk boot structures (/dev/sda MBR sector or partition tables). Detection correlates shell...]]
>     - Log Sources
>       - auditd:SYSCALL - write syscalls to /dev/sd* targeting offset 0
>       - auditd:EXECVE - Execution of dd/sgdisk with arguments writing to sector 0 or partition table
>     - Mutable Elements
>       - TargetDevices - Define specific device paths to monitor (e.g., /dev/sda, /dev/nvme0n1).
>       - OffsetThreshold - Focus on suspicious writes at disk offsets corresponding to MBR/partition structures.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0054-drive-access|Drive Access]]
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
>   - [[kb/mitre/analytics/AN0839-analytic-0839|AN0839 - Monitor for in-process mmap + mprotect + execve/execveat activity where memory permissions are changed from writable to executable inside the same process without a correspondin...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:MMAP - memory region with RWX permissions allocated
>     - Mutable Elements
>       - ProcessNameScope - Uncommon for service binaries to call memfd_create; detection tuned for high-risk processes.
>       - RWXMemoryThreshold - Adjust threshold for allowed RWX allocations to reduce false positives in JIT runtimes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0842-analytic-0842|AN0842 - A remote source rapidly touches a short sequence of closed ports (SYN→RST/S0) on a Windows host. Within a short window the host changes firewall state (WFP rule added/modified o...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Microsoft-Windows-Windows Firewall With Advanced Security/Firewall - EventCode=2004, 2005, 2006
>     - Mutable Elements
>       - TimeWindow - Seconds to correlate knock sequence → rule change → successful connect (60–300s typical).
>       - MinSequenceLen - Minimum number of distinct destination ports in the sequence (≥3 by default).
>       - RuleChangeAllowList - Accounts/processes allowed to adjust Windows Firewall (e.g., update agents).
>       - WatchedPorts - Ports of interest to flag when opened (e.g., 22,23,2323,8022,3389,8080).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0843-analytic-0843|AN0843 - A source performs a short closed-port sequence; the host then modifies iptables/nftables/ufw rules or starts a daemon binding a new socket, followed by a successful connection f...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Commands that alter firewall or start listeners: iptables|nft|ufw|firewall-cmd|pfctl|systemctl start sshd/telnet/dropbear; raw-socket/libpcap tools (tcpdump, tshark, nmap --raw).
>       - auditd:SYSCALL - socket/bind: New bind() to a previously closed port shortly after the sequence.
>       - NSM:Flow - Knock pattern: repeated REJ/S0 across ≥MinSequenceLen ports from same src_ip then SF success.
>     - Mutable Elements
>       - ServicePort - Candidate port expected to open after knock (e.g., 22/2323).
>       - KnockTolerance - Max seconds between hits inside the sequence.
>       - MgmtAllowList - Automation allowed to change firewall/daemon state (config mgmt, orchestration).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0844-analytic-0844|AN0844 - A source performs a closed-port sequence; the endpoint enables a PF/socketfilterfw rule or a background process binds a port; then a successful connection completes from the sam...]]
>     - Log Sources
>       - macos:unifiedlog - exec: Execution of pfctl, socketfilterfw, launchctl start ssh/telnet, libpcap consumers.
>       - macos:unifiedlog - Firewall/PF anchor load or rule change events.
>       - NSM:Flow - Sequence of REJ/S0 then SF success from same src_ip within TimeWindow.
>     - Mutable Elements
>       - PFAnchorPaths - Anchors/confs to monitor (/etc/pf.conf, /etc/pf.anchors/*).
>       - DevMode - Suppress expected PF testing on developer devices.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0846-analytic-0846|AN0846 - Adversary enumeration of local user accounts using Net.exe, WMI, or PowerShell.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - CommandLinePattern - Detects variations of 'net user', 'net localgroup', 'Get-LocalUser'.
>       - UserContext - Restrict monitoring to low-privileged or unexpected users executing enumeration.
>       - TimeWindow - Tune for bursts of enumeration commands in short succession.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0848-analytic-0848|AN0848 - Enumeration of macOS local users using dscl, id, dscacheutil, or /etc/passwd access.]]
>     - Log Sources
>       - macos:unifiedlog - None
>     - Mutable Elements
>       - CommandLine - Monitor dscl . list /Users, dscacheutil -q user, id -un.
>       - InteractiveSession - Focus on enumeration from non-console users or untrusted apps.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0849-analytic-0849|AN0849 - Enumeration of local ESXi accounts using esxcli or vSphere API from unauthorized sessions.]]
>     - Log Sources
>       - vpxd.log - vCenter Management
>       - esxi:shell - Shell Execution
>     - Mutable Elements
>       - CommandPattern - Look for 'esxcli system account list' and API calls from unusual sources.
>       - SessionType - Restrict detection to interactive sessions vs. maintenance/automation jobs.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0850-analytic-0850|AN0850 - Exploitation of system or application vulnerability (e.g., CVE-based exploit) followed by service crash, restart, or repeated failure within a short time frame, impacting applic...]]
>     - Log Sources
>       - WinEventLog:Application - EventCode=1000
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:System - EventCode=7031, 7034
>     - Mutable Elements
>       - TimeWindow - Time window between repeated service crashes or restarts (e.g., 5 crashes within 1 hour)
>       - TargetApplication - Critical applications to monitor based on environment (e.g., web server, database, VPN)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>   - [[kb/mitre/analytics/AN0852-analytic-0852|AN0852 - Application crash or repeated restart cycle triggered by malformed input or exploit file, observed via unified logs and process crash monitoring.]]
>     - Log Sources
>       - macos:unifiedlog - Crash log entries for a process receiving malformed input or known exploit patterns
>       - macos:unifiedlog - Unusual child process tree indicating attempted recovery after crash
>     - Mutable Elements
>       - CrashSignature - Binary crash hash or affected dylib for distinguishing malicious faults from benign ones
>       - InputVector - File, IPC, or network-based input that may be triggering exploitation (e.g., PDF file, POST request)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0868-analytic-0868|AN0868 - Detection of inconsistencies between reported sensor health and actual process/service state. For example, Windows Defender tray icon/UI showing healthy status while correspondi...]]
>     - Log Sources
>       - WinEventLog:System - EventCode=7036
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - ServiceNameList - Monitored list of critical security service names; environment-specific.
>       - FakeUIProcessPatterns - Patterns of filenames or paths mimicking Windows Security GUI elements.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>   - [[kb/mitre/analytics/AN0869-analytic-0869|AN0869 - Monitoring for discrepancies between system daemon/service state and reported health messages (e.g., syslog shows AV/IDS daemon stopped, but spoofed messages claim it is still r...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of binaries/scripts presenting false health messages for security daemons
>       - linux:syslog - Service stop or disable messages for security tools not reflected in SIEM alerts
>     - Mutable Elements
>       - SecurityDaemonList - Names of AV/IDS/EDR daemons monitored in Linux environments.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0870-analytic-0870|AN0870 - Detection of fake or spoofed macOS Security & Privacy GUIs showing healthy status after XProtect, Gatekeeper, or AV processes are disabled. Correlates user-space UI process crea...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of processes mimicking Apple Security & Privacy GUIs
>       - macos:unifiedlog - Termination or disabling of XProtect, Gatekeeper, or third-party AV daemons
>     - Mutable Elements
>       - TrustedDaemonList - Monitored list of macOS security daemons such as XProtect, Gatekeeper, or third-party AV.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0875-analytic-0875|AN0875 - Detects suspicious execution of network monitoring tools (e.g., Wireshark, tshark, Microsoft Message Analyzer), driver loading indicative of promiscuous mode, or non-admin user...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:System - EventCode=7045
>     - Mutable Elements
>       - ToolNames - Adjust list of known sniffing tools based on environment and known administrator usage.
>       - TimeWindow - Tune time of day or frequency of capture sessions to reduce false positives from authorized use.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>   - [[kb/mitre/analytics/AN0876-analytic-0876|AN0876 - Correlates interface mode changes to promiscuous with execution of sniffing tools like tcpdump, tshark, or custom pcap libraries. Detects abnormal NIC configurations and unautho...]]
>     - Log Sources
>       - auditd:SYSCALL - execve, setifflags
>       - auditd:SYSCALL - promiscuous mode transitions (ioctl or ifconfig)
>       - networkconfig  - interface flag PROMISC, netstat | ip link | ethtool
>     - Mutable Elements
>       - InterfaceList - Limit analysis to external interfaces (e.g., eth0, wlan0) and exclude virtual adapters.
>       - PromiscuousSessionThreshold - Raise alerts if interface remains in PROMISC longer than threshold duration.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0877-analytic-0877|AN0877 - Detects enabling of interface sniffing via packet capture tools or AppleScript triggering `tcpdump`. Leverages Unified Logs and process lineage to identify suspicious use of `pf...]]
>     - Log Sources
>       - macos:unifiedlog - eventMessage = 'promiscuous'
>       - macos:osquery - process_events where path like '%tcpdump%'
>       - fs:fsusage - access to BPF devices or interface IOCTLs
>     - Mutable Elements
>       - AllowedTools - Whitelist Apple-native tools used by IT admins and mobile device management (MDM).
>       - UserContext - Prioritize detections from non-admin or low-privilege users performing packet captures.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0883-analytic-0883|AN0883 - Execution of destructive utilities (dd, shred, wipe) targeting block devices, or processes invoking syscalls to directly overwrite /dev/sd* or /dev/nvme* partitions. Correlate a...]]
>     - Log Sources
>       - auditd:SYSCALL - open/write syscalls to block devices (/dev/sd*, /dev/nvme*)
>       - auditd:EXECVE - Execution of dd, shred, or wipe with arguments targeting block devices
>     - Mutable Elements
>       - TargetDevices - Exclude removable drives or designated partitions that may be overwritten during maintenance.
>       - EntropyThreshold - Tune detection for pseudorandom write patterns to reduce false positives during high-volume I/O.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0054-drive-access|Drive Access]]
>   - [[kb/mitre/analytics/AN0886-analytic-0886|AN0886 - Unusual service stop events, termination of AV/EDR processes, registry modifications disabling security tools, and firewall/defender configuration changes. Correlate process cre...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:System - EventCode=7045
>       - WinEventLog:Sysmon - EventCode=12
>     - Mutable Elements
>       - ProcessWhitelist - Exclude authorized administrative tools that stop services during maintenance.
>       - ServiceNamePatterns - Refine which services are considered security-critical (e.g., AV, EDR, firewall).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0056-windows-registry-key-creation|Windows Registry Key Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>   - [[kb/mitre/analytics/AN0887-analytic-0887|AN0887 - Execution of commands that stop or kill processes associated with logging or security daemons (auditd, syslog, falco). Detect modifications to iptables or disabling SELinux/AppA...]]
>     - Log Sources
>       - auditd:EXECVE - systemctl stop auditd, kill -9 <pid>, or modifications to /etc/selinux/config
>       - auditd:SYSCALL - kill syscalls targeting logging/security processes
>       - linux:syslog - iptables or nftables rule changes
>     - Mutable Elements
>       - ServiceList - Adjust monitored security service names depending on host configuration.
>       - TimeWindow - Correlate multiple kill/stop events in short succession.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0033-process-termination|Process Termination]]
>       - [[kb/mitre/data-components/DC0051-firewall-rule-modification|Firewall Rule Modification]]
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
>   - [[kb/mitre/analytics/AN0903-analytic-0903|AN0903 - Detects usage of commands or binaries (e.g., netstat, PowerShell Get-NetTCPConnection) and WMI or API calls to enumerate local or remote network connections.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - SuspiciousParentProcesses - Non-standard binaries launching PowerShell or netstat (e.g., winword.exe spawning powershell.exe).
>       - TimeWindow - Correlates discovery behavior before lateral movement or credential access.
>       - CommandPatternList - Regex or keyword patterns to match discovery utilities (e.g., `netstat`, `Get-NetTCPConnection`).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0904-analytic-0904|AN0904 - Detects use of netstat, ss, lsof, or custom shell scripts to list current network connections. Often paired with privilege escalation or staging.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:cli - command logging
>     - Mutable Elements
>       - UtilityNameList - List of binaries used for discovery (e.g., netstat, ss, lsof).
>       - UserContextScope - Limit detection to non-administrative or service accounts performing enumeration.
>       - ExecutionFrequencyThreshold - Unusual number of executions within a short time window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0905-analytic-0905|AN0905 - Detects shell-based enumeration of active connections using `netstat`, `lsof -i`, or AppleScript-based system discovery.]]
>     - Log Sources
>       - macos:osquery - process_events
>     - Mutable Elements
>       - ShellCommandWatchlist - Matches terminal commands like `lsof -i`, `netstat`, or scripts issued via Automator or AppleScript.
>       - TerminalBinaryDenylist - Tracks execution of networking discovery tools by apps outside Terminal.app or iTerm.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0911-analytic-0911|AN0911 - Execution of virtualization binaries (Parallels, VMware Fusion, VirtualBox) with arguments to hide UI. File monitoring for plist modifications indicating hidden virtualization b...]]
>     - Log Sources
>       - macos:unifiedlog - Process execution for VBoxHeadless, prl_vm_app, vmware-vmx
>       - macos:unifiedlog - Plist modifications containing virtualization run configurations
>     - Mutable Elements
>       - PlistKeyScope - Focus monitoring on UI suppression or VM auto-run keys.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0922-analytic-0922|AN0922 - Unusual process (e.g., `rundll32`, `mshta`, `wscript`, or custom payloads) initiates network connection to external IPs/domains that proxy C2 traffic, often over uncommon ports...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Microsoft-Windows-Windows Defender/Operational - Unusual external domain access
>     - Mutable Elements
>       - DestinationASN - Adjust for known benign but high-risk infrastructure (e.g., hosting providers like DigitalOcean, OVH, etc.).
>       - ParentProcess - Detect suspicious lineage—proxy tools launched from script interpreters or LOLBins.
>       - EntropyThreshold - Tune based on expected randomness in outbound request payloads.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0923-analytic-0923|AN0923 - `curl`, `wget`, `ncat`, `socat`, or custom binaries initiate outbound traffic to Internet-based proxies (e.g., via VPS or CDN). Behavior may include reverse shell constructs or...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Flow - conn.log or http.log
>       - NSM:Flow - alert log
>     - Mutable Elements
>       - CommandLinePattern - Regex or command substring matches indicative of dynamic proxy setup.
>       - ExternalIPList - Tunable list of IPs or ASNs related to known proxy/VPS abuse.
>       - UserContext - Unexpected users running networking tools (e.g., www-data, apache).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0924-analytic-0924|AN0924 - AppleScript or terminal sessions launch tools (`curl`, `nc`, `ssh`) to external IPs not commonly accessed. Outbound connections are made by LaunchAgents/LaunchDaemons, often mas...]]
>     - Log Sources
>       - macos:unifiedlog - process logs
>       - NSM:Flow - pf firewall logs
>       - macos:osquery - launchd or network_events
>     - Mutable Elements
>       - LaunchAgentPath - Detect persistence used to restart proxy after reboot.
>       - ExternalPort - Often high or non-standard ports, configurable for outbound proxy detection.
>       - ProcessReputation - Flag unsigned or anomalous binaries making external connections.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0925-analytic-0925|AN0925 - ESXi shell or guest VM tools initiate external connections via scripted traffic forwarding to Internet-based proxies. Detected by firewall or shell audit logs showing outbound c...]]
>     - Log Sources
>       - esxi:shell - None
>       - esxi:vmkernel - None
>       - NSM:Flow - conn.log
>     - Mutable Elements
>       - VMOutboundPatterns - Detect when VMs communicate with Internet IPs not in workload profiles.
>       - ProxyHostPattern - Regex for proxy-related tools/scripts executed on the host.
>       - ConnectionDirectionality - Outbound only connections from ESXi to new IPs.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0928-analytic-0928|AN0928 - Shell scripts or binaries implement custom mapping tables (tr/sed/awk/golang/rust/python encode loops), or emit long high-entropy tokens that fail Base64/Hex validation → correl...]]
>     - Log Sources
>       - auditd:SYSCALL - execve of interpreters (python, perl), custom binaries, or shell utilities with long arguments containing non-standard tokens
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - NSM:Flow - http: HTTP bodies/headers contain long tokens with non-standard alphabets or constant-size periodic POSTs
>     - Mutable Elements
>       - EntropyThreshold - Payload entropy minimum.
>       - TokenLengthThreshold - Length threshold for suspect tokens.
>       - BytesOutToInRatio - Asymmetry cutoff for flows.
>       - TimeWindow - Correlation join window.
>       - KnownEncoders - Legitimate internal tools/agents.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0929-analytic-0929|AN0929 - EndpointSecurity/Unified Logs show processes generating custom alphabets or long high-entropy, non-standard tokens → network logs (PF/Zeek/EDR) show asymmetric beacons, protocol...]]
>     - Log Sources
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC: arguments contain long, non-standard tokens / custom alphabets
>       - PF:Logs - high out:in ratio or fixed-size periodic flows
>       - NSM:Flow - http: suspicious long tokens with custom alphabets in body/headers
>     - Mutable Elements
>       - EntropyThreshold - Payload entropy minimum.
>       - TokenLengthThreshold - Minimum suspicious token length.
>       - BytesOutToInRatio - Asymmetry threshold.
>       - TimeWindow - Correlation window.
>       - AllowedSignedBinaries - Signed binaries that legitimately implement custom encoders.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0930-analytic-0930|AN0930 - ESXi shell or scripts produce long, high-entropy tokens (non-standard alphabets) in shell.log/hostd, followed by outbound flows (NSX/Zeek) with asymmetric ratios or protocol mis...]]
>     - Log Sources
>       - esxi:shell - commands containing long non-standard tokens or custom lookup tables
>       - esxi:hostd - unexpected script invocations producing long encoded strings
>       - NSM:Flow - network_flow: bytes_out >> bytes_in, fixed packet sizes/intervals to non-approved CIDRs
>       - NSM:Flow - http: HTTP bodies from ESXi host IPs containing long, non-standard tokens
>     - Mutable Elements
>       - MgmtCIDRs - CIDRs allowed for normal ESXi mgmt/backup.
>       - BytesOutToInRatio - Asymmetry cutoff (e.g., ≥3).
>       - TokenLengthThreshold - Minimum token length.
>       - TimeWindow - Correlation window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0931-analytic-0931|AN0931 - Remote Desktop (RDP) logon by a user followed by unusual process execution, file access, or lateral movement activity within a short timeframe.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Security - EventCode=4778, EventCode=4779
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TimeWindow - Temporal threshold to correlate login with post-login activity (e.g., 5 minutes)
>       - UserContext - Tune for non-admin users or service accounts expected to use RDP
>       - ProcessList - Define suspicious post-login processes such as cmd.exe, powershell.exe, certutil.exe
>       - HostAccessPatterns - Scope detection to uncommon or first-time access between source and destination hosts
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN0943-analytic-0943|AN0943 - Detects creation of scheduled tasks via `at.exe` or WMI `Win32_ScheduledJob` class, followed by execution of anomalous processes by svchost.exe or taskeng.exe.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4698
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TaskUser - Unusual users creating jobs (e.g., non-admin accounts or service users).
>       - ExecutionTimeWindow - Delay between task registration and execution.
>       - CommandLinePattern - Unexpected script or binary execution (e.g., cmd.exe /c PowerShell payload).
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0954-analytic-0954|AN0954 - Use of stolen Kerberos tickets or token impersonation resulting in logon sessions from accounts without expected interactive logon events.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TimeWindow - Allows tuning of how far apart related logon and process events can be correlated
>       - UserContext - Customize for high-value or service accounts with restricted access policies
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0966-analytic-0966|AN0966 - Detection of pbpaste/pbcopy clipboard access by processes without terminal sessions or linked to launch agents, potentially staged for collection.]]
>     - Log Sources
>       - macos:unifiedlog - process
>     - Mutable Elements
>       - ExecutionChainLength - How many chained or embedded processes to track for correlation.
>       - TerminalSession - Whether the pbpaste/pbcopy action is tied to a user terminal.
>       - BinaryPath - Adjust if clipboard tooling is relocated (e.g., /opt/empyre/pbpaste).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0967-analytic-0967|AN0967 - Detection of xclip or xsel access to clipboard buffers outside of user terminal context, especially when chained to staging (gzip, base64) or network exfiltration (curl, scp).]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - ClipboardCommand - Tool used (xclip, xsel, custom clipboard-read binary).
>       - CorrelationWindow - Temporal window to chain staging or network activity with clipboard access.
>       - TTYLinked - Was access linked to interactive user TTY?
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0969-analytic-0969|AN0969 - High-volume packet generation by local processes (e.g., PowerShell, cmd, curl.exe) or network service processes resulting in excessive outbound traffic over short time window, c...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - PacketRateThreshold - Defines the burst threshold (e.g., 10,000 pps) above which activity should be flagged as anomalous.
>       - TimeWindow - Duration over which to aggregate and analyze flow volume.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0970-analytic-0970|AN0970 - Kernel or userland processes generating high-rate network traffic (ICMP, UDP, TCP SYN) beyond expected interface throughput or user behavior norms.]]
>     - Log Sources
>       - auditd:SYSCALL - connect or sendto system call with burst pattern
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - SyscallBurstCount - Threshold of repeated socket calls within a short interval indicating flood behavior.
>       - UserContext - Restrict to non-admin user traffic unless elevated access is detected.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0971-analytic-0971|AN0971 - Excessive outbound traffic via `ping`, `curl`, or custom scripts indicating flooding behavior, especially with no UI context or user interaction.]]
>     - Log Sources
>       - macos:unifiedlog - process created with repeated ICMP or UDP flood behavior
>       - macos:unifiedlog - sudden burst in outgoing packets from same PID
>     - Mutable Elements
>       - BurstTimeWindow - Tunable range (e.g., 15s, 30s) for detecting packet floods.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0981-analytic-0981|AN0981 - Invocation of built-in commands like screencapture or use of undocumented APIs from suspicious parent processes.]]
>     - Log Sources
>       - macos:unifiedlog - process: exec
>     - Mutable Elements
>       - CommandLineRegex - Customize regex for flag detection (e.g., `screencapture -x`) based on usage patterns
>       - ParentProcessName - May vary depending on expected screencapture behavior (Terminal vs remote agent)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0982-analytic-0982|AN0982 - Use of tools like xwd or import to generate screenshots, especially under non-GUI parent processes.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - TerminalSession - Filter based on TTY sessions or remote terminal usage
>       - ExecutablePath - Match against known location of xwd/import binaries or renamed variants
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0989-analytic-0989|AN0989 - Monitors for processes reading sensitive files then immediately initiating unusual outbound connections or bulk transfer sessions over persistent sockets, particularly with encr...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - connect
>       - NSM:Flow - conn.log + files.log + ssl.log
>       - NSM:Flow - session stats with bytes_out > bytes_in
>     - Mutable Elements
>       - OutboundEntropyScore - Threshold for high-entropy payloads indicative of encoded or encrypted exfil data.
>       - ConnectionDuration - Defines length of time over which transfer size must be aggregated to trigger detection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0990-analytic-0990|AN0990 - Detects unauthorized applications or scripts accessing sensitive data followed by establishing encrypted outbound communication to rare external destinations or with abnormal by...]]
>     - Log Sources
>       - macos:unifiedlog - eventMessage = 'open', 'sendto', 'connect'
>       - macos:osquery - socket_events
>       - macos:osquery - process_events
>     - Mutable Elements
>       - ParentProcessAncestry - Enables defenders to tune legitimate vs. suspicious lineage (e.g., launchd → curl is uncommon).
>       - ProtocolList - Focus detection on unusual protocols (e.g., IRC, FTP, DNS over HTTPS).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0997-analytic-0997|AN0997 - Detection of execution of legacy scripting runtimes (e.g., older versions of Python, Bash, or PowerShell Core) lacking auditing. Monitoring for changes to EFI or system boot fil...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of older or non-standard interpreters
>       - macos:unifiedlog - Modifications or writes to EFI system partition for downgraded bootloaders
>     - Mutable Elements
>       - ApprovedInterpreterVersions - Defines the minimal version of interpreters expected; older versions flagged as downgrade attempts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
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
>   - [[kb/mitre/analytics/AN1012-analytic-1012|AN1012 - Burst of incomplete TCP handshakes (e.g., SYN floods) or uncorrelated ACK packets targeting the state table resulting in OS resource exhaustion.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Microsoft-Windows-TCPIP - Connection queue overflow or failure to allocate TCP state object
>       - NSM:Firewall - High rate of inbound TCP SYN or ACK packets with missing 3-way handshake completion
>     - Mutable Elements
>       - TimeWindow - Threshold for burst traffic over short period (e.g., 30s - 2min)
>       - ConnectionRateThreshold - SYN/ACK packet rate threshold that triggers investigation
>       - ProcessParentCheck - Whether parent process of flooding tool is a known admin shell or unexpected context
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1013-analytic-1013|AN1013 - Flood of spoofed SYN or ACK packets causing exhaustion of OS TCP state table, potentially via user-space utilities or kernel-level DoS agents.]]
>     - Log Sources
>       - auditd:SYSCALL - Invocation of packet generation tools (e.g., hping3, nping) or fork bombs
>       - NSM:Flow - High volumes of SYN/ACK packets with unacknowledged TCP handshakes
>       - NSM:Flow - TCP: possible SYN flood or backlog limit exceeded
>     - Mutable Elements
>       - AmplificationThreshold - Volume of fake TCP requests before OS begins degradation
>       - Interface - Which network interface is being targeted or impacted
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1014-analytic-1014|AN1014 - Adversary tool/script issuing mass SYN/ACK floods that degrade OS responsiveness and interrupt service response on macOS endpoints.]]
>     - Log Sources
>       - macos:unifiedlog - network stack resource exhaustion, tcp_accept queue overflow, repeated resets
>       - macos:osquery - Execution of flooding tools or compiled packet generators
>       - NSM:Firewall - Anomalous TCP SYN or ACK spikes from specific source or interface
>     - Mutable Elements
>       - SystemLoadThreshold - Observed CPU/network degradation level that triggers response
>       - ToolExecutionPath - Where DoS tools are commonly dropped or compiled
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1015-analytic-1015|AN1015 - Execution of utilities (e.g., ping, tracert, Test-NetConnection) or scripted methods to test Internet connectivity by interacting with external IPs/domains.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Security - EventCode=5156, 5157
>     - Mutable Elements
>       - DestinationIP - Tunable external IP ranges or domains used to verify Internet access (e.g., 8.8.8.8, example.com)
>       - TimeWindow - Cluster rapid test connections with command execution in < 60 seconds
>       - UserContext - Filter out known admin/script contexts to reduce false positives
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1016-analytic-1016|AN1016 - Execution of ping, traceroute, or curl/wget against public IPs/domains to verify Internet reachability.]]
>     - Log Sources
>       - auditd:EXECVE - execve
>       - linux:syslog - network
>     - Mutable Elements
>       - DomainPatterns - Regex for common test domains like example.com, google.com
>       - ProtocolType - Adjust focus to ICMP, HTTP, or mixed protocol testing
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1017-analytic-1017|AN1017 - Execution of ping, traceroute, or network utility tools to external destinations; may include `scutil` or system_profiler.]]
>     - Log Sources
>       - macos:unifiedlog - process
>     - Mutable Elements
>       - ExecutionFrequency - Rare use of ICMP utilities may be tuned based on user/host baselines
>       - EnrichmentLevel - Tune data joins with parent process and user activity context
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN1020-analytic-1020|AN1020 - Suspicious processes (e.g., Tor clients, relays, unknown binaries) launch with sustained encrypted outbound traffic to known anonymity infrastructure (e.g., Tor, I2P), and may r...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>       - dns:query - Outbound resolution to hidden service domains (e.g., `.onion`)
>     - Mutable Elements
>       - DomainCategory - Can be tuned to `.onion`, I2P, or suspicious CDN domains.
>       - ProcessParent - Detect known-good vs. abnormal launching binaries (e.g., mshta spawning Tor).
>       - ConnectionDuration - Threshold for persistent connections over known relay ports (e.g., 9050).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1021-analytic-1021|AN1021 - Tools such as `tor`, `nglite`, `proxychains`, `chisel`, or custom daemons repeatedly initiate outbound sessions to multiple nodes before final destination. This behavior is abno...]]
>     - Log Sources
>       - auditd:SYSCALL - execve for proxy tools
>       - NSM:Flow - conn.log + ssl.log with Tor fingerprinting
>       - Netfilter/iptables - Forwarded packets log
>     - Mutable Elements
>       - ExecutablePath - Match known proxy tools, tuned for environment.
>       - RelayCount - Detect outbound chaining behavior through >2 IPs in short succession.
>       - ProtocolType - Allow filtering by ICMP, TCP/443, UDP for obfuscation channels.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1022-analytic-1022|AN1022 - LaunchAgents or LaunchDaemons initiate persistent Tor or relay processes that make encrypted outbound connections. May be paired with sandbox bypasses or unsigned executables co...]]
>     - Log Sources
>       - macos:unifiedlog - process, socket, and DNS logs
>       - macos:osquery - process_events + launchd
>       - macos:unifiedlog - forwarded encrypted traffic
>     - Mutable Elements
>       - LaunchdLabel - Regex for masking patterns in LaunchAgents with proxy behavior.
>       - UnsignedBinary - Allow for exceptions for known unsigned binaries.
>       - SOCKSPortUsage - Monitor local 9050/9150 activity and rerouted system traffic.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1025-analytic-1025|AN1025 - Detection of domain group enumeration through command-line utilities such as 'net group /domain' or PowerShell cmdlets, followed by suspicious access to API calls or LSASS memory.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - TimeWindow - Adjustable window to track chained discovery activity (e.g., 5-10 minutes).
>       - UserContext - Tune to focus on non-admin users or service accounts performing enumeration.
>       - ProcessLineageDepth - How far back the parent-child process chain is correlated.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1026-analytic-1026|AN1026 - Behavioral detection of domain group enumeration via ldapsearch or custom scripts leveraging LDAP over the network.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:syslog - sshd logs
>       - NSM:Flow - ldap.log
>     - Mutable Elements
>       - LDAPQueryDepth - Tunable based on number of LDAP queries before flagging suspicious behavior.
>       - CommandPattern - Pattern matching against common ldapsearch or shell enumeration flags.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1027-analytic-1027|AN1027 - Enumeration of domain groups using dscacheutil or dscl commands, often following initial login or domain trust queries.]]
>     - Log Sources
>       - macos:unifiedlog - process events
>     - Mutable Elements
>       - CommandSignatureThreshold - Defines how strictly command patterns must match known enumeration syntax.
>       - TimeWindow - Adjustable window to correlate chained behavior such as group enumeration followed by user targeting.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN1031-analytic-1031|AN1031 - Detects adversarial abuse of WMI to execute local or remote commands via WMIC, PowerShell, or COM API through a multi-event chain: process creation, command execution, and corre...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:WMI - EventCode=5857, 5858, 5860, 5861
>     - Mutable Elements
>       - WMIQueryScope - Restrict detection scope to suspicious WMI namespaces like `\root\cimv2`, `\root\subscription`.
>       - TimeWindow - Set maximum allowable time window to correlate WMI process creation and remote connections.
>       - UserContext - Tune based on interactive vs. system-level execution (e.g., via SYSTEM or low-privileged users).
>       - RemoteDestinationThreshold - Number of unique remote hosts contacted using WMI within a time window.
>       - SuspiciousCommandPatterns - Regex patterns to identify adversary-like usage (e.g., `wmic process call`, `powershell Invoke-WmiMethod`).
>     - Data Components
>       - [[kb/mitre/data-components/DC0008-wmi-creation|WMI Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1045-analytic-1045|AN1045 - Monitor for suspicious use of Windows API calls such as IsDebuggerPresent() and NtQueryInformationProcess(), or processes manually checking the BeingDebugged flag in the Process...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - etw:Microsoft-Windows-Kernel-Process - NtQueryInformationProcess
>     - Mutable Elements
>       - ApiCallFrequencyThreshold - Number of repeated debug-related API calls allowed before raising an alert
>       - ProcessAllowList - Legitimate debuggers or developer tools that may trigger similar behaviors
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN1052-analytic-1052|AN1052 - Execution of PowerShell commands that modify mailbox permissions using Exchange cmdlets (e.g., Add-MailboxPermission), often tied to BEC or post-compromise persistence.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - m365:unified - PowerShell: Add-MailboxPermission
>     - Mutable Elements
>       - PowerShellCmdletFilter - Exchange cmdlets to include or exclude based on scope (e.g., Add-MailboxPermission, Set-MailboxFolderPermission).
>       - ExecutionParent - Flag suspicious script or interactive shell launch by non-admins.
>       - TimeWindow - Window in which Add-MailboxPermission is followed by anomalous usage (e.g., SendAs events).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN1057-analytic-1057|AN1057 - Detects processes performing network enumeration (e.g., port scans, service probing) by correlating process creation, socket connections, and sequential destination IP probing w...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - ScanRateThreshold - Defines the number of unique destination IPs or ports accessed within a time window that may indicate a scan.
>       - KnownScannerExeList - List of binaries allowed to scan or used by IT (e.g., Nmap, Nessus).
>       - TimeWindow - Temporal bounds for correlating sequential connections (e.g., 60 seconds).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1058-analytic-1058|AN1058 - Detects use of network scanning utilities or scripts performing rapid connections to multiple services or hosts using auditd and netflow/pcap telemetry.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Flow - Outbound TCP SYN or UDP to multiple ports/hosts
>     - Mutable Elements
>       - PortScanThreshold - Defines number of ports targeted per host within a short period.
>       - ToolPatternRegex - Regex to match common scanner arguments (e.g., `nmap -sS`, `nc -zv`).
>       - ExpectedScanSources - Trusted IPs or systems performing routine discovery.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1059-analytic-1059|AN1059 - Detects Bonjour-based mDNS enumeration or use of system tools (e.g., dns-sd, nmap) to find active services via multicast probing or targeted scans.]]
>     - Log Sources
>       - macos:unifiedlog - dns-sd, mDNSResponder, socket activity
>       - macos:osquery - process_events
>     - Mutable Elements
>       - MDNSServiceQueryPatterns - mDNS queries such as _ssh._tcp.local that may indicate service discovery.
>       - UserContext - Adjust alerting based on whether discovery activity originates from a background daemon vs. interactive session.
>       - ScanToolList - Expected tools that could trigger mDNS or TCP/UDP scans (e.g., dns-sd, nmap).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1060-analytic-1060|AN1060 - Detects lateral discovery or container breakout attempts using netcat, curl, or custom binaries probing other services within the same namespace or VPC subnet.]]
>     - Log Sources
>       - ebpf:syscalls - socket connect
>       - ebpf:syscalls - execve
>       - containerd:runtime - container-level outbound traffic events
>     - Mutable Elements
>       - ExecutablePath - Custom or renamed versions of tools may use different paths
>       - TimeWindow - Aggregation interval for identifying anomalous traffic
>       - NetworkDestinationCount - Tunable count of unique destinations to classify discovery
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1081-analytic-1081|AN1081 - Detects bash, sh, zsh, or BusyBox shell execution initiated via remote sessions, unauthorized users, or embedded within secondary script interpreters. Focus is on chained behavi...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:osquery - socket_events
>       - linux:syslog - auth.log / secure.log
>     - Mutable Elements
>       - ExecutableName - Detect variants like /bin/sh, /usr/local/bin/zsh, /bin/busybox sh.
>       - UserContext - Shell used by service accounts, root, or rare accounts.
>       - ParentProcess - Shell invoked by unexpected parents (e.g., curl, mail, apache2).
>       - TimeWindow - Execution outside maintenance windows or normal activity periods.
>       - CommandLinePattern - Flags use of loops, download commands, chaining (|, &&), or reverse shells.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1100-analytic-1100|AN1100 - Adversary spawns a process or script to enumerate installed software using WMI, registry, or PowerShell, potentially followed by additional discovery or evasion behavior.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:PowerShell - Execution of 'Get-WmiObject Win32_Product' or similar PowerShell cmdlets
>     - Mutable Elements
>       - TimeWindow - Detection may be scoped to multiple discovery commands within a short timeframe.
>       - ParentProcess - Tuning based on whether discovery activity stems from suspicious versus approved management tools.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1101-analytic-1101|AN1101 - Adversary invokes 'dpkg -l', 'rpm -qa', or other package managers via shell or script to enumerate installed software.]]
>     - Log Sources
>       - auditd:SYSCALL - Execution of dpkg, rpm, or other package manager with list flag
>       - linux:shell - Manual invocation of software enumeration commands via interactive shell
>     - Mutable Elements
>       - ScriptName - Path to the wrapper script that invokes enumeration commands.
>       - TTYContext - Scope detection to interactive vs. background shell contexts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1102-analytic-1102|AN1102 - Adversary runs 'system_profiler SPApplicationsDataType' or queries plist files to enumerate software via Terminal or scripts.]]
>     - Log Sources
>       - macos:unifiedlog - Execution of system_profiler or osascript invoking enumeration
>       - auditd:SYSCALL - Command line arguments including SPApplicationsDataType
>     - Mutable Elements
>       - AppScope - Whether enumeration targets user apps or system apps.
>       - ProcessGroup - Parent process or scripting environment (e.g., Python, osascript).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1111-analytic-1111|AN1111 - Detects abuse of AuthorizationExecuteWithPrivileges API to gain elevated privileges via user credential prompts, typically through invocation of /usr/libexec/security_authtrampo...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of /usr/libexec/security_authtrampoline or child processes originating from non-trusted binaries triggering credential prompts
>       - macos:unifiedlog - Calls to AuthorizationExecuteWithPrivileges() observed via Apple System Logger or security_auditing tools
>       - macos:unifiedlog - User credential prompt events without associated trusted installer package
>     - Mutable Elements
>       - BinaryReputationList - Allow list of trusted binaries invoking elevation prompts
>       - TimeWindow - Temporal correlation threshold between API call and credential prompt
>       - PromptContextValidation - Heuristic filters to determine whether a prompt context matches known legitimate installers
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN1113-analytic-1113|AN1113 - Detection of automated tools or scripts periodically transmitting data to external destinations using scheduled tasks or background processes.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TimeWindow - Used to detect repeated exfil activity over intervals (e.g., every 5 minutes).
>       - DestinationIP - Can be tuned to filter known internal or trusted destinations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1114-analytic-1114|AN1114 - Background scripts (e.g., via cron) or daemons transmitting data repeatedly to remote IPs or URLs.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Flow - Outbound Connections
>     - Mutable Elements
>       - CronJobInterval - Tunable time range for recurring tasks seen creating outbound connections.
>       - UserContext - Tunable for scope — service accounts vs user accounts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1115-analytic-1115|AN1115 - Observation of LaunchAgents or LaunchDaemons establishing periodic external connections indicative of automated data transfer.]]
>     - Log Sources
>       - macos:unifiedlog - process: exec
>       - macos:unifiedlog - network
>       - macos:cron - cron/launchd
>     - Mutable Elements
>       - LaunchInterval - Frequency of task recurrence linked to external communication.
>       - DestinationPort - Port number used for detection filtering.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1118-analytic-1118|AN1118 - Recurring network exfiltration initiated by scheduled or script-based processes exhibiting time-based regularity and consistent external destinations.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:System - EventCode=106, 200
>     - Mutable Elements
>       - TimeWindow - Duration threshold to consider a connection repetitive (e.g., same hour daily)
>       - DestIPAllowlist - Known external destinations to exclude (e.g., approved SFTP/backup servers)
>       - ParentProcessBaseline - Allowlisted job runners or scripts known to schedule legitimate transfers
>     - Data Components
>       - [[kb/mitre/data-components/DC0005-scheduled-job-metadata|Scheduled Job Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1119-analytic-1119|AN1119 - Detection of cron-based or script-based recurring transfers where the same script, user, or destination reappears at predictable intervals.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:cron - cron activity
>       - NSM:Flow - Outbound Connections
>     - Mutable Elements
>       - ScriptPathRegex - Path patterns for shell scripts responsible for scheduled transfers
>       - CronIntervalThreshold - Minimum repetition frequency (e.g., 24h for daily jobs)
>       - ExfilUserContext - Suspicious or unexpected users launching scheduled transfers
>     - Data Components
>       - [[kb/mitre/data-components/DC0005-scheduled-job-metadata|Scheduled Job Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1120-analytic-1120|AN1120 - LaunchAgent or launchd recurring jobs initiating data transfer to consistent external IPs or domains with repeat timing signatures.]]
>     - Log Sources
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>       - macos:launchd - launchd.plist and logs
>       - macos:unifiedlog - networkd or com.apple.network
>     - Mutable Elements
>       - AgentPathPatterns - Regex for job locations like ~/Library/LaunchAgents/
>       - RepeatIntervalDelta - Time-based logic to determine schedule (e.g., ~24h ± 5m)
>       - UserHomeJobs - Transfers originating from non-admin user context
>     - Data Components
>       - [[kb/mitre/data-components/DC0005-scheduled-job-metadata|Scheduled Job Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1122-analytic-1122|AN1122 - Detects local daemons or scripts generating outbound DNS queries with long or frequent subdomains, indicative of DNS tunneling via tools like `iodine`, `dnscat2`, or `dig` from...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Flow - dns.log
>     - Mutable Elements
>       - SubdomainEntropyScore - Detects encoded payloads or randomness in DNS labels
>       - DaemonAllowList - Allowlisted system daemons expected to perform frequent lookups
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1142-analytic-1142|AN1142 - Command-line initiated UDP traffic bursts to external reflection amplification ports using built-in scripting or binaries with network anomalies]]
>     - Log Sources
>       - macos:unifiedlog - Execution of ping, nping, or crafted network packets via bash or python to reflection services
>       - macos:unifiedlog - Outbound UDP spikes to external reflector IPs
>     - Mutable Elements
>       - ReflectionPorts - Ports known for reflection abuse — DNS, NTP, SSDP, Memcached
>       - TrafficSpikeThreshold - How much deviation in outbound traffic constitutes a suspicious spike
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1144-analytic-1144|AN1144 - Detects anomalous NTLM LogonType 3 authentications that occur without accompanying domain logon events, especially from lateral systems or involving built-in administrative tool...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Security - EventCode=4768
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TimeWindow - Allows tuning the correlation timeframe between authentication, session creation, and process/network activity.
>       - SourceAccountAnomalyThreshold - Supports tuning detection sensitivity based on deviations from normal user login patterns or usage context.
>       - LogonTypeFilter - Allows focusing detection on specific logon types (e.g., LogonType 3 for network logon, Type 10 for RDP).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0084-active-directory-credential-request|Active Directory Credential Request]]
>   - [[kb/mitre/analytics/AN1149-analytic-1149|AN1149 - Detect adversaries filtering traffic or modifying server responses to evade scanning. Monitor iptables, nftables, or proxy configurations that deny or redirect requests from kno...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of commands modifying iptables/nftables to block selective IPs
>       - NSM:Flow - Altered response metadata or blocked content based on user-agent or geolocation
>     - Mutable Elements
>       - BlockedAgents - User-agent strings or scanning tools to monitor for selective filtering.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0106-response-metadata|Response Metadata]]
>   - [[kb/mitre/analytics/AN1150-analytic-1150|AN1150 - Monitor unified logs for manipulation of proxy configurations, DNS resolution, or filtering rules. Adversaries may redirect responses or use trusted domains that later resolve t...]]
>     - Log Sources
>       - macos:unifiedlog - System process modifications altering DNS/proxy settings
>       - NSM:Flow - Suspicious changes in TLS certificate responses or redirected domains
>     - Mutable Elements
>       - TrustedHostingProviders - Known hosting/CDN providers often abused to hide malicious C2 infrastructure.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0104-response-content|Response Content]]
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
>   - [[kb/mitre/analytics/AN1164-analytic-1164|AN1164 - Detects AppleScript execution via 'osascript', NSAppleScript/OSAScript APIs, and abnormal application control events across user sessions. Focuses on causal chains such as osasc...]]
>     - Log Sources
>       - macos:unifiedlog - process: spawn, exec
>     - Mutable Elements
>       - ScriptInvocationParent - Identify rare or suspicious parent processes launching AppleScript (e.g., Safari, Mail, msedge).
>       - TimeWindow - Flag AppleScript execution during user-inactive hours, especially for automation frameworks.
>       - AppleEventActionType - Filter AppleEvent-based automation involving UI interaction, keystrokes, or remote control.
>       - TargetApplicationSet - Scope AppleScript use toward security-sensitive apps (e.g., Terminal, ssh, Keychain Access).
>       - ExecutionPathRegex - Restrict to unusual paths like /tmp/, ~/Library/, or embedded in Automator workflows.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1165-analytic-1165|AN1165 - Repeated invocation of high-resource application endpoints or GUI components causing CPU and memory spikes, logged as elevated request volumes, prolonged handle locks, or freque...]]
>     - Log Sources
>       - WinEventLog:Application - High-frequency errors or hangs from resource-intensive application components (e.g., .NET, IIS, Office Suite)
>       - WinEventLog:Sysmon - EventCode=1
>       - Windows:perfmon - Sudden spikes in CPU/Memory usage linked to specific application processes
>     - Mutable Elements
>       - CPUThreshold - Define what percentage of CPU usage indicates abnormal behavior.
>       - MemoryConsumptionWindow - Window (e.g., 5 mins) during which sustained memory usage may be abnormal.
>       - AppCrashFrequency - Threshold for frequency of application faults within a specific interval.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1166-analytic-1166|AN1166 - Automated scripts or repeated CLI/API requests that trigger application backends to consume high CPU or memory (e.g., Apache/PHP, MySQL, mail servers), resulting in syslog error...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:syslog - Error/warning logs from services indicating load spike or worker exhaustion
>       - NSM:Flow - Sustained abnormal inbound request rate targeting application ports (e.g., 80/443/25)
>     - Mutable Elements
>       - SyslogErrorRate - Defines number of critical errors in logs within time window.
>       - PortRequestSpikeThreshold - Spike rate on monitored service port triggering alert.
>       - ProcessSpawnRate - Rate of process creation that may overwhelm the system.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1167-analytic-1167|AN1167 - Repetitive triggering of GUI or backend application workflows that cause increased CPU/memory usage, logged in unified logs as spin reports or crash dumps.]]
>     - Log Sources
>       - macos:unifiedlog - Application errors or resource contention from excessive frontend or script invocation
>       - macos:osquery - Rapid spawning of resource-heavy applications (e.g., Preview, Safari, Office)
>     - Mutable Elements
>       - SpinReportCount - Threshold for number of system spin/crash reports in a defined window.
>       - HeavyAppReopenRate - Frequency of user or script reopening GUI-heavy apps.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1169-analytic-1169|AN1169 - Detects FTP, SMB, or TFTP traffic initiated by suspicious processes like PowerShell, cmd.exe, or rundll32.exe—especially with large outbound file transfers or unbalanced traffic...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>       - NSM:Flow - ftp.log, smb_files.log
>     - Mutable Elements
>       - ProcessImageFilter - Limit to non-standard FTP clients or suspicious binaries (e.g., cmd, mshta)
>       - DataFlowDirectionThreshold - Ratio of outbound:inbound bytes; e.g., >90% outbound
>       - FilenamePattern - Suspicious file extensions or naming (e.g., .zip, .rar, random hash names)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1170-analytic-1170|AN1170 - Detects usage of FTP, SCP, or TFTP by non-interactive shells or automation scripts transferring large data volumes to untrusted IPs.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Flow - ftp.log, conn.log
>     - Mutable Elements
>       - TransferSizeThreshold - Bytes sent in FTP upload or SCP push
>       - CommandLinePatternMatch - e.g., scp -r /var/log/* or ftp upload scripts
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1174-analytic-1174|AN1174 - Monitor command execution of powercfg.exe with arguments modifying sleep, hibernate, or display timeouts. Abnormal or repeated modifications to power settings outside administra...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - AllowedAdminTools - Whitelist expected administrative scripts that legitimately modify power settings.
>       - TimeWindow - Correlation period between powercfg.exe invocation and registry/policy changes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1176-analytic-1176|AN1176 - Monitor pmset command executions altering sleep/hibernate/standby parameters. Unexpected modifications to /Library/Preferences/SystemConfiguration/com.apple.PowerManagement.plis...]]
>     - Log Sources
>       - macos:unifiedlog - Process creation events where command line = pmset with arguments affecting sleep, hibernatemode, displaysleep
>       - macos:unifiedlog - write: File modification to com.apple.PowerManagement.plist or related system preference files
>     - Mutable Elements
>       - AdminWhitelists - Allowlist expected pmset invocations by IT administrators for power policy enforcement.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1178-analytic-1178|AN1178 - Correlate DNS queries that generate domains with high entropy or gibberish patterns, combined with short-lived connections from unusual processes. Monitor Sysmon DNS events and...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - EntropyThreshold - Set threshold for randomness in queried domain strings (e.g., >4.0)
>       - QueryFailureRate - Failed resolution ratio above normal baseline (e.g., >30%)
>       - TimeWindow - Duration for aggregating suspicious DNS queries (e.g., 5–10 min)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1180-analytic-1180|AN1180 - Monitor unified DNS logs for abnormal domain queries with low lexical similarity to known domains, repeated failed lookups, and random string structures. Cross-check with proces...]]
>     - Log Sources
>       - macos:unifiedlog - High entropy domain queries with multiple NXDOMAINs
>       - macos:unifiedlog - Unexpected apps performing repeated DNS lookups
>     - Mutable Elements
>       - ReputationFeedWhitelist - Exclude trusted CDN and cloud provider domains
>       - LexicalScoreThreshold - Adjust score for word-based vs. letter-based DGAs
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1223-analytic-1223|AN1223 - Detects anomalous process execution patterns where a process's parent terminates quickly after process creation or is re-parented to 'init' (PID 1), often indicating double-fork...]]
>     - Log Sources
>       - auditd:SYSCALL - fork/clone/daemon syscall tracing
>       - auditd:SYSCALL - execve of re-parented process
>     - Mutable Elements
>       - TimeWindow - Maximum time between parent and child process creation and parent process termination
>       - ReparentingDetectionScope - Scope for detecting unexpected re-parenting to init/systemd
>       - ExecutableScope - Subset of monitored executables or services likely to abuse double-fork
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1224-analytic-1224|AN1224 - Detects execution patterns where a child process is detached from its original parent, often showing up under 'launchd' (PID 1) with no parent lineage. These breakages in the pr...]]
>     - Log Sources
>       - macos:unifiedlog - Process creation with parent PID of 1 (launchd)
>       - fs:fsusage - Detached process execution with no associated parent
>     - Mutable Elements
>       - AnomalyParentPID - Triggering PID used to flag abnormal child adoption (commonly PID 1)
>       - AllowedServices - Allowlist of background daemons legitimately using launchd as parent
>       - ProcessNameEntropy - Entropy score threshold for abnormal process names in detached state
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1226-analytic-1226|AN1226 - Detects suspicious curl, wget, or custom socket traffic that leverages DNS, HTTPS, or IRC-style protocols with unbalanced traffic or beacon-like intervals.]]
>     - Log Sources
>       - NSM:Flow - dns, ssl, conn
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - KnownPortsToMonitor - Uncommon ports for HTTPS, IRC, DNS (e.g., 8443, 5353)
>       - BeaconTimingThreshold - Detect intervals of outbound traffic within fixed timeframes
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1229-analytic-1229|AN1229 - Suspicious process spawning (e.g., `rundll32`, `svchost`, `powershell`, or `netsh`) followed by network connection creation to internal hosts or uncommon external endpoints on h...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>       - NSM:Connections - Outbound Connection
>     - Mutable Elements
>       - ParentProcessName - Legitimate system processes that may rarely spawn network-capable child processes (e.g., `rundll32`, `svchost`).
>       - DestinationPort - Watch for high-numbered ports or well-known proxy ports like 1080, 8080, 4444.
>       - TimeWindow - Capture unusual spikes in outbound connections over a short period.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1230-analytic-1230|AN1230 - User-space tools (e.g., `socat`, `ncat`, `iptables`, `ssh`) used in non-standard ways to establish reverse shells, port-forwarding, or inter-host connections. Often chained with...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Flow - Connection Tracking
>     - Mutable Elements
>       - CommandLinePattern - Shell piping into tools like `socat`, `ncat`, or `openssl` for tunnel creation.
>       - OutboundPortRange - Flag connections made from internal systems to uncommon high ports externally.
>       - ProcessUserContext - Capture low-privilege or unexpected users executing system-level network tools.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1231-analytic-1231|AN1231 - AppleScript, LaunchAgents, or remote login services (`ssh`, `networksetup`) establishing proxy tunnels or dynamic port forwards to external IPs or alternate local hosts.]]
>     - Log Sources
>       - macos:unifiedlog - None
>       - NSM:Firewall - pf firewall logs
>       - NSM:Flow - connection attempts
>     - Mutable Elements
>       - TargetDomain - Identify suspicious domains often associated with CDN-routed or anonymized endpoints (e.g., Cloudflare, Fastly).
>       - AppleScriptUsage - Alert when AppleScript or Automator tools are used for network tunneling tasks.
>       - LaunchAgentSource - Monitor for LaunchAgents executing proxy tools or dynamic ports.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1235-analytic-1235|AN1235 - Adversary uses built-in tools like 'net user /add', PowerShell, or WMI to create a local user. Sequence: Account creation event (4720) follows process creation of a suspicious e...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4720
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - ParentProcessName - Attackers may use cmd.exe, wscript.exe, or renamed binaries to evade detection
>       - TimeWindow - Define time threshold between process start and user creation event (e.g., 5s–2m)
>       - UserContext - Correlate if process runs under SYSTEM, Administrator, or untrusted account
>     - Data Components
>       - [[kb/mitre/data-components/DC0014-user-account-creation|User Account Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN1259-analytic-1259|AN1259 - Adversary modifies Active Directory domain trust settings via `netdom`, `nltest`, or PowerShell to add new domain trust or alter federation. Modifications occur in AD object att...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=5136
>       - WinEventLog:Security - EventCode=4704
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - ObjectType - Focus on `trustedDomain` or `foreignSecurityPrincipal` AD objects in trust containers.
>       - AttributeModified - Monitor attributes like `trustPartner`, `trustDirection`, `trustType`, `msDS-TrustForestTrustInfo`.
>       - TimeWindow - Correlate trust creation with unusual logon events or certificate modifications.
>       - UserContext - Flag rare accounts or non-standard admin users performing trust changes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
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
>   - [[kb/mitre/analytics/AN1280-analytic-1280|AN1280 - Enumeration of saved Wi-Fi profiles and cleartext password retrieval using `netsh wlan` or API-level access to `wlanAPI.dll`.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - WiFiProfileName - Filter by known saved SSID names to reduce benign usage of network diagnostics
>       - ParentProcess - Anomalous parent-child relationships may be used to spot abuse (e.g., Office → netsh)
>       - TimeWindow - Correlate profile enumeration and password dumping within short timeframe (e.g., 60 seconds)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1282-analytic-1282|AN1282 - Use of the `security` command or Keychain API to extract known Wi-Fi passwords for target SSIDs.]]
>     - Log Sources
>       - macos:unifiedlog - process
>     - Mutable Elements
>       - WiFiNetworkFilter - Match suspicious SSIDs being queried via `security find-generic-password -wa`
>       - ExecutionUser - Monitor root/admin usage of credential tools not linked to UI/system processes
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN1295-analytic-1295|AN1295 - Detection of binaries spawning encrypted sessions using OpenSSL or curl to external services with mismatched ports/protocols. Identifies behavior where internal services simulat...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Flow - Network Capture TLS/HTTP
>     - Mutable Elements
>       - ProtocolMatchConfidence - Threshold for header-field mismatch against expected service behavior.
>       - TimeWindow - Correlation window between process spawn and encrypted session.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1304-analytic-1304|AN1304 - Correlate the creation or modification of containers using restart policies (e.g., 'always') or DaemonSets with elevated host access, service account misuse, or privileged conta...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - systemd:unit - container run with restart policy set to 'always' or 'unless-stopped'
>       - kubernetes:audit - create
>       - kubernetes:audit - create
>     - Mutable Elements
>       - restartPolicy - Tune for environments that legitimately use 'always' or 'unless-stopped' in trusted containers
>       - targetNamespace - Scope detection to high-risk namespaces (e.g., kube-system)
>       - nodeSelector|nodeName - Adjust if targeting known cluster configurations or test environments
>       - unitFilePath - Adapt to your OS/systemd hierarchy and container binary references
>       - TimeWindow - Adjust temporal correlation (e.g., container launch → privilege escalation)
>     - Data Components
>       - [[kb/mitre/data-components/DC0019-pod-creation|Pod Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0072-container-creation|Container Creation]]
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
>   - [[kb/mitre/analytics/AN1313-analytic-1313|AN1313 - Adversaries using WinRM to remotely execute commands, launch child processes, or access WMI. The detection chain includes service use, network activity, remote session logon, an...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:WinRM - EventCode=6
>       - NSM:Connections - Inbound on ports 5985/5986
>     - Mutable Elements
>       - TimeWindow - Defines max time between remote shell creation and child process execution (e.g., 60 seconds)
>       - UserContext - Scope to unexpected remote user logons (non-admins, service accounts)
>       - CommandLineAnomalyScore - Score for suspicious command usage via WinRM (e.g., encoded PowerShell)
>       - KnownAdminHosts - List of trusted systems allowed to use WinRM legitimately
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1325-analytic-1325|AN1325 - Enumeration of services via native CLI tools (e.g., `sc query`, `tasklist /svc`, `net start`) or API calls via PowerShell and WMI.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - ProcessName - Can be tuned to specific binaries used for service enumeration (e.g., `sc.exe`, `tasklist.exe`).
>       - CommandLineMatch - Filters for variations like `sc query`, `net start`, `Get-Service`.
>       - ParentProcess - Used to suppress known admin scripts or automation jobs.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1326-analytic-1326|AN1326 - Execution of service management commands like `systemctl list-units`, `service --status-all`, or direct reading of `/etc/init.d`.]]
>     - Log Sources
>       - auditd:EXECVE - execve
>     - Mutable Elements
>       - CommandPattern - Includes service enumeration commands like `systemctl`, `service`, or custom scripts.
>       - ExecutionUser - Tunable by user context (e.g., root vs. standard user).
>       - TimeWindow - Used for correlation with privilege escalation or lateral movement.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1327-analytic-1327|AN1327 - Discovery via launchctl commands, or process enumeration using `ps aux | grep com.apple.` to identify daemons and services.]]
>     - Log Sources
>       - macos:unifiedlog - None
>       - macos:osquery - process_events
>     - Mutable Elements
>       - CommandLineContent - Tune to recognize `launchctl list`, `launchctl print`, or service grep strings.
>       - ProcessParent - Filter known benign automation or MDM agent invocations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1331-analytic-1331|AN1331 - Identify repeated DNS resolutions where the same domain name returns multiple IPs in short succession, combined with low TTL values and high query volume from unusual processes....]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Security - EventCode=1
>     - Mutable Elements
>       - DNSQueryBurstThreshold - Number of unique IPs returned per domain in a short window
>       - TimeWindow - Adjust correlation timeframe for fast flux detection (e.g., 5–10 minutes)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1333-analytic-1333|AN1333 - Use unified logs to identify processes issuing repeated DNS queries where the resolved IP addresses change frequently within very short TTL values. Correlate with outbound netwo...]]
>     - Log Sources
>       - macos:unifiedlog - Rapid domain-to-IP resolution changes for same domain
>       - macos:unifiedlog - Unexpected apps generating frequent DNS queries
>     - Mutable Elements
>       - DNSRotationRate - Rate of IP churn per domain to trigger detection
>       - NewDomainThreshold - Flag if domain was registered recently (e.g., < 30 days)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1355-analytic-1355|AN1355 - Execution of system utilities like 'system_profiler' and 'ioreg' to enumerate hardware components or USB devices, particularly if followed by clipboard, file, or network activity.]]
>     - Log Sources
>       - macos:unifiedlog - process exec
>       - macos:osquery - usb_devices
>     - Mutable Elements
>       - BinaryList - Commands like 'system_profiler SPUSBDataType', 'ioreg -p IOUSB' that may indicate enumeration
>       - TimeWindow - Temporal grouping of enumeration with follow-on activity (e.g., clipboard capture, exfiltration)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0054-drive-access|Drive Access]]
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
>   - [[kb/mitre/analytics/AN1361-analytic-1361|AN1361 - Monitor for anomalous access to financial applications, browser-based banking sessions, or enterprise ERP systems from Windows endpoints. Detect mass emailing of payment instruc...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - FinanceAppList - Baseline of finance-related executables or ERP processes to monitor closely.
>       - HighRiskAccounts - Accounts belonging to finance, treasury, or executives that should be monitored with higher sensitivity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN1363-analytic-1363|AN1363 - Monitor unified logs for access to payment applications, browser plug-ins, or Apple Pay services from non-standard processes. Detect anomalous use of Automator scripts or keycha...]]
>     - Log Sources
>       - macos:unifiedlog - Non-standard processes invoking financial applications or payment APIs
>       - macos:unifiedlog - Anomalous keychain access attempts targeting payment credentials
>     - Mutable Elements
>       - MonitoredApps - Financial or payment applications to explicitly monitor for unauthorized use.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN1370-analytic-1370|AN1370 - Detects kill/systemctl/service commands against EDR, auditd, falco, osquery, rsyslog, journald, or agent processes; configuration edits disabling startup; module unload attempts...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: systemctl stop, service stop, or kill -9 on security daemons (e.g., falcon-sensor, auditd)
>       - auditd:CONFIG_CHANGE - delete: Modification of systemd unit files or config for security agents
>     - Mutable Elements
>       - AgentServiceNames - List of endpoint protection service names (varies across deployments).
>       - AllowedAdminAccounts - Accounts permitted to legitimately stop or reconfigure services.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>   - [[kb/mitre/analytics/AN1371-analytic-1371|AN1371 - Detection of adversary disabling endpoint security tools by unloading launch agents/daemons, modifying configuration profiles, or disabling Gatekeeper/XProtect/logging settings,...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of launchctl unload, kill, or removal of security agent daemons
>       - macos:unifiedlog - Modification of system configuration profiles affecting security tools
>     - Mutable Elements
>       - DaemonNames - Expected security agent daemons (e.g., com.crowdstrike.falcon.Agent).
>       - TimeWindow - Detection correlation period for multiple security tool disable actions.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>   - [[kb/mitre/analytics/AN1375-analytic-1375|AN1375 - A process creates a brand‑new logon session/token (LogonUser*/LsaLogonUser) and then assigns/impersonates it (SetThreadToken/ImpersonateLoggedOnUser) to run actions under that f...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Security - EventCode=4672
>       - etw:Microsoft-Windows-Security-Auditing - api_call: LogonUser(A|W), LsaLogonUser, SetThreadToken, ImpersonateLoggedOnUser
>     - Mutable Elements
>       - TimeWindow - Correlation window between LogonUser*/SetThreadToken and the first spawned process (default 5–10 minutes).
>       - SuspiciousLogonTypes - Which 4624 LogonTypes to treat as high risk (e.g., 9 NewCredentials, 3 Network when sourced locally).
>       - AllowedImpersonators - Processes/accounts legitimately creating tokens (e.g., winlogon.exe, lsass.exe, IIS worker, trusted service accounts).
>       - ParentChildUserMismatch - Whether to alert on any SID/LogonId mismatch between parent/child not in allow-list.
>       - IntegrityEscalationDelta - Minimum integrity level jump (e.g., Medium→High/System) to raise severity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN1389-analytic-1389|AN1389 - Detects the execution of non-browser processes establishing outbound encrypted network connections using uncommon symmetric encryption protocols (e.g., AES via PowerShell or cus...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - PayloadEntropyThreshold - Flag high-entropy payloads sent over unexpected protocols.
>       - TimeWindow - Define allowable transfer window (e.g., abnormal traffic outside business hours).
>       - ExecutableAllowlist - List of known-good binaries for encrypted traffic (e.g., Chrome, Outlook).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1390-analytic-1390|AN1390 - Detects command-line utilities or scripts using encryption libraries or symmetric algorithms (e.g., OpenSSL AES, GPG, Python + PyCrypto) in conjunction with outbound file transf...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - connect
>       - NSM:Flow - conn.log or flow data
>       - NSM:Flow - ssl.log (for TLS handshake analysis), dns.log (tunneling indicators)
>     - Mutable Elements
>       - FileTransferIndicator - Threshold for transferred data size or extension type.
>       - LibraryCallTracking - Hooks into use of encryption libraries like `libcrypto.so`, `pycrypto`, `gpg`.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1391-analytic-1391|AN1391 - Detects symmetric key-based encryption operations (e.g., AES via Python, AppleScript, or OpenSSL) followed by unusual outbound connections from non-browser applications or scrip...]]
>     - Log Sources
>       - macos:unifiedlog - log stream process subsystem
>       - macos:osquery - socket_events
>       - macos:unifiedlog - log stream network activity
>     - Mutable Elements
>       - ApplicationProfileBaseline - Expected outbound connection profiles per app.
>       - EncryptionRoutinePattern - Indicators of manual encryption operations (e.g., script strings invoking AES).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1394-analytic-1394|AN1394 - Detection of command-line activity exhibiting syntactic obfuscation patterns, such as excessive escape characters, base64 encoding, command concatenation, or outlier command len...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - CommandLineEntropyThreshold - Used to flag base64 or token-heavy command-line strings
>       - SuspiciousCharacterCount - Escape character and symbol frequency in command-line strings
>       - TimeWindow - Window between command execution and follow-up child or file write behavior
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1395-analytic-1395|AN1395 - Detection of shell commands that leverage encoded execution, command chaining, excessive piping, or unusual token patterns indicative of obfuscation.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:osquery - process_events.command_line
>     - Mutable Elements
>       - CommandLineTokenCount - Tuning value for token or argument count in shell invocations
>       - EncodedExecRegex - Environment-specific regex patterns for encoded or eval'd command lines
>       - GlobPatternAnomalies - Shell-specific globbing or directory traversal string detection
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1396-analytic-1396|AN1396 - Detection of obfuscated commands via shell, osascript, or AppleScript interpreters using unusual tokens, encoding, variable substitution, or runtime string reconstruction.]]
>     - Log Sources
>       - macos:unifiedlog - process:spawn, process:exec
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>     - Mutable Elements
>       - InterpreterParentFilter - Limits detection scope to shell or scripting interpreters like zsh, bash, osascript
>       - ScriptEntropyThreshold - Minimum entropy required to consider the command or script obfuscated
>       - ArgumentLengthDeviation - Deviation from baseline for long or highly nested arguments
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN1409-analytic-1409|AN1409 - Detects SVGs downloaded via browser that invoke AppleScript, osascript, or JavaScriptCore processes, followed by network egress or file drop to LaunchAgents or ~/Library.]]
>     - Log Sources
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
>       - macos:unifiedlog - subsystem: com.apple.WebKit or com.apple.WebKit.Networking
>     - Mutable Elements
>       - ScriptEngines - Scriptable binaries such as osascript, jsc, JavaScriptCore – may vary by OS version
>       - UserContext - Restrict to non-system users or only specific login sessions
>       - EmbeddedContentIndicators - SVGs embedded inside PDFs or HTML with script-based triggers
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1419-analytic-1419|AN1419 - Detects exploitation attempts targeting vulnerable kernel drivers or OS components, often followed by unusual process or token behavior.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=6
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4672
>     - Mutable Elements
>       - DriverNamePattern - Targeted BYOVD drivers may vary based on campaign and tooling.
>       - TimeWindow - Controls temporal linking of driver load → process spawn → privilege use.
>       - ParentProcessPath - Parent-child relationships vary by exploitation vector (e.g., LOLBin vs. dropper).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0079-driver-load|Driver Load]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN1428-analytic-1428|AN1428 - Detects the execution of scripting or command interpreters (e.g., powershell.exe, cmd.exe, wscript.exe) outside expected administrative time windows or from abnormal user contex...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - CommandLinePattern - Tunable to match encoded or uncommon script execution patterns specific to the environment.
>       - ParentProcessName - May vary across managed/unmanaged workstations or user-driven script activity.
>       - TimeWindow - Used to restrict analysis to work hours or known admin maintenance windows.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1429-analytic-1429|AN1429 - Detects use of shell interpreters (e.g., bash, sh, python, perl) initiated by users or processes not normally executing them, especially when chaining suspicious utilities like...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - InterpreterName - Regex to identify which interpreters (bash, python, ruby) to monitor based on typical usage.
>       - UserContext - Scope to users or service accounts not expected to run interpreters interactively.
>       - ExecutionChainLength - Defines maximum process tree depth to correlate interpreter execution with its effects.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1430-analytic-1430|AN1430 - Detects launch of command-line interpreters via Terminal, Automator, or hidden `osascript`, especially when parent process lineage deviates from user-initiated applications.]]
>     - Log Sources
>       - macos:unifiedlog - log stream --info --predicate 'eventMessage CONTAINS "exec"'
>     - Mutable Elements
>       - LaunchAgentName - Monitor for specific plist agents frequently abused for persistence or payload execution.
>       - ScriptName - Path or script name pattern (e.g., hidden files, /tmp locations).
>       - TerminalAppUsage - Adjust based on whether Terminal.app use is common or restricted in user policy.
>     - Data Components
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
>   - [[kb/mitre/analytics/AN1434-analytic-1434|AN1434 - Executable or script generating large outbound network traffic targeting remote hosts or known amplification ports]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - ThresholdEventVolume - Number of connections per second that should trigger anomaly logic
>       - DestinationDiversity - Count of unique destination IPs or ports
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1435-analytic-1435|AN1435 - Flooding tools like hping3 or nping sending large volumes of packets across multiple ports or IPs]]
>     - Log Sources
>       - auditd:SYSCALL - Execution of network stress tools or anomalies in socket/syscall behavior
>       - NSM:Flow - High volume flows with incomplete TCP sessions or single-packet bursts
>     - Mutable Elements
>       - PacketRateThreshold - Packets per second beyond normal behavior
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1438-analytic-1438|AN1438 - Detects log-clearing behavior by correlating suspicious command execution targeting log files under /var/log/, anomalous deletions or truncations of system logs, and unusual chi...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - PATH
>     - Mutable Elements
>       - TimeWindow - The time window used to correlate log file interaction and suspicious command execution.
>       - LogFilePathPattern - Regex pattern used to match monitored log file paths (e.g., /var/log/auth.log).
>       - UserContext - User or group (e.g., root) that should trigger higher severity detection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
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
>   - [[kb/mitre/analytics/AN1440-analytic-1440|AN1440 - Detects suspicious use of PowerShell, .NET, or script interpreters to spawn processes that mimic UAC prompts, often with credential capture dialogue boxes invoked from non-stand...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - CommandLine - Tunable to detect suspicious prompts like 'Enter your password' or 'CredentialRequired'
>       - ParentProcessName - Tune to flag UI prompts spawned from unexpected processes like cmd.exe or user scripts
>       - TimeWindow - Scope correlation of script execution and prompt appearance
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1441-analytic-1441|AN1441 - Detects GUI-based credential prompts invoked via zenity/kdialog/dialog or X11 APIs from non-user-facing scripts or background shell sessions, often with authentication-related t...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:cli - Terminal Command History
>     - Mutable Elements
>       - ExecutableName - Filter zenity/kdialog prompts launched from unexpected parent shells
>       - PromptString - Look for 'password', 'authentication required', or similar tokens
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1448-analytic-1448|AN1448 - A remote host sends a short sequence of failed connection attempts (RST/ICMP unreachable) to a set of closed ports. Within a brief window the endpoint (a) adds/enables a firewal...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Microsoft-Windows-Windows Firewall With Advanced Security/Firewall - EventCode=2004, 2005, 2006
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - TimeWindowKnock - Window to correlate knock sequence → rule change → successful connect (e.g., 120s).
>       - PortSequenceMinLen - Minimum number of distinct closed ports hit before success (e.g., 3).
>       - SuspiciousProcesses - List of binaries that commonly toggle firewall/sniff (netsh.exe, powershell.exe, npcapservice.exe, windivert, rawsock tools).
>       - AllowedFirewallChangers - Service accounts or software update agents allowed to change firewall.
>       - WoLAllowedWindows - Maintenance windows when magic packets are expected.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1449-analytic-1449|AN1449 - Closed-port knock sequence from a remote IP followed by on-host firewall change (iptables/nftables) or daemon starts listening (socket open) and a successful TCP/UDP connect. Op...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Commands altering firewall or enabling listeners (iptables, nft, ufw, firewall-cmd, systemctl start *ssh*/*telnet*, ip route add, tcpdump, tshark)
>       - auditd:SYSCALL - socket/bind: Process binds to a new local port shortly after knock
>       - NSM:Flow - Knock pattern: multiple REJ/S0 to distinct closed ports then successful connection to service_port
>       - NSM:Flow - Packets with unusual flags or payloads outside established flows (e.g., WoL magic FF×6 + 16×MAC)
>     - Mutable Elements
>       - ServicePort - Port that becomes available post-knock (e.g., 22/8022/2323).
>       - KnockResetRatio - Percentage of failed attempts with RST/ICMP vs SYN/SYN-ACK to qualify as closed-port probing.
>       - ProcessAllowList - Automation expected to touch firewall/daemon configs (config-mgmt agents).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1450-analytic-1450|AN1450 - Remote knock sequence followed by PF/socketfilterfw rule update or a background process listening on a new port; then a successful TCP session. Also flags WoL magic packets on l...]]
>     - Log Sources
>       - macos:unifiedlog - exec: Execution of /sbin/pfctl, /usr/libexec/ApplicationFirewall/socketfilterfw, ifconfig, tcpdump, npcap/libpcap consumers
>       - macos:unifiedlog - Firewall rule enable/disable or listen socket changes
>       - NSM:Flow - Closed-port hits followed by success from same src_ip
>     - Mutable Elements
>       - PFAnchorPaths - Anchors or conf files monitored for change (/etc/pf.conf, /etc/pf.anchors/*).
>       - DeveloperMode - Reduce noise on dev endpoints compiling or testing PF rules.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1453-analytic-1453|AN1453 - Execution of system enumeration commands such as `uname`, `df`, `uptime`, `hostname`, `lscpu`, and `cat /etc/os-release` through local terminal or scripts.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - CommandList - Customize list of commands of interest (e.g., uname, lscpu, etc.)
>       - TerminalSessionID - Correlate sessions for behavior context.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN1468-analytic-1468|AN1468 - An SMB-based remote file share access followed by lateral movement actions such as remote service creation, task scheduling, or suspicious process execution on the target host u...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - ShareName - Targeted admin share path, such as C$, ADMIN$, IPC$
>       - TimeWindow - Correlation window between remote file access and remote execution (e.g., 5-10 minutes)
>       - UserContext - Distinguish expected remote administrators vs. rare/first-time access by specific users
>       - ProcessList - List of suspicious binaries or tools executed post remote copy (e.g., cmd.exe, powershell.exe, runonce.exe)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1472-analytic-1472|AN1472 - Detects behavioral sequence where an adversary gains elevated privileges and clears event logs using native binaries (e.g., wevtutil), PowerShell, or direct file deletion of .ev...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=1102
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=23
>     - Mutable Elements
>       - TimeWindow - Time range between log-clearing command and 1102 event; tunable to reduce false positives
>       - UserContext - Filter by admin/elevated users; allow tuning to detect abuse of high-privilege accounts
>       - CommandLinePattern - Match common variations of log-clearing commands like `Remove-EventLog`, `wevtutil cl`
>       - TargetLogName - Scope detection to Security, System, Application, or custom logs based on environment
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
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
>   - [[kb/mitre/analytics/AN1483-analytic-1483|AN1483 - Processes such as plink.exe, ssh.exe, or netsh.exe establishing outbound network connections where traffic patterns show encapsulated protocols (e.g., RDP over SSH). Defender ob...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - AllowedTools - Whitelist legitimate tunneling tools (e.g., used by admins).
>       - DataAsymmetryThreshold - Ratio of sent vs received bytes that indicates tunneling activity.
>       - TimeWindow - Correlate process creation with network connection within N seconds.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1484-analytic-1484|AN1484 - sshd, socat, or custom binaries initiating port forwarding or encapsulating traffic (e.g., RDP, SMB) through SSH or HTTP. Defender sees abnormal connect/bind syscalls, encrypted...]]
>     - Log Sources
>       - auditd:SYSCALL - socket/connect calls showing SSH processes forwarding arbitrary ports
>       - linux:syslog - sshd sessions with unusual port forwarding parameters
>       - linux:osquery - socat, ssh, or nc processes opening unexpected ports
>     - Mutable Elements
>       - ForwardingFlags - Specific sshd config flags indicating port forwarding.
>       - ProtocolBaseline - Define expected application protocols by port to catch tunneling mismatches.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1485-analytic-1485|AN1485 - launchd or user-invoked processes (ssh, socat) encapsulating traffic via SSH tunnels, VPN-style tooling, or DNS-over-HTTPS clients. Defender sees outbound TLS traffic with embed...]]
>     - Log Sources
>       - macos:unifiedlog - process execution of ssh with -L/-R forwarding flags
>       - macos:unifiedlog - encrypted outbound traffic carrying unexpected application data
>     - Mutable Elements
>       - ExpectedDoHResolvers - Known legitimate DoH resolvers used in environment.
>       - PayloadEntropyThreshold - Flag excessive randomness in payloads on standard ports.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1489-analytic-1489|AN1489 - Sustained execution of resource-intensive processes (e.g., cryptocurrency miners), often launched via scheduled tasks, WMI, or PowerShell. These processes frequently establish p...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Security - EventCode=4698
>     - Mutable Elements
>       - Image - The executable name of the miner or wrapper—can vary across campaigns.
>       - DestinationIP - May differ depending on the mining pool or proxy server.
>       - ParentProcessName - Useful for filtering known-good automation vs malicious task runners.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1490-analytic-1490|AN1490 - Unusual long-running processes consuming high CPU cycles (e.g., via 'top' or 'ps') initiated via cron, shell scripts, or Docker. Connections to known mining pools or DNS over HT...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Flow - Outbound connection to mining pool port (3333, 4444, 5555)
>       - linux:cron - Scheduled execution of unknown or unusual script/binary
>     - Mutable Elements
>       - CommandLine - The miner's execution path and options may vary by campaign.
>       - CPUThreshold - Environment-specific definition of anomalous CPU usage.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1491-analytic-1491|AN1491 - Persistent or background daemons (e.g., plist or launchd jobs) spawning high-CPU processes like xmrig or cpuminer. Outbound encrypted traffic to IPs/domains commonly used by min...]]
>     - Log Sources
>       - macos:unifiedlog - launchd or cron spawning mining binaries
>       - macos:unifiedlog - Persistent outbound connections with consistent periodicity
>     - Mutable Elements
>       - launchd.plist_label - May be disguised with benign-looking names.
>       - DestinationDomain - Varying mining pool or obfuscated destination.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1492-analytic-1492|AN1492 - Ephemeral or unauthorized container instantiation using public images (e.g., from DockerHub) that initiate high CPU usage shortly after startup. Often scheduled via Kubernetes o...]]
>     - Log Sources
>       - containerd:events - create
>       - auditd:SYSCALL - execve
>       - NSM:Flow - Outbound traffic to mining pool upon container launch
>     - Mutable Elements
>       - ImageSource - May vary depending on where the image is pulled from (registry or custom URL).
>       - Namespace - Helps differentiate attacker-created namespaces.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0072-container-creation|Container Creation]]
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
>   - [[kb/mitre/analytics/AN1498-analytic-1498|AN1498 - Applications or launchd services invoking RSA or public-key routines from the Security framework, followed by outbound SSL/TLS sessions with unrecognized certs or anomalous hand...]]
>     - Log Sources
>       - macos:unifiedlog - Process invoking SecKeyCreateRandomKey or asymmetric crypto APIs
>       - macos:unifiedlog - TLS connections with abnormal handshake sequence or self-signed cert
>     - Mutable Elements
>       - TrustedDoHEndpoints - Known legitimate DoH/SSL endpoints.
>       - PayloadEntropyThreshold - Entropy scoring for outbound payloads.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1507-analytic-1507|AN1507 - Installation of malicious IIS/Apache/SQL server modules that later execute command-line interpreters or establish outbound connections.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4698
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Application - Unusual DLL/plugin registration for IIS/SQL/Apache or unexpected error logs
>     - Mutable Elements
>       - TimeWindow - Time delta between module install and process execution (e.g., persistence delay).
>       - ParentProcessName - Custom server wrapper processes or renamed webserver processes may require tuning.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1508-analytic-1508|AN1508 - Abuse of extensible server modules (e.g., Apache, Nginx, Tomcat) to load rogue plugins that initiate bash, connect to C2, or spawn reverse shells.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - linux:syslog - Module registration or stacktrace logs indicating segmentation faults or unknown module errors
>       - NSM:Flow - Outbound connections from web server binaries (apache2, nginx, php-fpm) to unknown external IPs
>     - Mutable Elements
>       - ServerBinaryPath - Alternate install paths like /opt/httpd or user-compiled binaries
>       - OutboundPortRange - Tunable to match expected versus suspicious outbound traffic patterns
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1509-analytic-1509|AN1509 - Malicious use of webserver plugins (e.g., for nginx, PHP, Node.js) that execute AppleScript or open network sockets.]]
>     - Log Sources
>       - macos:unifiedlog - Script interpreter invoked by nginx/apache worker process
>       - macos:unifiedlog - Web server process initiating outbound TCP connections not tied to normal server traffic
>     - Mutable Elements
>       - ParentBinaryPath - If homebrew or manually compiled nginx/httpd used, baseline accordingly.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1538-analytic-1538|AN1538 - Correlate process execution of shutdown/reboot commands (e.g., shutdown.exe, restart-computer) with host status change logs (Event IDs 1074, 6006) and absence of related adminis...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=1074
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - UserContext - Defines if user has appropriate privileges to initiate shutdown/reboot.
>       - TimeWindow - Unexpected shutdowns during business hours may warrant increased scrutiny.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1540-analytic-1540|AN1540 - Identify use of 'shutdown', 'reboot', or 'osascript' system shutdown invocations within unified logs and track unexpected shutdown sequences initiated by GUI or script. Cross-re...]]
>     - Log Sources
>       - macos:unifiedlog - shutdown -h now or reboot
>       - macos:unifiedlog - System shutdown or reboot requested
>     - Mutable Elements
>       - LaunchMechanism - Scripted vs interactive shutdowns.
>       - LogGranularity - May vary depending on macOS version and unified log verbosity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1543-analytic-1543|AN1543 - Detection of compromised or misused valid accounts via anomalous logon patterns, abnormal logon types, and inconsistent geographic or time-based activity across Windows endpoints.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624
>       - WinEventLog:Security - EventCode=4776, 4625
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - LogonType - Flag unexpected logon types (e.g., Type 10 for remote interactive logins) for sensitive accounts.
>       - TimeWindow - Define acceptable hours for interactive logon activity (e.g., 9AM-6PM local).
>       - GeoIPMismatch - Trigger on location anomalies based on prior user behavior or policy.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN1544-analytic-1544|AN1544 - Detection of valid account misuse through SSH logins, sudo/su abuse, and service account anomalies outside expected patterns.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Connections - sshd or PAM logins
>     - Mutable Elements
>       - UserContext - Identify logins to root or sudoers not aligned with normal usage profiles.
>       - HostDensityThreshold - Number of unique systems a user authenticates to in a time window.
>       - LoginMethod - Trigger on rarely used access methods such as password instead of SSH key.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1545-analytic-1545|AN1545 - Detection of interactive and remote logins by service accounts or users at unusual times, with unexpected child process activity.]]
>     - Log Sources
>       - macos:unifiedlog - loginwindow, sshd
>       - macos:unifiedlog - exec logs
>     - Mutable Elements
>       - LoginOrigin - Login sourced from unexpected remote addresses.
>       - ProcessTreeDepth - Track execution depth or anomalous chains post-login.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN1554-analytic-1554|AN1554 - ESXi hypervisor environmental validation behavioral chain: (1) Virtual machine inventory and configuration enumeration through vim-cmd and esxcli commands, (2) Host hardware and...]]
>     - Log Sources
>       - esxi:shell - shell command execution for system discovery (vim-cmd, esxcli, vmware-cmd) targeting VM inventory and host configuration
>       - esxi:hostd - host daemon events related to VM operations and configuration queries during reconnaissance
>     - Mutable Elements
>       - ESXiDiscoveryCommands - ESXi commands commonly used for hypervisor and VM reconnaissance
>       - VMInventoryEnumerationThreshold - Number of VM inventory queries within time window indicating reconnaissance activity
>       - HypervisorEnvironmentBaseline - Normal hypervisor management activity patterns for distinguishing malicious reconnaissance
>       - DatastoreAccessPatterns - Unusual datastore access patterns indicating environmental validation or target selection
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1555-analytic-1555|AN1555 - Detection of environment variable tampering (HISTFILE, HISTCONTROL, HISTFILESIZE) and absence of expected bash history writes. Correlation of unset or zeroed history variables w...]]
>     - Log Sources
>       - auditd:SYSCALL - execve calls modifying HISTFILE or HISTCONTROL via unset/export
>       - linux:osquery - processes modifying environment variables related to history logging
>     - Mutable Elements
>       - MonitoredUsers - Specific accounts or groups where history logging must always be enforced.
>       - TimeWindow - Correlation period to detect unset/export of history variables during active shells.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1557-analytic-1557|AN1557 - Detection of PowerShell history suppression using Set-PSReadLineOption with SaveNothing or altered HistorySavePath. Correlating these options with PowerShell usage highlights ad...]]
>     - Log Sources
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - AllowedPaths - List of acceptable PowerShell history save paths for baseline comparison.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1561-analytic-1561|AN1561 - Registry access to system language keys (e.g., HKLM\SYSTEM\CurrentControlSet\Control\Nls\Language) or suspicious processes invoking locale-related APIs (e.g., GetUserDefaultUILa...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=1
>       - ETW - Calls to GetUserDefaultUILanguage, GetSystemDefaultUILanguage, GetKeyboardLayoutList
>     - Mutable Elements
>       - ParentProcessAllowList - Defines trusted processes allowed to query registry language keys or APIs. Unexpected parent-child process chains may indicate adversary use.
>       - QueryThreshold - Frequency threshold for language registry or API calls within a set time window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0050-windows-registry-key-access|Windows Registry Key Access]]
>   - [[kb/mitre/analytics/AN1562-analytic-1562|AN1562 - Processes executing commands to query system locale and language settings, such as 'locale', 'echo $LANG', or parsing environment variables. Suspicious activity is indicated by...]]
>     - Log Sources
>       - auditd:SYSCALL - execve calls to /usr/bin/locale or shell execution of $LANG
>       - linux:Sysmon - EventCode=1
>     - Mutable Elements
>       - UserContext - Unexpected or non-admin users executing locale commands may suggest malicious behavior.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1563-analytic-1563|AN1563 - Execution of commands to query system locale and language settings, such as 'defaults read -g AppleLocale' or 'systemsetup -gettimezone'. Unusual parent processes or execution c...]]
>     - Log Sources
>       - macos:unifiedlog - defaults read -g AppleLocale or systemsetup -gettimezone
>       - macos:osquery - execve
>     - Mutable Elements
>       - ExecutionPath - Restrict or monitor processes outside of system utilities that query AppleLocale or system language settings.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1564-analytic-1564|AN1564 - Detection of Office or document viewer processes (e.g., winword.exe) initiating network connections to remote templates or executing scripts due to manipulated template referenc...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TemplateURLPatterns - Can be tuned to flag known bad domains or external resources in template fields.
>       - ParentProcess - May be environment-specific; typically Word, Excel, PowerPoint.
>       - TimeWindow - Correlation window for process + network activity.
>       - ChildProcessAnomalyThreshold - Trigger when document-spawned child process deviates from expected profile.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1567-analytic-1567|AN1567 - Detects suspicious USB HID device enumeration and keystroke injection patterns, such as rapid sequences of input with no user context, scripts executed through simulated keystro...]]
>     - Log Sources
>       - WinEventLog:System - EventCode=2003
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - AuthorizedUSBDevices - List of known, legitimate USB vendor/product IDs authorized for use in the enterprise.
>       - ExecutionTimeWindow - Restrict detection to times when no user is logged in or activity is outside business hours.
>       - ParentProcessWhitelist - List of legitimate parent processes expected to spawn PowerShell or scripting engines.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1568-analytic-1568|AN1568 - Detects USB HID device enumeration under `/sys/bus/usb/devices/` and rapid keystroke injection resulting in command execution such as bash or Python scripts launched without int...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: parent process is usb/hid device handler, child process bash/python invoked
>       - linux:syslog - New HID device enumeration with type 'keyboard' followed by immediate input injection
>     - Mutable Elements
>       - USBVendorIDs - Track suspicious or unapproved USB vendor/product IDs.
>       - ScriptExecutionThreshold - Time threshold for script execution after HID injection, e.g., less than 10 seconds.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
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
>   - [[kb/mitre/analytics/AN1583-analytic-1583|AN1583 - Execution of network enumeration utilities (e.g., net.exe, ping.exe, tracert.exe) in short succession, often chained with lateral movement tools or system enumeration commands.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TimeWindow - Define bursty execution patterns of enumeration commands (e.g., <30s)
>       - CommandLinePattern - Tunable per org’s scripting/IT tools (e.g., exclude SCCM, PsExec)
>       - ParentProcess - Flag suspicious process ancestry (e.g., Word.exe spawning net.exe)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1584-analytic-1584|AN1584 - Use of bash scripts or interactive shells to issue sequential ping, arp, or traceroute commands to map remote hosts.]]
>     - Log Sources
>       - auditd:EXECVE - execve
>       - linux:syslog - network
>     - Mutable Elements
>       - TargetIPRange - Tune for sensitive internal segments or known lateral targets
>       - ShellContext - Distinguish user-interactive enumeration vs. cronjob or baseline tooling
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1589-analytic-1589|AN1589 - Creation of inbox rules via PowerShell (New-InboxRule) or transport rules using Exchange cmdlets. Correlates user behavior, cmdlet usage, and rule properties.]]
>     - Log Sources
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Security - EventCode=4688
>       - m365:exchange - Cmdlet - New-InboxRule
>     - Mutable Elements
>       - UserContext - Certain service accounts or admin contexts may be expected to run these rules.
>       - TimeWindow - Correlate between rule creation and follow-on message forwarding within this timeframe.
>       - TargetMailbox - Whitelisted or trusted destination addresses may be tuned per org policy.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0070-cloud-service-metadata|Cloud Service Metadata]]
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
>   - [[kb/mitre/analytics/AN1597-analytic-1597|AN1597 - Detect loading or inspection of kernel extensions (kextstat, kextfind) and file access to /System/Library/Extensions/. Monitor unexpected usage of these utilities by non-adminis...]]
>     - Log Sources
>       - macos:unifiedlog - exec: Execution of kextstat, kextfind, or ioreg targeting driver information
>       - macos:unifiedlog - read: File access to /System/Library/Extensions/ or related kernel extension paths
>     - Mutable Elements
>       - AllowedMaintenanceTasks - Tune detection by excluding expected system diagnostic or patch-related invocations of kext utilities.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1600-analytic-1600|AN1600 - Curl, wget, or custom HTTP clients initiated by uncommon user accounts or cron jobs to popular web services, with no observed response parsing logic.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - iptables:LOG - OUTBOUND
>     - Mutable Elements
>       - ParentProcess - May tune to detect unknown parents like custom scripts or reverse shells
>       - CommandLineArgs - May adjust based on known curl/wget C2 behaviors
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1601-analytic-1601|AN1601 - Process using URLSession or similar API to fetch from web services without any response handling, indicative of one-way C2 channels.]]
>     - Log Sources
>       - macos:unifiedlog - process, network
>       - macos:endpointsecurity - exec events
>     - Mutable Elements
>       - UserContext - Flag unexpected outbound activity from non-admin or system users
>       - EntropyScore - Optional if script-based obfuscation is seen in web requests
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1604-analytic-1604|AN1604 - Adversary uses built-in OS tools or API calls to create local or domain accounts for persistence or lateral movement. Tools such as 'net user', PowerShell, or MMC snap-ins may b...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4720
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TimeWindow - Correlation between Event ID 4720 and creating process may vary by environment and automation delays
>       - ParentProcessName - Tools like net.exe or powershell.exe can be normal or malicious depending on user context
>       - UserContext - System vs. administrator vs. low-privilege user context changes alert criticality
>     - Data Components
>       - [[kb/mitre/data-components/DC0014-user-account-creation|User Account Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN1612-analytic-1612|AN1612 - Detection of processes performing local or domain account enumeration by invoking account directory queries or security APIs followed by structured output of account lists. The...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Security - EventCode=4798, 4799
>     - Mutable Elements
>       - CommandLinePattern - Match variations in enumeration commands like 'net user', 'Get-ADUser', 'dsquery'.
>       - TimeWindow - Short burst of account enumeration commands may indicate automation.
>       - UserContext - Restrict to non-admin accounts or unexpected users executing enumeration commands.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0099-group-enumeration|Group Enumeration]]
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
>   - [[kb/mitre/analytics/AN1614-analytic-1614|AN1614 - Detection of account enumeration through directory service queries or system utilities accessing account metadata stores, followed by structured enumeration output.]]
>     - Log Sources
>       - macos:unifiedlog - process event
>       - macos:unifiedlog - DirectoryService queries retrieving account information
>     - Mutable Elements
>       - CommandLine - Tune for dscl -list, dscacheutil -q user, id -un, etc.
>       - ExecutionContext - Alert if enumeration is performed in non-console session or by unusual users.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1620-analytic-1620|AN1620 - Detection of suspicious use of `tscon.exe` or equivalent methods to hijack legitimate RDP sessions. Defenders can observe anomalies such as session reassignments without corresp...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:System - EventCode=7045
>     - Mutable Elements
>       - ExpectedRDPHosts - Whitelist of systems and accounts authorized to use RDP; deviations indicate possible hijacking.
>       - TimeWindow - Time threshold for correlating logon events with session reassignment and process execution.
>       - SessionIDMapping - Environment-specific mapping of user accounts to session IDs; inconsistencies may reveal hijacking.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1621-analytic-1621|AN1621 - Detects enabling of reversible password encryption in Active Directory or Group Policy, suspicious PowerShell commands modifying AD user properties, and unusual account configur...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4739
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - MonitoredOUs - Scope of Organizational Units where reversible encryption property monitoring is enabled.
>       - TimeWindow - Time window in which to correlate Group Policy modification and subsequent user property changes.
>       - SuspiciousCmdletList - List of PowerShell cmdlets to monitor for account configuration changes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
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
>   - [[kb/mitre/analytics/AN1634-analytic-1634|AN1634 - Detects kernel- or user-space exploitation attempts targeting auditd, AV daemons, or security monitoring agents. Defender observation includes unexpected segfaults, privilege es...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of suspicious exploit binaries targeting security daemons
>       - linux:syslog - Segfaults, kernel oops, or crashes in security software processes
>     - Mutable Elements
>       - WatchedBinaries - List of critical security daemons (e.g., auditd, falco, AV agents) to monitor for exploitation.
>       - CrashPatterns - Regex or patterns for kernel/syslog errors correlated with exploitation attempts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1635-analytic-1635|AN1635 - Detects exploitation of macOS security and integrity services, such as Gatekeeper, XProtect, or EDR agents. Defender observations include unsigned processes attempting privilege...]]
>     - Log Sources
>       - macos:unifiedlog - Abnormal terminations of com.apple.security.* or 3rd-party security daemons
>       - macos:osquery - execve: Unsigned or unnotarized processes launched with high privileges
>     - Mutable Elements
>       - SecurityDaemons - Monitored Apple and third-party EDR/AV daemon names.
>       - UnsignedProcessThreshold - Number of unsigned high-privilege executions before alerting.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1638-analytic-1638|AN1638 - SSH login from a remote system (via sshd), followed by user context execution of suspicious binaries or privilege escalation behavior.]]
>     - Log Sources
>       - auditd:EXECVE - EXECVE
>       - linux:syslog - None
>       - NSM:Flow - TCP port 22 traffic
>     - Mutable Elements
>       - TimeWindow - Defines correlation window from login to first post-SSH process (e.g., 60s)
>       - SuspiciousProcessList - List of binaries considered unusual in SSH context (e.g., nc, base64, bash -i)
>       - UsernameFilter - Accounts of interest for SSH logins (e.g., root, admin)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1639-analytic-1639|AN1639 - SSH login detected via Unified Logs, followed by unusual process execution, especially outside normal user behavior patterns.]]
>     - Log Sources
>       - macos:unifiedlog - process = 'sshd'
>       - macos:unifiedlog - process = 'ssh' OR eventMessage CONTAINS 'ssh'
>       - macos:osquery - process_events
>     - Mutable Elements
>       - TimeWindow - Time range to correlate post-SSH activities (e.g., 45s)
>       - UserContext - Define authorized users to reduce false positives
>       - CommandLineKeywords - Suspicious terms like reverse shells, base64, curl
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN2031-analytic-2031|AN2031 - Detection of HTTP outbound requests with inconsistent or spoofed User-Agent headers from command-line tools (e.g., curl, wget, python requests) following interactive user shells...]]
>     - Log Sources
>       - NSM:Flow - http.log, conn.log
>       - auditd:SYSCALL - outbound connections
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - HeaderSignatureMatch - Specific HTTP header anomalies or patterns (e.g., spoofed User-Agent).
>       - UserAgentFingerprint - Flag browser-based sessions
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN2032-analytic-2032|AN2032 - Observation of scripted network requests (e.g., using osascript, curl, or python) that include mismatched or spoofed browser User-Agent strings compared to the typical macOS Saf...]]
>     - Log Sources
>       - macos:unifiedlog - network connection events
>       - NSM:Flow - Inbound HTTP POST with suspicious payload size or user-agent
>       - macos:unifiedlog - exec logs
>     - Mutable Elements
>       - UserAgentFingerprint - Flag browser-based sessions
>       - HeaderSignatureMatch - Specific HTTP header anomalies or patterns (e.g., spoofed User-Agent).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN2038-analytic-2038|AN2038 - Detects suspicious interactions with security products followed by service crashes, unexpected restarts, driver unloads, telemetry gaps, or tamper-state changes. Correlates expl...]]
>     - Log Sources
>       - WinEventLog:System - EventCode=7035
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=6
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - CrashCorrelationWindow - Time between suspicious interaction and security service failure
>       - ProtectedServiceList - Security agents/services expected to remain stable
>       - TelemetryGapThreshold - Acceptable heartbeat silence duration
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>       - [[kb/mitre/data-components/DC0079-driver-load|Driver Load]]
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
> - Process - None
> - auditd:SYSCALL - execve
> - macos:unifiedlog - log stream 'eventMessage contains pubsub or broker'
> - WinEventLog:Sysmon - EventCode=1
> - linux:osquery - Execution of binary resolved from $PATH not located in /usr/bin or /bin
> - macos:unifiedlog - Process execution path inconsistent with baseline PATH directories
> - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC
> - WinEventLog:Security - EventCode=4688
> - linux:osquery - process_events
> - macos:endpointsecurity - exec
> - macos:osquery - processes
> - macos:unifiedlog - Execution of launchctl with suspicious arguments
> - auditd:SYSCALL - execve network tools
> - macos:osquery - process_events
> - auditd:SYSCALL - execve calls to soffice.bin with suspicious macro execution flags
> - macos:unifiedlog - Process execution of Microsoft Word, Excel, PowerPoint with macro execution attempts
> - macos:osquery - process reading browser configuration paths
> - macos:unifiedlog - exec logs
> - auditd:EXECVE - execve: Processes launched with LD_PRELOAD/LD_LIBRARY_PATH pointing to non-system dirs
> - macos:endpointsecurity - exec: Process execution context for loaders calling dlopen/dlsym
> - auditd:EXECVE - EXECVE
> - auditd:EXECVE - execution of unexpected binaries during user shell startup
> - macos:unifiedlog - launch of Terminal.app or shell with non-standard environment setup
> - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC with unusual parent-child process relationships from zsh
> - auditd:SYSCALL - execve of systemctl or service stop
> - auditd:SYSCALL - execve of launchctl or pkill
> - macos:unifiedlog - process::exec
> - auditd:SYSCALL - execve: Execution of klist, kinit, or tools interacting with ccache outside normal user context
> - macos:osquery - Execution of non-standard binaries accessing Kerberos APIs
> - auditd:SYSCALL - execve: Electron-based binary spawning shell or script interpreter
> - macos:unifiedlog - Electron app spawning unexpected child process
> - esxi:shell - /root/.ash_history or /etc/init.d/*
> - auditd:SYSCALL - execve calls with high-frequency or known bandwidth-intensive tools
> - macos:unifiedlog - exec or spawn calls to proxy tools or torrent clients
> - containers:osquery - bandwidth-intensive command execution from within a container namespace
> - macos:unifiedlog - process launch
> - macos:unifiedlog - log stream --info --predicate 'subsystem == "com.apple.cfprefsd"'
> - macos:unifiedlog - execution of security, sqlite3, or unauthorized binaries
> - macos:unifiedlog - Unexpected applications generating outbound DNS queries
> - linux:Sysmon - EventCode=1
> - macos:osquery - execve
> - macos:unifiedlog - Unexpected child process of Safari or Chrome
> - auditd:SYSCALL - execve or syscall invoking vm artifact check commands (e.g., dmidecode, lspci, dmesg)
> - macos:unifiedlog - execution of system_profiler, ioreg, kextstat with argument patterns related to VM/sandbox checks
> - macos:unifiedlog - process writes or modifies files in excluded paths
> - macos:unifiedlog - process
> - macos:unifiedlog - com.apple.mail.* exec.*
> - macos:unifiedlog - execution of memory inspection tools (lldb, gdb, osqueryi)
> - esxi:vobd - /var/log/vobd.log
> - kubernetes:apiserver - kubectl exec or kubelet API calls targeting running pods
> - docker:audit - Process execution events within container namespace context
> - auditd:SYSCALL - process persists beyond parent shell termination
> - macos:unifiedlog - background process persists beyond user logout
> - auditd:SYSCALL - execve: Execution of scripts or binaries sourced from mail directories (/var/mail, ~/Maildir)
> - macos:unifiedlog - Preview.app, Safari.app, or Mail.app spawning new processes outside normal patterns
> - esxi:hostd - process execution across cloud VM
> - auditd:EXECVE - systemctl spawning managed processes
> - macos:unifiedlog - None
> - esxi:shell - /var/log/shell.log
> - macos:unifiedlog - Execution of processes linked to hijacked sessions (e.g., anomalous parent-child process lineage)
> - macos:unifiedlog - exec events where web process starts a shell/tooling
> - docker:events - Docker/Kubernetes audit of exec/attach (kubectl exec) or unexpected child processes inside container
> - macos:unifiedlog - exec of osascript, bash, curl with suspicious parameters
> - auditd:SYSCALL - execve: Execution of container management CLIs (docker, crictl, kubectl) or interpreted shells (sh, bash, python) within container context
> - macos:endpointsecurity - es_event_exec
> - auditd:SYSCALL - execve: Execution of discovery commands targeting backup binaries, processes, or config paths
> - macos:unifiedlog - Process execution logs showing discovery commands like mdfind, system_profiler, or launchctl list
> - macos:osquery - process_events OR launchd
> - auditd:EXECVE - execve
> - macos:osquery - launchd or process_events
> - macos:unifiedlog - process and file events via log stream
> - auditd:SYSCALL - execve: Execution of scripts or binaries spawned from browser processes
> - macos:unifiedlog - Browser processes launching unexpected interpreters (osascript, bash)
> - macos:unifiedlog - exec: Execution of defaults, plutil, or common editors (vim/nano) targeting plist files
> - auditd:SYSCALL - EXECVE
> - macos:unifiedlog - process:exec
> - auditd:SYSCALL - execve: Execution of bash, python, or perl processes spawned by browser/email client
> - macos:unifiedlog - Execution of osascript, bash, or Terminal initiated from Mail.app or Safari
> - auditd:SYSCALL - execve of /bin/sh,/bin/bash,/usr/bin/curl,/usr/bin/python by service accounts (e.g., apache, mysql, nobody) immediately after inbound network activity.
> - macos:osquery - parent_name in ('sshd','httpd','screensharingd') spawning shells or scripting runtimes.
> - macos:unifiedlog - process activity stream
> - auditd:SYSCALL - SYSCALL record where exe contains passwd/userdel/chage and auid != root
> - macos:unifiedlog - Post-login execution of unrecognized child process from launchd or loginwindow
> - auditd:SYSCALL - execve of base64|openssl|xxd|python|perl with arguments matching Base64 flags
> - macos:unifiedlog - process command line contains base64, -enc, openssl enc -base64
> - macos:endpointsecurity - exec: arguments contain Base64-like strings
> - esxi:shell - commands containing base64, openssl enc -base64, xxd -p
> - macos:unifiedlog - Execution of process launched via loginwindow session restore
> - macos:unifiedlog - process: exec + filewrite: ~/.ssh/authorized_keys
> - containerd:runtime - /var/log/containers/*.log
> - macos:unifiedlog - Execution of Java apps or other processes with hidden window attributes
> - macos:unifiedlog - Process Execution
> - auditd:SYSCALL - execve on code or jetbrains-gateway with remote flags
> - macos:unifiedlog - process: code or jetbrains-gateway launching with --tunnel or --remote
> - macos:unifiedlog - log stream --predicate 'processImagePath CONTAINS "curl" OR "osascript"'
> - auditd:EXECVE - Execution of dd, shred, wipe targeting block devices
> - auditd:SYSCALL - execve of sleep or ping command within script interpreted by bash/python
> - auditd:SYSCALL - execve or socket/connect system calls from processes using crypto libraries
> - macos:unifiedlog - Process using AES/RC4 routines unexpectedly
> - linux:osquery - execution of known firewall binaries
> - auditd:SYSCALL - type=EXECVE or SYSCALL for /bin/date, /usr/bin/timedatectl, /sbin/hwclock, /bin/cat /etc/timezone, /bin/cat /proc/uptime
> - linux:osquery - execve: command like 'date', 'timedatectl', 'hwclock', 'cat /etc/timezone'
> - macos:unifiedlog - process exec events of systemsetup, date, ioreg with command_line parameters indicating time discovery
> - macos:endpointsecurity - exec: binary == "/usr/sbin/systemsetup" and args contains "-gettimezone"
> - macos:osquery - execve: command LIKE '%systemsetup -gettimezone%' OR '%date%'
> - macos:unifiedlog - execution of osascript, curl, or unexpected automation
> - macos:unifiedlog - exec /usr/bin/pwpolicy
> - auditd:SYSCALL - socket(AF_PACKET|AF_INET, SOCK_RAW, *), setsockopt(… SO_ATTACH_FILTER|SO_ATTACH_BPF …), bpf(cmd=BPF_PROG_LOAD), open/openat path="/dev/bpf*" (BSD/macOS-like) or setcap cap_net_raw.
> - linux:syslog - KERN messages about eBPF program load/verify or LSM denials related to bpf.
> - OpenBSM:AuditTrail - open/openat of /dev/bpf*; ioctl BIOCSETF-like operations.
> - macos:unifiedlog - Exec of tcpdump, rvictl, custom tools linked to libpcap.A.dylib; sysextd/systemextensionsctl events for NetworkExtension content filters.
> - auditd:EXECVE - /usr/sbin/postfix, /usr/sbin/exim, /usr/sbin/sendmail
> - auditd:SYSCALL - execution of known flash tools (e.g., flashrom, fwupd)
> - macos:unifiedlog - com.apple.firmwareupdater activity or update-firmware binary invoked
> - auditd:SYSCALL - execve of system tools like dmidecode, lspci, lscpu, dmesg, systemd-detect-virt
> - macos:unifiedlog - exec or spawn of 'system_profiler', 'ioreg', 'kextstat', 'sysctl', or calls to sysctl API
> - macos:endpointSecurity - ES_EVENT_TYPE_NOTIFY_EXEC
> - auditd:SYSCALL - execve: Suspicious binaries or scripts interacting with authentication binaries (sshd, gdm, login)
> - macos:osquery - execve: Processes unexpectedly invoking Keychain or authentication APIs
> - auditd:SYSCALL - execve: execve calls where a browser/webview process is parent and child is interpreter (python, sh, ruby) or downloader (curl, wget)
> - macos:unifiedlog - process_create: Process creation where parent is Safari/Google Chrome and child is script interpreter or signed-but-unusual helper binary
> - auditd:EXECVE - None
> - macos:unifiedlog - process:launch
> - auditd:EXECVE - Shell commands invoked by SQL process such as postgres, mysqld, or mariadbd
> - auditd:SYSCALL - execve of smbclient, smbmap, rpcclient, nmblookup, crackmapexec smb
> - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC: Process execution of "sharing -l", "smbutil view", "mount_smbfs"
> - macos:unifiedlog - Execution of scp, rsync, curl with remote destination
> - macos:unifiedlog - logMessage contains pbpaste or osascript
> - auditd:SYSCALL - execve call with argv matching known disk enumeration commands (lsblk, parted, fdisk)
> - macos:unifiedlog - process launch of diskutil or system_profiler with SPStorageDataType
> - esxi:hostd - execution of esxcli with args matching 'storage', 'filesystem', 'core device list'
> - macos:unifiedlog - Mail.app executing with parameters updating rules state
> - esxi:shell - /var/log/vmkernel.log, /var/log/vmkwarning.log
> - macos:endpointsecurity - exec: Exec of ffmpeg, avfoundation-based binaries, or custom signed apps accessing camera
> - kubernetes:apiserver - exec into pod followed by secret retrieval via API
> - macos:unifiedlog - process_name IN ("VBoxManage", "prlctl") AND command CONTAINS ("list", "show")
> - macos:unifiedlog - exec srm|exec openssl|exec gpg
> - linux:osquery - Process execution with LD_PRELOAD or modified library path
> - macos:unifiedlog - Execution of process with DYLD_INSERT_LIBRARIES set
> - linux:Sysmon - process creation events linked to container namespaces executing host-level binaries
> - macos:unifiedlog - process and signing chain events
> - macos:unifiedlog - launchservices events for misleading extensions
> - fs:fsusage - Execution of disguised binaries
> - linux:osquery - process listening or connecting on non-standard ports
> - macos:unifiedlog - launchd services binding to non-standard ports
> - auditd:SYSCALL - execve, connect
> - esxi:cron - process or cron activity
> - macos:unifiedlog - Execution of binaries with unsigned or anomalously signed certificates
> - auditd:SYSCALL - execve logging for /usr/bin/systemctl and systemd-run
> - macos:osquery - Invocation of osascript or dylib injection
> - auditd:SYSCALL - execve: Execution of files saved in mail or download directories
> - macos:unifiedlog - Execution of Terminal, osascript, or other interpreters originating from Mail or Preview
> - macos:unifiedlog - process events
> - linux:syslog - Unauthorized sudo or shell access, especially leading to file changes in /var/www or /srv/http
> - macos:unifiedlog - Execution of unexpected terminal or web scripts modifying /Library/WebServer/Documents
> - auditd:SYSCALL - execve: Execution of CLI tools like psql, mysql, mongo, sqlite3
> - macos:unifiedlog - Process start of Java or native DB client tools
> - macos:unifiedlog - loginwindow or tccd-related entries
> - macos:osquery - query: process_events, launchd, and tcc.db access
> - ebpf:syscalls - process execution or network connect from just-created container PID namespace
> - auditd:SYSCALL - execve: Execution of pip, npm, gem, or similar package managers
> - macos:unifiedlog - Command line invocation of pip3, brew install, npm install from interactive Terminal
> - auditd:SYSCALL - fork/exec of service via PID 1 (systemd)
> - auditd:EXECVE - Execution of ssh/scp/sftp without corresponding authentication log
> - macos:unifiedlog - Execution of ssh or sftp without corresponding login event
> - auditd:SYSCALL - execve: execve where exe=/usr/bin/python3 or similar interpreter
> - macos:unifiedlog - launch of remote desktop app or helper binary
> - macos:unifiedlog - Unexpected processes making network calls based on DNS-derived ports
> - macos:unifiedlog - launchctl spawning new processes
> - macos:unifiedlog - launchctl activity and process creation
> - containerd:events - New container with suspicious image name or high resource usage
> - macos:unifiedlog - Execution of Python, Swift, or other binaries invoking archiving libraries
> - linux:osquery - Processes linked with libssl or crypto libraries making outbound connections
> - macos:unifiedlog - Process invoking SSL routines from Security framework
> - auditd:SYSCALL - Execution of binaries located in /etc/init.d/ or systemd service paths
> - macos:unifiedlog - Execution of binary listed in newly modified LaunchAgent plist
> - macos:unifiedlog - Execution of bless or nvram modifying boot parameters
> - macos:unifiedlog - Unexpected processes registered with launchd
> - macos:unifiedlog - Process launch
> - macos:unifiedlog - execution of curl, osascript, or unexpected Office processes
> - macos:osquery - exec
> - macos:unifiedlog - Trust validation failures or bypass attempts during notarization and code signing checks
> - esxi:vmkernel - spawned shell or execution environment activity
> - macos:unifiedlog - process_exec: image in {/bin/bash,/bin/zsh,/usr/bin/osascript,/usr/bin/python*,/usr/bin/curl,/usr/bin/ssh,/usr/bin/open} AND parent in {Preview, TextEdit, Microsoft Word, Microsoft Excel, AdobeReader, Archive Utility, Finder}
> - auditd:SYSCALL - execve: exe in {/bin/bash,/bin/sh,/usr/bin/python*,/usr/bin/perl,/usr/bin/php,/usr/bin/node,/usr/bin/curl,/usr/bin/wget,/usr/bin/xdg-open,/usr/bin/ssh,/usr/bin/rundll32 (wine)} AND ppid process is a document viewer/browser
> - auditd:EXECVE - Execution of dd/sgdisk with arguments writing to sector 0 or partition table
> - macos:unifiedlog - Execution of zip, ditto, hdiutil, or openssl by processes not normally associated with archiving
> - macos:unifiedlog - process execution events for chmod, chown, chflags with unusual parameters or targets
> - m365:defender - AdvancedHunting(DeviceEvents, ProcessCreate, ImageLoad, AMSI/ETW derived signals)
> - macos:unifiedlog - execve or dylib load from memory without backing file
> - auditd:SYSCALL - execve: Commands that alter firewall or start listeners: iptables|nft|ufw|firewall-cmd|pfctl|systemctl start sshd/telnet/dropbear; raw-socket/libpcap tools (tcpdump, tshark, nmap --raw).
> - macos:unifiedlog - exec: Execution of pfctl, socketfilterfw, launchctl start ssh/telnet, libpcap consumers.
> - esxi:shell - Shell Execution
> - macos:unifiedlog - Unusual child process tree indicating attempted recovery after crash
> - auditd:SYSCALL - execve: Execution of binaries/scripts presenting false health messages for security daemons
> - macos:unifiedlog - Execution of processes mimicking Apple Security & Privacy GUIs
> - auditd:SYSCALL - execve, setifflags
> - macos:osquery - process_events where path like '%tcpdump%'
> - auditd:EXECVE - Execution of dd, shred, or wipe with arguments targeting block devices
> - auditd:EXECVE - systemctl stop auditd, kill -9 <pid>, or modifications to /etc/selinux/config
> - macos:unifiedlog - execution of curl, git, or Office processes with network connections
> - macos:unifiedlog - log stream - process subsystem
> - auditd:SYSCALL - execve calls for qemu-system*, kvm, or VBoxHeadless
> - macos:unifiedlog - Process execution for VBoxHeadless, prl_vm_app, vmware-vmx
> - macos:unifiedlog - process logs
> - esxi:shell - None
> - auditd:SYSCALL - execve of interpreters (python, perl), custom binaries, or shell utilities with long arguments containing non-standard tokens
> - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_EXEC: arguments contain long, non-standard tokens / custom alphabets
> - macos:unifiedlog - command line or log output shows non-standard encoding routines
> - esxi:shell - commands containing long non-standard tokens or custom lookup tables
> - macos:unifiedlog - Execution of /usr/sbin/installer spawning child process from within /private/tmp or package contents
> - auditd:SYSCALL - Execution of dpkg or rpm followed by fork/execve from within postinst, prerm, etc.
> - macos:unifiedlog - execve: Helper tools invoked through XPC executing unexpected binaries
> - macos:unifiedlog - execution of modified binary without valid signature
> - auditd:SYSCALL - execve: exe in (/usr/bin/bash,/usr/bin/sh,/usr/bin/zsh,/usr/bin/python*) AND cmdline matches '(curl|wget).*(\||\|\s*sh|bash)|base64\s*-d|python\s*-c'
> - macos:unifiedlog - exec: ParentImage in (Terminal, iTerm2) AND Image in (/bin/zsh,/bin/bash,/usr/bin/python*) AND CommandLine matches '(curl|wget).*(\||\|\s*sh|bash)|base64 -D|python -c'
> - macos:unifiedlog - process created with repeated ICMP or UDP flood behavior
> - fs:fsusage - binary execution of security_authtrampoline
> - macos:unifiedlog - process: exec
> - esxi:vmkernel - Exec
> - macos:unifiedlog - Child processes of Safari, Chrome, or Firefox executing scripting interpreters
> - macos:unifiedlog - Execution of older or non-standard interpreters
> - linux:osquery - process execution events for permission modification utilities with command-line analysis
> - macos:unifiedlog - process execution events for chmod, chown, chflags with parameter analysis and target path examination
> - macos:osquery - process execution monitoring for permission modification utilities with command-line argument analysis
> - auditd:SYSCALL - Invocation of packet generation tools (e.g., hping3, nping) or fork bombs
> - macos:osquery - Execution of flooding tools or compiled packet generators
> - esxi:hostd - process
> - auditd:SYSCALL - execve for proxy tools
> - macos:unifiedlog - process, socket, and DNS logs
> - macos:osquery - process_events table
> - macos:unifiedlog - Command line containing `trap` or `echo 'trap` written to login shell files
> - macos:unifiedlog - log collect --predicate
> - auditd:SYSCALL - execve or nanosleep with no stdout/stderr I/O
> - macos:unifiedlog - launchd or osascript spawns process with delay command
> - linux:syslog - systemd-udevd spawning user-defined action from RUN+=
> - ebpf:syscalls - execve
> - macos:unifiedlog - process:spawn
> - macos:unifiedlog - log stream --predicate 'eventMessage contains "exec"'
> - auditd:EXECVE - cat|less|grep accessing .bash_history from a non-shell process
> - auditd:EXECVE - Process execution via .desktop Exec path from /etc/xdg/autostart or ~/.config/autostart
> - auditd:SYSCALL - Execution of dpkg, rpm, or other package manager with list flag
> - macos:unifiedlog - Execution of system_profiler or osascript invoking enumeration
> - auditd:SYSCALL - apache2 or nginx spawning sh, bash, or python interpreter
> - macos:unifiedlog - httpd spawning bash, zsh, python, or osascript
> - macos:unifiedlog - Execution of /usr/libexec/security_authtrampoline or child processes originating from non-trusted binaries triggering credential prompts
> - macos:unifiedlog - execution of security or osascript
> - macos:unifiedlog - launchd spawning processes tied to new or modified LaunchDaemon .plist entries
> - macos:unifiedlog - Execution of ping, nping, or crafted network packets via bash or python to reflection services
> - auditd:SYSCALL - execve: Execution of commands modifying iptables/nftables to block selective IPs
> - macos:unifiedlog - System process modifications altering DNS/proxy settings
> - containerd:Events - unusual process spawned from container image context
> - macos:osquery - curl, python scripts, rsync with internal share URLs
> - macos:unifiedlog - process: spawn, exec
> - macos:osquery - Rapid spawning of resource-heavy applications (e.g., Preview, Safari, Office)
> - macos:unifiedlog - Process creation events where command line = pmset with arguments affecting sleep, hibernatemode, displaysleep
> - macos:unifiedlog - Unexpected apps performing repeated DNS lookups
> - macos:unifiedlog - launchservices or loginwindow events
> - auditd:SYSCALL - execve with LD_PRELOAD or linker-related environment variables set
> - macos:unifiedlog - execution of process with DYLD_INSERT_LIBRARIES set
> - macos:unifiedlog - Suspicious Swift/Objective-C or scripting processes writing archive-like outputs
> - auditd:SYSCALL - execve of re-parented process
> - linux:osquery - Anomalous parent PID change
> - macos:unifiedlog - Process creation with parent PID of 1 (launchd)
> - linux:osquery - child process invoking dynamic linker post-ptrace
> - macos:osquery - Processes executing kextload, spctl, or modifying kernel extension directories
> - macos:osquery - Unsigned or ad-hoc signed process executions in user contexts
> - macos:unifiedlog - Execution of diskutil or hdiutil attaching hidden partitions
> - macos:unifiedlog - process execution events for discovery utilities (system_profiler, sw_vers, dscl, networksetup) with command-line parameter analysis
> - macos:osquery - process event monitoring with focus on discovery utilities and cryptographic framework usage correlation
> - macos:unifiedlog - Unexpected apps generating frequent DNS queries
> - macos:unifiedlog - process exec
> - auditd:SYSCALL - socket: Suspicious creation of AF_UNIX sockets outside expected daemons
> - macos:unifiedlog - Non-standard processes invoking financial applications or payment APIs
> - auditd:SYSCALL - execve: Agent/headless flags (listen/connect/reverse/tunnel) or remote-control binaries spawning shells
> - auditd:SYSCALL - systemctl enable/start: Creation/enablement of custom .service units in /etc/systemd/system
> - macos:unifiedlog - Process exec of remote-control apps or binaries with headless/connect flags
> - auditd:SYSCALL - execve: systemctl stop, service stop, or kill -9 on security daemons (e.g., falcon-sensor, auditd)
> - macos:unifiedlog - Execution of launchctl unload, kill, or removal of security agent daemons
> - macos:unifiedlog - process activity, exec events
> - macos:unifiedlog - log stream process subsystem
> - macos:unifiedlog - process:exec and kext load events
> - macos:unifiedlog - log stream --info --predicate 'eventMessage CONTAINS "exec"'
> - WinEventLog:Microsoft-Windows-DotNETRuntime - Unexpected AppDomain creation events or anomalous AppDomainManager assembly load behavior
> - auditd:SYSCALL - Execution of network stress tools or anomalies in socket/syscall behavior
> - macos:unifiedlog - Unsigned binary execution following SIP change
> - auditd:SYSCALL - execve: Commands altering firewall or enabling listeners (iptables, nft, ufw, firewall-cmd, systemctl start *ssh*/*telnet*, ip route add, tcpdump, tshark)
> - macos:unifiedlog - exec: Execution of /sbin/pfctl, /usr/libexec/ApplicationFirewall/socketfilterfw, ifconfig, tcpdump, npcap/libpcap consumers
> - macos:unifiedlog - Execution of zip, ditto, hdiutil, or openssl by non-terminal parent processes
> - macos:unifiedlog - Execution of binaries with TCC protected access under unexpected parent processes such as Finder.app, SystemUIServer, or nsurlsessiond
> - WinEventLog:AppLocker - EventCode=8003, 8004
> - auditd:SYSCALL - execve, unlink
> - macos:osquery - launchd, processes
> - linux:osquery - socat, ssh, or nc processes opening unexpected ports
> - macos:unifiedlog - process execution of ssh with -L/-R forwarding flags
> - macos:unifiedlog - launchd or cron spawning mining binaries
> - auditd:SYSCALL - execve or socket/connect system calls for processes using RSA handshake
> - macos:unifiedlog - Process invoking SecKeyCreateRandomKey or asymmetric crypto APIs
> - azure:vmguest - Unexpected execution of cloud agent processes (e.g., WindowsAzureGuestAgent.exe, ssm-agent) followed by arbitrary script or binary execution
> - macos:unifiedlog - Script interpreter invoked by nginx/apache worker process
> - macos:unifiedlog - execution of Office binaries with network activity
> - macos:unifiedlog - launch of bash/zsh/python/osascript targeting key file locations
> - macos:unifiedlog - execution of /sbin/emond with child processes launched
> - etw:Microsoft-Windows-Kernel-Process - provider: ETW CreateProcess events linking msbuild.exe to suspicious children where standard logs are incomplete
> - macos:unifiedlog - shutdown -h now or reboot
> - macos:unifiedlog - Execution of Code.app, idea, JetBrainsToolbox, eclipse with install/extension flags
> - macos:unifiedlog - process execution events for system discovery utilities (system_profiler, sysctl, networksetup, ioreg) with parameter analysis
> - OpenBSM:AuditTrail - BSM audit events for process execution and system call monitoring during reconnaissance
> - esxi:hostd - host daemon events related to VM operations and configuration queries during reconnaissance
> - esxi:vmkernel - VMware kernel events for hardware and system configuration access during environmental validation
> - linux:osquery - processes modifying environment variables related to history logging
> - auditd:SYSCALL - execve: parent process is usb/hid device handler, child process bash/python invoked
> - macos:unifiedlog - execution of curl, rclone, or Office apps invoking network sessions
> - macos:unifiedlog - exec: Execution of kextstat, kextfind, or ioreg targeting driver information
> - macos:endpointsecurity - exec events
> - macos:unifiedlog - Process creation involving binaries interacting with resource fork data
> - macos:unifiedlog - process event
> - auditd:SYSCALL - execve: Execution of suspicious exploit binaries targeting security daemons
> - macos:osquery - execve: Unsigned or unnotarized processes launched with high privileges
> - macos:unifiedlog - security OR injection attempts into 1Password OR LastPass
> - AndroidLogs:Kernel - init or zygote process executing scripts or binaries from non-standard data or sdcard locations during early boot
> - iOS:unifiedlog - launchd invocation of binary from non-Apple, non-AppStore, or sideloaded location during boot or shortly after unlock
> - AndroidLogs:Framework - Creation of a new process running as system or root UID whose executable path resides under an app container path (for example, /data/app or /data/user/0/<pkg>), or whose parent process originates from an app sandbox
> - iOS:unifiedlog - Creation of a new process with elevated UID or sensitive entitlements whose binary path is associated with an app container or whose parent/caller is a low-privileged app/webcontent process
> - android:logcat - dlopen of a recently created .so OR short-lived child (/system/bin/sh,toybox,linker) spawned by app_process
> - android:logcat - startActivity on top of <target_pkg> (launchMode/singleTop), task switch immediately after focus
> - android:logcat - unexpected spikes in fork/exec/app process start events for helper utilities used for enumeration (ps, toybox/toolbox variants) from same UID
> - MobileEDR:telemetry - Application writes audio buffer or recorded audio file into application storage directories
> - MobileEDR:telemetry - Browser or WebView-hosting application brought to foreground and navigates to external content, followed by abnormal state transition, crash, restart, or process spawn behavior
> - MobileEDR:telemetry - application installed from adb, sideload, or unknown USB source
> - MobileEDR:telemetry - Application invokes Runtime.exec, ProcessBuilder, JNI-backed command launcher, or equivalent command-execution bridge immediately before shell or command process creation
> - MobileEDR:telemetry - Managed app invokes lower-level OS process-launch or command-execution behavior before file or network effects, including interpreter-like execution flow where visible to sensor
> - MobileEDR:telemetry - application execution triggered with unexpected parent context or via indirect invocation (intent redirection or component hijack)
>
> **References:**
> - https://attack.mitre.org/data-components/DC0032
