---
aliases:
  - "DC0018"
  - "Host Status"
canonical_id: "mitre:data_component:DC0018"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0018"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0018"
generated: true
generated_at: "2026-05-04T08:12:46.337127+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0018-host-status.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.272Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0018"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "no logging host, no aaa new-model, no snmp-server, commit"
    name: "networkdevice:syslog"
  -
    channel: "ACCESS_FINE_LOCATION|NEARBY_DEVICES|BLUETOOTH_SCAN used in close proximity to network-context queries"
    name: "android:appops"
  -
    channel: "SafetyNet attestation with CTSProfileMatch=false or BasicIntegrity=false"
    name: "AndroidAttestation:SafetyNet"
  -
    channel: "Verified Boot or dm-verity reports partition hash mismatch, non-green boot state, or integrity failure"
    name: "AndroidAttestation:VerifiedBoot"
  -
    channel: "Crash or abnormal restart of privileged system services (for example, system_server, mediaserver, installd) followed shortly by new privileged process activity or binder connections from a single app UID"
    name: "AndroidLogs:Crash"
  -
    channel: "Application or system process crash/restart patterns temporally associated with remote service communications"
    name: "AndroidLogs:Crash"
  -
    channel: "firmware_update, kexec_load"
    name: "auditd:SYSCALL"
  -
    channel: "Autoscaling, memory/cpu alarms, or instance unhealthiness"
    name: "AWS:CloudMetrics"
  -
    channel: "Sustained spike in CPU usage on EC2 instance with web service role"
    name: "AWS:CloudWatch"
  -
    channel: "StatusCheckFailed or StatusCheckFailed_System for burstable instances (t2/t3)"
    name: "AWS:CloudWatch"
  -
    channel: "Sustained EC2 CPU usage above normal baseline"
    name: "AWS:CloudWatch"
  -
    channel: "NetworkOut spike beyond baseline"
    name: "AWS:CloudWatch"
  -
    channel: "Sudden spike in network output without a corresponding inbound request ratio"
    name: "AWS:CloudWatch"
  -
    channel: "Unusual CPU burst or metric anomalies"
    name: "AWS:CloudWatch"
  -
    channel: "Powering off or restarting host"
    name: "esxi:hostd"
  -
    channel: "Device risk, compliance, or security posture changes after trusted host pairing or developer-state transition"
    name: "iOS:MDMLog"
  -
    channel: "code signature validation failure / exec of invalidly-signed payload from sandboxed app"
    name: "iOS:unifiedlog"
  -
    channel: "Application crash logs, watchdog terminations, or abnormal execution events associated with service communication"
    name: "iOS:unifiedlog"
  -
    channel: "Secure Boot failure, firmware version change"
    name: "journald:boot"
  -
    channel: "CrashLoopBackOff, OOMKilled, container restart count exceeds threshold"
    name: "kubernetes:events"
  -
    channel: "Sustained high /proc/[pid]/stat usage"
    name: "linux:procfs"
  -
    channel: "Out of memory killer invoked or kernel panic entries"
    name: "linux:syslog"
  -
    channel: "Service stop or disable messages for security tools not reflected in SIEM alerts"
    name: "linux:syslog"
  -
    channel: "system is powering down"
    name: "linux:syslog"
  -
    channel: "interface_details "
    name: "macos:osquery"
  -
    channel: "Hardware UUID or device list drift"
    name: "macos:syslog"
  -
    channel: "Web service process (e.g., httpd) entering crash loop or consuming excessive CPU"
    name: "macos:unifiedlog"
  -
    channel: "Spike in CPU or memory use from non-user-initiated processes"
    name: "macos:unifiedlog"
  -
    channel: "Termination or disabling of XProtect, Gatekeeper, or third-party AV daemons"
    name: "macos:unifiedlog"
  -
    channel: "network stack resource exhaustion, tcp_accept queue overflow, repeated resets"
    name: "macos:unifiedlog"
  -
    channel: "EFI firmware integrity check failed"
    name: "macos:unifiedlog"
  -
    channel: "System Integrity Protection (SIP) state reported as disabled"
    name: "macos:unifiedlog"
  -
    channel: "System shutdown or reboot requested"
    name: "macos:unifiedlog"
  -
    channel: "jailbreak/root compromise indicators or integrity attestation failures enabling process visibility"
    name: "MDM:DeviceIntegrity"
  -
    channel: "System reboot scheduled or performed"
    name: "networkdevice:syslog"
  -
    channel: "TCP: possible SYN flood or backlog limit exceeded"
    name: "NSM:Flow"
  -
    channel: "Samsung Knox attestation shows attestation_state=COMPROMISED or warranty bit set"
    name: "OEMAttestation:Knox"
  -
    channel: "Container CPU/Memory usage exceeding threshold"
    name: "prometheus:metrics"
  -
    channel: "Outbound network saturation with minimal process activity"
    name: "sar:network"
  -
    channel: "None"
    name: "Sensor Health"
  -
    channel: "Sustained CPU/memory exhaustion by service process (e.g., w3wp.exe)"
    name: "Windows:perfmon"
  -
    channel: "High sustained CPU usage by a single process"
    name: "Windows:perfmon"
  -
    channel: "Sudden spike in outbound throughput without corresponding inbound traffic"
    name: "Windows:perfmon"
  -
    channel: "Sudden spikes in CPU/Memory usage linked to specific application processes"
    name: "Windows:perfmon"
  -
    channel: "Connection queue overflow or failure to allocate TCP state object"
    name: "WinEventLog:Microsoft-Windows-TCPIP"
  -
    channel: "EventCode=1166, 7045"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=1074"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=6006"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=16"
    name: "WinEventLog:Sysmon"
  -
    channel: "System shutdowns due to bugcheck (Event ID 1001) or watchdog timer expirations"
    name: "WinEventLog:System"
mitre_mitigations: []
mitre_modified: "2026-04-20T18:17:23.974Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--85a533a4-5fa4-4dba-b45d-f0717bedd6e6"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0018"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0214"
  - "mitre:analytic:AN0489"
  - "mitre:analytic:AN0491"
  - "mitre:analytic:AN0492"
  - "mitre:analytic:AN0584"
  - "mitre:analytic:AN0585"
  - "mitre:analytic:AN0586"
  - "mitre:analytic:AN0587"
  - "mitre:analytic:AN0588"
  - "mitre:analytic:AN0667"
  - "mitre:analytic:AN0741"
  - "mitre:analytic:AN0742"
  - "mitre:analytic:AN0744"
  - "mitre:analytic:AN0745"
  - "mitre:analytic:AN0869"
  - "mitre:analytic:AN0870"
  - "mitre:analytic:AN0972"
  - "mitre:analytic:AN1012"
  - "mitre:analytic:AN1013"
  - "mitre:analytic:AN1014"
  - "mitre:analytic:AN1035"
  - "mitre:analytic:AN1036"
  - "mitre:analytic:AN1037"
  - "mitre:analytic:AN1140"
  - "mitre:analytic:AN1141"
  - "mitre:analytic:AN1143"
  - "mitre:analytic:AN1165"
  - "mitre:analytic:AN1168"
  - "mitre:analytic:AN1374"
  - "mitre:analytic:AN1474"
  - "mitre:analytic:AN1493"
  - "mitre:analytic:AN1538"
  - "mitre:analytic:AN1539"
  - "mitre:analytic:AN1540"
  - "mitre:analytic:AN1541"
  - "mitre:analytic:AN1542"
  - "mitre:data_component:DC0018"
related_mitre_ids:
  - "DC0018"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T08:12:44.163959+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0018"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Host Status"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.1"
ws_path: "ws/mitre/data-components/DC0018-host-status.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Logging, messaging, and other artifacts that highlight the health and operational state of host-based security sensors, such as Endpoint Detection and Response (EDR) agents, antivirus software, logging services, and system monitoring tools. Monitoring sensor health is essential for detecting misconfigurations, sensor failures, tampering, or deliberate security control evasion by adversaries.
>
> *Data Collection Measures:*
>
> - Windows Event Logs:
>     - Event ID 1074 (System Shutdown): Detects unexpected system reboots/shutdowns.
>     - Event ID 6006 (Event Log Stopped): Logs when Windows event logging is stopped.
>     - Event ID 16 (Sysmon): Detects configuration state changes that may indicate log tampering.
>     - Event ID 12 (Windows Defender Status Change) – Detects changes in Windows Defender state.
> - Linux/macOS Monitoring:
>     - `/var/log/syslog`, `/var/log/auth.log`, `/var/log/kern.log`
>     - Journald (journalctl) for kernel and system alerts.
> - Endpoint Detection and Response (EDR) Tools:
>     - Monitor agent health status, detect sensor tampering, and alert on missing telemetry.
> - Mobile Threat Intelligence Logs:
>     - Samsung Knox, SafetyNet, iOS Secure Enclave provide sensor health status for mobile endpoints.

![[ws/mitre/data-components/DC0018-host-status]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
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
>   - [[kb/mitre/analytics/AN0489-analytic-0489|AN0489 - High-frequency, repetitive service requests (e.g., HTTP, TLS renegotiation) originating from a single or small set of source IPs targeting endpoint web services or application p...]]
>     - Log Sources
>       - WinEventLog:Application - Unexpected spikes in request volume, application-level errors, or thread pool exhaustion in web or API logs
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - Windows:perfmon - Sustained CPU/memory exhaustion by service process (e.g., w3wp.exe)
>     - Mutable Elements
>       - TimeWindow - Defines burst threshold (e.g., 1 min, 5 min) for connection spikes
>       - TargetServicePort - Specific ports/services likely to be abused (e.g., 80, 443, 8080)
>       - CPUThreshold - Level of sustained CPU usage considered anomalous for a given service
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0491-analytic-0491|AN0491 - Flood of incoming TLS or HTTP(S) connections to macOS-hosted services (e.g., MAMP, Apache), causing high CPU usage and system unresponsiveness.]]
>     - Log Sources
>       - macos:unifiedlog - Web service process (e.g., httpd) entering crash loop or consuming excessive CPU
>       - macos:unifiedlog - Rapid incoming TLS handshakes or HTTP requests in quick succession
>     - Mutable Elements
>       - TLSHandshakeRate - Number of renegotiations per minute considered suspicious
>       - ServiceCrashFrequency - Threshold of crashes before alerting on instability
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0492-analytic-0492|AN0492 - Automated or scripted HTTP/TLS flooding from one VM or cloud instance against another service, exploiting compute-based billing or exhaustion of service infrastructure.]]
>     - Log Sources
>       - AWS:CloudTrail - AuthorizeSecurityGroupIngress
>       - AWS:VPCFlowLogs - Unusual volume of inbound packets from single source across short time interval
>       - AWS:CloudWatch - Sustained spike in CPU usage on EC2 instance with web service role
>     - Mutable Elements
>       - VPCFlowBurstRate - Threshold for traffic burst on target service port
>       - EC2CPUThreshold - Compute saturation level for alerting (e.g., >90% for 3 minutes)
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0051-firewall-rule-modification|Firewall Rule Modification]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0586-analytic-0586|AN0586 - Adversary launches high-entropy process or malformed app bundle causing repeated application crashes and system slowdowns.]]
>     - Log Sources
>       - macos:unifiedlog - Repeated process crashes logged by CrashReporter or system instability logs in com.apple.console
>       - macos:unifiedlog - Spike in CPU or memory use from non-user-initiated processes
>     - Mutable Elements
>       - CrashCountThreshold - Number of app crashes within monitoring window
>       - PayloadEntropyThreshold - Used for high-entropy binaries often observed in DoS malware samples
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0587-analytic-0587|AN0587 - Instance enters degraded/unhealthy state due to abnormal process load or memory exhaustion, often caused by automation or script-based attacks.]]
>     - Log Sources
>       - AWS:CloudWatch - StatusCheckFailed or StatusCheckFailed_System for burstable instances (t2/t3)
>       - AWS:CloudTrail - StartInstances
>       - VPCFlowLogs:All - High volume internal traffic with low entropy indicating looped or malicious DoS script
>     - Mutable Elements
>       - InstanceType - Burstable vs compute-optimized instances impact DoS effect
>       - FailureThreshold - How many consecutive StatusCheckFailed events to consider critical
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0080-instance-start|Instance Start]]
>   - [[kb/mitre/analytics/AN0588-analytic-0588|AN0588 - Container orchestrator logs show crashlooping pods, repeated resource exhaustion, or malicious binaries with infinite loops consuming systemd/cgroup limits.]]
>     - Log Sources
>       - kubernetes:events - CrashLoopBackOff, OOMKilled, container restart count exceeds threshold
>       - docker:events - Container exited with non-zero code repeatedly in short period
>     - Mutable Elements
>       - RestartCountThreshold - Number of container restarts within a time window
>       - ContainerImageEntropy - Payload entropy of container image as an anomaly factor
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0667-analytic-0667|AN0667 - Correlates registry modifications to EventLog or WMI Autologger keys, suspicious use of Set-EtwTraceProvider, and Sysmon configuration changes. Defender sees interruption or red...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=16
>       - WinEventLog:Security - EventCode=4657
>     - Mutable Elements
>       - MonitoredETWProviders - List of ETW providers to baseline and monitor for unexpected removal.
>       - AuthorizedConfigChanges - Whitelist of expected admin actions modifying Sysmon or ETW configurations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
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
>   - [[kb/mitre/analytics/AN0744-analytic-0744|AN0744 - Sudden spikes in cloud VM CPU usage with outbound traffic to mining pools and unauthorized instance creation.]]
>     - Log Sources
>       - AWS:CloudTrail - RunInstances
>       - AWS:CloudWatch - Sustained EC2 CPU usage above normal baseline
>       - AWS:VPCFlowLogs - Outbound flow logs to known mining pools
>     - Mutable Elements
>       - CPUUtilizationThreshold - CloudWatch alarm trigger for sustained CPU
>       - UnusualRegionList - Instances launched in unexpected regions
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0080-instance-start|Instance Start]]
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
>   - [[kb/mitre/analytics/AN0972-analytic-0972|AN0972 - VM or cloud instance generating anomalously high network egress targeting same destination IP or service, especially using stateless protocols.]]
>     - Log Sources
>       - AWS:VPCFlowLogs - source instance sends large volume of traffic in short window
>       - AWS:CloudWatch - NetworkOut spike beyond baseline
>     - Mutable Elements
>       - InstanceTrafficThreshold - Alert when egress exceeds normal usage by X%.
>       - ProtocolType - Prioritize alerts on stateless protocols such as UDP and ICMP.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1140-analytic-1140|AN1140 - Outbound spoofed traffic to known amplification protocols (e.g., DNS, NTP, Memcached) combined with abnormal network traffic volume targeting remote reflectors, resulting in dis...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - Windows:perfmon - Sudden spike in outbound throughput without corresponding inbound traffic
>     - Mutable Elements
>       - TimeWindow - Interval for measuring sudden outbound spike or volume pattern
>       - AmplificationProtocolPorts - List of known ports used for reflection amplification (e.g., 53/DNS, 123/NTP, 11211/Memcached)
>       - PacketToByteRatio - Heuristic threshold where the response volume far outweighs the request volume
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1143-analytic-1143|AN1143 - Cloud-hosted VM or container generates spoofed UDP requests to third-party services on known amplifier ports, with high outbound-to-inbound traffic ratios in VPC Flow Logs]]
>     - Log Sources
>       - AWS:CloudTrail - Create egress rule allowing UDP to port 53, 123, 11211
>       - AWS:VPCFlowLogs - Large outbound UDP traffic to multiple public reflector IPs
>       - AWS:CloudWatch - Sudden spike in network output without a corresponding inbound request ratio
>     - Mutable Elements
>       - EgressRulePorts - Cloud security group rules permitting UDP to reflector protocols
>       - OutboundToInboundRatio - Ratio threshold to flag traffic as potential reflection behavior
>       - VMInstanceTagContext - Cloud metadata that can help scope anomalous behavior to development, testing, or external-facing services
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0051-firewall-rule-modification|Firewall Rule Modification]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1168-analytic-1168|AN1168 - Automated abuse of cloud-hosted applications (e.g., web apps, REST endpoints, internal APIs) causing compute exhaustion, high 5xx error rates, or frequent autoscaling triggers l...]]
>     - Log Sources
>       - AWS:CloudWatch - Elevated 5xx response rates in application logs or gateway layer
>       - AWS:CloudTrail - InvokeFunction
>       - AWS:CloudMetrics - Autoscaling, memory/cpu alarms, or instance unhealthiness
>     - Mutable Elements
>       - HTTP5xxRateThreshold - Ratio of 5xx error codes over requests indicating resource exhaustion.
>       - FunctionInvocationRate - Spike in lambda/API gateway executions indicating scripted behavior.
>       - AutoscaleEventCount - Triggers linked to app DoS where legitimate scaling is mimicked.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0070-cloud-service-metadata|Cloud Service Metadata]]
>   - [[kb/mitre/analytics/AN1374-analytic-1374|AN1374 - Detects disabling AAA, syslog, SNMP traps, ACL logging, or security features on routers/switches/firewalls; correlates privileged login followed by configuration commit reducing...]]
>     - Log Sources
>       - networkdevice:config - write: Startup configuration changes disabling security checks
>       - networkdevice:syslog - no logging host, no aaa new-model, no snmp-server, commit
>     - Mutable Elements
>       - ConfigBaseline - Reference configuration state for detecting unauthorized modifications.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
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
>   - [[kb/mitre/analytics/AN1493-analytic-1493|AN1493 - Unauthorized instance creation in unmonitored or unused regions. Burst of compute-intensive jobs in spot instances or sudden spike in resource usage in legitimate VMs.]]
>     - Log Sources
>       - AWS:CloudTrail - RunInstances
>       - AWS:CloudWatch - Unusual CPU burst or metric anomalies
>     - Mutable Elements
>       - Region - Adversaries may deploy resources in rarely used or misconfigured regions.
>       - TagKey - Used to evade detection with benign-looking tags or names.
>     - Data Components
>       - [[kb/mitre/data-components/DC0018-host-status|Host Status]]
>       - [[kb/mitre/data-components/DC0080-instance-start|Instance Start]]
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

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - networkdevice:syslog - no logging host, no aaa new-model, no snmp-server, commit
> - android:appops - ACCESS_FINE_LOCATION|NEARBY_DEVICES|BLUETOOTH_SCAN used in close proximity to network-context queries
> - AndroidAttestation:SafetyNet - SafetyNet attestation with CTSProfileMatch=false or BasicIntegrity=false
> - AndroidAttestation:VerifiedBoot - Verified Boot or dm-verity reports partition hash mismatch, non-green boot state, or integrity failure
> - AndroidLogs:Crash - Crash or abnormal restart of privileged system services (for example, system_server, mediaserver, installd) followed shortly by new privileged process activity or binder connections from a single app UID
> - AndroidLogs:Crash - Application or system process crash/restart patterns temporally associated with remote service communications
> - auditd:SYSCALL - firmware_update, kexec_load
> - AWS:CloudMetrics - Autoscaling, memory/cpu alarms, or instance unhealthiness
> - AWS:CloudWatch - Sustained spike in CPU usage on EC2 instance with web service role
> - AWS:CloudWatch - StatusCheckFailed or StatusCheckFailed_System for burstable instances (t2/t3)
> - AWS:CloudWatch - Sustained EC2 CPU usage above normal baseline
> - AWS:CloudWatch - NetworkOut spike beyond baseline
> - AWS:CloudWatch - Sudden spike in network output without a corresponding inbound request ratio
> - AWS:CloudWatch - Unusual CPU burst or metric anomalies
> - esxi:hostd - Powering off or restarting host
> - iOS:MDMLog - Device risk, compliance, or security posture changes after trusted host pairing or developer-state transition
> - iOS:unifiedlog - code signature validation failure / exec of invalidly-signed payload from sandboxed app
> - iOS:unifiedlog - Application crash logs, watchdog terminations, or abnormal execution events associated with service communication
> - journald:boot - Secure Boot failure, firmware version change
> - kubernetes:events - CrashLoopBackOff, OOMKilled, container restart count exceeds threshold
> - linux:procfs - Sustained high /proc/[pid]/stat usage
> - linux:syslog - Out of memory killer invoked or kernel panic entries
> - linux:syslog - Service stop or disable messages for security tools not reflected in SIEM alerts
> - linux:syslog - system is powering down
> - macos:osquery - interface_details 
> - macos:syslog - Hardware UUID or device list drift
> - macos:unifiedlog - Web service process (e.g., httpd) entering crash loop or consuming excessive CPU
> - macos:unifiedlog - Spike in CPU or memory use from non-user-initiated processes
> - macos:unifiedlog - Termination or disabling of XProtect, Gatekeeper, or third-party AV daemons
> - macos:unifiedlog - network stack resource exhaustion, tcp_accept queue overflow, repeated resets
> - macos:unifiedlog - EFI firmware integrity check failed
> - macos:unifiedlog - System Integrity Protection (SIP) state reported as disabled
> - macos:unifiedlog - System shutdown or reboot requested
> - MDM:DeviceIntegrity - jailbreak/root compromise indicators or integrity attestation failures enabling process visibility
> - networkdevice:syslog - System reboot scheduled or performed
> - NSM:Flow - TCP: possible SYN flood or backlog limit exceeded
> - OEMAttestation:Knox - Samsung Knox attestation shows attestation_state=COMPROMISED or warranty bit set
> - prometheus:metrics - Container CPU/Memory usage exceeding threshold
> - sar:network - Outbound network saturation with minimal process activity
> - Sensor Health - None
> - Windows:perfmon - Sustained CPU/memory exhaustion by service process (e.g., w3wp.exe)
> - Windows:perfmon - High sustained CPU usage by a single process
> - Windows:perfmon - Sudden spike in outbound throughput without corresponding inbound traffic
> - Windows:perfmon - Sudden spikes in CPU/Memory usage linked to specific application processes
> - WinEventLog:Microsoft-Windows-TCPIP - Connection queue overflow or failure to allocate TCP state object
> - WinEventLog:Security - EventCode=1166, 7045
> - WinEventLog:Security - EventCode=1074
> - WinEventLog:Security - EventCode=6006
> - WinEventLog:Sysmon - EventCode=16
> - WinEventLog:System - System shutdowns due to bugcheck (Event ID 1001) or watchdog timer expirations
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0018
