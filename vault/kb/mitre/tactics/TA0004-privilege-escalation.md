---
title: "Privilege Escalation"
mitre_id: "TA0004"
type: "tactic"
stix_id: "x-mitre-tactic--5e29b093-294e-49e9-a803-dab3d73b77dd"
created: "2018-10-17T00:14:20.652Z"
modified: "2025-04-25T14:45:33.853Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/tactics/TA0004"
external_references:
  - source_name: "mitre-attack"
    external_id: "TA0004"
    url: "https://attack.mitre.org/tactics/TA0004"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tactic"
  - "tactic/privilege-escalation"
shortname: "privilege-escalation"
technique_count: 96
techniques:
  - "T1037"
  - "T1037.001"
  - "T1037.002"
  - "T1037.003"
  - "T1037.004"
  - "T1037.005"
  - "T1053"
  - "T1053.002"
  - "T1053.003"
  - "T1053.005"
  - "T1053.006"
  - "T1053.007"
  - "T1055"
  - "T1055.001"
  - "T1055.002"
  - "T1055.003"
  - "T1055.004"
  - "T1055.005"
  - "T1055.008"
  - "T1055.009"
  - "T1055.011"
  - "T1055.012"
  - "T1055.013"
  - "T1055.014"
  - "T1055.015"
  - "T1068"
  - "T1078"
  - "T1078.001"
  - "T1078.002"
  - "T1078.003"
  - "T1078.004"
  - "T1098"
  - "T1098.001"
  - "T1098.002"
  - "T1098.003"
  - "T1098.004"
  - "T1098.005"
  - "T1098.006"
  - "T1098.007"
  - "T1134"
  - "T1134.001"
  - "T1134.002"
  - "T1134.003"
  - "T1134.004"
  - "T1134.005"
  - "T1484"
  - "T1484.001"
  - "T1484.002"
  - "T1543"
  - "T1543.001"
  - "T1543.002"
  - "T1543.003"
  - "T1543.004"
  - "T1543.005"
  - "T1546"
  - "T1546.001"
  - "T1546.002"
  - "T1546.003"
  - "T1546.004"
  - "T1546.005"
  - "T1546.006"
  - "T1546.007"
  - "T1546.008"
  - "T1546.009"
  - "T1546.010"
  - "T1546.011"
  - "T1546.012"
  - "T1546.013"
  - "T1546.014"
  - "T1546.015"
  - "T1546.016"
  - "T1546.017"
  - "T1546.018"
  - "T1547"
  - "T1547.001"
  - "T1547.002"
  - "T1547.003"
  - "T1547.004"
  - "T1547.005"
  - "T1547.006"
  - "T1547.007"
  - "T1547.008"
  - "T1547.009"
  - "T1547.010"
  - "T1547.012"
  - "T1547.013"
  - "T1547.014"
  - "T1547.015"
  - "T1548"
  - "T1548.001"
  - "T1548.002"
  - "T1548.003"
  - "T1548.004"
  - "T1548.005"
  - "T1548.006"
  - "T1611"
---

The adversary is trying to gain higher-level permissions.

Privilege Escalation consists of techniques that adversaries use to gain higher-level permissions on a system or network. Adversaries can often enter and explore a network with unprivileged access but require elevated permissions to follow through on their objectives. Common approaches are to take advantage of system weaknesses, misconfigurations, and vulnerabilities. Examples of elevated access include: 

* SYSTEM/root level
* local administrator
* user account with admin-like access 
* user accounts with access to specific system or perform specific function

These techniques often overlap with Persistence techniques, as OS features that let an adversary persist can execute in an elevated context.  

- [[ws/mitre/tactics/TA0004-privilege-escalation-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1037-boot-or-logon-initialization-scripts|T1037 Boot or Logon Initialization Scripts]]
  - [[kb/mitre/techniques/T1037.001-logon-script-windows|T1037.001 Logon Script (Windows)]]
  - [[kb/mitre/techniques/T1037.002-login-hook|T1037.002 Login Hook]]
  - [[kb/mitre/techniques/T1037.003-network-logon-script|T1037.003 Network Logon Script]]
  - [[kb/mitre/techniques/T1037.004-rc-scripts|T1037.004 RC Scripts]]
  - [[kb/mitre/techniques/T1037.005-startup-items|T1037.005 Startup Items]]
- [[kb/mitre/techniques/T1053-scheduled-task-job|T1053 Scheduled Task/Job]]
  - [[kb/mitre/techniques/T1053.002-at|T1053.002 At]]
  - [[kb/mitre/techniques/T1053.003-cron|T1053.003 Cron]]
  - [[kb/mitre/techniques/T1053.005-scheduled-task|T1053.005 Scheduled Task]]
  - [[kb/mitre/techniques/T1053.006-systemd-timers|T1053.006 Systemd Timers]]
  - [[kb/mitre/techniques/T1053.007-container-orchestration-job|T1053.007 Container Orchestration Job]]
- [[kb/mitre/techniques/T1055-process-injection|T1055 Process Injection]]
  - [[kb/mitre/techniques/T1055.001-dynamic-link-library-injection|T1055.001 Dynamic-link Library Injection]]
  - [[kb/mitre/techniques/T1055.002-portable-executable-injection|T1055.002 Portable Executable Injection]]
  - [[kb/mitre/techniques/T1055.003-thread-execution-hijacking|T1055.003 Thread Execution Hijacking]]
  - [[kb/mitre/techniques/T1055.004-asynchronous-procedure-call|T1055.004 Asynchronous Procedure Call]]
  - [[kb/mitre/techniques/T1055.005-thread-local-storage|T1055.005 Thread Local Storage]]
  - [[kb/mitre/techniques/T1055.008-ptrace-system-calls|T1055.008 Ptrace System Calls]]
  - [[kb/mitre/techniques/T1055.009-proc-memory|T1055.009 Proc Memory]]
  - [[kb/mitre/techniques/T1055.011-extra-window-memory-injection|T1055.011 Extra Window Memory Injection]]
  - [[kb/mitre/techniques/T1055.012-process-hollowing|T1055.012 Process Hollowing]]
  - [[kb/mitre/techniques/T1055.013-process-doppelg-nging|T1055.013 Process Doppelgänging]]
  - [[kb/mitre/techniques/T1055.014-vdso-hijacking|T1055.014 VDSO Hijacking]]
  - [[kb/mitre/techniques/T1055.015-listplanting|T1055.015 ListPlanting]]
- [[kb/mitre/techniques/T1068-exploitation-for-privilege-escalation|T1068 Exploitation for Privilege Escalation]]
- [[kb/mitre/techniques/T1078-valid-accounts|T1078 Valid Accounts]]
  - [[kb/mitre/techniques/T1078.001-default-accounts|T1078.001 Default Accounts]]
  - [[kb/mitre/techniques/T1078.002-domain-accounts|T1078.002 Domain Accounts]]
  - [[kb/mitre/techniques/T1078.003-local-accounts|T1078.003 Local Accounts]]
  - [[kb/mitre/techniques/T1078.004-cloud-accounts|T1078.004 Cloud Accounts]]
- [[kb/mitre/techniques/T1098-account-manipulation|T1098 Account Manipulation]]
  - [[kb/mitre/techniques/T1098.001-additional-cloud-credentials|T1098.001 Additional Cloud Credentials]]
  - [[kb/mitre/techniques/T1098.002-additional-email-delegate-permissions|T1098.002 Additional Email Delegate Permissions]]
  - [[kb/mitre/techniques/T1098.003-additional-cloud-roles|T1098.003 Additional Cloud Roles]]
  - [[kb/mitre/techniques/T1098.004-ssh-authorized-keys|T1098.004 SSH Authorized Keys]]
  - [[kb/mitre/techniques/T1098.005-device-registration|T1098.005 Device Registration]]
  - [[kb/mitre/techniques/T1098.006-additional-container-cluster-roles|T1098.006 Additional Container Cluster Roles]]
  - [[kb/mitre/techniques/T1098.007-additional-local-or-domain-groups|T1098.007 Additional Local or Domain Groups]]
- [[kb/mitre/techniques/T1134-access-token-manipulation|T1134 Access Token Manipulation]]
  - [[kb/mitre/techniques/T1134.001-token-impersonation-theft|T1134.001 Token Impersonation/Theft]]
  - [[kb/mitre/techniques/T1134.002-create-process-with-token|T1134.002 Create Process with Token]]
  - [[kb/mitre/techniques/T1134.003-make-and-impersonate-token|T1134.003 Make and Impersonate Token]]
  - [[kb/mitre/techniques/T1134.004-parent-pid-spoofing|T1134.004 Parent PID Spoofing]]
  - [[kb/mitre/techniques/T1134.005-sid-history-injection|T1134.005 SID-History Injection]]
- [[kb/mitre/techniques/T1484-domain-or-tenant-policy-modification|T1484 Domain or Tenant Policy Modification]]
  - [[kb/mitre/techniques/T1484.001-group-policy-modification|T1484.001 Group Policy Modification]]
  - [[kb/mitre/techniques/T1484.002-trust-modification|T1484.002 Trust Modification]]
- [[kb/mitre/techniques/T1543-create-or-modify-system-process|T1543 Create or Modify System Process]]
  - [[kb/mitre/techniques/T1543.001-launch-agent|T1543.001 Launch Agent]]
  - [[kb/mitre/techniques/T1543.002-systemd-service|T1543.002 Systemd Service]]
  - [[kb/mitre/techniques/T1543.003-windows-service|T1543.003 Windows Service]]
  - [[kb/mitre/techniques/T1543.004-launch-daemon|T1543.004 Launch Daemon]]
  - [[kb/mitre/techniques/T1543.005-container-service|T1543.005 Container Service]]
- [[kb/mitre/techniques/T1546-event-triggered-execution|T1546 Event Triggered Execution]]
  - [[kb/mitre/techniques/T1546.001-change-default-file-association|T1546.001 Change Default File Association]]
  - [[kb/mitre/techniques/T1546.002-screensaver|T1546.002 Screensaver]]
  - [[kb/mitre/techniques/T1546.003-windows-management-instrumentation-event-subscription|T1546.003 Windows Management Instrumentation Event Subscription]]
  - [[kb/mitre/techniques/T1546.004-unix-shell-configuration-modification|T1546.004 Unix Shell Configuration Modification]]
  - [[kb/mitre/techniques/T1546.005-trap|T1546.005 Trap]]
  - [[kb/mitre/techniques/T1546.006-lc_load_dylib-addition|T1546.006 LC_LOAD_DYLIB Addition]]
  - [[kb/mitre/techniques/T1546.007-netsh-helper-dll|T1546.007 Netsh Helper DLL]]
  - [[kb/mitre/techniques/T1546.008-accessibility-features|T1546.008 Accessibility Features]]
  - [[kb/mitre/techniques/T1546.009-appcert-dlls|T1546.009 AppCert DLLs]]
  - [[kb/mitre/techniques/T1546.010-appinit-dlls|T1546.010 AppInit DLLs]]
  - [[kb/mitre/techniques/T1546.011-application-shimming|T1546.011 Application Shimming]]
  - [[kb/mitre/techniques/T1546.012-image-file-execution-options-injection|T1546.012 Image File Execution Options Injection]]
  - [[kb/mitre/techniques/T1546.013-powershell-profile|T1546.013 PowerShell Profile]]
  - [[kb/mitre/techniques/T1546.014-emond|T1546.014 Emond]]
  - [[kb/mitre/techniques/T1546.015-component-object-model-hijacking|T1546.015 Component Object Model Hijacking]]
  - [[kb/mitre/techniques/T1546.016-installer-packages|T1546.016 Installer Packages]]
  - [[kb/mitre/techniques/T1546.017-udev-rules|T1546.017 Udev Rules]]
  - [[kb/mitre/techniques/T1546.018-python-startup-hooks|T1546.018 Python Startup Hooks]]
- [[kb/mitre/techniques/T1547-boot-or-logon-autostart-execution|T1547 Boot or Logon Autostart Execution]]
  - [[kb/mitre/techniques/T1547.001-registry-run-keys-startup-folder|T1547.001 Registry Run Keys / Startup Folder]]
  - [[kb/mitre/techniques/T1547.002-authentication-package|T1547.002 Authentication Package]]
  - [[kb/mitre/techniques/T1547.003-time-providers|T1547.003 Time Providers]]
  - [[kb/mitre/techniques/T1547.004-winlogon-helper-dll|T1547.004 Winlogon Helper DLL]]
  - [[kb/mitre/techniques/T1547.005-security-support-provider|T1547.005 Security Support Provider]]
  - [[kb/mitre/techniques/T1547.006-kernel-modules-and-extensions|T1547.006 Kernel Modules and Extensions]]
  - [[kb/mitre/techniques/T1547.007-re-opened-applications|T1547.007 Re-opened Applications]]
  - [[kb/mitre/techniques/T1547.008-lsass-driver|T1547.008 LSASS Driver]]
  - [[kb/mitre/techniques/T1547.009-shortcut-modification|T1547.009 Shortcut Modification]]
  - [[kb/mitre/techniques/T1547.010-port-monitors|T1547.010 Port Monitors]]
  - [[kb/mitre/techniques/T1547.012-print-processors|T1547.012 Print Processors]]
  - [[kb/mitre/techniques/T1547.013-xdg-autostart-entries|T1547.013 XDG Autostart Entries]]
  - [[kb/mitre/techniques/T1547.014-active-setup|T1547.014 Active Setup]]
  - [[kb/mitre/techniques/T1547.015-login-items|T1547.015 Login Items]]
- [[kb/mitre/techniques/T1548-abuse-elevation-control-mechanism|T1548 Abuse Elevation Control Mechanism]]
  - [[kb/mitre/techniques/T1548.001-setuid-and-setgid|T1548.001 Setuid and Setgid]]
  - [[kb/mitre/techniques/T1548.002-bypass-user-account-control|T1548.002 Bypass User Account Control]]
  - [[kb/mitre/techniques/T1548.003-sudo-and-sudo-caching|T1548.003 Sudo and Sudo Caching]]
  - [[kb/mitre/techniques/T1548.004-elevated-execution-with-prompt|T1548.004 Elevated Execution with Prompt]]
  - [[kb/mitre/techniques/T1548.005-temporary-elevated-cloud-access|T1548.005 Temporary Elevated Cloud Access]]
  - [[kb/mitre/techniques/T1548.006-tcc-manipulation|T1548.006 TCC Manipulation]]
- [[kb/mitre/techniques/T1611-escape-to-host|T1611 Escape to Host]]

## References

None.
