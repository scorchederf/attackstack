---
aliases:
  - "Command Execution"
  - "DC0064"
canonical_id: "mitre:data_component:DC0064"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0064"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0064"
generated: true
generated_at: "2026-05-04T11:23:39.013318+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0064-command-execution.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.273Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0064"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "Command 'pm list packages' executed by app sandbox or child proc"
    name: "android:logcat"
  -
    channel: "udev rule reload or trigger command executed"
    name: "auditd:CONFIG_CHANGE"
  -
    channel: "execve of script/interpreter (bash, python, node) with suspicious encoded or non-printable content"
    name: "auditd:EXECVE"
  -
    channel: "Use of mv or cp to rename files with '.' prefix"
    name: "auditd:EXECVE"
  -
    channel: "execve: Execution of update-ca-certificates or trust anchor modification commands"
    name: "auditd:EXECVE"
  -
    channel: "gcore, gdb, strings, hexdump execution"
    name: "auditd:EXECVE"
  -
    channel: "Execution of auditctl, systemctl stop auditd, or kill -9 auditd"
    name: "auditd:EXECVE"
  -
    channel: "execution of systemctl with subcommands start, stop, enable, disable"
    name: "auditd:EXECVE"
  -
    channel: "Execution of GUI-related binaries with suppressed window/display flags"
    name: "auditd:EXECVE"
  -
    channel: "curl -X POST, wget --post-data"
    name: "auditd:EXECVE"
  -
    channel: "command line arguments containing lsblk, fdisk, parted"
    name: "auditd:EXECVE"
  -
    channel: "exec: Execution of dd, efibootmgr, or flashrom modifying firmware/boot partitions"
    name: "auditd:EXECVE"
  -
    channel: "curl -d, wget --post-data"
    name: "auditd:EXECVE"
  -
    channel: "grep/cat/awk on files with password fields"
    name: "auditd:EXECVE"
  -
    channel: "git push, curl -X POST"
    name: "auditd:EXECVE"
  -
    channel: "Execution of gsettings set org.gnome.login-screen disable-user-list true"
    name: "auditd:EXECVE"
  -
    channel: "execution of setfattr or getfattr commands"
    name: "auditd:EXECVE"
  -
    channel: "Process execution of update-ca-certificates or openssl with suspicious arguments"
    name: "auditd:EXECVE"
  -
    channel: "Execution of chattr to set +i or +a attributes"
    name: "auditd:EXECVE"
  -
    channel: "curl or wget with POST/PUT options"
    name: "auditd:EXECVE"
  -
    channel: "curl -T, rclone copy"
    name: "auditd:EXECVE"
  -
    channel: "execve of curl,wget,bash,sh,python with piped or remote content"
    name: "auditd:EXECVE"
  -
    channel: "execve, kill, ptrace, insmod, rmmod targeting security processes"
    name: "auditd:EXECVE"
  -
    channel: "proctitle contains chmod, chown, setfacl, or attr commands with suspicious parameters"
    name: "auditd:PROCTITLE"
  -
    channel: "proctitle contains chmod, chown, chgrp, setfacl, or attr with suspicious parameters (777, 755, +x, -R)"
    name: "auditd:PROCTITLE"
  -
    channel: "process title records containing discovery command sequences and environmental assessment patterns"
    name: "auditd:PROCTITLE"
  -
    channel: "command-line execution patterns for system discovery utilities (uname, hostname, ifconfig, netstat, lsof, ps, mount)"
    name: "auditd:PROCTITLE"
  -
    channel: "execution of realmd, samba-tool, or ldapmodify with user-related arguments"
    name: "auditd:SYSCALL"
  -
    channel: "Execution of script interpreters by systemd timer (ExecStart)"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Commands like systemctl stop <service>, service <service> stop, or kill -9 <pid>"
    name: "auditd:SYSCALL"
  -
    channel: "execve calls to locale, timedatectl, or cat /etc/timezone"
    name: "auditd:SYSCALL"
  -
    channel: "sleep function usage or loops (nanosleep, usleep) in scripts"
    name: "auditd:SYSCALL"
  -
    channel: "connect, execve, write"
    name: "auditd:SYSCALL"
  -
    channel: "execve call including 'nohup' or trailing '&'"
    name: "auditd:SYSCALL"
  -
    channel: "None"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Commands executed within an SSH session where no matching logon/authentication event exists"
    name: "auditd:SYSCALL"
  -
    channel: "chmod, execve"
    name: "auditd:SYSCALL"
  -
    channel: "execve: iptables, nft, firewall-cmd modifications"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Invocation of scp, rsync, curl, or sftp"
    name: "auditd:SYSCALL"
  -
    channel: "execve calls modifying local mail filter configuration files"
    name: "auditd:SYSCALL"
  -
    channel: "execve: process_name IN (\"virsh\", \"VBoxManage\", \"qemu-img\") AND command IN (\"list\", \"info\")"
    name: "auditd:SYSCALL"
  -
    channel: "execve: service stop syslog, systemctl stop rsyslog, kill -9 syslog"
    name: "auditd:SYSCALL"
  -
    channel: "execve: openssl pkcs12, certutil, keytool"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Process in container namespace executes curl|wget|bash|sh|python|nc with outbound args"
    name: "auditd:SYSCALL"
  -
    channel: "execution of systemctl or service with enable/start parameters"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Execution of cat, less, grep, journalctl targeting log directories (/var/log/)"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Execution of python, perl, or custom binaries invoking compression libraries"
    name: "auditd:SYSCALL"
  -
    channel: "execve, USER_CMD"
    name: "auditd:SYSCALL"
  -
    channel: "bash/zsh of base64, tar, gzip, or openssl immediately after file write"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Processes executing sendmail/postfix with forged headers"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Execution of tar, gzip, bzip2, xz, zip, or openssl with compression/encryption arguments"
    name: "auditd:SYSCALL"
  -
    channel: "promiscuous mode transitions (ioctl or ifconfig)"
    name: "auditd:SYSCALL"
  -
    channel: "chattr, rm, shred, dd run on recovery directories or partitions"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Execution of curl or wget writing files to /tmp/* followed by chmod or execution"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Execution of downgraded interpreters such as python2 or forced fallback commands"
    name: "auditd:SYSCALL"
  -
    channel: "Command line arguments including SPApplicationsDataType"
    name: "auditd:SYSCALL"
  -
    channel: "Execution of spoofing tools (e.g., hping3, nping, scapy) sending UDP packets to known amplifier ports"
    name: "auditd:SYSCALL"
  -
    channel: "execution of tools like cat, grep, or awk on credential files"
    name: "auditd:SYSCALL"
  -
    channel: "execve of curl, rsync, wget with internal knowledge base or IPs"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Execution of systemctl, loginctl, or systemd-inhibit commands related to sleep/hibernate"
    name: "auditd:SYSCALL"
  -
    channel: "Execution of xev, xdotool, or input activity emulators"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Execution of interpreters creating archive-like outputs without calling tar/gzip"
    name: "auditd:SYSCALL"
  -
    channel: "Execution of insmod, modprobe, or rmmod commands by non-standard users or outside expected timeframes"
    name: "auditd:SYSCALL"
  -
    channel: "execve syscalls for discovery commands (uname, hostname, id, whoami, ps, netstat, mount) with command-line parameter analysis"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Execution of curl, wget, or custom scripts accessing financial endpoints"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Execution of tar, gzip, bzip2, or openssl with output redirection"
    name: "auditd:SYSCALL"
  -
    channel: "execve=/sbin/shutdown or /sbin/reboot"
    name: "auditd:SYSCALL"
  -
    channel: "execve calls modifying HISTFILE or HISTCONTROL via unset/export"
    name: "auditd:SYSCALL"
  -
    channel: "execve calls to /usr/bin/locale or shell execution of $LANG"
    name: "auditd:SYSCALL"
  -
    channel: "execution of systemctl or service with enable/start/modify"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Execution of lsmod, modinfo, or cat /proc/modules"
    name: "auditd:SYSCALL"
  -
    channel: "USER_CMD"
    name: "auditd:USER_CMD"
  -
    channel: "InvokeFunction"
    name: "AWS:CloudTrail"
  -
    channel: "eventName: RunInstances, CreateUser, PutRolePolicy, InvokeCommand"
    name: "AWS:CloudTrail"
  -
    channel: "SSM RunCommand"
    name: "AWS:CloudTrail"
  -
    channel: "GetLogEvents: High frequency log exports from CloudWatch or equivalent services"
    name: "AWS:CloudTrail"
  -
    channel: "command-line execution invoking credential enumeration"
    name: "AWS:CloudTrail"
  -
    channel: "ssm:GetCommandInvocation"
    name: "AWS:CloudTrail"
  -
    channel: "SendCommand, StartSession, ExecuteCommand: Unexpected AWS Systems Manager command execution targeting EC2 instances"
    name: "AWS:CloudTrail"
  -
    channel: "Intune PowerShell Scripts"
    name: "azure:activity"
  -
    channel: "OperationName=SetDomainAuthentication OR Update-MsolFederatedDomain"
    name: "azure:signinlogs"
  -
    channel: "None"
    name: "Command"
  -
    channel: "docker logs access or container inspect commands from non-administrative users"
    name: "docker:api"
  -
    channel: "docker exec or docker run with unexpected command/entrypoint"
    name: "docker:daemon"
  -
    channel: "container exec rm|container stop --force"
    name: "docker:events"
  -
    channel: "useradd or /etc/passwd modified inside container"
    name: "ebpf:syscalls"
  -
    channel: "None"
    name: "EDR:AMSI"
  -
    channel: "Command Line Telemetry"
    name: "EDR:cli"
  -
    channel: "command execution"
    name: "esxi:hostd"
  -
    channel: "/var/log/hostd.log"
    name: "esxi:hostd"
  -
    channel: "modification of config files or shell command execution"
    name: "esxi:hostd"
  -
    channel: "shell access or job registration"
    name: "esxi:hostd"
  -
    channel: "logline inspection"
    name: "esxi:hostd"
  -
    channel: "esxcli network firewall set commands"
    name: "esxi:hostd"
  -
    channel: "event stream"
    name: "esxi:hostd"
  -
    channel: "scp/ssh used to move file across hosts"
    name: "esxi:hostd"
  -
    channel: "None"
    name: "esxi:hostd"
  -
    channel: "esxcli system syslog config set or reload"
    name: "esxi:hostd"
  -
    channel: "command log"
    name: "esxi:hostd"
  -
    channel: "Execution of '/bin/vmx' or modifications to '/etc/rc.local.d/local.sh'"
    name: "esxi:hostd"
  -
    channel: "Command Execution"
    name: "esxi:hostd"
  -
    channel: "remote CLI + vim-cmd logging"
    name: "esxi:hostd"
  -
    channel: "execution + payload hints"
    name: "esxi:hostd"
  -
    channel: "esxcli system syslog config set/reload, services.sh restart/stop"
    name: "esxi:shell"
  -
    channel: "snapshot create/copy, esxcli"
    name: "esxi:shell"
  -
    channel: "interactive shell"
    name: "esxi:shell"
  -
    channel: "/var/log/shell.log"
    name: "esxi:shell"
  -
    channel: "invoked remote scripts (esxcli)"
    name: "esxi:shell"
  -
    channel: "base64 or gzip use within shell session"
    name: "esxi:shell"
  -
    channel: "scripts or binaries with misleading names"
    name: "esxi:shell"
  -
    channel: "/var/log/shell.log entries containing \"esxcli system clock get\""
    name: "esxi:shell"
  -
    channel: "None"
    name: "esxi:shell"
  -
    channel: "command IN (\"esxcli vm process list\", \"vim-cmd vmsvc/getallvms\")"
    name: "esxi:shell"
  -
    channel: "openssl|tar|dd"
    name: "esxi:shell"
  -
    channel: "Execution of cat, tail, grep targeting /var/log/vmkernel.log or /var/log/hostd.log"
    name: "esxi:shell"
  -
    channel: "CLI usage logs"
    name: "esxi:shell"
  -
    channel: "Command execution trace"
    name: "esxi:shell"
  -
    channel: "shell command execution for chmod, chown, or file permission modification on VMFS or system files"
    name: "esxi:shell"
  -
    channel: "esxcli system syslog config set --loghost='' or stopping hostd service"
    name: "esxi:shell"
  -
    channel: "Shell Access/Command Execution"
    name: "esxi:shell"
  -
    channel: "esxcli software vib list"
    name: "esxi:shell"
  -
    channel: "/root/.ash_history"
    name: "esxi:shell"
  -
    channel: "mv, rename, or chmod commands moving VM files into hidden directories"
    name: "esxi:shell"
  -
    channel: "`esxcli software vib install` with `--force` or `--no-sig-check` from shell history or `shell.log`"
    name: "esxi:shell"
  -
    channel: "CLI session activity"
    name: "esxi:shell"
  -
    channel: "esxcli system shutdown or reboot invoked"
    name: "esxi:shell"
  -
    channel: "shell command execution for system discovery (vim-cmd, esxcli, vmware-cmd) targeting VM inventory and host configuration"
    name: "esxi:shell"
  -
    channel: "unset HISTFILE or HISTFILESIZE modifications"
    name: "esxi:shell"
  -
    channel: "boot logs"
    name: "esxi:syslog"
  -
    channel: "/var/log/vmkernel.log"
    name: "esxi:vmkernel"
  -
    channel: "DCUI shell start, BusyBox activity"
    name: "esxi:vmkernel"
  -
    channel: "esxcli system account add"
    name: "esxi:vmkernel"
  -
    channel: "Unexpected restarts of management agents or shell access"
    name: "esxi:vmkernel"
  -
    channel: "esxcli, vim-cmd invocation"
    name: "esxi:vmkernel"
  -
    channel: "shell session start"
    name: "esxi:vobd"
  -
    channel: "vCenter Management"
    name: "esxi:vpxd"
  -
    channel: "file system activity monitor"
    name: "fs:fsusage"
  -
    channel: "access to BPF devices or interface IOCTLs"
    name: "fs:fsusage"
  -
    channel: "None"
    name: "gcp:audit"
  -
    channel: "methodName: setIamPolicy, startInstance, createServiceAccount"
    name: "gcp:audit"
  -
    channel: "Shell process (e.g., /bin/sh, /bin/bash) spawned in a container without an interactive session attached (i.e., automation anomaly)"
    name: "kubernetes:audit"
  -
    channel: "process execution involving curl, grep, or awk on secrets"
    name: "kubernetes:audit"
  -
    channel: "None"
    name: "linus:syslog"
  -
    channel: "command logging"
    name: "linux:cli"
  -
    channel: "Shell history logs"
    name: "linux:cli"
  -
    channel: "Terminal Command History"
    name: "linux:cli"
  -
    channel: "/home/*/.bash_history"
    name: "linux:cli"
  -
    channel: "Command-line includes base64 -d or openssl enc -d"
    name: "linux:osquery"
  -
    channel: "process_events.command_line"
    name: "linux:osquery"
  -
    channel: "Manual invocation of software enumeration commands via interactive shell"
    name: "linux:shell"
  -
    channel: "cron activity"
    name: "linux:syslog"
  -
    channel: "Suspicious script or command execution targeting browser folders"
    name: "linux:syslog"
  -
    channel: "Unusual outbound transfers from CLI tools like base64, gzip, or netcat"
    name: "linux:syslog"
  -
    channel: "sudo chage|grep pam_pwquality|cat /etc/login.defs"
    name: "linux:syslog"
  -
    channel: "sudo execution of ffmpeg/gst-launch/v4l2-ctl by non-standard user"
    name: "linux:syslog"
  -
    channel: "sshd logs"
    name: "linux:syslog"
  -
    channel: "CLI access to 'show running-config', 'show password', or 'cat config.txt'"
    name: "linux:syslog"
  -
    channel: "Sudo or root escalation followed by filesystem mount commands"
    name: "linux:syslog"
  -
    channel: "nslcd or winbind logs"
    name: "linuxsyslog"
  -
    channel: "Activity Log: Command Invocation"
    name: "m365:defender"
  -
    channel: "Cmdlet: Get-GlobalAddressList, Get-Recipient"
    name: "m365:exchange"
  -
    channel: "Get-RoleGroup, Get-DistributionGroup"
    name: "m365:exchange"
  -
    channel: "Inbound email triggers execution of mailbox-stored custom form"
    name: "m365:messagetrace"
  -
    channel: "Inbound email matches crafted rule trigger pattern tied to persistence logic"
    name: "m365:messagetrace"
  -
    channel: "Inbound email triggering Outlook to auto-access folder tied to malicious Home Page"
    name: "m365:messagetrace"
  -
    channel: "Startup execution includes non-default component"
    name: "m365:office"
  -
    channel: "Execution of unsigned macro from template"
    name: "m365:office"
  -
    channel: "Automated forwarding or file sync initiated by a logic app"
    name: "m365:unified"
  -
    channel: "Search-Mailbox, Get-MessageTrace, eDiscovery requests"
    name: "m365:unified"
  -
    channel: "Set-Mailbox, New-InboxRule"
    name: "m365:unified"
  -
    channel: "Set-Mailbox, Set-MailboxPolicy, Set-TrustedLocation"
    name: "m365:unified"
  -
    channel: "Interpreter exec with suspicious arguments as above"
    name: "macos:osquery"
  -
    channel: "launchd + process_events"
    name: "macos:osquery"
  -
    channel: "system.log"
    name: "macos:syslog"
  -
    channel: "/var/log/system.log"
    name: "macos:syslog"
  -
    channel: "dsconfigad or dscl with create or append options for AD-bound users"
    name: "macos:unifiedlog"
  -
    channel: "launchctl unload, kill, or pkill commands affecting daemons or background services"
    name: "macos:unifiedlog"
  -
    channel: "execution of security-agent detection or enumeration commands"
    name: "macos:unifiedlog"
  -
    channel: "log stream --predicate"
    name: "macos:unifiedlog"
  -
    channel: "Execution of chflags hidden or SetFile -a V"
    name: "macos:unifiedlog"
  -
    channel: "log stream"
    name: "macos:unifiedlog"
  -
    channel: "defaults read -g AppleLocale, systemsetup -gettimezone"
    name: "macos:unifiedlog"
  -
    channel: "profiles install -type=configuration"
    name: "macos:unifiedlog"
  -
    channel: "log stream --predicate 'eventMessage contains \"loginwindow\" or \"pfctl\"'"
    name: "macos:unifiedlog"
  -
    channel: "exec or sudo usage with NOPASSWD context or echo modifying sudoers"
    name: "macos:unifiedlog"
  -
    channel: "Execution of /usr/bin/security add-trusted-cert or keychain modifications to System.keychain"
    name: "macos:unifiedlog"
  -
    channel: "nohup, disown, or osascript execution patterns"
    name: "macos:unifiedlog"
  -
    channel: "Execution of 'profiles install -type=configuration'"
    name: "macos:unifiedlog"
  -
    channel: "subsystem:com.apple.Terminal"
    name: "macos:unifiedlog"
  -
    channel: "base64 or curl processes chained within short execution window"
    name: "macos:unifiedlog"
  -
    channel: "exec: Invocation of /usr/bin/defaults write or /usr/bin/plutil modifying plist keys"
    name: "macos:unifiedlog"
  -
    channel: "chmod command with arguments including '+s', 'u+s', or numeric values 4000–6777"
    name: "macos:unifiedlog"
  -
    channel: "command includes dscl . delete or sysadminctl --deleteUser"
    name: "macos:unifiedlog"
  -
    channel: "DS daemon log entries"
    name: "macos:unifiedlog"
  -
    channel: "diskutil eraseDisk / asr restore with destructive flags"
    name: "macos:unifiedlog"
  -
    channel: "pfctl -d, socketfilterfw --setglobalstate off, or modifications to com.apple.alf"
    name: "macos:unifiedlog"
  -
    channel: "pwpolicy|PasswordPolicy"
    name: "macos:unifiedlog"
  -
    channel: "Command line contains smbutil view //, mount_smbfs //"
    name: "macos:unifiedlog"
  -
    channel: "log messages related to disk enumeration context or Terminal session"
    name: "macos:unifiedlog"
  -
    channel: "defaults write com.apple.system.logging or logd manipulation"
    name: "macos:unifiedlog"
  -
    channel: "process calling security find-certificate, export, or import"
    name: "macos:unifiedlog"
  -
    channel: "Execution of log show, fs_usage, or cat targeting system.log"
    name: "macos:unifiedlog"
  -
    channel: "execution of launchctl load/unload/start commands"
    name: "macos:unifiedlog"
  -
    channel: "base64 -d or osascript invoked on staged file"
    name: "macos:unifiedlog"
  -
    channel: "diskutil partitionDisk or eraseVolume with partition scheme modifications"
    name: "macos:unifiedlog"
  -
    channel: "grep/cat on files matching credential patterns"
    name: "macos:unifiedlog"
  -
    channel: "diskutil eraseDisk/zeroDisk or asr restore with destructive flags"
    name: "macos:unifiedlog"
  -
    channel: "spctl --master-disable, csrutil disable, or defaults write to disable Gatekeeper"
    name: "macos:unifiedlog"
  -
    channel: "process: at, job runner"
    name: "macos:unifiedlog"
  -
    channel: "Execution of dscl . create with IsHidden=1"
    name: "macos:unifiedlog"
  -
    channel: "log stream --predicate 'processImagePath contains \"zip\" OR \"base64\"'"
    name: "macos:unifiedlog"
  -
    channel: "xattr utility execution with -w or -p flags"
    name: "macos:unifiedlog"
  -
    channel: "execution of 'security', 'cat', or 'grep' commands accessing credential storage"
    name: "macos:unifiedlog"
  -
    channel: "launchctl load or boot-time plist registration"
    name: "macos:unifiedlog"
  -
    channel: "dscl -create"
    name: "macos:unifiedlog"
  -
    channel: "kextload execution from Terminal or suspicious paths"
    name: "macos:unifiedlog"
  -
    channel: "xattr -d com.apple.quarantine or similar removal commands"
    name: "macos:unifiedlog"
  -
    channel: "Security framework operations including keychain access, cryptographic operations, and certificate validation"
    name: "macos:unifiedlog"
  -
    channel: "None"
    name: "macos:unifiedlog"
  -
    channel: "Execution of chflags hidden or setfile -a V"
    name: "macos:unifiedlog"
  -
    channel: "process:spawn, process:exec"
    name: "macos:unifiedlog"
  -
    channel: "csrutil disable"
    name: "macos:unifiedlog"
  -
    channel: "log show --predicate 'process == <utility>'"
    name: "macos:unifiedlog"
  -
    channel: "Execution of launchctl with setenv or bootout targeting TCC.db or AppleScript under Finder context"
    name: "macos:unifiedlog"
  -
    channel: "command execution triggered by emond (e.g., shell, curl, python)"
    name: "macos:unifiedlog"
  -
    channel: "Set or unset HIST* variables in shell environment"
    name: "macos:unifiedlog"
  -
    channel: "defaults read -g AppleLocale or systemsetup -gettimezone"
    name: "macos:unifiedlog"
  -
    channel: "launchctl load/unload or plist file modification"
    name: "macos:unifiedlog"
  -
    channel: "dscl . -create"
    name: "macos:unifiedlog"
  -
    channel: "Execution of commands like `ls -l@`, `xattr -l`, or custom tools interacting with resource forks"
    name: "macos:unifiedlog"
  -
    channel: "Execution of osascript, sh, bash, zsh, installer, open"
    name: "macos:unifiedlog"
  -
    channel: "Application spawns shell, command interpreter, or command-executing child process with arguments during command-execution phase"
    name: "MobileEDR:telemetry"
  -
    channel: "Application spawns Unix shell process or superuser binary such as sh, su, toybox, toolbox, or shell-like child process with parameters during execution phase"
    name: "MobileEDR:telemetry"
  -
    channel: "CLI command"
    name: "networkdevice:cli"
  -
    channel: "Policy Update"
    name: "networkdevice:cli"
  -
    channel: "ip ssh pubkey-chain"
    name: "networkdevice:cli"
  -
    channel: "erase flash:, erase startup-config, format disk"
    name: "networkdevice:cli"
  -
    channel: "CLI command logs"
    name: "networkdevice:cli"
  -
    channel: "cmd: cmd=show clock detail"
    name: "networkdevice:cli"
  -
    channel: "Execution of commands to load, copy, or replace system images (e.g., 'copy tftp flash', 'boot system')"
    name: "networkdevice:cli"
  -
    channel: "None"
    name: "networkdevice:cli"
  -
    channel: "Execution of commands like 'show running-config', 'copy running-config', or 'export config'"
    name: "networkdevice:cli"
  -
    channel: "Execution of CLI commands altering crypto parameters (e.g., 'crypto key generate rsa modulus 512')"
    name: "networkdevice:cli"
  -
    channel: "format flash:, format disk, reformat commands"
    name: "networkdevice:cli"
  -
    channel: "erase flash:, erase nvram:, format disk"
    name: "networkdevice:cli"
  -
    channel: "command logs"
    name: "networkdevice:cli"
  -
    channel: "command logging"
    name: "networkdevice:cli"
  -
    channel: "Interface commands"
    name: "networkdevice:cli"
  -
    channel: "Execution of privileged commands such as 'copy tftp flash', 'boot system', or 'debug memory'"
    name: "networkdevice:cli"
  -
    channel: "Execution of commands disabling crypto hardware acceleration (e.g., 'no crypto engine enable')"
    name: "networkdevice:cli"
  -
    channel: "shell command"
    name: "networkdevice:cli"
  -
    channel: "Commands like 'no logging' or equivalents that disable session history"
    name: "networkdevice:cli"
  -
    channel: "Execution of commands such as 'copy tftp flash', 'boot system <image>', 'reload'"
    name: "networkdevice:cli"
  -
    channel: "PKI export or certificate manipulation commands"
    name: "networkdevice:config"
  -
    channel: "Configuration changes referencing 'boot system tftp' or modification of startup-config pointing to external TFTP servers"
    name: "networkdevice:config"
  -
    channel: "Audit trail or CLI/API access indicating commands like no access-list, delete rule-set, clear config"
    name: "networkdevice:Firewall"
  -
    channel: "Command Audit / Configuration Change"
    name: "networkdevice:syslog"
  -
    channel: "eventlog"
    name: "networkdevice:syslog"
  -
    channel: "command_exec"
    name: "networkdevice:syslog"
  -
    channel: "command-exec: CLI commands containing \"show clock\", \"show clock detail\", \"show timezone\" executed by suspicious user/source"
    name: "networkdevice:syslog"
  -
    channel: "cmd='show aaa*' OR 'show running-config | include password|aaa' OR 'show aaa common-criteria policy all'"
    name: "networkdevice:syslog"
  -
    channel: "CLI command audit"
    name: "networkdevice:syslog"
  -
    channel: "system boot logs"
    name: "networkdevice:syslog"
  -
    channel: "exec command='monitor capture'"
    name: "networkdevice:syslog"
  -
    channel: "no logging buffered, no aaa new-model, disable firewall"
    name: "networkdevice:syslog"
  -
    channel: "interactive shell logging"
    name: "networkdevice:syslog"
  -
    channel: "command sequence: erase → format → reload"
    name: "networkdevice:syslog"
  -
    channel: "CLI Command Logging"
    name: "networkdevice:syslog"
  -
    channel: "CLI Command Audit"
    name: "networkdevice:syslog"
  -
    channel: "command audit"
    name: "networkdevice:syslog"
  -
    channel: "Privilege-level command execution"
    name: "networkdevice:syslog"
  -
    channel: "Detected CLI command to export key material"
    name: "networkdevice:syslog"
  -
    channel: "reload command issued"
    name: "networkdevice:syslog"
  -
    channel: "syslog facility LOCAL7 or trap messages"
    name: "networkdevice:syslog"
  -
    channel: "Commit message or branch name contains encoded strings or payload indicators"
    name: "saas:PRMetadata"
  -
    channel: "VM inventory queries and configuration enumeration through vCenter API calls"
    name: "vpxd.log"
  -
    channel: "Unexpected DLL or component loaded at Office startup"
    name: "WinEventLog:Microsoft-Office-Alerts"
  -
    channel: "Office application warning or alert on macro execution from template"
    name: "WinEventLog:Microsoft-Office-Alerts"
  -
    channel: "Outlook loading add-in via unexpected load path or non-default profile context"
    name: "WinEventLog:Microsoft-Office/OutlookAddinMonitor"
  -
    channel: "Get-ADTrust|GetAllTrustRelationships"
    name: "WinEventLog:PowerShell"
  -
    channel: "EventCode=4103, 4104, 4105, 4106"
    name: "WinEventLog:PowerShell"
  -
    channel: "Execution of Microsoft script to enumerate custom forms in Outlook mailbox"
    name: "WinEventLog:PowerShell"
  -
    channel: "CommandLine=copy-item or robocopy from UNC path"
    name: "WinEventLog:PowerShell"
  -
    channel: "PowerShell launched from outlook.exe or triggered without user invocation"
    name: "WinEventLog:PowerShell"
  -
    channel: "Execution of PowerShell script to enumerate or remove malicious Home Page folder config"
    name: "WinEventLog:PowerShell"
  -
    channel: "Exchange Cmdlets"
    name: "WinEventLog:PowerShell"
  -
    channel: "CmdletName: Get-Recipient, Get-User"
    name: "WinEventLog:PowerShell"
  -
    channel: "Execution of 'Get-WmiObject Win32_Product' or similar PowerShell cmdlets"
    name: "WinEventLog:PowerShell"
  -
    channel: "Execution of PowerShell without -NoProfile flag"
    name: "WinEventLog:PowerShell"
  -
    channel: "EventCode=4101"
    name: "WinEventLog:PowerShell"
  -
    channel: "EventCode=4103, 4104, 4105, 4106"
    name: "WinEventLog:Security"
mitre_mitigations: []
mitre_modified: "2026-04-24T19:47:16.123Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--685f917a-e95e-4ba0-ade1-c7d354dae6e0"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0064"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0007"
  - "mitre:analytic:AN0008"
  - "mitre:analytic:AN0012"
  - "mitre:analytic:AN0014"
  - "mitre:analytic:AN0016"
  - "mitre:analytic:AN0017"
  - "mitre:analytic:AN0025"
  - "mitre:analytic:AN0027"
  - "mitre:analytic:AN0028"
  - "mitre:analytic:AN0037"
  - "mitre:analytic:AN0038"
  - "mitre:analytic:AN0044"
  - "mitre:analytic:AN0046"
  - "mitre:analytic:AN0047"
  - "mitre:analytic:AN0050"
  - "mitre:analytic:AN0077"
  - "mitre:analytic:AN0085"
  - "mitre:analytic:AN0086"
  - "mitre:analytic:AN0089"
  - "mitre:analytic:AN0092"
  - "mitre:analytic:AN0093"
  - "mitre:analytic:AN0098"
  - "mitre:analytic:AN0099"
  - "mitre:analytic:AN0115"
  - "mitre:analytic:AN0116"
  - "mitre:analytic:AN0120"
  - "mitre:analytic:AN0121"
  - "mitre:analytic:AN0124"
  - "mitre:analytic:AN0128"
  - "mitre:analytic:AN0131"
  - "mitre:analytic:AN0132"
  - "mitre:analytic:AN0133"
  - "mitre:analytic:AN0135"
  - "mitre:analytic:AN0136"
  - "mitre:analytic:AN0138"
  - "mitre:analytic:AN0143"
  - "mitre:analytic:AN0151"
  - "mitre:analytic:AN0152"
  - "mitre:analytic:AN0154"
  - "mitre:analytic:AN0155"
  - "mitre:analytic:AN0157"
  - "mitre:analytic:AN0166"
  - "mitre:analytic:AN0168"
  - "mitre:analytic:AN0171"
  - "mitre:analytic:AN0173"
  - "mitre:analytic:AN0175"
  - "mitre:analytic:AN0177"
  - "mitre:analytic:AN0181"
  - "mitre:analytic:AN0182"
  - "mitre:analytic:AN0183"
  - "mitre:analytic:AN0194"
  - "mitre:analytic:AN0197"
  - "mitre:analytic:AN0200"
  - "mitre:analytic:AN0208"
  - "mitre:analytic:AN0210"
  - "mitre:analytic:AN0213"
  - "mitre:analytic:AN0215"
  - "mitre:analytic:AN0217"
  - "mitre:analytic:AN0232"
  - "mitre:analytic:AN0233"
  - "mitre:analytic:AN0239"
  - "mitre:analytic:AN0252"
  - "mitre:analytic:AN0254"
  - "mitre:analytic:AN0256"
  - "mitre:analytic:AN0257"
  - "mitre:analytic:AN0262"
  - "mitre:analytic:AN0263"
  - "mitre:analytic:AN0264"
  - "mitre:analytic:AN0271"
  - "mitre:analytic:AN0272"
  - "mitre:analytic:AN0274"
  - "mitre:analytic:AN0280"
  - "mitre:analytic:AN0286"
  - "mitre:analytic:AN0303"
  - "mitre:analytic:AN0304"
  - "mitre:analytic:AN0305"
  - "mitre:analytic:AN0306"
  - "mitre:analytic:AN0307"
  - "mitre:analytic:AN0308"
  - "mitre:analytic:AN0336"
  - "mitre:analytic:AN0344"
  - "mitre:analytic:AN0354"
  - "mitre:analytic:AN0359"
  - "mitre:analytic:AN0361"
  - "mitre:analytic:AN0363"
  - "mitre:analytic:AN0364"
  - "mitre:analytic:AN0365"
  - "mitre:analytic:AN0371"
  - "mitre:analytic:AN0386"
  - "mitre:analytic:AN0387"
  - "mitre:analytic:AN0388"
  - "mitre:analytic:AN0392"
  - "mitre:analytic:AN0399"
  - "mitre:analytic:AN0407"
  - "mitre:analytic:AN0408"
  - "mitre:analytic:AN0409"
  - "mitre:analytic:AN0416"
  - "mitre:analytic:AN0426"
  - "mitre:analytic:AN0427"
  - "mitre:analytic:AN0430"
  - "mitre:analytic:AN0433"
  - "mitre:analytic:AN0434"
  - "mitre:analytic:AN0437"
  - "mitre:analytic:AN0455"
  - "mitre:analytic:AN0456"
  - "mitre:analytic:AN0457"
  - "mitre:analytic:AN0461"
  - "mitre:analytic:AN0469"
  - "mitre:analytic:AN0471"
  - "mitre:analytic:AN0472"
  - "mitre:analytic:AN0482"
  - "mitre:analytic:AN0502"
  - "mitre:analytic:AN0503"
  - "mitre:analytic:AN0507"
  - "mitre:analytic:AN0513"
  - "mitre:analytic:AN0515"
  - "mitre:analytic:AN0517"
  - "mitre:analytic:AN0519"
  - "mitre:analytic:AN0537"
  - "mitre:analytic:AN0538"
  - "mitre:analytic:AN0551"
  - "mitre:analytic:AN0553"
  - "mitre:analytic:AN0559"
  - "mitre:analytic:AN0562"
  - "mitre:analytic:AN0563"
  - "mitre:analytic:AN0569"
  - "mitre:analytic:AN0571"
  - "mitre:analytic:AN0572"
  - "mitre:analytic:AN0573"
  - "mitre:analytic:AN0589"
  - "mitre:analytic:AN0605"
  - "mitre:analytic:AN0622"
  - "mitre:analytic:AN0626"
  - "mitre:analytic:AN0641"
  - "mitre:analytic:AN0647"
  - "mitre:analytic:AN0660"
  - "mitre:analytic:AN0661"
  - "mitre:analytic:AN0668"
  - "mitre:analytic:AN0669"
  - "mitre:analytic:AN0670"
  - "mitre:analytic:AN0672"
  - "mitre:analytic:AN0673"
  - "mitre:analytic:AN0681"
  - "mitre:analytic:AN0691"
  - "mitre:analytic:AN0696"
  - "mitre:analytic:AN0701"
  - "mitre:analytic:AN0706"
  - "mitre:analytic:AN0707"
  - "mitre:analytic:AN0708"
  - "mitre:analytic:AN0709"
  - "mitre:analytic:AN0727"
  - "mitre:analytic:AN0734"
  - "mitre:analytic:AN0736"
  - "mitre:analytic:AN0737"
  - "mitre:analytic:AN0739"
  - "mitre:analytic:AN0740"
  - "mitre:analytic:AN0748"
  - "mitre:analytic:AN0751"
  - "mitre:analytic:AN0754"
  - "mitre:analytic:AN0768"
  - "mitre:analytic:AN0769"
  - "mitre:analytic:AN0775"
  - "mitre:analytic:AN0788"
  - "mitre:analytic:AN0793"
  - "mitre:analytic:AN0829"
  - "mitre:analytic:AN0830"
  - "mitre:analytic:AN0832"
  - "mitre:analytic:AN0834"
  - "mitre:analytic:AN0835"
  - "mitre:analytic:AN0837"
  - "mitre:analytic:AN0855"
  - "mitre:analytic:AN0857"
  - "mitre:analytic:AN0858"
  - "mitre:analytic:AN0859"
  - "mitre:analytic:AN0860"
  - "mitre:analytic:AN0876"
  - "mitre:analytic:AN0877"
  - "mitre:analytic:AN0879"
  - "mitre:analytic:AN0880"
  - "mitre:analytic:AN0881"
  - "mitre:analytic:AN0884"
  - "mitre:analytic:AN0885"
  - "mitre:analytic:AN0888"
  - "mitre:analytic:AN0890"
  - "mitre:analytic:AN0893"
  - "mitre:analytic:AN0896"
  - "mitre:analytic:AN0903"
  - "mitre:analytic:AN0904"
  - "mitre:analytic:AN0906"
  - "mitre:analytic:AN0907"
  - "mitre:analytic:AN0912"
  - "mitre:analytic:AN0932"
  - "mitre:analytic:AN0934"
  - "mitre:analytic:AN0936"
  - "mitre:analytic:AN0945"
  - "mitre:analytic:AN0962"
  - "mitre:analytic:AN0964"
  - "mitre:analytic:AN0993"
  - "mitre:analytic:AN0996"
  - "mitre:analytic:AN0998"
  - "mitre:analytic:AN1002"
  - "mitre:analytic:AN1003"
  - "mitre:analytic:AN1015"
  - "mitre:analytic:AN1025"
  - "mitre:analytic:AN1026"
  - "mitre:analytic:AN1028"
  - "mitre:analytic:AN1043"
  - "mitre:analytic:AN1044"
  - "mitre:analytic:AN1056"
  - "mitre:analytic:AN1065"
  - "mitre:analytic:AN1066"
  - "mitre:analytic:AN1073"
  - "mitre:analytic:AN1074"
  - "mitre:analytic:AN1082"
  - "mitre:analytic:AN1083"
  - "mitre:analytic:AN1084"
  - "mitre:analytic:AN1087"
  - "mitre:analytic:AN1089"
  - "mitre:analytic:AN1100"
  - "mitre:analytic:AN1101"
  - "mitre:analytic:AN1102"
  - "mitre:analytic:AN1103"
  - "mitre:analytic:AN1104"
  - "mitre:analytic:AN1135"
  - "mitre:analytic:AN1136"
  - "mitre:analytic:AN1141"
  - "mitre:analytic:AN1154"
  - "mitre:analytic:AN1155"
  - "mitre:analytic:AN1159"
  - "mitre:analytic:AN1161"
  - "mitre:analytic:AN1171"
  - "mitre:analytic:AN1172"
  - "mitre:analytic:AN1175"
  - "mitre:analytic:AN1177"
  - "mitre:analytic:AN1183"
  - "mitre:analytic:AN1194"
  - "mitre:analytic:AN1207"
  - "mitre:analytic:AN1208"
  - "mitre:analytic:AN1214"
  - "mitre:analytic:AN1218"
  - "mitre:analytic:AN1219"
  - "mitre:analytic:AN1220"
  - "mitre:analytic:AN1227"
  - "mitre:analytic:AN1232"
  - "mitre:analytic:AN1233"
  - "mitre:analytic:AN1237"
  - "mitre:analytic:AN1238"
  - "mitre:analytic:AN1239"
  - "mitre:analytic:AN1243"
  - "mitre:analytic:AN1244"
  - "mitre:analytic:AN1245"
  - "mitre:analytic:AN1247"
  - "mitre:analytic:AN1248"
  - "mitre:analytic:AN1252"
  - "mitre:analytic:AN1260"
  - "mitre:analytic:AN1272"
  - "mitre:analytic:AN1280"
  - "mitre:analytic:AN1288"
  - "mitre:analytic:AN1293"
  - "mitre:analytic:AN1305"
  - "mitre:analytic:AN1306"
  - "mitre:analytic:AN1307"
  - "mitre:analytic:AN1309"
  - "mitre:analytic:AN1312"
  - "mitre:analytic:AN1325"
  - "mitre:analytic:AN1327"
  - "mitre:analytic:AN1360"
  - "mitre:analytic:AN1362"
  - "mitre:analytic:AN1385"
  - "mitre:analytic:AN1386"
  - "mitre:analytic:AN1387"
  - "mitre:analytic:AN1392"
  - "mitre:analytic:AN1395"
  - "mitre:analytic:AN1396"
  - "mitre:analytic:AN1416"
  - "mitre:analytic:AN1431"
  - "mitre:analytic:AN1432"
  - "mitre:analytic:AN1436"
  - "mitre:analytic:AN1437"
  - "mitre:analytic:AN1440"
  - "mitre:analytic:AN1441"
  - "mitre:analytic:AN1447"
  - "mitre:analytic:AN1448"
  - "mitre:analytic:AN1452"
  - "mitre:analytic:AN1454"
  - "mitre:analytic:AN1455"
  - "mitre:analytic:AN1457"
  - "mitre:analytic:AN1459"
  - "mitre:analytic:AN1461"
  - "mitre:analytic:AN1464"
  - "mitre:analytic:AN1473"
  - "mitre:analytic:AN1474"
  - "mitre:analytic:AN1475"
  - "mitre:analytic:AN1502"
  - "mitre:analytic:AN1510"
  - "mitre:analytic:AN1512"
  - "mitre:analytic:AN1519"
  - "mitre:analytic:AN1532"
  - "mitre:analytic:AN1533"
  - "mitre:analytic:AN1534"
  - "mitre:analytic:AN1537"
  - "mitre:analytic:AN1539"
  - "mitre:analytic:AN1541"
  - "mitre:analytic:AN1542"
  - "mitre:analytic:AN1551"
  - "mitre:analytic:AN1552"
  - "mitre:analytic:AN1554"
  - "mitre:analytic:AN1555"
  - "mitre:analytic:AN1556"
  - "mitre:analytic:AN1557"
  - "mitre:analytic:AN1558"
  - "mitre:analytic:AN1559"
  - "mitre:analytic:AN1562"
  - "mitre:analytic:AN1563"
  - "mitre:analytic:AN1567"
  - "mitre:analytic:AN1570"
  - "mitre:analytic:AN1572"
  - "mitre:analytic:AN1576"
  - "mitre:analytic:AN1577"
  - "mitre:analytic:AN1586"
  - "mitre:analytic:AN1587"
  - "mitre:analytic:AN1589"
  - "mitre:analytic:AN1590"
  - "mitre:analytic:AN1592"
  - "mitre:analytic:AN1596"
  - "mitre:analytic:AN1603"
  - "mitre:analytic:AN1606"
  - "mitre:analytic:AN1609"
  - "mitre:analytic:AN1617"
  - "mitre:analytic:AN1621"
  - "mitre:analytic:AN1628"
  - "mitre:analytic:AN1640"
  - "mitre:analytic:AN2030"
  - "mitre:analytic:AN2036"
  - "mitre:analytic:AN2037"
  - "mitre:analytic:AN2039"
  - "mitre:analytic:AN2044"
  - "mitre:analytic:AN2064"
  - "mitre:analytic:AN2065"
  - "mitre:data_component:DC0064"
related_mitre_ids:
  - "DC0064"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T11:23:30.103481+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0064"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Command Execution"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.1"
ws_path: "ws/mitre/data-components/DC0064-command-execution.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Command Execution involves monitoring and capturing the execution of textual commands (including shell commands, cmdlets, and scripts) within an operating system or application. These commands may include arguments or parameters and are typically executed through interpreters such as `cmd.exe`, `bash`, `zsh`, `PowerShell`, or programmatic execution. Examples: 
>
> - Windows Command Prompt
>     - dir – Lists directory contents.
>     - net user – Queries or manipulates user accounts.
>     - tasklist – Lists running processes.
> - PowerShell
>     - Get-Process – Retrieves processes running on a system.
>     - Set-ExecutionPolicy – Changes PowerShell script execution policies.
>     - Invoke-WebRequest – Downloads remote resources.
> - Linux Shell
>     - ls – Lists files in a directory.
>     - cat /etc/passwd – Reads the user accounts file.
>     - curl http://malicious-site.com – Retrieves content from a malicious URL.
> - Container Environments
>     - docker exec – Executes a command inside a running container.
>     - kubectl exec – Runs commands in Kubernetes pods.
> - macOS Terminal
>     - open – Opens files or URLs.
>     - dscl . -list /Users – Lists all users on the system.
>     - osascript -e – Executes AppleScript commands.

![[ws/mitre/data-components/DC0064-command-execution]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0007-analytic-0007|AN0007 - Adversary with access to domain management tools (e.g., `realmd`, `samba-tool`, `ldapmodify`) creates a new domain user via command-line utilities. Behavior chain: LDAP command...]]
>     - Log Sources
>       - auditd:SYSCALL - execution of realmd, samba-tool, or ldapmodify with user-related arguments
>       - NSM:Flow - TGS-REQ and AS-REQ seen for new user shortly after domain-modifying process
>     - Mutable Elements
>       - DomainToolUsed - realmd, samba-tool, ldapmodify or custom script
>       - TrafficWindow - Expected Kerberos traffic from new domain account within X minutes of command
>       - SessionType - Script execution from interactive shell vs scheduled task
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0008-analytic-0008|AN0008 - macOS clients joined to AD via LDAP may script account provisioning via `dsconfigad`, `dscl`, or LDAP scripts. Detection occurs when such tools run on a domain-joined system, fo...]]
>     - Log Sources
>       - macos:unifiedlog - dsconfigad or dscl with create or append options for AD-bound users
>       - macos:unifiedlog - UserLoggedIn
>     - Mutable Elements
>       - EnrollmentStatus - Only flag on AD-bound systems with valid LDAP context
>       - AccountType - Distinguish between user accounts and computer accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0017-analytic-0017|AN0017 - Cloud login from atypical geolocation or user-agent string, followed by resource enumeration or infrastructure manipulation using cloud CLI/API]]
>     - Log Sources
>       - AWS:CloudTrail - ConsoleLogin, AssumeRole, ListResources
>       - gcp:audit - None
>     - Mutable Elements
>       - IPGeoRiskScore - Tunable scoring system for evaluating geo-divergent or TOR-origin logins
>       - UserAgentFingerprint - Flag rare CLI tools or browser-based sessions
>       - SessionDuration - Threshold for how long between login and API access
>       - CloudResourceScope - Limit monitoring to high-value resource groups or sensitive tenants
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0027-analytic-0027|AN0027 - Monitors cloud function creation triggered by specific audit log events (e.g., IAM changes, object creation), followed by anomalous behavior from new service accounts.]]
>     - Log Sources
>       - AWS:CloudTrail - CreateFunction
>       - AWS:CloudTrail - InvokeFunction
>     - Mutable Elements
>       - TriggerEventType - Specific cloud event (e.g., PutObject, CreateRole) that causes function invocation
>       - ServiceAccountRole - Expected permissions for roles used in function execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN0028-analytic-0028|AN0028 - Correlates Power Automate or similar logic app workflows triggered by SaaS file uploads or email rules with data forwarding or anomalous access patterns.]]
>     - Log Sources
>       - m365:unified - Creation of Power Automate flow triggered by OneDrive or Exchange event
>       - m365:unified - Automated forwarding or file sync initiated by a logic app
>     - Mutable Elements
>       - TriggerCondition - Event types that initiate SaaS automation (e.g., file add, new email)
>       - AppIdentityScope - Scopes/permissions granted to automation app accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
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
>   - [[kb/mitre/analytics/AN0046-analytic-0046|AN0046 - Detects adversary attempts to monopolize control of compromised systems by issuing service stop commands, unloading vulnerable modules, or forcefully killing competing processes...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Commands like systemctl stop <service>, service <service> stop, or kill -9 <pid>
>       - linux:syslog - Unexpected termination of daemons or critical services not aligned with admin change tickets
>     - Mutable Elements
>       - CriticalProcessList - Defines specific Linux daemons and processes that should not be terminated outside maintenance windows.
>       - AdminUserContext - Defines expected accounts permitted to execute service stop commands; deviations may be suspicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0033-process-termination|Process Termination]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0047-analytic-0047|AN0047 - Detects unauthorized termination of system daemons or commands issued through launchctl or kill to stop competing services or malware processes. Defenders should monitor unified...]]
>     - Log Sources
>       - macos:unifiedlog - launchctl unload, kill, or pkill commands affecting daemons or background services
>       - macos:osquery - process_termination: Unexpected termination of processes tied to vulnerable or high-value services
>     - Mutable Elements
>       - ProtectedServiceList - Defines macOS services (e.g., securityd, keychain-related daemons) that should never be disabled.
>     - Data Components
>       - [[kb/mitre/data-components/DC0033-process-termination|Process Termination]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0050-analytic-0050|AN0050 - Adversary attempts to detect monitoring agents such as Little Snitch, KnockKnock, or other system daemons via process listing (`ps -e`), application folder checks, and system ex...]]
>     - Log Sources
>       - macos:unifiedlog - execution of security-agent detection or enumeration commands
>       - auditd:SYSCALL - execve
>     - Mutable Elements
>       - ToolNameMatch - Adversary may search for specific software names; defenders can tune based on local deployments
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0077-analytic-0077|AN0077 - Detects applications such as Automator, AppleScript, or LaunchDaemons invoking HTTP/S traffic to non-standard domains or using suspicious headers (e.g., Base64 in URIs or cookie...]]
>     - Log Sources
>       - macos:osquery - socket_events
>       - macos:unifiedlog - log stream --predicate
>     - Mutable Elements
>       - SuspiciousParentProcess - Non-browser parent of web traffic (e.g., AppleScript, bash)
>       - URIEntropyThreshold - Unusually encoded data in GET/POST URIs
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0086-analytic-0086|AN0086 - Outlook form execution upon message receipt or client launch results in automated code execution within user session. Form definitions deviate from standard templates and includ...]]
>     - Log Sources
>       - m365:unified - Unusual form activity within Outlook client, including load of non-default forms
>       - m365:messagetrace - Inbound email triggers execution of mailbox-stored custom form
>     - Mutable Elements
>       - AuditPolicyScope - Not all tenants may enable audit logs of custom form activity or COM component usage in Office
>       - MessageSenderAnomalyThreshold - Ruler-style delivery may come from external accounts with forged headers or low reputation
>       - FormExecutionRate - Frequency of form triggers may be anomalously high compared to baseline Outlook usage
>     - Data Components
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
>   - [[kb/mitre/analytics/AN0092-analytic-0092|AN0092 - Creation of files or directories with a leading '.' in privileged directories (/etc, /var, /usr/bin). Defender view: monitoring auditd logs for file creations where name begins...]]
>     - Log Sources
>       - auditd:FILE - File creation with name starting with '.'
>       - auditd:EXECVE - Use of mv or cp to rename files with '.' prefix
>     - Mutable Elements
>       - DirectoryScope - Restrict detection to critical directories to avoid noise from benign hidden files like .ssh or .config.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0093-analytic-0093|AN0093 - Use of chflags hidden or SetFile -a V commands to hide files, or creation of hidden files with leading '.'. Defender view: monitoring process execution and file metadata changes...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of chflags hidden or SetFile -a V
>       - macos:unifiedlog - File metadata updated with UF_HIDDEN flag
>     - Mutable Elements
>       - HiddenAttributeScope - Restrict detection to non-standard directories where hidden flags are unexpected.
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0115-analytic-0115|AN0115 - Detects deletion of launch agents (~/Library/LaunchAgents/) and launch daemons (/Library/LaunchDaemons/), especially after suspicious process execution or when tied to known per...]]
>     - Log Sources
>       - macos:unifiedlog - log stream
>       - macos:osquery - file_events
>     - Mutable Elements
>       - LaunchDaemonPath - Common plist file paths for persistence: ~/Library/LaunchAgents/*.plist
>       - CorrelatedProcessImage - Ties deletion to parent process (e.g., suspicious AppleScript runner)
>     - Data Components
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0116-analytic-0116|AN0116 - Detects adversary removal of persistence implants (e.g., rc.local entries or crontab injections) via CLI (`rm`, `sed`, `crontab -r`) and deletion of startup or management scripts.]]
>     - Log Sources
>       - esxi:vmkernel - /var/log/vmkernel.log
>       - esxi:shell - shell history
>     - Mutable Elements
>       - ScriptRemovalPath - e.g., /etc/rc.local, /etc/init.d/custom.sh
>       - StartupEntryClearance - Wipe or truncate of persistence locations
>     - Data Components
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0131-analytic-0131|AN0131 - Detects adversaries accessing remote mail systems (e.g., Exchange Online, O365) using stolen credentials or OAuth tokens, followed by scripted access to mailbox contents via Pow...]]
>     - Log Sources
>       - azure:signinlogs - Abnormal sign-in from scripting tools (PowerShell, AADInternals)
>       - m365:purview - MailItemsAccessed & Exchange Audit
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - UserAgentPattern - Filters user agents like 'PowerShell', 'AADInternals', 'python-requests' which can vary depending on script/tool.
>       - TimeWindow - Defines the temporal correlation window between login, command execution, and outbound email access.
>       - KnownIPLocations - Defines baseline geo/IP address ranges to suppress known corporate access.
>       - PrivilegedUserList - Defines the accounts considered privileged (admin, execs) and worthy of tighter thresholds.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0132-analytic-0132|AN0132 - Monitors programmatic access to user mailboxes in cloud-based email systems (e.g., O365, Exchange Online) using APIs or tokens. Focuses on OAuth misuse, suspicious MailItemsAcce...]]
>     - Log Sources
>       - m365:purview - MailItemsAccessed, Search-Mailbox events
>       - azure:signinlogs - Suspicious login to cloud mailbox system
>       - m365:unified - Search-Mailbox, Get-MessageTrace, eDiscovery requests
>     - Mutable Elements
>       - MailAccessVolumeThreshold - Number of emails accessed within time window to flag anomaly.
>       - OAuthClientIDAllowList - Allows tuning based on known app registrations.
>       - KeywordSearchFrequency - Flag high volumes of message searches using suspicious patterns.
>       - LoginGeolocationVariance - Trigger when IP geolocation varies significantly from user's historical profile.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0136-analytic-0136|AN0136 - Detects firewall rule modifications or reset of logs/connection tables (e.g., `clear logging`, `erase startup-config`, `write erase`) following remote access activity on routers...]]
>     - Log Sources
>       - networkdevice:syslog - Command Audit / Configuration Change
>       - NSM:Flow - Session History Reset
>     - Mutable Elements
>       - CommandPattern - e.g., `clear logging`, `no logging buffered`, `no ip domain-lookup`
>       - DeviceTypeFilter - Switches vs VPN vs routers
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0138-analytic-0138|AN0138 - Malicious Office add-ins loaded via VSTO, COM, or VBA auto-load paths. Upon launch of Word/Excel/Outlook, the add-in executes code without user action. Add-in resides in trusted...]]
>     - Log Sources
>       - WinEventLog:Application - Office Add-in load errors, abnormal loading context, or unsigned add-in warnings
>       - WinEventLog:Microsoft-Office/OutlookAddinMonitor - Outlook loading add-in via unexpected load path or non-default profile context
>     - Mutable Elements
>       - UnsignedAddInBehavior - Admins may allow or block unsigned add-ins depending on GPO configuration
>       - OfficeProductVersion - Different Office versions store trusted paths and add-in configs in version-specific locations
>       - AddInTrigger - Some add-ins only load on specific actions (new document, open file, etc.)
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0143-analytic-0143|AN0143 - Detect sudo activity with NOPASSWD in /etc/sudoers or disabling tty_tickets, followed by immediate privileged commands (e.g., echo 'Defaults !tty_tickets' >> /etc/sudoers).]]
>     - Log Sources
>       - macos:unifiedlog - exec or sudo usage with NOPASSWD context or echo modifying sudoers
>       - macos:unifiedlog - Terminal process killed (killall Terminal) immediately after sudoers modification
>     - Mutable Elements
>       - admin_user_context - Define allowed users who may modify sudoers without investigation
>       - terminal_restart_window - Time window after sudoers file change to monitor for Terminal restarts
>     - Data Components
>       - [[kb/mitre/data-components/DC0033-process-termination|Process Termination]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0151-analytic-0151|AN0151 - Outlook or Word used to forward suspicious internal attachments with macro content. Defender observes attachment forwarding, auto-opening behaviors, or macro prompt interactions.]]
>     - Log Sources
>       - m365:unified - SendOnBehalf, MessageSend, AttachmentPreviewed
>       - WinEventLog:Security - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - MacroExecutionWindow - Timing between mail open and macro invocation
>       - AttachmentNameHeuristics - Patterns of known internal spearphishing lures (e.g., invoice, HR_policy)
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0208-analytic-0208|AN0208 - Configuration of internal NAT or proxy rules that redirect traffic between client segments internally (e.g., site-to-site port forwarding). Often used to relay internal beaconin...]]
>     - Log Sources
>       - Firewall Audit Logs - Config Change
>       - NSM:Flow - Inter-segment traffic
>       - networkdevice:cli - Policy Update
>     - Mutable Elements
>       - ProxyTarget - Internal subnets or endpoint roles allowed for port forwarding.
>       - ConfigChangeUser - Detect changes made outside scheduled or authorized windows.
>       - FlowThreshold - Volume of data relayed through proxy exceeds historical norms.
>     - Data Components
>       - [[kb/mitre/data-components/DC0051-firewall-rule-modification|Firewall Rule Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0213-analytic-0213|AN0213 - Use of `rfkill`, `nmcli`, or low-level tools (e.g., `iw`, `hcitool`, `pppd`) to enable alternate interfaces followed by data transfer via non-primary NICs.]]
>     - Log Sources
>       - auditd:SYSCALL - None
>       - NSM:Flow - None
>     - Mutable Elements
>       - CommandPattern - Match known interface manipulation utilities or driver invocations.
>       - NetworkDevice - Tunable to non-default or rarely used interfaces (e.g., wlan1, hci0).
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0215-analytic-0215|AN0215 - Detects adversarial use of cloud APIs for command execution, resource control, or reconnaissance. Focuses on CLI/SDK/scripting language abuse via stolen credentials or in-browse...]]
>     - Log Sources
>       - AWS:CloudTrail - eventName: RunInstances, CreateUser, PutRolePolicy, InvokeCommand
>       - azure:activity - operationName: Write, Access Review, RoleAssignment
>       - Okta:SystemLog - eventType: user.authentication.sso, app.oauth2.token.grant
>     - Mutable Elements
>       - TimeWindow - Off-hours API usage or configuration changes are more suspicious outside business context.
>       - UserAgent - Unexpected SDK usage (e.g., `boto3`, `azcopy`, unknown User-Agent strings).
>       - CredentialType - High-risk if access token or API key used outside expected geographic/IP behavior.
>       - APISequence - Unusual or rapid chaining of provisioning, IAM, and execution APIs.
>       - ConsoleContext - Browser-based Cloud Shell vs local CLI may indicate insider vs external use case.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN0217-analytic-0217|AN0217 - Detection of SSH/Telnet session hijacking via discrepancies between authentication logs and active session tables. Adversary behavior includes reusing or stealing active PTY ses...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Commands executed within an SSH session where no matching logon/authentication event exists
>       - NSM:Connections - Mismatch between recorded user logon and active sessions (e.g., wtmp/utmp entries without corresponding authentication in auth.log)
>       - NSM:Flow - Long-lived or hijacked SSH sessions maintained with no active user activity
>     - Mutable Elements
>       - MonitoredServicePorts - Ports for SSH/Telnet/RDP monitored for session hijacking; may vary by environment.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0257-analytic-0257|AN0257 - Adversary executes CLI commands like `show users`, `show ssh`, or attempts to dump AAA user lists from routers or switches.]]
>     - Log Sources
>       - networkdevice:syslog - aaa privilege_exec
>       - networkdevice:syslog - eventlog
>     - Mutable Elements
>       - CLICommandBaseline - Expected command set per device role/user role combination
>       - DeviceRoleSensitivity - Correlate access with core vs. edge vs. management plane sensitivity
>       - CommandFrequencyThreshold - Detect burst usage of `show` or `debug` commands by non-admin users
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0264-analytic-0264|AN0264 - Adversary adds a new Outlook rule with modified or obfuscated PR_RULE_MSG_NAME and PR_RULE_MSG_PROVIDER attributes using MFCMapi or Ruler. Rule is triggered when email arrives,...]]
>     - Log Sources
>       - m365:unified - Creation or modification of inbox rule outside of normal user behavior
>       - m365:messagetrace - Inbound email matches crafted rule trigger pattern tied to persistence logic
>     - Mutable Elements
>       - AuditPolicyScope - Mailbox rule changes may not be captured unless advanced audit logging is enabled
>       - RuleProviderName - Malicious rules may use spoofed or non-standard PR_RULE_MSG_PROVIDER values
>       - TriggerSubjectKeywords - Triggering emails may contain uncommon but benign-looking subjects
>       - UserContext - Target user account may be inactive or high-value (e.g., VIP, service account)
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0271-analytic-0271|AN0271 - Processes using Win32 API calls (e.g., EnumWindows, GetForegroundWindow) or scripting tools (e.g., PowerShell, VBScript) to enumerate open windows. These often appear with recon...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - AccessedFunction - Tune to focus on suspicious function calls (e.g., user32.dll!EnumWindows).
>       - UserContext - Detect behavior from non-interactive or low-privileged users where enumeration is uncommon.
>       - TimeWindow - Shorten detection scope to rapid successive window enumeration attempts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0280-analytic-0280|AN0280 - Detects Lua script execution via native or 3rd party interpreters, chained with unsigned binaries or unexpected parent lineage.]]
>     - Log Sources
>       - macos:unifiedlog - log stream
>     - Mutable Elements
>       - ParentProcessName - Adjustable based on system activity patterns (e.g., Terminal vs GUI)
>       - SignatureStatus - Helps filter unsigned or self-signed Lua payloads.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0304-analytic-0304|AN0304 - Processes use built-in encoding utilities (e.g., `base64`, `xxd`, or `plutil`) to encode file contents followed by HTTP/HTTPS transfer via curl or custom applications.]]
>     - Log Sources
>       - macos:unifiedlog - base64 or curl processes chained within short execution window
>       - macos:unifiedlog - HTTP POST with encoded content in user-agent or cookie field
>     - Mutable Elements
>       - EncodedCommandLengthThreshold - Minimum byte size of encoded strings to treat as suspicious
>       - SuspiciousProcessChainDepth - Number of chained processes within a short window to treat as a correlated behavior
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0305-analytic-0305|AN0305 - ESXi daemons (e.g., hostd, vpxa) are wrapped or impersonated to send large outbound traffic using gzip/Base64 encoding over SSH or HTTP. These actions follow suspicious logins o...]]
>     - Log Sources
>       - esxi:shell - base64 or gzip use within shell session
>       - esxi:vmkernel - Outbound traffic using encoded payloads post-login
>       - ESXiLogs:authlog - Unexpected login followed by encoding commands
>     - Mutable Elements
>       - AuthSourceTrustLevel - Use to scope encoded traffic suspicion to accounts that should not initiate transfers
>       - ExfilBurstThreshold - Threshold for bursty outbound traffic size deviation from baseline
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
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
>   - [[kb/mitre/analytics/AN0336-analytic-0336|AN0336 - Execution of dscl or sysadminctl commands to disable, delete, or modify users combined with anomalous process ancestry or terminal session launch.]]
>     - Log Sources
>       - macos:unifiedlog - command includes dscl . delete or sysadminctl --deleteUser
>       - macos:unifiedlog - successful sudo or authentication for account not normally associated with admin actions
>     - Mutable Elements
>       - CommandLinePattern - Allow variation in dscl/sysadminctl command structure
>       - AnomalousUserFlag - Detect new or rarely seen users performing user removal
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0354-analytic-0354|AN0354 - Use of command-line like `ip ssh pubkey-chain` to bind SSH keys to privileged accounts on routers or switches.]]
>     - Log Sources
>       - networkdevice:cli - ip ssh pubkey-chain
>     - Mutable Elements
>       - CLIUserRole - Was the role allowed to push persistent config changes?
>       - DeviceModel - Variations in syntax or log behavior across device OS
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0359-analytic-0359|AN0359 - Adversary places scripts or binaries with misleading names in /etc/rc.local.d or /var/spool/cron, or registers services with legitimate-sounding names not present in default ESX...]]
>     - Log Sources
>       - esxi:hostd - registers services with legitimate-sounding names
>       - esxi:shell - scripts or binaries with misleading names
>     - Mutable Elements
>       - ServiceNameBaseline - Tune based on default service names vs. suspicious new entries
>       - ScriptFilePath - Watch for new binaries/scripts in boot or cron folders
>       - ExecutionContext - Determine if execution happens at boot or scheduled interval
>     - Data Components
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0361-analytic-0361|AN0361 - Suspicious invocation of GUI utilities or scripts with suppressed or redirected windowing options. Defender view: detection of X11 or Wayland calls to spawn windows that do not...]]
>     - Log Sources
>       - auditd:EXECVE - Execution of GUI-related binaries with suppressed window/display flags
>       - auditd:SYSCALL - Use of fork/exec with DISPLAY unset or redirected
>     - Mutable Elements
>       - DisplayScope - Restrict monitoring to interactive GUI contexts rather than server/headless processes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0371-analytic-0371|AN0371 - Detects outbound traffic from hostd/vpxa or guest VM interfaces using unauthorized protocols such as FTP, HTTP POST bursts, or long-lived DNS tunnels.]]
>     - Log Sources
>       - esxi:hostd - logline inspection
>       - esxi:vmkernel - protocol egress
>     - Mutable Elements
>       - GuestTrafficBaseline - Expected protocols used by VMs attached to host interfaces.
>       - ServiceAccountProfile - Unexpected network activity from hypervisor processes or monitoring agents.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0386-analytic-0386|AN0386 - Abnormal invocation of diskutil, asr, or low-level APIs (IOKit) to erase/partition drives. Correlate process execution with unified log entries showing destructive disk operations.]]
>     - Log Sources
>       - macos:unifiedlog - diskutil eraseDisk / asr restore with destructive flags
>       - macos:unifiedlog - IOKit disk write calls targeting raw devices
>     - Mutable Elements
>       - AdminToolWhitelist - System administrators may legitimately use diskutil/asr for provisioning — whitelist by user or context.
>     - Data Components
>       - [[kb/mitre/data-components/DC0046-drive-modification|Drive Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0387-analytic-0387|AN0387 - Execution of destructive CLI commands such as 'erase startup-config', 'erase flash:' or 'format disk' on routers/switches. Detect privilege level escalation preceding destructiv...]]
>     - Log Sources
>       - networkdevice:cli - erase flash:, erase startup-config, format disk
>       - networkdevice:syslog - User privilege escalation to level 15/root prior to destructive commands
>     - Mutable Elements
>       - PrivilegedUsers - Tune to exclude approved maintenance sessions by known administrators.
>       - CommandPatterns - Adjust monitored destructive command list depending on device vendor and OS.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0399-analytic-0399|AN0399 - Detects unauthorized or anomalous use of command-line interfaces (CLI) on network devices. Focuses on remote access sessions (e.g., SSH/Telnet), privilege escalation within CLI...]]
>     - Log Sources
>       - networkdevice:syslog - command_exec
>       - NSM:Flow - remote CLI session detection
>       - networkdevice:syslog - authorization/accounting logs
>     - Mutable Elements
>       - TimeWindow - Config changes made outside of maintenance windows are more suspicious.
>       - UserContext - Unexpected CLI activity by service accounts or users not assigned to manage network devices.
>       - CommandPattern - Regex or keyword match on dangerous or unusual commands (e.g., 'no logging', 'reload', 'copy tftp', 'config replace').
>       - SourceIP - Remote CLI sessions originating from untrusted networks or jump hosts.
>       - SessionDuration - Abnormally short or long SSH/Telnet CLI sessions compared to baseline.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0407-analytic-0407|AN0407 - Detection of iptables, nftables, or firewalld rule modifications. Correlation of sudden drops in active firewall rules with suspicious processes suggests adversarial evasion.]]
>     - Log Sources
>       - auditd:SYSCALL - execve: iptables, nft, firewall-cmd modifications
>       - linux:osquery - execution of known firewall binaries
>     - Mutable Elements
>       - AllowedScripts - Baseline admin scripts allowed to make firewall modifications.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0408-analytic-0408|AN0408 - Detection of PF firewall rule modifications via pfctl, socketfilterfw, or defaults write to com.apple.alf. Adversaries often disable firewall profiles entirely or whitelist mali...]]
>     - Log Sources
>       - macos:unifiedlog - pfctl -d, socketfilterfw --setglobalstate off, or modifications to com.apple.alf
>     - Mutable Elements
>       - PFConfigFiles - Monitor for baseline pf.conf and custom rule file modifications.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0409-analytic-0409|AN0409 - Detection of firewall changes using esxcli network firewall set or vSphere API modifications. Sudden disabling of firewall rules across management interfaces is a strong adversa...]]
>     - Log Sources
>       - esxi:hostd - esxcli network firewall set commands
>       - esxi:hostd - vSphere API calls modifying firewall settings
>     - Mutable Elements
>       - APIMethods - Whitelist of authorized vSphere API methods for firewall configuration.
>     - Data Components
>       - [[kb/mitre/data-components/DC0051-firewall-rule-modification|Firewall Rule Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0416-analytic-0416|AN0416 - Container process executes destructive file operations inside volume mounts or host paths. Includes `rm -rf /mnt/volumes/`, container breakout followed by host deletion attempts.]]
>     - Log Sources
>       - auditd:SYSCALL - unlink, unlinkat, rmdir
>       - docker:events - container exec rm|container stop --force
>     - Mutable Elements
>       - MountPoint - Identify when deletions occur inside persistent or shared volume paths.
>       - ContainerImage - Correlate destructive behavior with unknown or untrusted container sources.
>     - Data Components
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0426-analytic-0426|AN0426 - Detects shell-based scripts accessing configuration files or snapshots and transmitting them over unencrypted protocols such as FTP or HTTP to non-management IPs.]]
>     - Log Sources
>       - esxi:hostd - event stream
>       - NSM:Flow - flow records
>       - NSM:Flow - http.log
>     - Mutable Elements
>       - VMConfigAccessPathWatchlist - Locations of VMX/CFG/SNAPSHOT files that should not be accessed by non-admin shells.
>       - OutboundProtocolProfile - Expected network protocols for guest and host interfaces.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0427-analytic-0427|AN0427 - Detects use of unencrypted protocols (e.g., TFTP, FTP, HTTP) to transfer configuration files, routing tables, or logs to untrusted IP addresses, especially using administrative...]]
>     - Log Sources
>       - networkdevice:cli - CLI command logs
>       - networkdevice:syslog - flow records
>       - NSM:Flow - PCAP inspection
>     - Mutable Elements
>       - ProtocolCommandWatchlist - Flag commands like `copy`, `archive tar`, or `upload` directed at external hosts.
>       - DestinationIPBlocklist - Define external IP ranges unauthorized to receive router/switch configs.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0461-analytic-0461|AN0461 - Chain: (1) privileged CLI sessions run read-only commands that dump AAA/password policies (e.g., `show aaa`, `show password-policy`); (2) same account changes AAA or user DB sho...]]
>     - Log Sources
>       - networkdevice:syslog - cmd='show aaa*' OR 'show running-config | include password|aaa' OR 'show aaa common-criteria policy all'
>     - Mutable Elements
>       - ApprovedNOCSources - Jump hosts permitted to run show commands.
>       - DeviceTier - Higher risk weight on edge/critical devices.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0471-analytic-0471|AN0471 - Detects use of `clear history` or `clear logging` commands on network device CLI to remove past activity logs.]]
>     - Log Sources
>       - networkdevice:syslog - CLI command audit
>     - Mutable Elements
>       - CommandPattern - Support detection of known variants: 'clear history', 'clear logging', etc.
>       - DeviceType - Router, switch, firewall—may have different CLI behaviors.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0503-analytic-0503|AN0503 - Malicious HTML or script is rendered as a Home Page for a specific Outlook folder. Outlook accesses that folder, loads remote content, and executes embedded JavaScript or Active...]]
>     - Log Sources
>       - m365:unified - Folder configuration updated with external or HTML-formatted Home Page via Set-MailboxFolder
>       - m365:messagetrace - Inbound email triggering Outlook to auto-access folder tied to malicious Home Page
>     - Mutable Elements
>       - AuditPolicyScope - Home Page customization may not be audited unless detailed message or folder auditing is enabled
>       - FolderAccessRate - Anomalous access to folders not usually interacted with can signal triggering of malicious view
>       - ExternalURLAllowlist - Mail clients may restrict remote Home Page content unless domain is explicitly allowed
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0551-analytic-0551|AN0551 - Suspicious creation or modification of inbox rules through PowerShell (New-InboxRule, Set-InboxRule) to automatically delete, move, or hide emails. Defender perspective: unusual...]]
>     - Log Sources
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - m365:unified - New-InboxRule or Set-InboxRule events recorded in Exchange Online
>     - Mutable Elements
>       - SuspiciousKeywords - Keywords like 'phish', 'malware', 'suspicious' used in inbox rules to hide emails.
>       - UserContext - Scope mailbox monitoring to high-value users such as executives or admins.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0553-analytic-0553|AN0553 - Rule manipulation through local email clients (e.g., Evolution, Thunderbird) or server-side filtering scripts (e.g., sieve) creating conditions to move or discard emails with se...]]
>     - Log Sources
>       - auditd:SYSCALL - execve calls modifying local mail filter configuration files
>       - ApplicationLog:MailServer - Unexpected additions of sieve rules or filtering directives
>     - Mutable Elements
>       - MailServerLogs - Customize based on mail server software (Postfix, Dovecot, Exim).
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0562-analytic-0562|AN0562 - Use of `esxcli network` commands (e.g., `esxcli network nic list`, `esxcli network ip interface ipv4 get`) via SSH or hostd to enumerate adapter and IP information.]]
>     - Log Sources
>       - esxi:hostd - None
>     - Mutable Elements
>       - SSHSessionOrigin - Detection may vary based on internal vs remote terminal usage
>       - esxcliCommandDepth - Distinguish between benign status checks and deep enumeration chains
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0563-analytic-0563|AN0563 - CLI-based execution of interface and routing discovery commands (e.g., `show ip interface`, `show arp`, `show route`) over Telnet, SSH, or console.]]
>     - Log Sources
>       - networkdevice:cli - None
>     - Mutable Elements
>       - Username - Highlight low-privileged or non-routine users performing discovery
>       - CommandString - Allow for tuning based on command regex or frequency
>       - TransportType - SSH vs Telnet vs Console session logging scope
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0572-analytic-0572|AN0572 - Monitor for execution of hypervisor management commands such as `esxcli vm process list` or `vim-cmd vmsvc/getallvms` that enumerate virtual machines. Defenders observe unexpect...]]
>     - Log Sources
>       - esxi:shell - command IN ("esxcli vm process list", "vim-cmd vmsvc/getallvms")
>     - Mutable Elements
>       - ExpectedAdminUsers - List of known administrators authorized to run ESXi enumeration commands.
>       - UnexpectedCommandPaths - Defines restricted paths or contexts where VM enumeration should not occur.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0573-analytic-0573|AN0573 - Detects attempts to enumerate VMs via hypervisor tools like `virsh`, `VBoxManage`, or `qemu-img`. Defender correlates suspicious command invocations with parent process lineage...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: process_name IN ("virsh", "VBoxManage", "qemu-img") AND command IN ("list", "info")
>     - Mutable Elements
>       - NonRootAccounts - Monitor non-root users invoking hypervisor management utilities.
>       - KnownAdminScripts - Whitelist of scripts expected to run VM enumeration as part of routine operations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0626-analytic-0626|AN0626 - Detects cloud-native software deployment or management (e.g., SSM Run Command, Intune) initiating script execution on endpoints outside expected org IDs, admin groups, or mainte...]]
>     - Log Sources
>       - AWS:CloudTrail - SSM RunCommand
>     - Mutable Elements
>       - IAMRoleAllowList - Approved deployment administrators or service accounts
>       - ExecutionTargetList - Expected endpoints targeted by SaaS deployments
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0647-analytic-0647|AN0647 - Defenders may observe adversary attempts to collect or export full device configurations by detecting unusual SNMP queries, Smart Install (SMI) activity, or CLI/API commands tha...]]
>     - Log Sources
>       - networkdevice:syslog - Failed and successful logins to network devices outside approved admin IP ranges
>       - networkdevice:cli - Execution of commands like 'show running-config', 'copy running-config', or 'export config'
>       - NSM:Flow - Outbound SCP, TFTP, or FTP sessions carrying configuration file content
>       - snmp:access - GETBULK/GETNEXT requests for OIDs associated with configuration parameters
>     - Mutable Elements
>       - AuthorizedAdminIPs - Known trusted IP addresses permitted to execute configuration dump commands.
>       - NormalConfigExportRate - Baseline frequency of legitimate configuration exports; anomalies above threshold may indicate malicious activity.
>       - AllowedTransferProtocols - Expected transfer methods (e.g., SCP vs. TFTP). Unexpected use of weak protocols may indicate exfiltration.
>       - TimeWindow - Normal maintenance windows for authorized configuration exports; activity outside these windows may be suspicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0668-analytic-0668|AN0668 - Detects disabling or reconfiguration of syslog or rsyslog services. Monitors sudden stops in logging daemons and suspicious execution of kill or service stop commands targeting...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: service stop syslog, systemctl stop rsyslog, kill -9 syslog
>       - linux:osquery - unexpected termination of syslog or rsyslog processes
>     - Mutable Elements
>       - SyslogServiceName - Service name for syslog daemon, which can differ across distributions.
>     - Data Components
>       - [[kb/mitre/data-components/DC0033-process-termination|Process Termination]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0669-analytic-0669|AN0669 - Detection of tampering with Apple's Unified Logging framework or modification of system log forwarding settings. Defender observes execution of logd-related commands or defaults...]]
>     - Log Sources
>       - macos:unifiedlog - defaults write com.apple.system.logging or logd manipulation
>     - Mutable Elements
>       - AllowedLogConfigs - Baseline of approved logging preference modifications to reduce noise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0670-analytic-0670|AN0670 - Detection of syslog configuration tampering using esxcli system syslog config set or reload. Defender correlates command execution with absence of syslog forwarding activity.]]
>     - Log Sources
>       - esxi:hostd - esxcli system syslog config set or reload
>     - Mutable Elements
>       - SyslogServerBaseline - Expected syslog destination servers for ESXi hosts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0691-analytic-0691|AN0691 - CONTAINERS (Docker/K8s/containerd): A user pulls an untrusted image from a public/unknown registry and then creates/starts a container from that image. Shortly after start, the...]]
>     - Log Sources
>       - containerd:events - Image pull from untrusted registry (name NOT IN allowlist) or new digest never seen before
>       - kubernetes:audit - create: Pod/Container created with image tag 'latest' or mutable tag; imagePullPolicy=Always; noDigest=true
>       - kubernetes:events - start: ContainerStarted or Pulling image → Started container
>       - auditd:SYSCALL - execve: Process in container namespace executes curl|wget|bash|sh|python|nc with outbound args
>       - NSM:Flow - New egress from container IP/namespace to Internet or non-approved CIDRs/ASNs
>     - Mutable Elements
>       - ImageRegistryAllowList - Approved registries/namespaces (e.g., ECR/GCR/ACR org repos).
>       - TimeWindow - Correlation window from image pull to container activity (e.g., ≤15m).
>       - SuspiciousBinaries - Executables treated as high-risk when run in app containers (bash, sh, curl, wget, nc, powershell for Windows containers).
>       - NamespaceScope - K8s namespaces that should never pull from Internet or run mutable tags.
>       - OutboundCIDRBlockList - Destination networks/domains that should not be contacted by containers.
>     - Data Components
>       - [[kb/mitre/data-components/DC0015-image-creation|Image Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0072-container-creation|Container Creation]]
>       - [[kb/mitre/data-components/DC0077-container-start|Container Start]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0696-analytic-0696|AN0696 - Identifies unauthorized access or enumeration of administrative roles, security groups, or distribution groups via Exchange/SharePoint/Teams APIs or role discovery scripts.]]
>     - Log Sources
>       - m365:exchange - Get-RoleGroup, Get-DistributionGroup
>       - m365:sharepoint - Enumerate ACLs/role bindings
>     - Mutable Elements
>       - AccessScope - Adjust based on tenant-level vs. site-level group visibility.
>       - ScriptExecutionContext - Detect script-based role listing (e.g., Graph API call chains).
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0105-group-metadata|Group Metadata]]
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
>   - [[kb/mitre/analytics/AN0727-analytic-0727|AN0727 - Detects local staging behavior via snapshot creation or files written into VMFS partitions by scripts or unauthorized shell access.]]
>     - Log Sources
>       - esxi:vmkernel - snapshot create/write events
>       - esxi:shell - CLI usage logs
>     - Mutable Elements
>       - SnapshotThreshold - Rapid creation or deletion of snapshots
>       - CLIInvoker - Unexpected CLI/script invocation outside maintenance windows
>       - VMFSWriteRate - Volume of data written locally in short time
>     - Data Components
>       - [[kb/mitre/data-components/DC0057-snapshot-creation|Snapshot Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0739-analytic-0739|AN0739 - Detects removal of Apple Mail artifacts via AppleScript or direct deletion of mailbox content in ~/Library/Mail/, especially when preceded by Remote Login or C2-related API access.]]
>     - Log Sources
>       - macos:unifiedlog - log stream
>       - macos:osquery - file_events
>     - Mutable Elements
>       - ScriptCommandMatch - AppleScript references to Mail.app and delete commands
>       - LibraryPathMatch - Files within ~/Library/Mail/V*/ folders
>     - Data Components
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0740-analytic-0740|AN0740 - Detects Exchange Online or on-prem transport rule changes (e.g., header stripping) and mailbox export cleanup via `Remove-MailboxExportRequest`, as well as admin actions via Exc...]]
>     - Log Sources
>       - m365:exchange - Admin Audit Logs, Transport Rules
>       - WinEventLog:PowerShell - Exchange Cmdlets
>     - Mutable Elements
>       - CmdletFilter - Include `New-TransportRule`, `Set-TransportRule`, `Remove-*` actions
>       - UserRoleScope - Track role assignments for admins performing deletions
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0751-analytic-0751|AN0751 - SSH session from new source IP followed by interactive shell or privilege escalation (e.g., sudo, su) and outbound lateral connection.]]
>     - Log Sources
>       - linux:syslog - sshd: Accepted password/publickey
>       - auditd:SYSCALL - execve, USER_CMD
>     - Mutable Elements
>       - SourceIP - Limit to new/unexpected SSH source IPs
>       - CommandList - Flag suspicious post-SSH command patterns
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0754-analytic-0754|AN0754 - vSphere API logins (vimService) or SSH to ESXi host followed by unauthorized shell commands or lateral remote logins from the ESXi host.]]
>     - Log Sources
>       - esxi:vmkernel - vim.fault.*, DCUI login, SSH shell
>       - esxi:shell - Command execution trace
>     - Mutable Elements
>       - SessionType - Filter by DCUI, SSH, vSphere API
>       - CommandPattern - Watch for remote access tool invocations (e.g., netcat, ssh)
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0768-analytic-0768|AN0768 - The adversary uses native utilities like base64, gzip, tar, or openssl to decode, decompress, or decrypt files that were previously staged or downloaded. These tools may be chai...]]
>     - Log Sources
>       - auditd:SYSCALL - bash/zsh of base64, tar, gzip, or openssl immediately after file write
>     - Mutable Elements
>       - ShellProcessName - Shell interpreter may vary (bash, zsh, dash, sh)
>       - DecodeUtility - May include base64, openssl, gunzip, tar, uudecode
>       - ParentProcess - Expected parent process may vary in attacker chain (e.g., curl, bash, ssh)
>       - ArgumentPattern - Detection regex should support flexible patterning of decode switches
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0769-analytic-0769|AN0769 - The adversary invokes built-in scripting or decoding tools like base64, plutil, or AppleScript-based utilities to decode files embedded in staging artifacts. Decoding often occu...]]
>     - Log Sources
>       - macos:unifiedlog - base64 -d or osascript invoked on staged file
>     - Mutable Elements
>       - DecodeInterpreter - Could involve base64, osascript, python, perl, or plutil
>       - ExecutionContext - Deobfuscation may happen within GUI app context or LaunchAgent/Daemon
>       - UserContext - May differ depending on local user, root escalation, or persistence method
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0793-analytic-0793|AN0793 - Monitor mail server logs (Postfix, Sendmail, Exim) for anomalous From headers mismatching authenticated SMTP identities. Detect abnormal relay attempts, spoofed envelope-from va...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Processes executing sendmail/postfix with forged headers
>       - Application:Mail - Mismatch between authenticated username and From header in email
>     - Mutable Elements
>       - KnownRelayHosts - Filter trusted relays or automated notification systems from impersonation alerts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0829-analytic-0829|AN0829 - Abnormal invocation of diskutil or asr that modifies partition tables or initializes raw devices. Monitor for IOKit system calls targeting disk headers or EFI boot sectors, corr...]]
>     - Log Sources
>       - macos:unifiedlog - diskutil partitionDisk or eraseVolume with partition scheme modifications
>       - macos:unifiedlog - IOKit raw disk write to EFI/boot partition sectors
>     - Mutable Elements
>       - AdminToolWhitelist - System provisioning workflows may legitimately re-partition disks; whitelist by context.
>     - Data Components
>       - [[kb/mitre/data-components/DC0046-drive-modification|Drive Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0830-analytic-0830|AN0830 - Execution of destructive CLI commands such as format flash:, format disk, or equivalent vendor-specific commands that erase filesystem structures. Detection correlates AAA logs...]]
>     - Log Sources
>       - networkdevice:cli - format flash:, format disk, reformat commands
>       - networkdevice:syslog - Privileged login followed by destructive format command
>     - Mutable Elements
>       - CommandPatterns - Expand detection to cover vendor-specific destructive commands.
>       - PrivilegedUsers - Whitelist authorized maintenance sessions to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0855-analytic-0855|AN0855 - Defender observes configuration changes on firewall/network appliance involving rule creation, modification, or deletion from abnormal management IPs or non-console channels (e....]]
>     - Log Sources
>       - networkdevice:Firewall - update_rule: Access control or NAT rule modified or disabled outside maintenance window
>       - networkdevice:Firewall - Login from untrusted IP, or new admin account accessing firewall console/API
>       - networkdevice:Firewall - Audit trail or CLI/API access indicating commands like no access-list, delete rule-set, clear config
>       - NSM:Flow - Outbound traffic spike through formerly blocked ports/subnets following config change
>     - Mutable Elements
>       - TrustedAdminIPs - Allowlisted IPs/subnets where administrative access is expected (e.g., jump box, VPN mgmt)
>       - ConfigChangeWindow - Expected maintenance window (e.g., 02:00–04:00 UTC) to filter benign changes
>       - RuleScopeThreshold - Number of rules affected or port ranges modified to determine severity
>       - NewUserPrivilegeThreshold - Flag new users making changes without observed privilege elevation path
>     - Data Components
>       - [[kb/mitre/data-components/DC0051-firewall-rule-modification|Firewall Rule Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0879-analytic-0879|AN0879 - Detects execution of capture commands via CLI (`monitor capture`, `debug packet`, etc.) or unauthorized CLI access followed by logging configuration changes on Cisco/Juniper/Ari...]]
>     - Log Sources
>       - networkdevice:syslog - admin login events
>       - networkdevice:syslog - exec command='monitor capture'
>       - networkdevice:syslog - config change (e.g., logging buffered, pcap buffers)
>     - Mutable Elements
>       - AdminSessionDuration - Tunable alerting threshold for interactive CLI sessions.
>       - CaptureCommandList - Define set of known capture/debug commands per vendor to flag unexpected usage.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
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
>   - [[kb/mitre/analytics/AN0884-analytic-0884|AN0884 - Abnormal invocation of diskutil or asr with destructive flags (eraseDisk, zeroDisk), or low-level IOKit calls that overwrite raw disk content. Detect correlation between elevate...]]
>     - Log Sources
>       - macos:unifiedlog - diskutil eraseDisk/zeroDisk or asr restore with destructive flags
>       - macos:unifiedlog - IOKit raw disk write activity targeting physical devices
>     - Mutable Elements
>       - AdminToolWhitelist - Provisioning workflows may legitimately use diskutil/asr — whitelist by user or system context.
>     - Data Components
>       - [[kb/mitre/data-components/DC0046-drive-modification|Drive Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0885-analytic-0885|AN0885 - Execution of CLI commands erasing file systems or storage (erase flash:, format disk, erase nvram:). Detect authentication events followed by destructive commands within the sam...]]
>     - Log Sources
>       - networkdevice:cli - erase flash:, erase nvram:, format disk
>       - networkdevice:syslog - Privileged login followed by destructive command sequence
>     - Mutable Elements
>       - PrivilegedUsers - Tune to exclude approved maintenance performed by authorized administrators.
>       - CommandPatterns - Expand or narrow destructive command coverage depending on vendor-specific syntax.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0888-analytic-0888|AN0888 - Execution of commands or APIs that disable Gatekeeper, XProtect, or system integrity protections. Detect configuration changes through unified logs. Monitor termination of syste...]]
>     - Log Sources
>       - macos:unifiedlog - spctl --master-disable, csrutil disable, or defaults write to disable Gatekeeper
>       - macos:unifiedlog - Termination of syspolicyd or XProtect processes
>     - Mutable Elements
>       - AdminToolWhitelist - Developers may legitimately disable Gatekeeper; whitelist approved contexts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0033-process-termination|Process Termination]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0890-analytic-0890|AN0890 - Unusual ESXi shell commands disabling syslog forwarding or stopping hostd/vpxa daemons. Detect modifications to firewall rules on ESXi host or disabling of lockdown mode.]]
>     - Log Sources
>       - esxi:shell - esxcli system syslog config set --loghost='' or stopping hostd service
>       - esxi:vmkernel - Disabling or modifying firewall rules
>     - Mutable Elements
>       - LogDestination - Tune for environment-specific log forwarding hosts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0043-firewall-disable|Firewall Disable]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0893-analytic-0893|AN0893 - Execution of commands disabling AAA, logging, or security features on routers/switches. Detect privilege escalation followed by config changes that disable defense mechanisms.]]
>     - Log Sources
>       - networkdevice:syslog - no logging buffered, no aaa new-model, disable firewall
>     - Mutable Elements
>       - CommandPatterns - Customize destructive command list per vendor platform.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0906-analytic-0906|AN0906 - Detects shell or API usage of `esxcli network ip connection list` or `netstat` to enumerate ESXi host connections.]]
>     - Log Sources
>       - esxi:hostd - command log
>     - Mutable Elements
>       - ExecutionOriginCheck - Detect commands executed outside normal management interfaces (e.g., SSH or root shell).
>       - ExpectedAdminAccessWindow - Timeframe when host connection audits are expected (e.g., maintenance windows).
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0907-analytic-0907|AN0907 - Detects interactive or automated use of CLI commands like `show ip sockets`, `show tcp brief`, or SNMP queries for active sessions on routers/switches.]]
>     - Log Sources
>       - networkdevice:cli - command logs
>       - snmp:trap - management queries
>     - Mutable Elements
>       - CommandPatternList - Monitors for known socket/session query strings.
>       - PrivilegedUserCheck - Restrict detections to non-admin roles executing advanced queries.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0912-analytic-0912|AN0912 - Direct execution of /bin/vmx or presence of rogue .vmx files not registered in vCenter inventory. Defender perspective: anomalous commands in shell history, edits to rc.local.d/...]]
>     - Log Sources
>       - esxi:hostd - Execution of '/bin/vmx' or modifications to '/etc/rc.local.d/local.sh'
>       - esxi:vmkernel - VMX startup messages without associated vCenter inventory records
>     - Mutable Elements
>       - VMInventorySync - Cross-verify running VMs with vCenter inventory for rogue instances.
>     - Data Components
>       - [[kb/mitre/data-components/DC0028-image-metadata|Image Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0934-analytic-0934|AN0934 - Shell utilities or scripts deleting `/etc/systemd/system/rescue.target`, `/etc/fstab` backups, or `/boot/efi` partitions; chattr used to block snapshot auto-recovery]]
>     - Log Sources
>       - auditd:SYSCALL - chattr, rm, shred, dd run on recovery directories or partitions
>       - auditd:CONFIG_CHANGE - /etc/fstab, /etc/systemd/*
>     - Mutable Elements
>       - WatchedFilePaths - Modify to include specific OS backup configs or LVM snapshots
>       - ShellProcessUser - Restrict detection to root or sudo users
>     - Data Components
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0936-analytic-0936|AN0936 - Execution of `erase`, `format`, and `reload` in immediate sequence from a privileged AAA session]]
>     - Log Sources
>       - networkdevice:syslog - command sequence: erase → format → reload
>     - Mutable Elements
>       - CommandSequenceWindow - Time between erase and reload command to establish causality
>       - UserPrivilegeLevel - Filter for high-privilege user sessions
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0996-analytic-0996|AN0996 - Monitors execution of older or legacy interpreters (e.g., python2, bash with restricted history logging), downgrade of TLS/SSL configurations, or forced fallback to unencrypted...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of downgraded interpreters such as python2 or forced fallback commands
>       - linux:syslog - Kernel or daemon warnings of downgraded TLS or cryptographic settings
>     - Mutable Elements
>       - AllowedCryptoProtocols - List of TLS/SSL versions approved for use; alerts triggered if older protocols (e.g., TLS 1.0) are used.
>     - Data Components
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1044-analytic-1044|AN1044 - Execution of file discovery commands (e.g., 'dir', 'show flash', 'nvram:') from CLI interfaces, especially by unauthorized users or from abnormal source IPs.]]
>     - Log Sources
>       - networkdevice:syslog - CLI Command Logging
>     - Mutable Elements
>       - CommandWhitelist - Filter allowed commands by account or IP
>       - SessionOrigin - Tunable to restrict detection to remote terminal or Telnet/SSH
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1073-analytic-1073|AN1073 - Collection of device configuration via CLI commands (e.g., `show running-config`, `copy flash`, `more`), often followed by TFTP/SCP transfers.]]
>     - Log Sources
>       - networkdevice:cli - command logging
>     - Mutable Elements
>       - CommandScope - Defines list of configuration or diagnostic commands to monitor.
>       - AuthenticatedUserList - Helps reduce false positives by whitelisting known admins.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1083-analytic-1083|AN1083 - Detects BusyBox or Ash shell execution from unauthorized logins or remote connections. Focus is on rare shell invocations from DCUI, SSH sessions, or remote management paths. Al...]]
>     - Log Sources
>       - esxi:vmkernel - DCUI shell start, BusyBox activity
>       - esxi:auth - Shell login or escalation
>     - Mutable Elements
>       - UserContext - Non-root use of shell (or root outside maintenance window).
>       - CommandPattern - Use of ‘nc’, ‘wget’, or dropper-like behavior in shell.
>       - ShellPath - Unexpected invocation of BusyBox/ash from mounted ISO or datastore.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN1084-analytic-1084|AN1084 - Detects Unix shell usage on network appliances (e.g., routers, firewalls, embedded Linux) through rare console commands, CLI interfaces, or script injection via exposed APIs or...]]
>     - Log Sources
>       - networkdevice:syslog - CLI Command Audit
>       - NSM:Flow - remote access
>     - Mutable Elements
>       - Interface - Flags command line access via remote console (telnet/SSH/API) from non-whitelisted source.
>       - CommandString - Monitors rare/privileged shell commands (e.g., enable, tftp, firmware mod).
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1087-analytic-1087|AN1087 - Enumeration of identity roles and users via API calls such as `Get-MsolRoleMember`, `az ad user list`, or Graph API tokens from unauthorized users or automation accounts.]]
>     - Log Sources
>       - Microsoft Entra ID Audit Logs - RoleManagement.Read.Directory or Directory.Read.All
>       - azure:signinlogs - Interactive/Non-Interactive Sign-In
>       - m365:defender - Activity Log: Command Invocation
>     - Mutable Elements
>       - TokenScope - Flags excessive or abnormal use of directory read scopes by unexpected principals.
>       - AppContext - Differentiate authorized automation from rogue access tokens or external tools.
>       - TimeWindow - Trigger correlation across short bursts of high-volume enumeration.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1089-analytic-1089|AN1089 - Bulk enumeration of cloud user email identities through `Get-Recipient`, `Get-Mailbox`, `Get-User`, or Graph API directory listings by abnormal accounts or suspicious sessions.]]
>     - Log Sources
>       - WinEventLog:PowerShell - CmdletName: Get-Recipient, Get-User
>       - Microsoft Graph API Logs - users.list, directoryObjects.getByIds
>     - Mutable Elements
>       - CmdletVolume - Tune threshold for recipient/mailbox queries by volume per hour.
>       - UserAgent - Match known admin consoles and exclude sanctioned tools like MSOL PowerShell.
>       - SessionContext - Elevate sessions from unmanaged or external endpoints.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1103-analytic-1103|AN1103 - Adversary uses cloud-native APIs or CLI (e.g., AWS Systems Manager, Azure Resource Graph) to list installed software on cloud workloads.]]
>     - Log Sources
>       - AWS:CloudTrail - ssm:ListInventoryEntries
>       - AWS:CloudTrail - ssm:GetCommandInvocation
>     - Mutable Elements
>       - UserAgent - Differentiate access from automated scripts vs. authorized console.
>       - InventoryType - May focus on Application or Platform inventory only.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0083-cloud-service-enumeration|Cloud Service Enumeration]]
>   - [[kb/mitre/analytics/AN1104-analytic-1104|AN1104 - Adversary uses 'esxcli software vib list' to enumerate installed VIBs, drivers, and modules.]]
>     - Log Sources
>       - esxi:shell - esxcli software vib list
>       - esxi:hostd - Host daemon command log entries related to vib enumeration
>     - Mutable Elements
>       - HostAccessMode - Detection may vary based on whether enumeration is local or remote.
>       - ScriptChain - Presence of enumeration in broader scripted sequence.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1141-analytic-1141|AN1141 - Spoofed outbound packets sent to amplification services from command-line tools or scripts, combined with abnormal outbound packet volume on known reflector ports]]
>     - Log Sources
>       - auditd:SYSCALL - Execution of spoofing tools (e.g., hping3, nping, scapy) sending UDP packets to known amplifier ports
>       - NSM:Flow - Outbound UDP floods targeting common reflection services with spoofed IP headers
>       - sar:network - Outbound network saturation with minimal process activity
>     - Mutable Elements
>       - TimeWindow - Sliding interval for detecting volumetric anomalies
>       - AmplificationProtocolList - Which protocols to watch (e.g., DNS, NTP, SSDP, Memcached)
>       - ExecutionToolList - Set of binaries and scripts commonly abused for spoofing/reflection
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1159-analytic-1159|AN1159 - Use of configuration backup utilities or CLI access to dump plaintext passwords, local user hashes, or SNMP strings.]]
>     - Log Sources
>       - linux:syslog - CLI access to 'show running-config', 'show password', or 'cat config.txt'
>       - NSM:Flow - large transfer from management IPs to unauthorized host
>     - Mutable Elements
>       - ManagementInterfaceIPs - IP ranges authorized to perform credential dumps
>       - CommandPattern - Regex patterns for suspicious CLI commands
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1161-analytic-1161|AN1161 - Command-line tools (e.g., curl, rsync, wget, or custom Python scripts) used to scrape documentation systems or internal REST APIs. Unusual access patterns to knowledge base fold...]]
>     - Log Sources
>       - auditd:SYSCALL - execve of curl, rsync, wget with internal knowledge base or IPs
>       - linux:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - CommandRegex - Regex matching internal doc servers, knowledge base paths, or IP patterns.
>       - TimeWindow - Burst access of repositories over a short time window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1171-analytic-1171|AN1171 - Detects Automator, AppleScript, or Terminal executing curl, lftp, or TFTP for binary transfer to untrusted IPs or unusual ports.]]
>     - Log Sources
>       - macos:osquery - socket_events
>       - macos:unifiedlog - log stream --predicate
>     - Mutable Elements
>       - FilePathAccessed - e.g., ~/Documents, ~/Library/logs/
>       - NetworkPortAnomaly - Non-standard FTP/TFTP ports used (e.g., FTP over 443)
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1172-analytic-1172|AN1172 - Detects file movement or outbound TFTP/FTP transfers from ESXi host initiated via shell commands or injected scripts, particularly from scratch partitions or /tmp.]]
>     - Log Sources
>       - esxi:shell - /root/.ash_history
>       - NSM:Flow - mirror/SPAN port
>     - Mutable Elements
>       - TransferTargetDomainOrIP - Public IPs or domains not belonging to known ESXi mgmt infra
>       - SourceDirectoryFilter - Monitor transfers from /tmp/, /etc/, /vmfs/volumes/
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1175-analytic-1175|AN1175 - Detect execution of system utilities (systemctl, systemd-inhibit, systemdsleep) modifying sleep or hibernate behavior. Abnormal edits to system configuration files (e.g., /etc/s...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of systemctl, loginctl, or systemd-inhibit commands related to sleep/hibernate
>       - auditd:PATH - write: File modifications to /etc/systemd/sleep.conf or related power configuration files
>     - Mutable Elements
>       - KnownMaintenanceWindows - Filter benign modifications during patching or system maintenance intervals.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1194-analytic-1194|AN1194 - CLI or automated utilities accessing raw device volumes or flash storage directly (e.g., via `copy flash:`, `format`, or `partition` commands).]]
>     - Log Sources
>       - networkdevice:cli - command logging
>     - Mutable Elements
>       - CommandScope - Limit detection to volume-level commands (e.g., `format`, `copy`, `mount`, `erase`).
>       - DeviceTypeFilter - Filter by internal vs. removable volume interactions (e.g., flash, SD card).
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1219-analytic-1219|AN1219 - Detects firmware or script relocation attempts (e.g., CLI-based `copy`, `move`, or `rename`) between temporary partitions and config startup folders on routers or switches.]]
>     - Log Sources
>       - networkdevice:syslog - command audit
>     - Mutable Elements
>       - StartupConfigPath - Targeted config folders like flash:/startup-config or nvram:
>       - CommandPatternMatch - e.g., `copy tftp flash`, `rename`, `move flash:/old.bin flash:/new.bin`
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1227-analytic-1227|AN1227 - Detects applications using abnormal protocols or high volume traffic not previously associated with the process image, such as Automator or AppleScript invoking curl or python s...]]
>     - Log Sources
>       - macos:osquery - socket_events
>       - macos:unifiedlog - log stream
>     - Mutable Elements
>       - SocketParentProcessMatch - Non-browser processes opening sockets to external IPs
>       - DataFlowImbalanceRatio - High outbound/inbound ratio indicating C2 beacon
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1232-analytic-1232|AN1232 - Direct use of `nc`, `socat`, or reverse tunnel scripts initiated by abnormal user contexts or unauthorized VIBs initiating connections from hypervisor to external systems.]]
>     - Log Sources
>       - esxi:shell - None
>       - esxi:vmkernel - None
>       - NSM:Flow - conn.log
>     - Mutable Elements
>       - CLICommand - Custom proxy or port forwarding scripts executed from ESXi shell.
>       - DestinationIP - Unusual outbound connections from ESXi host, particularly to internet.
>       - UserContext - Root or elevated users initiating unexpected tunnels.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1233-analytic-1233|AN1233 - Dynamic or static port forwarding rules added to route traffic through an internal host, or configuration changes to proxy firewall rules not aligned with baselined policy.]]
>     - Log Sources
>       - NSM:Firewall - Policy Change / Rule Update
>       - NSM:Flow - Flow Creation (NetFlow/sFlow)
>       - networkdevice:cli - Interface commands
>     - Mutable Elements
>       - RuleType - Focus on new allow/permit rules with dynamic NAT or port forwarders.
>       - ChangeUser - Flag any non-admins initiating proxy config changes.
>       - FlowVolumeDelta - Detect sharp changes in bi-directional traffic patterns.
>     - Data Components
>       - [[kb/mitre/data-components/DC0051-firewall-rule-modification|Firewall Rule Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1238-analytic-1238|AN1238 - Account created using esxcli commands. Sequence includes esxcli execution and successful modification to account DB.]]
>     - Log Sources
>       - esxi:vmkernel - esxcli system account add
>     - Mutable Elements
>       - CommandOrigin - Console sessions vs SSH vs vSphere CLI session may affect alert fidelity
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1239-analytic-1239|AN1239 - Account created in a running container (e.g., via 'useradd' or by modifying /etc/passwd directly). Detectable via runtime telemetry (e.g., Falco or eBPF hooks).]]
>     - Log Sources
>       - ebpf:syscalls - useradd or /etc/passwd modified inside container
>     - Mutable Elements
>       - ContainerContext - Distinguish between ephemeral containers and long-lived service containers
>       - NamespaceScope - Determine if account was added inside host, user, or PID namespace
>     - Data Components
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
>   - [[kb/mitre/analytics/AN1260-analytic-1260|AN1260 - Adversary adds federated identity provider (IdP) or modifies tenant domain authentication from Managed to Federated. Detected via API, PowerShell, or Admin Portal through federa...]]
>     - Log Sources
>       - m365:unified - Set federation settings on domain|Set domain authentication|Add federated identity provider
>       - azure:signinlogs - OperationName=SetDomainAuthentication OR Update-MsolFederatedDomain
>     - Mutable Elements
>       - OperationName - Identify rare trust-modification operations (SetDomainAuthentication, Update-MsolFederatedDomain).
>       - InitiatedBy - Flag federated trust changes performed by unknown users, service principals, or tokens.
>       - UserAgent - Separate scripted/API interactions from GUI-based administrative changes.
>       - TimeWindow - Correlate trust change to federated login or SAML token injection within short window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1309-analytic-1309|AN1309 - Correlates creation of email forwarding rules or header anomalies (e.g., X-MS-Exchange-Organization-AutoForwarded) with suspicious process execution, file access of .pst/.ost fi...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=5145
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Application - Exchange logs or header artifacts
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - TimeWindow - Defines correlation window across email rule creation and outbound SMTP.
>       - UserContext - Filters for admin or service accounts to reduce false positives.
>       - SMTPDomainList - Allows tuning based on expected external email domains.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0102-network-share-access|Network Share Access]]
>   - [[kb/mitre/analytics/AN1312-analytic-1312|AN1312 - Correlates unusual auto-forwarding rule creation via Exchange Web Services or Outlook rules engine, presence of X-MS-Exchange-Organization-AutoForwarded headers, and logon sessi...]]
>     - Log Sources
>       - m365:unified - Set-Mailbox, New-InboxRule
>       - m365:exchange - MessageTrace logs
>       - azure:ad - SignInEvents
>     - Mutable Elements
>       - UserAgentList - Restrict rules from non-browser agents
>       - ExternalSMTPDomainList - Allow listing for org-sanctioned forwarding domains
>       - TimeWindow - Time delta between rule creation and suspicious sign-in
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN1362-analytic-1362|AN1362 - Monitor server and endpoint logs for unusual outbound network connections to cryptocurrency nodes, unauthorized scripts accessing financial systems, or automation targeting paym...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of curl, wget, or custom scripts accessing financial endpoints
>       - linux:syslog - Authentication attempts into finance-related servers from unusual IPs or times
>     - Mutable Elements
>       - KnownFinanceIPs - Whitelisted IPs for finance-related traffic to reduce noise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1387-analytic-1387|AN1387 - Abuse of VMFS or ESXi shell to hide datastore files, renaming/moving VMDK or VMX files into hidden directories. Defender view: anomalous ESXi shell commands or file operations o...]]
>     - Log Sources
>       - esxi:shell - mv, rename, or chmod commands moving VM files into hidden directories
>       - esxi:syslog - Datastore file hidden or renamed unexpectedly
>     - Mutable Elements
>       - VMFileScope - Restrict to VMDK, VMX, or log files critical for VM operations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1392-analytic-1392|AN1392 - Detects unexpected encrypted egress traffic from management services (e.g., hostd) or guest VMs utilizing symmetric encryption without traditional protocols (e.g., FTP with embe...]]
>     - Log Sources
>       - esxi:vmkernel - egress log analysis
>       - esxi:hostd - execution + payload hints
>       - NSM:Flow - host switch egress data
>     - Mutable Elements
>       - GuestVMExfilWatchlist - VMs with data sensitivity labels or outside normal behavior.
>       - ServiceEgressProfile - Expected egress destinations and volume for core services.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1416-analytic-1416|AN1416 - Detects unexpected encrypted outbound connections from management components or guest VMs using TLS, particularly after data volume spikes or script-based orchestration from wit...]]
>     - Log Sources
>       - esxi:hostd - event stream
>       - esxi:vmkernel - egress logs
>     - Mutable Elements
>       - VMToEgressPathWatchlist - Expected traffic routes for monitored VMs.
>       - TLSClientAppIdentifier - Applications allowed to initiate TLS sessions from hypervisor level.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1431-analytic-1431|AN1431 - Detects use of 'esxcli system' or direct interpreter commands (e.g., busybox shell) invoked from SSH or host terminal unexpectedly.]]
>     - Log Sources
>       - esxi:vobd - shell session start
>     - Mutable Elements
>       - ShellEnabledFlag - Control alerting based on whether ESXi shell access is typically disabled.
>       - SSHContext - Scope detection to SSH session origins or internal vs. remote access.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1432-analytic-1432|AN1432 - Identifies CLI interpreter access (e.g., Cisco IOS, Juniper JUNOS) via `enable` mode or scripting-capable sessions used by uncommon accounts or from unknown IPs.]]
>     - Log Sources
>       - networkdevice:cli - shell command
>       - networkdevice:syslog - authentication & authorization
>     - Mutable Elements
>       - UserRole - Which roles or privilege levels should be monitored for interpreter misuse.
>       - DeviceType - Support filtering for routers, switches, firewalls depending on network segmentation.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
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
>   - [[kb/mitre/analytics/AN1437-analytic-1437|AN1437 - Malicious VBA macros embedded in base templates like Normal.dotm or Personal.xlsb are automatically loaded and executed at startup. Template path may be hijacked to load a remot...]]
>     - Log Sources
>       - m365:unified - Set-Mailbox, Set-MailboxPolicy, Set-TrustedLocation
>     - Mutable Elements
>       - TemplateSource - Macros may be embedded in local user templates or retrieved from shared network paths
>       - MacroSecurityLevel - Macro execution policy (disabled, warn, enabled) varies by tenant or user configuration
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1454-analytic-1454|AN1454 - Execution of system info utilities like `systemsetup`, `sw_vers`, `uname`, or `sysctl` by terminal or scripted processes.]]
>     - Log Sources
>       - macos:unifiedlog - log show --predicate 'process == <utility>'
>     - Mutable Elements
>       - ParentProcess - Determine if script or terminal executed the command.
>       - FrequencyThreshold - Number of discovery commands in a short window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1455-analytic-1455|AN1455 - Execution of `esxcli system hostname get`, `esxcli system version get`, or `esxcli hardware` commands through SSH or local shell.]]
>     - Log Sources
>       - esxi:vmkernel - /var/log/vmkernel.log
>     - Mutable Elements
>       - SessionOrigin - Track SSH or console-based entry points.
>       - CommandString - Customize detection for expected CLI queries.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1457-analytic-1457|AN1457 - Execution of `show version`, `show hardware`, or `show system` commands through CLI via SSH or console.]]
>     - Log Sources
>       - networkdevice:syslog - Privilege-level command execution
>     - Mutable Elements
>       - Username - Highlight unexpected users issuing diagnostic commands.
>       - CommandList - Tailor to vendor-specific command syntax.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1510-analytic-1510|AN1510 - Use of ESXi web interface plugins or vSphere extensions to embed persistent malicious scripts or services.]]
>     - Log Sources
>       - esxi:hostd - New extension/module install with unknown vendor ID
>       - esxi:vmkernel - Unexpected restarts of management agents or shell access
>     - Mutable Elements
>       - PluginVendorName - Whitelist known vendor plug-in names for extension correlation
>       - AccessVector - Limit exposure of plugin installation via HTTPS or SSH
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1519-analytic-1519|AN1519 - CLI-based export of private key material (e.g., 'crypto pki export') with anomalous user session or AAA role escalation.]]
>     - Log Sources
>       - networkdevice:syslog - Detected CLI command to export key material
>     - Mutable Elements
>       - CLICommandMatch - Regex for export commands (e.g., crypto pki export, export ssh-key)
>       - AAAUserContext - Source username or role performing export — may tune for known admins
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1537-analytic-1537|AN1537 - Detects suspicious use of ESXi native CLI tools like esxcli and vim-cmd by unauthorized users or outside expected maintenance windows. Focus is on actions such as stopping VMs,...]]
>     - Log Sources
>       - esxi:vmkernel - esxcli, vim-cmd invocation
>       - esxi:auth - SSH session/login
>     - Mutable Elements
>       - TimeWindow - Helps scope detection to off-hours or change control gaps.
>       - UserContext - Environment-specific users may run these commands as part of normal ops.
>       - CommandPattern - CLI commands vary by adversary intent (e.g., 'stop', 'reboot', 'firewall set')
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1539-analytic-1539|AN1539 - Detect 'shutdown', 'reboot', or 'systemctl poweroff' executions with auditd/syslog and absence of scheduled maintenance windows or approved user context.]]
>     - Log Sources
>       - auditd:SYSCALL - execve=/sbin/shutdown or /sbin/reboot
>       - linux:syslog - system is powering down
>     - Mutable Elements
>       - CommandLineMatch - Supports multiple binary names or symlinked utilities.
>       - UserContext - Privileged user (e.g., root or via sudo) context matching expected roles.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1541-analytic-1541|AN1541 - Detect commands such as 'esxcli system shutdown' or 'vim-cmd vmsvc/power.shutdown' executed outside of maintenance windows or via unusual users. Reboot logs in hostd.log and she...]]
>     - Log Sources
>       - esxi:hostd - Powering off or restarting host
>       - esxi:shell - esxcli system shutdown or reboot invoked
>     - Mutable Elements
>       - AccountRole - Administrative account context validation.
>       - MaintenanceWindow - Expected times for reboot/shutdown behavior.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1542-analytic-1542|AN1542 - Monitor CLI 'reload' commands issued without scheduled maintenance, and correlate to TACACS+/AAA logs for privilege validation.]]
>     - Log Sources
>       - networkdevice:syslog - reload command issued
>       - networkdevice:syslog - System reboot scheduled or performed
>     - Mutable Elements
>       - PrivilegeLevel - TACACS+/AAA role thresholds for command execution.
>       - ChangeTicketCorrelation - Track change control windows or ITSM integration.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1556-analytic-1556|AN1556 - Detection of bash/zsh history suppression via HISTFILE/HISTCONTROL manipulation and absence of ~/.bash_history updates. Observing environment variable changes tied to terminal p...]]
>     - Log Sources
>       - macos:unifiedlog - Set or unset HIST* variables in shell environment
>     - Mutable Elements
>       - ShellProfiles - Different shells (bash, zsh, fish) may require customized monitoring for history tampering.
>     - Data Components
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
>   - [[kb/mitre/analytics/AN1558-analytic-1558|AN1558 - Detection of unset HISTFILE or modified history variables in ESXi shell sessions. Correlation of suspicious shell sessions with no recorded commands despite active usage.]]
>     - Log Sources
>       - esxi:shell - unset HISTFILE or HISTFILESIZE modifications
>     - Mutable Elements
>       - AdminSessions - Differentiate root/admin shell sessions from adversarial misuse of ESXi shell.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1559-analytic-1559|AN1559 - Detection of CLI commands that disable history logging such as 'no logging'. Anomalous lack of new commands in session logs while activity persists is a strong signal.]]
>     - Log Sources
>       - networkdevice:cli - Commands like 'no logging' or equivalents that disable session history
>     - Mutable Elements
>       - DeviceVendors - Command syntax differs across Cisco, Juniper, Fortinet, etc., requiring vendor-aware tuning.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1586-analytic-1586|AN1586 - ESXi shell or SSH access issuing `esxcli network diag ping` or viewing routing tables to identify connected hosts.]]
>     - Log Sources
>       - esxi:hostd - None
>     - Mutable Elements
>       - ESXCommandPattern - Match specific diag/debug commands abused for recon
>       - RemoteUserShell - Detect unauthorized shell use or user context (e.g., root over SSH)
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1587-analytic-1587|AN1587 - Execution of discovery commands like `show cdp neighbors`, `show arp`, and other interface-level introspection on Cisco or Juniper devices.]]
>     - Log Sources
>       - networkdevice:syslog - syslog facility LOCAL7 or trap messages
>     - Mutable Elements
>       - CommandList - Device-specific recon commands to monitor based on make/model
>       - PrivLevel - Trigger detection for privilege escalation prior to recon commands
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1596-analytic-1596|AN1596 - Detect attempts to enumerate kernel modules through lsmod, modinfo, or inspection of /proc/modules and /dev entries. Focus on unusual execution contexts such as unprivileged use...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of lsmod, modinfo, or cat /proc/modules
>       - auditd:FS - read: File access to /proc/modules or /sys/module/
>     - Mutable Elements
>       - KnownAdminUsers - Limit detection noise by filtering expected kernel module inspection by root or system maintenance scripts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1603-analytic-1603|AN1603 - Detection of unauthorized changes to boot configurations pointing to TFTP servers, unusual firmware loads during netbooting, or suspicious TFTP traffic. Correlation of boot conf...]]
>     - Log Sources
>       - networkdevice:config - Configuration changes referencing 'boot system tftp' or modification of startup-config pointing to external TFTP servers
>       - networkdevice:syslog - Boot information log showing image loaded from TFTP server instead of local storage
>       - NSM:Flow - Unexpected inbound/outbound TFTP traffic for device image files
>     - Mutable Elements
>       - ApprovedTFTPServers - Whitelist of TFTP servers authorized for netbooting in the environment
>       - TimeWindow - Detection correlation window between config change, TFTP activity, and system reboot
>       - BaselineBootImageHash - Expected system image hashes to validate integrity of boot images loaded via TFTP
>     - Data Components
>       - [[kb/mitre/data-components/DC0004-firmware-modification|Firmware Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1617-analytic-1617|AN1617 - Detection of enumeration activity when system processes query ESXi host account configuration or management APIs to retrieve user account listings.]]
>     - Log Sources
>       - esxi:vpxd - vCenter Management
>     - Mutable Elements
>       - CommandPattern - Tune based on known enumeration commands: 'vim-cmd vimsvc/auth/userlist'.
>       - PrivilegedSession - Elevated enumeration from vpxuser or root may indicate threat activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1640-analytic-1640|AN1640 - SSH login via hostd or `/var/log/auth.log`, followed by CLI access to host shell or file manipulation in restricted areas.]]
>     - Log Sources
>       - esxi:auth - None
>       - esxi:shell - None
>       - esxi:vmkernel - port 22 access
>     - Mutable Elements
>       - AllowedUsers - Legitimate SSH users to this host
>       - TimeWindow - Correlate SSH login and unauthorized commands or shell access
>       - CommandList - Flag commands like esxcli, rm, chmod post-login
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN2039-analytic-2039|AN2039 - Detects exploitation attempts against security daemons or kernel security modules followed by daemon termination, disabled logging, module unload, audit stoppage, or reduced end...]]
>     - Log Sources
>       - auditd:EXECVE - execve, kill, ptrace, insmod, rmmod targeting security processes
>       - auditd:DAEMON - auditd stopped, config changed, logging suspended
>     - Mutable Elements
>       - ProtectedProcessNames - Names of EDR, audit, AV, firewall daemons
>       - ModuleUnloadAllowlist - Approved maintenance unload operations
>       - HealthGapThreshold - Expected telemetry heartbeat tolerance
>     - Data Components
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN2044-analytic-2044|AN2044 - Detects esxcli commands disabling syslog, firewall, lockdown mode, or stopping hostd/vpxa; correlates command execution with reduced forwarding activity.]]
>     - Log Sources
>       - esxi:shell - esxcli system syslog config set/reload, services.sh restart/stop
>       - esxi:hostd - service state change
>     - Mutable Elements
>       - ExpectedAdminIPs - Authorized management sources.
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0065-service-modification|Service Modification]]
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
> - android:logcat - Command 'pm list packages' executed by app sandbox or child proc
> - auditd:CONFIG_CHANGE - udev rule reload or trigger command executed
> - auditd:EXECVE - execve of script/interpreter (bash, python, node) with suspicious encoded or non-printable content
> - auditd:EXECVE - Use of mv or cp to rename files with '.' prefix
> - auditd:EXECVE - execve: Execution of update-ca-certificates or trust anchor modification commands
> - auditd:EXECVE - gcore, gdb, strings, hexdump execution
> - auditd:EXECVE - Execution of auditctl, systemctl stop auditd, or kill -9 auditd
> - auditd:EXECVE - execution of systemctl with subcommands start, stop, enable, disable
> - auditd:EXECVE - Execution of GUI-related binaries with suppressed window/display flags
> - auditd:EXECVE - curl -X POST, wget --post-data
> - auditd:EXECVE - command line arguments containing lsblk, fdisk, parted
> - auditd:EXECVE - exec: Execution of dd, efibootmgr, or flashrom modifying firmware/boot partitions
> - auditd:EXECVE - curl -d, wget --post-data
> - auditd:EXECVE - grep/cat/awk on files with password fields
> - auditd:EXECVE - git push, curl -X POST
> - auditd:EXECVE - Execution of gsettings set org.gnome.login-screen disable-user-list true
> - auditd:EXECVE - execution of setfattr or getfattr commands
> - auditd:EXECVE - Process execution of update-ca-certificates or openssl with suspicious arguments
> - auditd:EXECVE - Execution of chattr to set +i or +a attributes
> - auditd:EXECVE - curl or wget with POST/PUT options
> - auditd:EXECVE - curl -T, rclone copy
> - auditd:EXECVE - execve of curl,wget,bash,sh,python with piped or remote content
> - auditd:EXECVE - execve, kill, ptrace, insmod, rmmod targeting security processes
> - auditd:PROCTITLE - proctitle contains chmod, chown, setfacl, or attr commands with suspicious parameters
> - auditd:PROCTITLE - proctitle contains chmod, chown, chgrp, setfacl, or attr with suspicious parameters (777, 755, +x, -R)
> - auditd:PROCTITLE - process title records containing discovery command sequences and environmental assessment patterns
> - auditd:PROCTITLE - command-line execution patterns for system discovery utilities (uname, hostname, ifconfig, netstat, lsof, ps, mount)
> - auditd:SYSCALL - execution of realmd, samba-tool, or ldapmodify with user-related arguments
> - auditd:SYSCALL - Execution of script interpreters by systemd timer (ExecStart)
> - auditd:SYSCALL - execve: Commands like systemctl stop <service>, service <service> stop, or kill -9 <pid>
> - auditd:SYSCALL - execve calls to locale, timedatectl, or cat /etc/timezone
> - auditd:SYSCALL - sleep function usage or loops (nanosleep, usleep) in scripts
> - auditd:SYSCALL - connect, execve, write
> - auditd:SYSCALL - execve call including 'nohup' or trailing '&'
> - auditd:SYSCALL - None
> - auditd:SYSCALL - execve: Commands executed within an SSH session where no matching logon/authentication event exists
> - auditd:SYSCALL - chmod, execve
> - auditd:SYSCALL - execve: iptables, nft, firewall-cmd modifications
> - auditd:SYSCALL - execve: Invocation of scp, rsync, curl, or sftp
> - auditd:SYSCALL - execve calls modifying local mail filter configuration files
> - auditd:SYSCALL - execve: process_name IN ("virsh", "VBoxManage", "qemu-img") AND command IN ("list", "info")
> - auditd:SYSCALL - execve: service stop syslog, systemctl stop rsyslog, kill -9 syslog
> - auditd:SYSCALL - execve: openssl pkcs12, certutil, keytool
> - auditd:SYSCALL - execve: Process in container namespace executes curl|wget|bash|sh|python|nc with outbound args
> - auditd:SYSCALL - execution of systemctl or service with enable/start parameters
> - auditd:SYSCALL - execve: Execution of cat, less, grep, journalctl targeting log directories (/var/log/)
> - auditd:SYSCALL - execve: Execution of python, perl, or custom binaries invoking compression libraries
> - auditd:SYSCALL - execve, USER_CMD
> - auditd:SYSCALL - bash/zsh of base64, tar, gzip, or openssl immediately after file write
> - auditd:SYSCALL - execve: Processes executing sendmail/postfix with forged headers
> - auditd:SYSCALL - execve: Execution of tar, gzip, bzip2, xz, zip, or openssl with compression/encryption arguments
> - auditd:SYSCALL - promiscuous mode transitions (ioctl or ifconfig)
> - auditd:SYSCALL - chattr, rm, shred, dd run on recovery directories or partitions
> - auditd:SYSCALL - execve: Execution of curl or wget writing files to /tmp/* followed by chmod or execution
> - auditd:SYSCALL - execve: Execution of downgraded interpreters such as python2 or forced fallback commands
> - auditd:SYSCALL - Command line arguments including SPApplicationsDataType
> - auditd:SYSCALL - Execution of spoofing tools (e.g., hping3, nping, scapy) sending UDP packets to known amplifier ports
> - auditd:SYSCALL - execution of tools like cat, grep, or awk on credential files
> - auditd:SYSCALL - execve of curl, rsync, wget with internal knowledge base or IPs
> - auditd:SYSCALL - execve: Execution of systemctl, loginctl, or systemd-inhibit commands related to sleep/hibernate
> - auditd:SYSCALL - Execution of xev, xdotool, or input activity emulators
> - auditd:SYSCALL - execve: Execution of interpreters creating archive-like outputs without calling tar/gzip
> - auditd:SYSCALL - Execution of insmod, modprobe, or rmmod commands by non-standard users or outside expected timeframes
> - auditd:SYSCALL - execve syscalls for discovery commands (uname, hostname, id, whoami, ps, netstat, mount) with command-line parameter analysis
> - auditd:SYSCALL - execve: Execution of curl, wget, or custom scripts accessing financial endpoints
> - auditd:SYSCALL - execve: Execution of tar, gzip, bzip2, or openssl with output redirection
> - auditd:SYSCALL - execve=/sbin/shutdown or /sbin/reboot
> - auditd:SYSCALL - execve calls modifying HISTFILE or HISTCONTROL via unset/export
> - auditd:SYSCALL - execve calls to /usr/bin/locale or shell execution of $LANG
> - auditd:SYSCALL - execution of systemctl or service with enable/start/modify
> - auditd:SYSCALL - execve: Execution of lsmod, modinfo, or cat /proc/modules
> - auditd:USER_CMD - USER_CMD
> - AWS:CloudTrail - InvokeFunction
> - AWS:CloudTrail - eventName: RunInstances, CreateUser, PutRolePolicy, InvokeCommand
> - AWS:CloudTrail - SSM RunCommand
> - AWS:CloudTrail - GetLogEvents: High frequency log exports from CloudWatch or equivalent services
> - AWS:CloudTrail - command-line execution invoking credential enumeration
> - AWS:CloudTrail - ssm:GetCommandInvocation
> - AWS:CloudTrail - SendCommand, StartSession, ExecuteCommand: Unexpected AWS Systems Manager command execution targeting EC2 instances
> - azure:activity - Intune PowerShell Scripts
> - azure:signinlogs - OperationName=SetDomainAuthentication OR Update-MsolFederatedDomain
> - Command - None
> - docker:api - docker logs access or container inspect commands from non-administrative users
> - docker:daemon - docker exec or docker run with unexpected command/entrypoint
> - docker:events - container exec rm|container stop --force
> - ebpf:syscalls - useradd or /etc/passwd modified inside container
> - EDR:AMSI - None
> - EDR:cli - Command Line Telemetry
> - esxi:hostd - command execution
> - esxi:hostd - /var/log/hostd.log
> - esxi:hostd - modification of config files or shell command execution
> - esxi:hostd - shell access or job registration
> - esxi:hostd - logline inspection
> - esxi:hostd - esxcli network firewall set commands
> - esxi:hostd - event stream
> - esxi:hostd - scp/ssh used to move file across hosts
> - esxi:hostd - None
> - esxi:hostd - esxcli system syslog config set or reload
> - esxi:hostd - command log
> - esxi:hostd - Execution of '/bin/vmx' or modifications to '/etc/rc.local.d/local.sh'
> - esxi:hostd - Command Execution
> - esxi:hostd - remote CLI + vim-cmd logging
> - esxi:hostd - execution + payload hints
> - esxi:shell - esxcli system syslog config set/reload, services.sh restart/stop
> - esxi:shell - snapshot create/copy, esxcli
> - esxi:shell - interactive shell
> - esxi:shell - /var/log/shell.log
> - esxi:shell - invoked remote scripts (esxcli)
> - esxi:shell - base64 or gzip use within shell session
> - esxi:shell - scripts or binaries with misleading names
> - esxi:shell - /var/log/shell.log entries containing "esxcli system clock get"
> - esxi:shell - None
> - esxi:shell - command IN ("esxcli vm process list", "vim-cmd vmsvc/getallvms")
> - esxi:shell - openssl|tar|dd
> - esxi:shell - Execution of cat, tail, grep targeting /var/log/vmkernel.log or /var/log/hostd.log
> - esxi:shell - CLI usage logs
> - esxi:shell - Command execution trace
> - esxi:shell - shell command execution for chmod, chown, or file permission modification on VMFS or system files
> - esxi:shell - esxcli system syslog config set --loghost='' or stopping hostd service
> - esxi:shell - Shell Access/Command Execution
> - esxi:shell - esxcli software vib list
> - esxi:shell - /root/.ash_history
> - esxi:shell - mv, rename, or chmod commands moving VM files into hidden directories
> - esxi:shell - `esxcli software vib install` with `--force` or `--no-sig-check` from shell history or `shell.log`
> - esxi:shell - CLI session activity
> - esxi:shell - esxcli system shutdown or reboot invoked
> - esxi:shell - shell command execution for system discovery (vim-cmd, esxcli, vmware-cmd) targeting VM inventory and host configuration
> - esxi:shell - unset HISTFILE or HISTFILESIZE modifications
> - esxi:syslog - boot logs
> - esxi:vmkernel - /var/log/vmkernel.log
> - esxi:vmkernel - DCUI shell start, BusyBox activity
> - esxi:vmkernel - esxcli system account add
> - esxi:vmkernel - Unexpected restarts of management agents or shell access
> - esxi:vmkernel - esxcli, vim-cmd invocation
> - esxi:vobd - shell session start
> - esxi:vpxd - vCenter Management
> - fs:fsusage - file system activity monitor
> - fs:fsusage - access to BPF devices or interface IOCTLs
> - gcp:audit - None
> - gcp:audit - methodName: setIamPolicy, startInstance, createServiceAccount
> - kubernetes:audit - Shell process (e.g., /bin/sh, /bin/bash) spawned in a container without an interactive session attached (i.e., automation anomaly)
> - kubernetes:audit - process execution involving curl, grep, or awk on secrets
> - linus:syslog - None
> - linux:cli - command logging
> - linux:cli - Shell history logs
> - linux:cli - Terminal Command History
> - linux:cli - /home/*/.bash_history
> - linux:osquery - Command-line includes base64 -d or openssl enc -d
> - linux:osquery - process_events.command_line
> - linux:shell - Manual invocation of software enumeration commands via interactive shell
> - linux:syslog - cron activity
> - linux:syslog - Suspicious script or command execution targeting browser folders
> - linux:syslog - Unusual outbound transfers from CLI tools like base64, gzip, or netcat
> - linux:syslog - sudo chage|grep pam_pwquality|cat /etc/login.defs
> - linux:syslog - sudo execution of ffmpeg/gst-launch/v4l2-ctl by non-standard user
> - linux:syslog - sshd logs
> - linux:syslog - CLI access to 'show running-config', 'show password', or 'cat config.txt'
> - linux:syslog - Sudo or root escalation followed by filesystem mount commands
> - linuxsyslog - nslcd or winbind logs
> - m365:defender - Activity Log: Command Invocation
> - m365:exchange - Cmdlet: Get-GlobalAddressList, Get-Recipient
> - m365:exchange - Get-RoleGroup, Get-DistributionGroup
> - m365:messagetrace - Inbound email triggers execution of mailbox-stored custom form
> - m365:messagetrace - Inbound email matches crafted rule trigger pattern tied to persistence logic
> - m365:messagetrace - Inbound email triggering Outlook to auto-access folder tied to malicious Home Page
> - m365:office - Startup execution includes non-default component
> - m365:office - Execution of unsigned macro from template
> - m365:unified - Automated forwarding or file sync initiated by a logic app
> - m365:unified - Search-Mailbox, Get-MessageTrace, eDiscovery requests
> - m365:unified - Set-Mailbox, New-InboxRule
> - m365:unified - Set-Mailbox, Set-MailboxPolicy, Set-TrustedLocation
> - macos:osquery - Interpreter exec with suspicious arguments as above
> - macos:osquery - launchd + process_events
> - macos:syslog - system.log
> - macos:syslog - /var/log/system.log
> - macos:unifiedlog - dsconfigad or dscl with create or append options for AD-bound users
> - macos:unifiedlog - launchctl unload, kill, or pkill commands affecting daemons or background services
> - macos:unifiedlog - execution of security-agent detection or enumeration commands
> - macos:unifiedlog - log stream --predicate
> - macos:unifiedlog - Execution of chflags hidden or SetFile -a V
> - macos:unifiedlog - log stream
> - macos:unifiedlog - defaults read -g AppleLocale, systemsetup -gettimezone
> - macos:unifiedlog - profiles install -type=configuration
> - macos:unifiedlog - log stream --predicate 'eventMessage contains "loginwindow" or "pfctl"'
> - macos:unifiedlog - exec or sudo usage with NOPASSWD context or echo modifying sudoers
> - macos:unifiedlog - Execution of /usr/bin/security add-trusted-cert or keychain modifications to System.keychain
> - macos:unifiedlog - nohup, disown, or osascript execution patterns
> - macos:unifiedlog - Execution of 'profiles install -type=configuration'
> - macos:unifiedlog - subsystem:com.apple.Terminal
> - macos:unifiedlog - base64 or curl processes chained within short execution window
> - macos:unifiedlog - exec: Invocation of /usr/bin/defaults write or /usr/bin/plutil modifying plist keys
> - macos:unifiedlog - chmod command with arguments including '+s', 'u+s', or numeric values 4000–6777
> - macos:unifiedlog - command includes dscl . delete or sysadminctl --deleteUser
> - macos:unifiedlog - DS daemon log entries
> - macos:unifiedlog - diskutil eraseDisk / asr restore with destructive flags
> - macos:unifiedlog - pfctl -d, socketfilterfw --setglobalstate off, or modifications to com.apple.alf
> - macos:unifiedlog - pwpolicy|PasswordPolicy
> - macos:unifiedlog - Command line contains smbutil view //, mount_smbfs //
> - macos:unifiedlog - log messages related to disk enumeration context or Terminal session
> - macos:unifiedlog - defaults write com.apple.system.logging or logd manipulation
> - macos:unifiedlog - process calling security find-certificate, export, or import
> - macos:unifiedlog - Execution of log show, fs_usage, or cat targeting system.log
> - macos:unifiedlog - execution of launchctl load/unload/start commands
> - macos:unifiedlog - base64 -d or osascript invoked on staged file
> - macos:unifiedlog - diskutil partitionDisk or eraseVolume with partition scheme modifications
> - macos:unifiedlog - grep/cat on files matching credential patterns
> - macos:unifiedlog - diskutil eraseDisk/zeroDisk or asr restore with destructive flags
> - macos:unifiedlog - spctl --master-disable, csrutil disable, or defaults write to disable Gatekeeper
> - macos:unifiedlog - process: at, job runner
> - macos:unifiedlog - Execution of dscl . create with IsHidden=1
> - macos:unifiedlog - log stream --predicate 'processImagePath contains "zip" OR "base64"'
> - macos:unifiedlog - xattr utility execution with -w or -p flags
> - macos:unifiedlog - execution of 'security', 'cat', or 'grep' commands accessing credential storage
> - macos:unifiedlog - launchctl load or boot-time plist registration
> - macos:unifiedlog - dscl -create
> - macos:unifiedlog - kextload execution from Terminal or suspicious paths
> - macos:unifiedlog - xattr -d com.apple.quarantine or similar removal commands
> - macos:unifiedlog - Security framework operations including keychain access, cryptographic operations, and certificate validation
> - macos:unifiedlog - None
> - macos:unifiedlog - Execution of chflags hidden or setfile -a V
> - macos:unifiedlog - process:spawn, process:exec
> - macos:unifiedlog - csrutil disable
> - macos:unifiedlog - log show --predicate 'process == <utility>'
> - macos:unifiedlog - Execution of launchctl with setenv or bootout targeting TCC.db or AppleScript under Finder context
> - macos:unifiedlog - command execution triggered by emond (e.g., shell, curl, python)
> - macos:unifiedlog - Set or unset HIST* variables in shell environment
> - macos:unifiedlog - defaults read -g AppleLocale or systemsetup -gettimezone
> - macos:unifiedlog - launchctl load/unload or plist file modification
> - macos:unifiedlog - dscl . -create
> - macos:unifiedlog - Execution of commands like `ls -l@`, `xattr -l`, or custom tools interacting with resource forks
> - macos:unifiedlog - Execution of osascript, sh, bash, zsh, installer, open
> - MobileEDR:telemetry - Application spawns shell, command interpreter, or command-executing child process with arguments during command-execution phase
> - MobileEDR:telemetry - Application spawns Unix shell process or superuser binary such as sh, su, toybox, toolbox, or shell-like child process with parameters during execution phase
> - networkdevice:cli - CLI command
> - networkdevice:cli - Policy Update
> - networkdevice:cli - ip ssh pubkey-chain
> - networkdevice:cli - erase flash:, erase startup-config, format disk
> - networkdevice:cli - CLI command logs
> - networkdevice:cli - cmd: cmd=show clock detail
> - networkdevice:cli - Execution of commands to load, copy, or replace system images (e.g., 'copy tftp flash', 'boot system')
> - networkdevice:cli - None
> - networkdevice:cli - Execution of commands like 'show running-config', 'copy running-config', or 'export config'
> - networkdevice:cli - Execution of CLI commands altering crypto parameters (e.g., 'crypto key generate rsa modulus 512')
> - networkdevice:cli - format flash:, format disk, reformat commands
> - networkdevice:cli - erase flash:, erase nvram:, format disk
> - networkdevice:cli - command logs
> - networkdevice:cli - command logging
> - networkdevice:cli - Interface commands
> - networkdevice:cli - Execution of privileged commands such as 'copy tftp flash', 'boot system', or 'debug memory'
> - networkdevice:cli - Execution of commands disabling crypto hardware acceleration (e.g., 'no crypto engine enable')
> - networkdevice:cli - shell command
> - networkdevice:cli - Commands like 'no logging' or equivalents that disable session history
> - networkdevice:cli - Execution of commands such as 'copy tftp flash', 'boot system <image>', 'reload'
> - networkdevice:config - PKI export or certificate manipulation commands
> - networkdevice:config - Configuration changes referencing 'boot system tftp' or modification of startup-config pointing to external TFTP servers
> - networkdevice:Firewall - Audit trail or CLI/API access indicating commands like no access-list, delete rule-set, clear config
> - networkdevice:syslog - Command Audit / Configuration Change
> - networkdevice:syslog - eventlog
> - networkdevice:syslog - command_exec
> - networkdevice:syslog - command-exec: CLI commands containing "show clock", "show clock detail", "show timezone" executed by suspicious user/source
> - networkdevice:syslog - cmd='show aaa*' OR 'show running-config | include password|aaa' OR 'show aaa common-criteria policy all'
> - networkdevice:syslog - CLI command audit
> - networkdevice:syslog - system boot logs
> - networkdevice:syslog - exec command='monitor capture'
> - networkdevice:syslog - no logging buffered, no aaa new-model, disable firewall
> - networkdevice:syslog - interactive shell logging
> - networkdevice:syslog - command sequence: erase → format → reload
> - networkdevice:syslog - CLI Command Logging
> - networkdevice:syslog - CLI Command Audit
> - networkdevice:syslog - command audit
> - networkdevice:syslog - Privilege-level command execution
> - networkdevice:syslog - Detected CLI command to export key material
> - networkdevice:syslog - reload command issued
> - networkdevice:syslog - syslog facility LOCAL7 or trap messages
> - saas:PRMetadata - Commit message or branch name contains encoded strings or payload indicators
> - vpxd.log - VM inventory queries and configuration enumeration through vCenter API calls
> - WinEventLog:Microsoft-Office-Alerts - Unexpected DLL or component loaded at Office startup
> - WinEventLog:Microsoft-Office-Alerts - Office application warning or alert on macro execution from template
> - WinEventLog:Microsoft-Office/OutlookAddinMonitor - Outlook loading add-in via unexpected load path or non-default profile context
> - WinEventLog:PowerShell - Get-ADTrust|GetAllTrustRelationships
> - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
> - WinEventLog:PowerShell - Execution of Microsoft script to enumerate custom forms in Outlook mailbox
> - WinEventLog:PowerShell - CommandLine=copy-item or robocopy from UNC path
> - WinEventLog:PowerShell - PowerShell launched from outlook.exe or triggered without user invocation
> - WinEventLog:PowerShell - Execution of PowerShell script to enumerate or remove malicious Home Page folder config
> - WinEventLog:PowerShell - Exchange Cmdlets
> - WinEventLog:PowerShell - CmdletName: Get-Recipient, Get-User
> - WinEventLog:PowerShell - Execution of 'Get-WmiObject Win32_Product' or similar PowerShell cmdlets
> - WinEventLog:PowerShell - Execution of PowerShell without -NoProfile flag
> - WinEventLog:PowerShell - EventCode=4101
> - WinEventLog:Security - EventCode=4103, 4104, 4105, 4106
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0064
