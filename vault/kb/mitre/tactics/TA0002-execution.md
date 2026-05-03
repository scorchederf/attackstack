---
title: "Execution"
mitre_id: "TA0002"
type: "tactic"
stix_id: "x-mitre-tactic--4ca45d45-df4d-4613-8980-bac22d278fa5"
created: "2018-10-17T00:14:20.652Z"
modified: "2025-04-25T14:45:32.769Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/tactics/TA0002"
external_references:
  - source_name: "mitre-attack"
    external_id: "TA0002"
    url: "https://attack.mitre.org/tactics/TA0002"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tactic"
  - "tactic/execution"
shortname: "execution"
technique_count: 64
techniques:
  - "T1047"
  - "T1053"
  - "T1053.002"
  - "T1053.003"
  - "T1053.005"
  - "T1053.006"
  - "T1053.007"
  - "T1059"
  - "T1059.001"
  - "T1059.002"
  - "T1059.003"
  - "T1059.004"
  - "T1059.005"
  - "T1059.006"
  - "T1059.007"
  - "T1059.008"
  - "T1059.009"
  - "T1059.010"
  - "T1059.011"
  - "T1059.012"
  - "T1059.013"
  - "T1072"
  - "T1106"
  - "T1127"
  - "T1127.001"
  - "T1127.002"
  - "T1127.003"
  - "T1129"
  - "T1197"
  - "T1203"
  - "T1204"
  - "T1204.001"
  - "T1204.002"
  - "T1204.003"
  - "T1204.004"
  - "T1204.005"
  - "T1559"
  - "T1559.001"
  - "T1559.002"
  - "T1559.003"
  - "T1569"
  - "T1569.001"
  - "T1569.002"
  - "T1569.003"
  - "T1574"
  - "T1574.001"
  - "T1574.004"
  - "T1574.005"
  - "T1574.006"
  - "T1574.007"
  - "T1574.008"
  - "T1574.009"
  - "T1574.010"
  - "T1574.011"
  - "T1574.012"
  - "T1574.013"
  - "T1574.014"
  - "T1609"
  - "T1610"
  - "T1648"
  - "T1651"
  - "T1674"
  - "T1675"
  - "T1677"
---

The adversary is trying to run malicious code.

Execution consists of techniques that result in adversary-controlled code running on a local or remote system. Techniques that run malicious code are often paired with techniques from all other tactics to achieve broader goals, like exploring a network or stealing data. For example, an adversary might use a remote access tool to run a PowerShell script that does Remote System Discovery. 

- [[ws/mitre/tactics/TA0002-execution-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1047-windows-management-instrumentation|T1047 Windows Management Instrumentation]]
- [[kb/mitre/techniques/T1053-scheduled-task-job|T1053 Scheduled Task/Job]]
  - [[kb/mitre/techniques/T1053.002-at|T1053.002 At]]
  - [[kb/mitre/techniques/T1053.003-cron|T1053.003 Cron]]
  - [[kb/mitre/techniques/T1053.005-scheduled-task|T1053.005 Scheduled Task]]
  - [[kb/mitre/techniques/T1053.006-systemd-timers|T1053.006 Systemd Timers]]
  - [[kb/mitre/techniques/T1053.007-container-orchestration-job|T1053.007 Container Orchestration Job]]
- [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|T1059 Command and Scripting Interpreter]]
  - [[kb/mitre/techniques/T1059.001-powershell|T1059.001 PowerShell]]
  - [[kb/mitre/techniques/T1059.002-applescript|T1059.002 AppleScript]]
  - [[kb/mitre/techniques/T1059.003-windows-command-shell|T1059.003 Windows Command Shell]]
  - [[kb/mitre/techniques/T1059.004-unix-shell|T1059.004 Unix Shell]]
  - [[kb/mitre/techniques/T1059.005-visual-basic|T1059.005 Visual Basic]]
  - [[kb/mitre/techniques/T1059.006-python|T1059.006 Python]]
  - [[kb/mitre/techniques/T1059.007-javascript|T1059.007 JavaScript]]
  - [[kb/mitre/techniques/T1059.008-network-device-cli|T1059.008 Network Device CLI]]
  - [[kb/mitre/techniques/T1059.009-cloud-api|T1059.009 Cloud API]]
  - [[kb/mitre/techniques/T1059.010-autohotkey-autoit|T1059.010 AutoHotKey & AutoIT]]
  - [[kb/mitre/techniques/T1059.011-lua|T1059.011 Lua]]
  - [[kb/mitre/techniques/T1059.012-hypervisor-cli|T1059.012 Hypervisor CLI]]
  - [[kb/mitre/techniques/T1059.013-container-cli-api|T1059.013 Container CLI/API]]
- [[kb/mitre/techniques/T1072-software-deployment-tools|T1072 Software Deployment Tools]]
- [[kb/mitre/techniques/T1106-native-api|T1106 Native API]]
- [[kb/mitre/techniques/T1127-trusted-developer-utilities-proxy-execution|T1127 Trusted Developer Utilities Proxy Execution]]
  - [[kb/mitre/techniques/T1127.001-msbuild|T1127.001 MSBuild]]
  - [[kb/mitre/techniques/T1127.002-clickonce|T1127.002 ClickOnce]]
  - [[kb/mitre/techniques/T1127.003-jamplus|T1127.003 JamPlus]]
- [[kb/mitre/techniques/T1129-shared-modules|T1129 Shared Modules]]
- [[kb/mitre/techniques/T1197-bits-jobs|T1197 BITS Jobs]]
- [[kb/mitre/techniques/T1203-exploitation-for-client-execution|T1203 Exploitation for Client Execution]]
- [[kb/mitre/techniques/T1204-user-execution|T1204 User Execution]]
  - [[kb/mitre/techniques/T1204.001-malicious-link|T1204.001 Malicious Link]]
  - [[kb/mitre/techniques/T1204.002-malicious-file|T1204.002 Malicious File]]
  - [[kb/mitre/techniques/T1204.003-malicious-image|T1204.003 Malicious Image]]
  - [[kb/mitre/techniques/T1204.004-malicious-copy-and-paste|T1204.004 Malicious Copy and Paste]]
  - [[kb/mitre/techniques/T1204.005-malicious-library|T1204.005 Malicious Library]]
- [[kb/mitre/techniques/T1559-inter-process-communication|T1559 Inter-Process Communication]]
  - [[kb/mitre/techniques/T1559.001-component-object-model|T1559.001 Component Object Model]]
  - [[kb/mitre/techniques/T1559.002-dynamic-data-exchange|T1559.002 Dynamic Data Exchange]]
  - [[kb/mitre/techniques/T1559.003-xpc-services|T1559.003 XPC Services]]
- [[kb/mitre/techniques/T1569-system-services|T1569 System Services]]
  - [[kb/mitre/techniques/T1569.001-launchctl|T1569.001 Launchctl]]
  - [[kb/mitre/techniques/T1569.002-service-execution|T1569.002 Service Execution]]
  - [[kb/mitre/techniques/T1569.003-systemctl|T1569.003 Systemctl]]
- [[kb/mitre/techniques/T1574-hijack-execution-flow|T1574 Hijack Execution Flow]]
  - [[kb/mitre/techniques/T1574.001-dll|T1574.001 DLL]]
  - [[kb/mitre/techniques/T1574.004-dylib-hijacking|T1574.004 Dylib Hijacking]]
  - [[kb/mitre/techniques/T1574.005-executable-installer-file-permissions-weakness|T1574.005 Executable Installer File Permissions Weakness]]
  - [[kb/mitre/techniques/T1574.006-dynamic-linker-hijacking|T1574.006 Dynamic Linker Hijacking]]
  - [[kb/mitre/techniques/T1574.007-path-interception-by-path-environment-variable|T1574.007 Path Interception by PATH Environment Variable]]
  - [[kb/mitre/techniques/T1574.008-path-interception-by-search-order-hijacking|T1574.008 Path Interception by Search Order Hijacking]]
  - [[kb/mitre/techniques/T1574.009-path-interception-by-unquoted-path|T1574.009 Path Interception by Unquoted Path]]
  - [[kb/mitre/techniques/T1574.010-services-file-permissions-weakness|T1574.010 Services File Permissions Weakness]]
  - [[kb/mitre/techniques/T1574.011-services-registry-permissions-weakness|T1574.011 Services Registry Permissions Weakness]]
  - [[kb/mitre/techniques/T1574.012-cor_profiler|T1574.012 COR_PROFILER]]
  - [[kb/mitre/techniques/T1574.013-kernelcallbacktable|T1574.013 KernelCallbackTable]]
  - [[kb/mitre/techniques/T1574.014-appdomainmanager|T1574.014 AppDomainManager]]
- [[kb/mitre/techniques/T1609-container-administration-command|T1609 Container Administration Command]]
- [[kb/mitre/techniques/T1610-deploy-container|T1610 Deploy Container]]
- [[kb/mitre/techniques/T1648-serverless-execution|T1648 Serverless Execution]]
- [[kb/mitre/techniques/T1651-cloud-administration-command|T1651 Cloud Administration Command]]
- [[kb/mitre/techniques/T1674-input-injection|T1674 Input Injection]]
- [[kb/mitre/techniques/T1675-esxi-administration-command|T1675 ESXi Administration Command]]
- [[kb/mitre/techniques/T1677-poisoned-pipeline-execution|T1677 Poisoned Pipeline Execution]]

## References

None.
