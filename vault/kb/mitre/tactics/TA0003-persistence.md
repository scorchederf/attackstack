---
title: "Persistence"
mitre_id: "TA0003"
type: "tactic"
stix_id: "x-mitre-tactic--5bc1d813-693e-4823-9961-abf9af4b0e92"
created: "2018-10-17T00:14:20.652Z"
modified: "2025-04-25T14:45:33.492Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/tactics/TA0003"
external_references:
  - source_name: "mitre-attack"
    external_id: "TA0003"
    url: "https://attack.mitre.org/tactics/TA0003"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tactic"
  - "tactic/persistence"
shortname: "persistence"
technique_count: 113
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
  - "T1112"
  - "T1133"
  - "T1136"
  - "T1136.001"
  - "T1136.002"
  - "T1136.003"
  - "T1137"
  - "T1137.001"
  - "T1137.002"
  - "T1137.003"
  - "T1137.004"
  - "T1137.005"
  - "T1137.006"
  - "T1176"
  - "T1176.001"
  - "T1176.002"
  - "T1197"
  - "T1205"
  - "T1205.001"
  - "T1205.002"
  - "T1505"
  - "T1505.001"
  - "T1505.002"
  - "T1505.003"
  - "T1505.004"
  - "T1505.005"
  - "T1505.006"
  - "T1525"
  - "T1542"
  - "T1542.001"
  - "T1542.002"
  - "T1542.003"
  - "T1542.004"
  - "T1542.005"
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
  - "T1554"
  - "T1556"
  - "T1556.001"
  - "T1556.002"
  - "T1556.003"
  - "T1556.004"
  - "T1556.005"
  - "T1556.006"
  - "T1556.007"
  - "T1556.008"
  - "T1556.009"
  - "T1653"
  - "T1668"
  - "T1671"
---

The adversary is trying to maintain their foothold.

Persistence consists of techniques that adversaries use to keep access to systems across restarts, changed credentials, and other interruptions that could cut off their access. Techniques used for persistence include any access, action, or configuration changes that let them maintain their foothold on systems, such as replacing or hijacking legitimate code or adding startup code. 

- ![[ws/mitre/tactics/TA0003-persistence-note|Note]]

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
- [[kb/mitre/techniques/T1112-modify-registry|T1112 Modify Registry]]
- [[kb/mitre/techniques/T1133-external-remote-services|T1133 External Remote Services]]
- [[kb/mitre/techniques/T1136-create-account|T1136 Create Account]]
  - [[kb/mitre/techniques/T1136.001-local-account|T1136.001 Local Account]]
  - [[kb/mitre/techniques/T1136.002-domain-account|T1136.002 Domain Account]]
  - [[kb/mitre/techniques/T1136.003-cloud-account|T1136.003 Cloud Account]]
- [[kb/mitre/techniques/T1137-office-application-startup|T1137 Office Application Startup]]
  - [[kb/mitre/techniques/T1137.001-office-template-macros|T1137.001 Office Template Macros]]
  - [[kb/mitre/techniques/T1137.002-office-test|T1137.002 Office Test]]
  - [[kb/mitre/techniques/T1137.003-outlook-forms|T1137.003 Outlook Forms]]
  - [[kb/mitre/techniques/T1137.004-outlook-home-page|T1137.004 Outlook Home Page]]
  - [[kb/mitre/techniques/T1137.005-outlook-rules|T1137.005 Outlook Rules]]
  - [[kb/mitre/techniques/T1137.006-add-ins|T1137.006 Add-ins]]
- [[kb/mitre/techniques/T1176-software-extensions|T1176 Software Extensions]]
  - [[kb/mitre/techniques/T1176.001-browser-extensions|T1176.001 Browser Extensions]]
  - [[kb/mitre/techniques/T1176.002-ide-extensions|T1176.002 IDE Extensions]]
- [[kb/mitre/techniques/T1197-bits-jobs|T1197 BITS Jobs]]
- [[kb/mitre/techniques/T1205-traffic-signaling|T1205 Traffic Signaling]]
  - [[kb/mitre/techniques/T1205.001-port-knocking|T1205.001 Port Knocking]]
  - [[kb/mitre/techniques/T1205.002-socket-filters|T1205.002 Socket Filters]]
- [[kb/mitre/techniques/T1505-server-software-component|T1505 Server Software Component]]
  - [[kb/mitre/techniques/T1505.001-sql-stored-procedures|T1505.001 SQL Stored Procedures]]
  - [[kb/mitre/techniques/T1505.002-transport-agent|T1505.002 Transport Agent]]
  - [[kb/mitre/techniques/T1505.003-web-shell|T1505.003 Web Shell]]
  - [[kb/mitre/techniques/T1505.004-iis-components|T1505.004 IIS Components]]
  - [[kb/mitre/techniques/T1505.005-terminal-services-dll|T1505.005 Terminal Services DLL]]
  - [[kb/mitre/techniques/T1505.006-vsphere-installation-bundles|T1505.006 vSphere Installation Bundles]]
- [[kb/mitre/techniques/T1525-implant-internal-image|T1525 Implant Internal Image]]
- [[kb/mitre/techniques/T1542-pre-os-boot|T1542 Pre-OS Boot]]
  - [[kb/mitre/techniques/T1542.001-system-firmware|T1542.001 System Firmware]]
  - [[kb/mitre/techniques/T1542.002-component-firmware|T1542.002 Component Firmware]]
  - [[kb/mitre/techniques/T1542.003-bootkit|T1542.003 Bootkit]]
  - [[kb/mitre/techniques/T1542.004-rommonkit|T1542.004 ROMMONkit]]
  - [[kb/mitre/techniques/T1542.005-tftp-boot|T1542.005 TFTP Boot]]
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
- [[kb/mitre/techniques/T1554-compromise-host-software-binary|T1554 Compromise Host Software Binary]]
- [[kb/mitre/techniques/T1556-modify-authentication-process|T1556 Modify Authentication Process]]
  - [[kb/mitre/techniques/T1556.001-domain-controller-authentication|T1556.001 Domain Controller Authentication]]
  - [[kb/mitre/techniques/T1556.002-password-filter-dll|T1556.002 Password Filter DLL]]
  - [[kb/mitre/techniques/T1556.003-pluggable-authentication-modules|T1556.003 Pluggable Authentication Modules]]
  - [[kb/mitre/techniques/T1556.004-network-device-authentication|T1556.004 Network Device Authentication]]
  - [[kb/mitre/techniques/T1556.005-reversible-encryption|T1556.005 Reversible Encryption]]
  - [[kb/mitre/techniques/T1556.006-multi-factor-authentication|T1556.006 Multi-Factor Authentication]]
  - [[kb/mitre/techniques/T1556.007-hybrid-identity|T1556.007 Hybrid Identity]]
  - [[kb/mitre/techniques/T1556.008-network-provider-dll|T1556.008 Network Provider DLL]]
  - [[kb/mitre/techniques/T1556.009-conditional-access-policies|T1556.009 Conditional Access Policies]]
- [[kb/mitre/techniques/T1653-power-settings|T1653 Power Settings]]
- [[kb/mitre/techniques/T1668-exclusive-control|T1668 Exclusive Control]]
- [[kb/mitre/techniques/T1671-cloud-application-integration|T1671 Cloud Application Integration]]

## References

None.
