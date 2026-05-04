---
aliases:
  - "DC0082"
  - "Network Connection Creation"
canonical_id: "mitre:data_component:DC0082"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0082"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0082"
generated: true
generated_at: "2026-05-04T08:12:46.337127+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0082-network-connection-creation.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.274Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0082"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "log entries indicating network connection initiation on macOS"
    name: "NSM:Flow"
  -
    channel: "connect"
    name: "auditd:SYSCALL"
  -
    channel: "execve: Execs of chromium, google-chrome, firefox, libreoffice with http(s) in cmdline"
    name: "auditd:SYSCALL"
  -
    channel: "connect/sendto"
    name: "auditd:SYSCALL"
  -
    channel: "open or connect syscalls on /tmp/ssh-* or $SSH_AUTH_SOCK"
    name: "auditd:SYSCALL"
  -
    channel: "socket/connect with TLS context by unexpected process"
    name: "auditd:SYSCALL"
  -
    channel: "socket/bind: New bind() to a previously closed port shortly after the sequence."
    name: "auditd:SYSCALL"
  -
    channel: "sendto/connect"
    name: "auditd:SYSCALL"
  -
    channel: "outbound connections"
    name: "auditd:SYSCALL"
  -
    channel: "socket/bind: Process binds to a new local port shortly after knock"
    name: "auditd:SYSCALL"
  -
    channel: "socket/connect calls showing SSH processes forwarding arbitrary ports"
    name: "auditd:SYSCALL"
  -
    channel: "openat,connect -k discovery"
    name: "auditd:SYSCALL"
  -
    channel: "Outbound connection to 169.254.169.254 from EC2 workload"
    name: "AWS:VPCFlowLogs"
  -
    channel: "Large transfer volume (>20MB) from RDS IP range to external public IPs"
    name: "AWS:VPCFlowLogs"
  -
    channel: "High outbound traffic from new region resource"
    name: "AWS:VPCFlowLogs"
  -
    channel: "Outbound connections to port 22, 3389"
    name: "AWS:VPCFlowLogs"
  -
    channel: "Traffic observed on mirror destination instance"
    name: "AWS:VPCFlowLogs"
  -
    channel: "outbound connection to internal or external APIs"
    name: "cni:netflow"
  -
    channel: "socket connect"
    name: "ebpf:syscalls"
  -
    channel: "/var/log/esxupdate.log or /var/log/vmksummary.log"
    name: "esxi:esxupdate"
  -
    channel: "System service interactions"
    name: "esxi:hostd"
  -
    channel: "Service initiated connections"
    name: "esxi:hostd"
  -
    channel: "Service-Based Network Connection"
    name: "esxi:hostd"
  -
    channel: "protocol egress"
    name: "esxi:vmkernel"
  -
    channel: "network activity"
    name: "esxi:vmkernel"
  -
    channel: "None"
    name: "esxi:vmkernel"
  -
    channel: "network session initiation with external HTTPS services"
    name: "esxi:vmkernel"
  -
    channel: "family=AF_PACKET or protocol raw; process name not in allowlist."
    name: "linux:osquery"
  -
    channel: "network"
    name: "linux:syslog"
  -
    channel: "postfix/smtpd"
    name: "linux:syslog"
  -
    channel: "New Wi-Fi connection established or repeated association failures"
    name: "linux:syslog"
  -
    channel: "None"
    name: "linux:syslog"
  -
    channel: "EventCode=3, 22"
    name: "linux:Sysmon"
  -
    channel: "ES_EVENT_TYPE_NOTIFY_CONNECT"
    name: "macos:endpointsecurity"
  -
    channel: "process_events/socket_events"
    name: "macos:osquery"
  -
    channel: "execution of trusted tools interacting with external endpoints"
    name: "macos:osquery"
  -
    channel: "launchd or network_events"
    name: "macos:osquery"
  -
    channel: "process_events + launchd"
    name: "macos:osquery"
  -
    channel: "process_events, socket_events"
    name: "macos:osquery"
  -
    channel: "CONNECT: Long-lived connections from remote-control parents to external IPs/domains"
    name: "macos:osquery"
  -
    channel: "None"
    name: "macos:osquery"
  -
    channel: "connection attempts"
    name: "macos:unifiedlog"
  -
    channel: "connection open"
    name: "macos:unifiedlog"
  -
    channel: "network connection events"
    name: "macos:unifiedlog"
  -
    channel: "First outbound connection from the same PID/user shortly after an inbound trigger."
    name: "macos:unifiedlog"
  -
    channel: "network sessions initiated by remote desktop apps"
    name: "macos:unifiedlog"
  -
    channel: "Inbound connections to VNC/SSH ports"
    name: "macos:unifiedlog"
  -
    channel: "network"
    name: "macos:unifiedlog"
  -
    channel: "Outbound Traffic"
    name: "macos:unifiedlog"
  -
    channel: "None"
    name: "macos:unifiedlog"
  -
    channel: "networkd or socket"
    name: "macos:unifiedlog"
  -
    channel: "log stream network activity"
    name: "macos:unifiedlog"
  -
    channel: "Association and authentication events including failures and new SSIDs"
    name: "macos:unifiedlog"
  -
    channel: "None"
    name: "Network"
  -
    channel: "None"
    name: "Network Traffic"
  -
    channel: "Traffic from mirrored interface to mirror target IP"
    name: "networkdevice:Flow"
  -
    channel: "Dynamic route changes"
    name: "networkdevice:syslog"
  -
    channel: "web domain alerts"
    name: "NSM:Connections"
  -
    channel: "New outbound connection from Safari/Chrome/Firefox/Word"
    name: "NSM:Connections"
  -
    channel: "Outbound connections from newly spawned child processes or from the browser to uncommon endpoints or on anomalous ports"
    name: "NSM:Connections"
  -
    channel: "Outbound connection after script or installer launch"
    name: "NSM:Connections"
  -
    channel: "Outbound Connections"
    name: "NSM:Firewall"
  -
    channel: "proxy or TLS inspection logs"
    name: "NSM:Firewall"
  -
    channel: "New TCP/443 or TCP/80 to domain not previously seen for the user/host"
    name: "NSM:Flow"
  -
    channel: "conn.log"
    name: "NSM:Flow"
  -
    channel: "Outbound connection to *.tunnels.api.visualstudio.com or *.devtunnels.ms"
    name: "NSM:Flow"
  -
    channel: "Connections to *.devtunnels.ms or tunnels.api.visualstudio.com"
    name: "NSM:Flow"
  -
    channel: "HTTPs connection to tunnels.api.visualstudio.com"
    name: "NSM:Flow"
  -
    channel: "Outbound or inbound TFTP file transfers of ROMMON or firmware binaries"
    name: "NSM:Flow"
  -
    channel: "connection: TCP connections to ports 139/445 to multiple hosts"
    name: "NSM:Flow"
  -
    channel: "connection: SMB connections to multiple internal hosts"
    name: "NSM:Flow"
  -
    channel: "Outbound HTTP/S initiated by newly installed interpreter process"
    name: "NSM:Flow"
  -
    channel: "outbound connections to RMM services or to unusual destination ports"
    name: "NSM:Flow"
  -
    channel: "Multiple failed connections (conn_state=REJ/S0 or history has 'R') across distinct ports from the same src_ip followed by success to a specific port."
    name: "NSM:Flow"
  -
    channel: "Sequence of REJ/S0 then SF success from same src_ip within TimeWindow."
    name: "NSM:Flow"
  -
    channel: "Series of denied/closed flows to distinct ports then success to mgmt port from same src_ip within TimeWindow."
    name: "NSM:Flow"
  -
    channel: "Outbound traffic spike through formerly blocked ports/subnets following config change"
    name: "NSM:Flow"
  -
    channel: "New egress to Internet by the same UID/host shortly after terminal exec"
    name: "NSM:Flow"
  -
    channel: "connection: Inbound connections to SSH or VPN ports"
    name: "NSM:Flow"
  -
    channel: "External access to container ports (2375, 6443)"
    name: "NSM:Flow"
  -
    channel: "remote access"
    name: "NSM:Flow"
  -
    channel: "Outbound Connections"
    name: "NSM:Flow"
  -
    channel: "connection attempts"
    name: "NSM:Flow"
  -
    channel: "High-volume or repeated SNMP GETBULK/GETNEXT queries from untrusted or external IPs"
    name: "NSM:Flow"
  -
    channel: "outbound connections from host during or immediately after image build"
    name: "NSM:Flow"
  -
    channel: "new outbound connection from browser/office lineage"
    name: "NSM:Flow"
  -
    channel: "new outbound connection from exploited lineage"
    name: "NSM:Flow"
  -
    channel: "Multiple failed connections to closed ports (history contains 'R' or conn_state in {REJ, S0}) followed by a successful handshake to a new port from same src within TimeWindowKnock"
    name: "NSM:Flow"
  -
    channel: "Closed-port hits followed by success from same src_ip"
    name: "NSM:Flow"
  -
    channel: "Port-knock pattern from one src to device unicast,broadcast,network addresses on same port within TimeWindowKnock"
    name: "NSM:Flow"
  -
    channel: "Unexpected inbound/outbound TFTP traffic for device image files"
    name: "NSM:Flow"
  -
    channel: "Unexpected or unauthorized inbound connections to SNMP, NETCONF, or RESTCONF services"
    name: "NSM:Flow"
  -
    channel: "GETBULK/GETNEXT requests for OIDs associated with configuration parameters"
    name: "snmp:access"
  -
    channel: "BITS job lifecycle events such as job create/modify/transfer/complete and URL/remote name fields"
    name: "WinEventLog:Microsoft-Windows-Bits-Client/Operational"
  -
    channel: "EventCode=8001, 8002, 8003"
    name: "WinEventLog:Microsoft-Windows-WLAN-AutoConfig"
  -
    channel: "EventCode=5156, 5157"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=3, 22"
    name: "WinEventLog:Sysmon"
  -
    channel: "EventCode=8001"
    name: "WinEventLog:System"
mitre_mitigations: []
mitre_modified: "2026-04-23T18:37:33.992Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--181a9f8c-c780-4f1f-91a8-edb770e904ba"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0082"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0001"
  - "mitre:analytic:AN0002"
  - "mitre:analytic:AN0030"
  - "mitre:analytic:AN0032"
  - "mitre:analytic:AN0033"
  - "mitre:analytic:AN0052"
  - "mitre:analytic:AN0071"
  - "mitre:analytic:AN0075"
  - "mitre:analytic:AN0080"
  - "mitre:analytic:AN0100"
  - "mitre:analytic:AN0102"
  - "mitre:analytic:AN0109"
  - "mitre:analytic:AN0118"
  - "mitre:analytic:AN0123"
  - "mitre:analytic:AN0130"
  - "mitre:analytic:AN0131"
  - "mitre:analytic:AN0145"
  - "mitre:analytic:AN0158"
  - "mitre:analytic:AN0159"
  - "mitre:analytic:AN0160"
  - "mitre:analytic:AN0161"
  - "mitre:analytic:AN0165"
  - "mitre:analytic:AN0167"
  - "mitre:analytic:AN0178"
  - "mitre:analytic:AN0179"
  - "mitre:analytic:AN0180"
  - "mitre:analytic:AN0185"
  - "mitre:analytic:AN0204"
  - "mitre:analytic:AN0207"
  - "mitre:analytic:AN0212"
  - "mitre:analytic:AN0216"
  - "mitre:analytic:AN0219"
  - "mitre:analytic:AN0226"
  - "mitre:analytic:AN0227"
  - "mitre:analytic:AN0228"
  - "mitre:analytic:AN0238"
  - "mitre:analytic:AN0251"
  - "mitre:analytic:AN0274"
  - "mitre:analytic:AN0285"
  - "mitre:analytic:AN0298"
  - "mitre:analytic:AN0302"
  - "mitre:analytic:AN0320"
  - "mitre:analytic:AN0327"
  - "mitre:analytic:AN0331"
  - "mitre:analytic:AN0332"
  - "mitre:analytic:AN0333"
  - "mitre:analytic:AN0345"
  - "mitre:analytic:AN0346"
  - "mitre:analytic:AN0367"
  - "mitre:analytic:AN0368"
  - "mitre:analytic:AN0371"
  - "mitre:analytic:AN0375"
  - "mitre:analytic:AN0376"
  - "mitre:analytic:AN0377"
  - "mitre:analytic:AN0379"
  - "mitre:analytic:AN0400"
  - "mitre:analytic:AN0423"
  - "mitre:analytic:AN0424"
  - "mitre:analytic:AN0436"
  - "mitre:analytic:AN0445"
  - "mitre:analytic:AN0462"
  - "mitre:analytic:AN0463"
  - "mitre:analytic:AN0464"
  - "mitre:analytic:AN0485"
  - "mitre:analytic:AN0488"
  - "mitre:analytic:AN0489"
  - "mitre:analytic:AN0497"
  - "mitre:analytic:AN0498"
  - "mitre:analytic:AN0499"
  - "mitre:analytic:AN0513"
  - "mitre:analytic:AN0514"
  - "mitre:analytic:AN0515"
  - "mitre:analytic:AN0564"
  - "mitre:analytic:AN0568"
  - "mitre:analytic:AN0576"
  - "mitre:analytic:AN0590"
  - "mitre:analytic:AN0596"
  - "mitre:analytic:AN0597"
  - "mitre:analytic:AN0598"
  - "mitre:analytic:AN0622"
  - "mitre:analytic:AN0633"
  - "mitre:analytic:AN0637"
  - "mitre:analytic:AN0647"
  - "mitre:analytic:AN0651"
  - "mitre:analytic:AN0654"
  - "mitre:analytic:AN0655"
  - "mitre:analytic:AN0677"
  - "mitre:analytic:AN0679"
  - "mitre:analytic:AN0690"
  - "mitre:analytic:AN0700"
  - "mitre:analytic:AN0702"
  - "mitre:analytic:AN0710"
  - "mitre:analytic:AN0714"
  - "mitre:analytic:AN0715"
  - "mitre:analytic:AN0716"
  - "mitre:analytic:AN0728"
  - "mitre:analytic:AN0729"
  - "mitre:analytic:AN0741"
  - "mitre:analytic:AN0750"
  - "mitre:analytic:AN0753"
  - "mitre:analytic:AN0759"
  - "mitre:analytic:AN0760"
  - "mitre:analytic:AN0785"
  - "mitre:analytic:AN0787"
  - "mitre:analytic:AN0791"
  - "mitre:analytic:AN0797"
  - "mitre:analytic:AN0823"
  - "mitre:analytic:AN0842"
  - "mitre:analytic:AN0843"
  - "mitre:analytic:AN0844"
  - "mitre:analytic:AN0845"
  - "mitre:analytic:AN0855"
  - "mitre:analytic:AN0859"
  - "mitre:analytic:AN0862"
  - "mitre:analytic:AN0895"
  - "mitre:analytic:AN0922"
  - "mitre:analytic:AN0924"
  - "mitre:analytic:AN0925"
  - "mitre:analytic:AN0926"
  - "mitre:analytic:AN0927"
  - "mitre:analytic:AN0928"
  - "mitre:analytic:AN0931"
  - "mitre:analytic:AN0932"
  - "mitre:analytic:AN0962"
  - "mitre:analytic:AN0963"
  - "mitre:analytic:AN0968"
  - "mitre:analytic:AN0969"
  - "mitre:analytic:AN0988"
  - "mitre:analytic:AN0989"
  - "mitre:analytic:AN1004"
  - "mitre:analytic:AN1005"
  - "mitre:analytic:AN1006"
  - "mitre:analytic:AN1007"
  - "mitre:analytic:AN1015"
  - "mitre:analytic:AN1016"
  - "mitre:analytic:AN1020"
  - "mitre:analytic:AN1022"
  - "mitre:analytic:AN1023"
  - "mitre:analytic:AN1028"
  - "mitre:analytic:AN1031"
  - "mitre:analytic:AN1057"
  - "mitre:analytic:AN1060"
  - "mitre:analytic:AN1084"
  - "mitre:analytic:AN1091"
  - "mitre:analytic:AN1113"
  - "mitre:analytic:AN1114"
  - "mitre:analytic:AN1115"
  - "mitre:analytic:AN1118"
  - "mitre:analytic:AN1119"
  - "mitre:analytic:AN1121"
  - "mitre:analytic:AN1131"
  - "mitre:analytic:AN1132"
  - "mitre:analytic:AN1134"
  - "mitre:analytic:AN1140"
  - "mitre:analytic:AN1144"
  - "mitre:analytic:AN1148"
  - "mitre:analytic:AN1161"
  - "mitre:analytic:AN1169"
  - "mitre:analytic:AN1178"
  - "mitre:analytic:AN1185"
  - "mitre:analytic:AN1189"
  - "mitre:analytic:AN1190"
  - "mitre:analytic:AN1191"
  - "mitre:analytic:AN1192"
  - "mitre:analytic:AN1207"
  - "mitre:analytic:AN1225"
  - "mitre:analytic:AN1229"
  - "mitre:analytic:AN1231"
  - "mitre:analytic:AN1232"
  - "mitre:analytic:AN1249"
  - "mitre:analytic:AN1254"
  - "mitre:analytic:AN1255"
  - "mitre:analytic:AN1261"
  - "mitre:analytic:AN1294"
  - "mitre:analytic:AN1296"
  - "mitre:analytic:AN1297"
  - "mitre:analytic:AN1305"
  - "mitre:analytic:AN1308"
  - "mitre:analytic:AN1309"
  - "mitre:analytic:AN1310"
  - "mitre:analytic:AN1314"
  - "mitre:analytic:AN1315"
  - "mitre:analytic:AN1316"
  - "mitre:analytic:AN1331"
  - "mitre:analytic:AN1335"
  - "mitre:analytic:AN1344"
  - "mitre:analytic:AN1366"
  - "mitre:analytic:AN1367"
  - "mitre:analytic:AN1368"
  - "mitre:analytic:AN1376"
  - "mitre:analytic:AN1377"
  - "mitre:analytic:AN1378"
  - "mitre:analytic:AN1379"
  - "mitre:analytic:AN1381"
  - "mitre:analytic:AN1382"
  - "mitre:analytic:AN1383"
  - "mitre:analytic:AN1389"
  - "mitre:analytic:AN1390"
  - "mitre:analytic:AN1391"
  - "mitre:analytic:AN1397"
  - "mitre:analytic:AN1398"
  - "mitre:analytic:AN1407"
  - "mitre:analytic:AN1413"
  - "mitre:analytic:AN1414"
  - "mitre:analytic:AN1434"
  - "mitre:analytic:AN1448"
  - "mitre:analytic:AN1449"
  - "mitre:analytic:AN1450"
  - "mitre:analytic:AN1451"
  - "mitre:analytic:AN1464"
  - "mitre:analytic:AN1468"
  - "mitre:analytic:AN1476"
  - "mitre:analytic:AN1477"
  - "mitre:analytic:AN1478"
  - "mitre:analytic:AN1483"
  - "mitre:analytic:AN1484"
  - "mitre:analytic:AN1489"
  - "mitre:analytic:AN1496"
  - "mitre:analytic:AN1511"
  - "mitre:analytic:AN1515"
  - "mitre:analytic:AN1531"
  - "mitre:analytic:AN1532"
  - "mitre:analytic:AN1533"
  - "mitre:analytic:AN1535"
  - "mitre:analytic:AN1548"
  - "mitre:analytic:AN1551"
  - "mitre:analytic:AN1552"
  - "mitre:analytic:AN1564"
  - "mitre:analytic:AN1571"
  - "mitre:analytic:AN1583"
  - "mitre:analytic:AN1584"
  - "mitre:analytic:AN1599"
  - "mitre:analytic:AN1603"
  - "mitre:analytic:AN1610"
  - "mitre:analytic:AN1620"
  - "mitre:analytic:AN1630"
  - "mitre:analytic:AN2029"
  - "mitre:analytic:AN2031"
  - "mitre:analytic:AN2032"
  - "mitre:analytic:AN2035"
  - "mitre:analytic:AN2036"
  - "mitre:analytic:AN2037"
  - "mitre:analytic:AN2043"
  - "mitre:analytic:AN2063"
  - "mitre:analytic:AN2065"
  - "mitre:data_component:DC0082"
related_mitre_ids:
  - "DC0082"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T08:12:44.163959+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0082"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Network Connection Creation"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.1"
ws_path: "ws/mitre/data-components/DC0082-network-connection-creation.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> The initial establishment of a network session, where a system or process initiates a connection to a local or remote endpoint. This typically involves capturing socket information (source/destination IP, ports, protocol) and tracking session metadata. Monitoring these events helps detect lateral movement, exfiltration, and command-and-control (C2) activities.
>
> *Data Collection Measures:*
>
> - Windows:
>     - Event ID 5156 – Filtering Platform Connection - Logs network connections permitted by Windows Filtering Platform (WFP).
>     - Sysmon Event ID 3 – Network Connection Initiated - Captures process, source/destination IP, ports, and parent process.
> - Linux/macOS:
>     - Netfilter (iptables), nftables logs - Tracks incoming and outgoing network connections.
>     - AuditD (`connect` syscall) - Logs TCP, UDP, and ICMP connections.
>     - Zeek (`conn.log`) - Captures protocol, duration, and bytes transferred.
> - Cloud & Network Infrastructure:
>     - AWS VPC Flow Logs / Azure NSG Flow Logs - Logs IP traffic at the network level in cloud environments.
>     - Zeek (conn.log) or Suricata (network events) - Captures packet metadata for detection and correlation.
> - Endpoint Detection & Response (EDR):
>     - Detect anomalous network activity such as new C2 connections or data exfiltration attempts.

![[ws/mitre/data-components/DC0082-network-connection-creation]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0001-analytic-0001|AN0001 - Detects access attempts to cloud instance metadata endpoints (e.g., 169.254.169.254) from virtual machines or containerized workloads. This includes both direct access and SSRF...]]
>     - Log Sources
>       - AWS:VPCFlowLogs - Outbound connection to 169.254.169.254 from EC2 workload
>       - AWS:CloudTrail - GetInstanceIdentityDocument
>       - ebpf:syscalls - Process within container accesses link-local address 169.254.169.254
>     - Mutable Elements
>       - TimeWindow - Adjust temporal window for correlation of access attempts and SSRF triggers
>       - UserContext - Tune based on expected roles that access metadata APIs (e.g., root, service accounts)
>       - RequestHeaderMatch - Customize detection for HTTP Host headers indicating SSRF
>     - Data Components
>       - [[kb/mitre/data-components/DC0070-cloud-service-metadata|Cloud Service Metadata]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0002-analytic-0002|AN0002 - Detects non-standard processes (e.g., PowerShell, python.exe, rundll32.exe) making outbound connections using publish/subscribe protocols (e.g., MQTT, AMQP) over non-browser, en...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - NSM:Flow - mqtt.log / xmpp.log (custom log feeds)
>     - Mutable Elements
>       - UnusualProcessList - Detect suspicious processes initiating outbound pub/sub connections
>       - TimeWindow - Define beaconing interval used for temporal correlation
>       - ProtocolPortList - Custom MQTT/XMPP port use in non-standard ranges (e.g., 1883, 5222, 5672)
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0030-analytic-0030|AN0030 - Processes generating large outbound connections with disproportionate send/receive ratios, often to uncommon ports or hosts, potentially inserting meaningless data into protocol...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=10
>       - NSM:Flow - TCP/UDP
>     - Mutable Elements
>       - PayloadEntropyThreshold - Tunable threshold for Shannon entropy of network payloads.
>       - TimeWindow - Duration of outbound data transfer to evaluate disproportionate upload size.
>       - UserContext - Filter based on user accounts allowed to generate outbound traffic.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0033-analytic-0033|AN0033 - Anomalous traffic from ESXi host management daemons (like hostd or vpxa) embedding non-standard payloads in management protocols (e.g., HTTPS) or beaconing behavior.]]
>     - Log Sources
>       - esxi:vmkernel - Network activity
>       - esxi:hostd - System service interactions
>     - Mutable Elements
>       - TLSFingerprintMismatch - Detects mismatched TLS client behavior vs expected for hostd/vpxa.
>       - UnusualDestinationPorts - Highlight traffic from ESXi hosts to uncommon ports outside vCenter ranges.
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0075-analytic-0075|AN0075 - Detects unexpected or high-volume HTTP/S/WebSocket communication from suspicious processes (e.g., PowerShell, rundll32) using uncommon user agents or mimicking browser traffic t...]]
>     - Log Sources
>       - NSM:Flow - http.log, ssl.log
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - ProcessNameExclusions - Filter out legitimate browser/network utilities
>       - UserAgentAnomalies - Detect non-browser user-agents or spoofed headers
>       - OutboundByteRatioThreshold - Flag when outbound > inbound volume by 90%+
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0145-analytic-0145|AN0145 - Identifies custom or previously unseen userland processes initiating high-volume HTTP connections with low response volume.]]
>     - Log Sources
>       - auditd:SYSCALL - connect
>     - Mutable Elements
>       - UserProcessBaseline - Defines what is considered abnormal for a user-initiated process context
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0158-analytic-0158|AN0158 - Detection of a process or script that accesses a common web service to retrieve content containing obfuscated indicators of a secondary C2 server (dead drop resolver behavior).]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - etw:Microsoft-Windows-NDIS-PacketCapture - TLS Handshake/Network Flow
>     - Mutable Elements
>       - TargetDomain - FQDN or IP for the hosting site of the dead drop (e.g., pastebin.com, twitter.com)
>       - TimeWindow - Defines how close in time the suspicious network and process behavior must occur
>       - UserContext - Filter by user or system accounts to reduce noise
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0159-analytic-0159|AN0159 - Detection of a process or script that accesses a common web service to retrieve content containing obfuscated indicators of a secondary C2 server (dead drop resolver behavior).]]
>     - Log Sources
>       - auditd:SYSCALL - connect
>       - NSM:Flow - HTTP/TLS Logs
>     - Mutable Elements
>       - TargetDomain - Dead drop hosting domain (e.g., GitHub, Google Docs)
>       - PayloadEntropyThreshold - Detects high entropy in payloads signaling obfuscation
>       - TimeWindow - Causal proximity between access to resolver and follow-up connections
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0160-analytic-0160|AN0160 - Detection of a process or script that accesses a common web service to retrieve content containing obfuscated indicators of a secondary C2 server (dead drop resolver behavior).]]
>     - Log Sources
>       - macos:unifiedlog - subsystem: com.apple.network
>       - macos:osquery - process_events/socket_events
>     - Mutable Elements
>       - TargetService - Known services abused for D2 (e.g., iCloud, Dropbox)
>       - UserContext - Useful to isolate rare users accessing web services for C2
>       - TimeWindow - Max time gap between dead drop resolver fetch and follow-on traffic
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0161-analytic-0161|AN0161 - Detection of a process or script that accesses a common web service to retrieve content containing obfuscated indicators of a secondary C2 server (dead drop resolver behavior).]]
>     - Log Sources
>       - esxi:vobd - Network Events
>       - NSM:Firewall - Outbound Connections
>     - Mutable Elements
>       - DestinationIP - Identifies unusual IP destinations embedded in traffic
>       - Protocol - Used to detect uncommon protocols (e.g., DNS over HTTPS)
>       - TimeWindow - Used to correlate outbound web requests with process execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0285-analytic-0285|AN0285 - Detects web-based credential phishing by analyzing traffic to suspicious URLs that mimic login portals and POST credential content.]]
>     - Log Sources
>       - NSM:Flow - http.log
>       - NSM:Firewall - proxy or TLS inspection logs
>     - Mutable Elements
>       - UserAgent - Mismatched browser identifiers used by phishing kits
>       - URL_Path - Paths resembling known login forms but hosted on unknown domains
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0400-analytic-0400|AN0400 - Processes that typically do not perform cryptographic operations loading symmetric encryption libraries (e.g., bcryptprimitives.dll, aes.dll), then initiating outbound connectio...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - AllowedCryptoProcesses - Processes normally expected to use symmetric crypto (e.g., disk encryption, secure messaging).
>       - EntropyThreshold - Minimum payload entropy score for flagging unusual encrypted sessions.
>       - TimeWindow - Correlation window between module load and encrypted connection creation.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0485-analytic-0485|AN0485 - On Linux, defenders may observe forged cookie activity as unauthorized modifications to browser cookie databases (e.g., ~/.mozilla/firefox/*/cookies.sqlite, ~/.config/chromium/D...]]
>     - Log Sources
>       - auditd:SYSCALL - Unusual processes accessing or modifying cookie databases
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - CredentialFilePaths - Paths to cookie/session storage files to monitor.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0497-analytic-0497|AN0497 - Detection of anomalous ROMMON image changes or upgrades, unexpected reboots following firmware updates, and unauthorized use of firmware upgrade commands or TFTP transfers. Corr...]]
>     - Log Sources
>       - networkdevice:config - Log entries indicating ROMMON image upgrade commands (boot system, upgrade rom-monitor)
>       - networkdevice:syslog - Unexpected reload, crashinfo, or boot message not tied to scheduled maintenance
>       - NSM:Flow - Outbound or inbound TFTP file transfers of ROMMON or firmware binaries
>     - Mutable Elements
>       - ApprovedROMMONVersions - Baseline ROMMON image versions authorized for the environment
>       - TimeWindow - Correlation window between ROMMON update command, TFTP file transfer, and device reboot
>       - AdminUserContext - Expected privileged accounts allowed to execute ROMMON upgrade commands
>     - Data Components
>       - [[kb/mitre/data-components/DC0004-firmware-modification|Firmware Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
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
>   - [[kb/mitre/analytics/AN0564-analytic-0564|AN0564 - Suspicious outbound HTTPS connections where the TLS Server Name Indication (SNI) does not match the HTTP Host header, indicating potential use of domain fronting to mask C2 traf...]]
>     - Log Sources
>       - NSM:Connections - TLS handshake + HTTP headers
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - SNIHostMismatch - Define acceptable mismatch ratio between SNI and HTTP Host fields based on legitimate domain usage patterns.
>       - CDNAllowList - Whitelist of known safe CDN front-end domains (e.g., `cdn.company.com`).
>       - ProcessInitiator - Filter for suspicious initiators of domain fronting, e.g., scripting engines, lolbins, unknown binaries.
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0596-analytic-0596|AN0596 - Adversary uses a process to establish outbound connections that transmit uniform packet sizes at a consistent interval, avoiding threshold-based network alerts.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - NSM:Flow - NetFlow/sFlow/PCAP
>     - Mutable Elements
>       - PacketSizeThreshold - Minimum repetitive size in bytes to consider as anomalous behavior (e.g., 512B or 1024B)
>       - IntervalRepeatWindow - Timeframe over which repeated, evenly spaced transfers are flagged
>       - KnownServicePorts - Common ports expected to exhibit protocol behavior; outliers flagged if not matching expected usage
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0597-analytic-0597|AN0597 - Outbound connections from non-network-facing processes repeatedly send similarly sized payloads within uniform time intervals.]]
>     - Log Sources
>       - auditd:SYSCALL - connect/sendto
>       - NSM:Flow - Outbound Network Flow
>     - Mutable Elements
>       - ProcessNetworkBaseline - Whitelist of typical binaries expected to generate outbound connections (e.g., wget, curl)
>       - PayloadLengthVariance - Deviation threshold to consider data 'fixed size' (e.g., ±5% size delta)
>       - RepeatFrequencyThreshold - Number of observed transfers per minute/hour that signals anomalous repetition
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0598-analytic-0598|AN0598 - Processes on macOS initiate external connections that consistently transmit data in fixed sizes using LaunchAgents or unexpected users.]]
>     - Log Sources
>       - macos:unifiedlog - com.apple.network
>       - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_CONNECT
>     - Mutable Elements
>       - LaunchdJobContext - Agent context in which transfer occurs (e.g., user/privileged)
>       - TransferSizeMedian - Used to define what constitutes 'fixed size' chunks
>       - TransferProtocolOutlier - Detect if protocol usage deviates from common apps for given destination
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0679-analytic-0679|AN0679 - Database enumeration and export activity (e.g., `SELECT * FROM`, `SHOW DATABASES`) issued via ephemeral VMs, admin APIs, or cloud shell from non-monitoring accounts. Defender co...]]
>     - Log Sources
>       - AWS:CloudTrail - rds:ExecuteStatement: Large data access via RDS or Aurora with unknown session context
>       - AWS:CloudTrail - PutObject: S3 writes with .sql/.csv extension by same identity or within 5 min of DB access
>       - AWS:VPCFlowLogs - Large transfer volume (>20MB) from RDS IP range to external public IPs
>     - Mutable Elements
>       - IAMAccessPatterns - Define which IAM roles/accounts are allowed DB operations
>       - S3ExportThreshold - Size threshold (MB) or file pattern for S3-based exfil monitoring
>       - DBQueryVerbosityThreshold - Number of rows/columns or duration to flag long-running queries
>     - Data Components
>       - [[kb/mitre/data-components/DC0025-cloud-storage-access|Cloud Storage Access]]
>       - [[kb/mitre/data-components/DC0070-cloud-service-metadata|Cloud Service Metadata]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0690-analytic-0690|AN0690 - Detects creation of cloud instances, services, or resources in normally unused or unsupported regions, especially following initial account access or credential use from known r...]]
>     - Log Sources
>       - AWS:CloudTrail - RunInstances
>       - AWS:CloudTrail - CreateBucket
>       - CloudTrail:GetCallerIdentity - GetCallerIdentity
>       - AWS:VPCFlowLogs - High outbound traffic from new region resource
>     - Mutable Elements
>       - UnusedRegionList - List of regions historically unused by the organization (can vary per tenant/project)
>       - TimeWindow - Time interval for correlating activity following account access
>       - AllowedServiceList - Whitelist of services allowed in secondary/DR regions
>       - OutboundTrafficThreshold - Volume threshold to flag suspicious outbound activity
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0024-cloud-storage-creation|Cloud Storage Creation]]
>       - [[kb/mitre/data-components/DC0080-instance-start|Instance Start]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0729-analytic-0729|AN0729 - Inspect resolver and audit logs for processes initiating outbound connections to ports calculated from DNS response IPs. Abnormal ephemeral port usage shortly after DNS queries...]]
>     - Log Sources
>       - auditd:SYSCALL - connect
>       - linux:syslog - DNS response IPs followed by connections to non-standard calculated ports
>     - Mutable Elements
>       - EphemeralPortRange - Configured ephemeral port ranges per environment to reduce false positives
>       - ResolverWhitelist - Exclude trusted resolvers or internal services from analysis
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0753-analytic-0753|AN0753 - Use of cloud-based bastion or VM console session followed by commands that initiate outbound SSH or RDP sessions from the cloud instance to other environments.]]
>     - Log Sources
>       - AWS:CloudTrail - AWS ConsoleLogin, StartSession
>       - AWS:VPCFlowLogs - Outbound connections to port 22, 3389
>     - Mutable Elements
>       - SourceAssetTag - Limit detection to cloud admin/bastion hosts
>       - TargetPortList - Define critical remote service ports to flag
>     - Data Components
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN0759-analytic-0759|AN0759 - Processes that normally do not initiate network connections establishing outbound encrypted TLS/SSL sessions, especially with asymmetric traffic volumes (client sending more tha...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - AllowedEncryptedProcesses - Whitelist processes expected to use TLS (e.g., browsers, mail clients).
>       - EntropyThreshold - Payload randomness threshold to distinguish C2 encryption from legitimate traffic.
>       - TimeWindow - Correlation window between process creation, module load, and encrypted connection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0823-analytic-0823|AN0823 - Detects suspicious DNS/ARP poisoning attempts, unauthorized modifications to registry/network configuration, or abnormal TLS downgrade activity. Correlates changes in system con...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - MonitoredRegistryPaths - Specific network stack and DNS registry keys that vary by enterprise configuration.
>       - DowngradeCipherList - List of weak/legacy ciphers tuned per environment for TLS downgrade detection.
>       - TimeWindow - Correlation period between config changes and abnormal network connections.
>     - Data Components
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0845-analytic-0845|AN0845 - Router/switch receives a knock pattern (same src touches device unicast, broadcast, and network-address on same or stepped ports) followed by ACL/line-vty/service enable and the...]]
>     - Log Sources
>       - networkdevice:syslog - Config/ACL changes, line vty transport input changes, telnet/ssh/http(s) enable, image/feature module changes.
>       - NSM:Flow - Series of denied/closed flows to distinct ports then success to mgmt port from same src_ip within TimeWindow.
>     - Mutable Elements
>       - MgmtPortSet - Mgmt ports to focus on: 22,23,2323,80,443,161,4786.
>       - DeviceRole - Tighten thresholds on edge/internet-facing devices.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN0926-analytic-0926|AN0926 - Changes to NAT/firewall policies enabling outbound port forwarding from internal IPs to Internet-based proxy endpoints. Log spikes in outbound flows to CDN, VPS, or anomalous AS...]]
>     - Log Sources
>       - Firewall Audit Logs - Outbound NAT Rule Changes
>       - NSM:Flow - Outbound flow records
>       - networkdevice:syslog - Dynamic route changes
>     - Mutable Elements
>       - FlowThreshold - Number of flows or bytes transferred per minute—flag surges to unrecognized ASNs.
>       - DestinationIPCategory - Proxy destination categories: CDN, TOR exit node, anonymous hosting.
>       - ConfigChangeUser - Track if unexpected user or automation changed NAT/forwarding rules.
>     - Data Components
>       - [[kb/mitre/data-components/DC0051-firewall-rule-modification|Firewall Rule Modification]]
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
>   - [[kb/mitre/analytics/AN1004-analytic-1004|AN1004 - Unusual or unauthorized external remote access attempts (e.g., RDP, VPN, Citrix) → repeated failed logins followed by a successful session from uncommon geolocations or outside...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4776, 4625
>       - WinEventLog:Application - VPN, Citrix, or remote access gateway logs showing external IP addresses
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - BusinessHours - Normal business hours for logon activity.
>       - KnownRemoteIPs - List of approved external IPs or VPN endpoints.
>       - FailedLogonThreshold - Number of failed logons before raising suspicion (e.g., >5).
>       - GeoIPWhitelist - Geographic regions allowed for remote access.
>       - TimeWindow - Time window to correlate failed attempts and success (e.g., 15m).
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1005-analytic-1005|AN1005 - Repeated SSH, VPN, or RDP gateway authentication attempts from external IPs → subsequent successful logon → remote shell or lateral movement activity (e.g., scp/sftp).]]
>     - Log Sources
>       - auditd:SYSCALL - ssh logins or execve of remote commands
>       - NSM:Connections - Failed password or accepted password for SSH users
>       - NSM:Flow - connection: Inbound connections to SSH or VPN ports
>     - Mutable Elements
>       - KnownSSHClients - Legitimate IPs or client fingerprints for SSH/VPN.
>       - FailedLogonThreshold - Number of failed SSH logins to trigger alert.
>       - TimeWindow - Correlation window for failed attempts and success.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1006-analytic-1006|AN1006 - Unexpected inbound or outbound VNC/SSH/Screen Sharing connections from external sources → repeated failed logins followed by success → remote interactive sessions or abnormal fi...]]
>     - Log Sources
>       - macos:unifiedlog - Remote login (ssh) or screen sharing authentication attempts
>       - macos:unifiedlog - Inbound connections to VNC/SSH ports
>       - PF:Logs - External traffic to remote access services
>     - Mutable Elements
>       - KnownVNCServers - List of approved VNC/SSH sources.
>       - TimeWindow - Time correlation between failed attempts and success.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1007-analytic-1007|AN1007 - Connections to exposed container services (e.g., Docker API, Kubernetes API server) from unauthorized external IPs → abnormal container creation/start → lateral activity within...]]
>     - Log Sources
>       - ApplicationLog:API - Docker/Kubernetes API access from external sources
>       - kubernetes:audit - Unauthorized container creation or kubelet exec logs
>       - NSM:Flow - External access to container ports (2375, 6443)
>     - Mutable Elements
>       - AllowedCIDRs - Approved external IP ranges for container APIs.
>       - TimeWindow - Correlation window for API calls and container starts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN1023-analytic-1023|AN1023 - Outbound encrypted traffic initiated from hypervisor shell or via VM backdoor mechanisms to relays in VPS infrastructure, especially if traversing multiple nodes before reaching...]]
>     - Log Sources
>       - esxi:esxupdate - /var/log/esxupdate.log or /var/log/vmksummary.log
>       - esxi:vmkernel - /var/log/vmkernel.log
>       - NSM:Flow - Relay patterns across IP hops
>     - Mutable Elements
>       - HopCount - Threshold on number of IPs contacted in sequence without DNS resolution.
>       - ShellAccess - Flag if relay communication initiated by ESXi shell or unknown VM agent.
>       - VPSIPRange - Filter for known Tor/VPS egress networks.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1091-analytic-1091|AN1091 - Detects anomalous ARP traffic or cache modifications on Windows endpoints that indicate ARP poisoning. Behavioral focus is on multiple IP addresses resolving to a single MAC, or...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Security - ARP cache modification attempts observed through event tracing or security baselines
>     - Mutable Elements
>       - TrustedGatewayMAC - Expected MAC address for default gateways; deviations may indicate poisoning.
>       - TimeWindow - Correlation interval for repeated unsolicited ARP replies.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1121-analytic-1121|AN1121 - Detects high-frequency or anomalous DNS queries initiated by non-browser, non-system processes (e.g., PowerShell, rundll32, python.exe) used to establish command and control via...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - NSM:Flow - dns.log
>     - Mutable Elements
>       - QueryLengthThreshold - Subdomain length for detecting base32/base64-encoded payloads
>       - ProcessImageFilter - Flag non-standard executables making DNS queries
>       - TimeWindow - Rate of queries in short interval per process
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1131-analytic-1131|AN1131 - Configuration changes to virtual TAP/mirror policies that forward traffic to unapproved destinations. Detection correlates management plane API calls with mirrored traffic obser...]]
>     - Log Sources
>       - AWS:CloudTrail - CreateTrafficMirrorSession or ModifyTrafficMirrorTarget
>       - AWS:VPCFlowLogs - Traffic observed on mirror destination instance
>     - Mutable Elements
>       - TimeWindow - Detect mirror session creation followed by mirrored traffic within X seconds (e.g., 60s)
>       - MirrorDestinationCIDR - Define suspicious or external mirror targets (e.g., non-enterprise ranges)
>       - UserIdentity - Flag traffic mirror activity by non-privileged or unexpected IAM roles
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1132-analytic-1132|AN1132 - Unauthorized mirroring sessions initiated on routers/switches (e.g., via `monitor session`, `mirror port`) coupled with outbound traffic from mirrored interface to unexpected de...]]
>     - Log Sources
>       - networkdevice:syslog - Config change: CLI/NETCONF/SNMP – 'monitor session', 'mirror port'
>       - networkdevice:Flow - Traffic from mirrored interface to mirror target IP
>     - Mutable Elements
>       - ConfigChangeType - Tune based on accepted interface config changes (e.g., audit only mirror session creation)
>       - MirrorDestinationPort - Define high-risk ports used for exfil (e.g., 4443, 8443, 2055)
>       - DeviceRole - Define whether mirroring is expected on edge vs core vs distribution devices
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1148-analytic-1148|AN1148 - Monitor DNS queries, proxy logs, and user-agent strings for anomalous patterns associated with adversary attempts to hide infrastructure. Defenders may observe DNS resolutions t...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=5156, 5157
>       - dns:query - Excessive lookups for domains with suspicious WHOIS or short TTL values
>     - Mutable Elements
>       - SuspiciousDomains - List of domains registered with privacy-protected or suspicious WHOIS metadata.
>       - ResponderIPs - Known incident response or scanning infrastructure IP ranges.
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0101-domain-registration|Domain Registration]]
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
>   - [[kb/mitre/analytics/AN1189-analytic-1189|AN1189 - Detects unusual outbound connections to web services from uncommon processes using SSL/TLS, particularly those exhibiting high outbound data volume or persistence.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - NSM:Flow - SSL/TLS Inspection or PCAP
>     - Mutable Elements
>       - ProcessName - To tune for unexpected or uncommon executables initiating network connections
>       - DataTransferThreshold - Volume of outbound data in short time window (e.g., >1MB in <5 min)
>       - TimeWindow - Look for connections persisting outside of normal business hours
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1190-analytic-1190|AN1190 - Detects command-line tools, agents, or scripts making outbound HTTPS connections to popular web services like Discord, Slack, Dropbox, or Graph API in an unusual context.]]
>     - Log Sources
>       - auditd:SYSCALL - connect/sendto
>       - NSM:Flow - conn.log, ssl.log
>     - Mutable Elements
>       - ParentProcess - Unusual parent-child process behavior initiating external comms (e.g., bash > curl)
>       - HostnamePattern - Destination hostnames (e.g., *.dropboxapi.com, *.graph.microsoft.com)
>       - RequestFrequency - Repeated requests at unusual intervals, suggesting beaconing
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1191-analytic-1191|AN1191 - Detects user agents or background services making unauthorized or unscheduled web API calls to cloud/web services over HTTPS.]]
>     - Log Sources
>       - macos:unifiedlog - process + network activity
>       - macos:osquery - process_events, socket_events
>     - Mutable Elements
>       - ProcessSignature - Unsigned or user-modified apps communicating with cloud services
>       - ConnectionInterval - Beacon-like pattern of regular outbound communication
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1192-analytic-1192|AN1192 - Detects guest VMs or management agents issuing HTTP(S) traffic to external services without a valid patch management or backup justification.]]
>     - Log Sources
>       - esxi:vmkernel - network activity
>       - vpxd.log - API communication
>     - Mutable Elements
>       - RemoteIPRange - Filter to detect only external/public destinations
>       - VMContext - Exclude known backup or patch automation services
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1225-analytic-1225|AN1225 - Detects suspicious usage of common application-layer protocols (e.g., HTTP, HTTPS, DNS, SMB) by abnormal processes, with high outbound byte counts or irregular ports, possibly i...]]
>     - Log Sources
>       - NSM:Flow - http, dns, smb, ssl logs
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - ProtocolList - Limit detection to app-layer protocols of interest: HTTP, DNS, SSL, SMB, RDP
>       - DataVolumeThreshold - Detects asymmetric communication volume (e.g., >90% outbound)
>       - UnusualProcessList - Track processes not normally associated with network activity
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1254-analytic-1254|AN1254 - Anomalous use of ICMP or UDP by non-network service processes for data exfiltration or remote control, especially if traffic bypasses proxy infrastructure or shows unusual flow...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - NSM:Flow - ICMP/UDP traffic (Wireshark, Suricata, Zeek)
>     - Mutable Elements
>       - ProcessContextAllowList - Processes normally allowed to use ICMP/UDP (e.g., ping.exe, DNS resolver).
>       - ByteTransferAnomalyThreshold - Suspicion if client sends much more data than it receives (e.g., >90%).
>       - ProtocolUsageBaseline - Baseline which protocols are normal per host or segment (ICMP, UDP, etc.).
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1255-analytic-1255|AN1255 - ICMP or raw socket traffic generated by user-mode processes like bash, Python, or nc, typically using `ping`, `hping3`, or crafted packets via libpcap or scapy.]]
>     - Log Sources
>       - auditd:SYSCALL - sendto/connect
>       - NSM:Flow - icmp.log, weird.log
>     - Mutable Elements
>       - RawSocketExecutionPath - Uncommon programs using raw sockets (e.g., netcat, Python, nmap).
>       - TimeWindow - Tunable window for correlating execution with network events (e.g., 2m).
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1261-analytic-1261|AN1261 - Detection of container image build activity directly on the host using Docker or Kubernetes APIs. Defenders may observe Docker build requests, anomalous Dockerfile instructions...]]
>     - Log Sources
>       - docker:daemon - docker build or POST /build API request
>       - NSM:Flow - outbound connections from host during or immediately after image build
>     - Mutable Elements
>       - RegistryAllowList - Defines trusted registries for image pulls/builds. Builds referencing unapproved registries may indicate adversary behavior.
>       - NewImageThreshold - Threshold for number of new custom images created in a given time window. Exceeding this threshold may indicate malicious builds.
>       - TimeWindow - Defines correlation window (e.g., 5m) between suspicious build activity and subsequent network traffic anomalies.
>     - Data Components
>       - [[kb/mitre/data-components/DC0015-image-creation|Image Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1294-analytic-1294|AN1294 - Untrusted processes creating outbound TLS/HTTPS connections with malformed certificates or header fields, often mismatched with target service behavior. Detects protocol imperso...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - NSM:Flow - SSL/TLS Handshake Analysis
>     - Mutable Elements
>       - IssuerOrgFilter - Organizations in certificate issuer fields to allowlist or monitor.
>       - UserContext - Restrict detection to non-system users or external-facing applications.
>       - HeaderSignatureMatch - Specific HTTP header anomalies or patterns (e.g., missing User-Agent).
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1296-analytic-1296|AN1296 - Unsigned or suspicious applications initiating network traffic claiming to be browser, mail, or cloud clients. Detects impersonation via TLS fingerprint and User-Agent string de...]]
>     - Log Sources
>       - macos:unifiedlog - Outbound Traffic
>       - macos:osquery - Process Execution + Hash
>       - NSM:Content - HTTP Header Metadata
>     - Mutable Elements
>       - ParentProcessFilter - Limit detections to children of suspicious binaries.
>       - HeaderAnomalyScore - Threshold for deviation from expected headers (User-Agent, Host).
>     - Data Components
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1297-analytic-1297|AN1297 - ESXi hosts initiating connections from non-standard daemons mimicking HTTP/HTTPS or SNMP traffic, but with irregular payload formats or expired/unsigned TLS certificates.]]
>     - Log Sources
>       - esxi:hostd - Service-Based Network Connection
>       - NSM:Content - TLS Fingerprint and Certificate Analysis
>     - Mutable Elements
>       - TLSFingerprintMatch - Allows matching against known-good or known-bad JA3/JA3S hashes.
>       - AllowedServicePorts - Tune for expected network ports per ESXi role.
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1344-analytic-1344|AN1344 - Behavioral chain: (1) a login from a third-party account or untrusted source network establishes an interactive/remote session; (2) the session acquires elevated privileges or a...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Security - EventCode=4776, 4771, 4770
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>     - Mutable Elements
>       - ThirdPartyCIDRs - Ranges used by MSPs/contractors/VPN egress; used to enrich logons and network flows.
>       - ExpectedAdminHosts - Servers where third-party admins are allowed; deviations raise risk.
>       - TimeWindow - Correlation window linking logon → elevation → access (e.g., 30–120 minutes).
>       - HighValueResources - File shares/AD objects/servers that should never be touched by third-party sessions.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN1376-analytic-1376|AN1376 - Establishing network connections on uncommon ports or protocols following C2 disruption or blocking. Often executed by processes that typically exhibit no network activity.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - NSM:Flow - uncommon ports
>     - Mutable Elements
>       - DestinationPort - Can be tuned to include unexpected or high-entropy ports not typically associated with the process.
>       - ProcessName - Useful to filter benign applications vs suspicious fallback attempts.
>       - DataVolumeRatio - Tunable ratio of sent/received bytes to indicate potential C2 beaconing or exfiltration.
>       - TimeWindow - Adjust temporal window to match likely fallback C2 retries after primary channel fails.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1377-analytic-1377|AN1377 - Creation of outbound connections on alternate ports or using covert transport (e.g., ICMP, DNS) from non-network-intensive processes, following known disruption or blocked traffic.]]
>     - Log Sources
>       - auditd:SYSCALL - outbound connections
>       - NSM:Flow - alternate ports
>     - Mutable Elements
>       - ProtocolType - Can filter for rare fallback channel types (e.g., ICMP, DNS over HTTP).
>       - UserContext - Tuning by user (e.g., root vs. service account) helps suppress noise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1378-analytic-1378|AN1378 - Outbound fallback traffic from low-profile or background launch agents using unusual protocols or destinations after primary channel inactivity.]]
>     - Log Sources
>       - macos:unifiedlog - None
>       - NSM:Flow - None
>     - Mutable Elements
>       - LaunchAgentContext - Used to suppress known legitimate agents.
>       - PayloadEntropy - Can help isolate covert or encrypted fallback traffic.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1379-analytic-1379|AN1379 - Outbound traffic from host management services or guest-to-host interactions over unusual interfaces (e.g., backdoor API endpoints or external VPN tunnels).]]
>     - Log Sources
>       - esxi:vmkernel - None
>       - esxi:vpxd - None
>     - Mutable Elements
>       - InterfaceName - May vary based on ESXi build and should be filtered to suppress known interfaces.
>       - FallbackIPRanges - Environment-specific ranges to ignore (e.g., DR tunnels or out-of-band mgmt).
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1398-analytic-1398|AN1398 - Adversary gains high integrity or special privileges (e.g., SeDebugPrivilege), locates a running browser process, opens it with write/inject rights, and modifies it (e.g., Creat...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4672
>       - WinEventLog:Security - EventCode=4673
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=8
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - BrowserList - Set of monitored browsers (chrome.exe, msedge.exe, firefox.exe, iexplore.exe). Adjust per fleet.
>       - AccessMaskSet - Access rights implying injection (e.g., 0x1FFFFF, 0x1F3FF, VM_WRITE, VM_OPERATION, CREATE_THREAD). Tune by EDR mapping.
>       - SignerAllowList - Allowed module signers within browser processes (e.g., Microsoft, Google). Helps flag unsigned/unknown ImageLoad into browsers.
>       - InternalCIDR - Enterprise internal ranges or DNS suffixes to identify intranet pivoting via the browser.
>       - TimeWindow - Correlation interval (e.g., 10–20 minutes) linking privilege gain → access → modification → network usage.
>       - ParentAllowList - Legitimate tools that may automate browsers (e.g., Selenium drivers). Reduce FPs by allowlisting.
>       - UserContext - Scope analytics to high-value users, admin workstations, or servers where browsers shouldn’t be automated.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN1451-analytic-1451|AN1451 - Crafted ‘synful knock’ patterns toward routers/switches (same src hits interface/broadcast/network address on same port in short order) followed by ACL/telnet/SSH enablement or...]]
>     - Log Sources
>       - networkdevice:syslog - Config/ACL/line vty changes, service enable (telnet/ssh/http(s)), module reloads
>       - NSM:Flow - Port-knock pattern from one src to device unicast,broadcast,network addresses on same port within TimeWindowKnock
>     - Mutable Elements
>       - MgmtPortSet - Ports whose sudden enablement should alert (23, 22, 2323, 80/443, 4786).
>       - DeviceRole - Applies different thresholds to core/edge/branch devices.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1476-analytic-1476|AN1476 - Detects anomalous wireless connections such as unexpected SSID associations, failed or repeated authentication attempts, and connections outside of known geofenced networks. Def...]]
>     - Log Sources
>       - WinEventLog:Microsoft-Windows-WLAN-AutoConfig - EventCode=8001, 8002, 8003
>       - WinEventLog:Security - EventCode=4776, 4625
>     - Mutable Elements
>       - KnownSSIDList - Defines approved Wi-Fi SSIDs for the environment; deviations may indicate malicious connection attempts.
>       - GeoLocationContext - Correlates expected physical location of systems with observed Wi-Fi connections to detect anomalies.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1477-analytic-1477|AN1477 - Detects unauthorized wireless associations by monitoring wpa_supplicant logs, NetworkManager events, and system calls related to interface state changes. Anomalies include repea...]]
>     - Log Sources
>       - linux:syslog - New Wi-Fi connection established or repeated association failures
>       - auditd:SYSCALL - ioctl: Changes to wireless network interfaces (up, down, reassociate)
>     - Mutable Elements
>       - AllowedSSIDRegex - Regex-based whitelist of corporate SSIDs; anomalous matches indicate suspicious activity.
>       - RetryThreshold - Number of failed association attempts allowed before triggering detection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>   - [[kb/mitre/analytics/AN1478-analytic-1478|AN1478 - Detects unauthorized Wi-Fi associations and SSID scanning activity using unified logs and airport command telemetry. Anomalies include rapid SSID switching, connections to unapp...]]
>     - Log Sources
>       - macos:unifiedlog - Association and authentication events including failures and new SSIDs
>       - macos:osquery - query: Historical list of associated SSIDs compared against baseline
>     - Mutable Elements
>       - BaselineSSIDHistory - Historical record of corporate SSID associations per device; deviations may indicate rogue AP usage.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1496-analytic-1496|AN1496 - Processes not typically associated with encryption loading asymmetric crypto libraries (e.g., rsaenh.dll, crypt32.dll) and subsequently initiating outbound TLS/SSL connections w...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=3, 22
>     - Mutable Elements
>       - AllowedCryptoProcesses - Whitelist browsers, mail clients, or apps expected to use asymmetric crypto.
>       - CertificateAuthorityList - Baseline CA list for validating abnormal certs.
>       - HandshakeTimeout - Detection of incomplete or malformed handshakes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1515-analytic-1515|AN1515 - ESXi guest OS or management interface processes establishing unexpected external HTTPS connections. Defender perspective: monitor vmx or hostd processes making outbound web requ...]]
>     - Log Sources
>       - esxi:vmkernel - network session initiation with external HTTPS services
>       - esxi:hostd - file copy or datastore upload via HTTPS
>     - Mutable Elements
>       - DatastoreTransferThreshold - Threshold for outbound transfers from ESXi datastores.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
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
>   - [[kb/mitre/analytics/AN1599-analytic-1599|AN1599 - Suspicious process initiating outbound connections to web services without corresponding response or return traffic, indicative of one-way command channels.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - etw:Microsoft-Windows-WinINet - WinINet API telemetry
>     - Mutable Elements
>       - DestinationDomain - Can tune for popular web services (e.g., googleapis.com, github.com) based on threat actor tooling
>       - TimeWindow - May adjust temporal window to catch beaconing patterns (e.g., every 10-30 mins)
>       - ProcessName - Environment-specific tuning to exclude expected update or telemetry tools
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1630-analytic-1630|AN1630 - Defenders may observe adversary attempts to extract configuration data from management repositories by monitoring for anomalous SNMP queries, API calls, or protocol requests (e....]]
>     - Log Sources
>       - NSM:Flow - Unexpected or unauthorized inbound connections to SNMP, NETCONF, or RESTCONF services
>       - networkdevice:syslog - Authentication failures or unusual community string usage in SNMP queries
>     - Mutable Elements
>       - AuthorizedAdminIPs - Expected IP ranges or hosts permitted to query configuration repositories; deviations may indicate compromise.
>       - NormalAccessTimeWindow - Time periods when configuration queries normally occur; anomalies outside these windows may be suspicious.
>       - QueryVolumeThreshold - Number of queries allowed within a given period before an anomaly is triggered.
>       - ProtocolUsageBaseline - Expected usage of SNMP, NETCONF, or RESTCONF; deviations from baseline patterns may indicate misuse.
>     - Data Components
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN2029-analytic-2029|AN2029 - Process execution without GUI context (e.g., powershell.exe, wscript.exe) generates HTTP traffic with a spoofed User-Agent mimicking a legitimate browser. No corresponding UI ap...]]
>     - Log Sources
>       - NSM:Flow - Inbound HTTP POST with suspicious payload size or user-agent
>       - WinEventLog:Sysmon - EventCode=3, 22
>       - etw:Microsoft-Windows-Kernel-Process - API Calls
>     - Mutable Elements
>       - HeaderSignatureMatch - Specific HTTP header anomalies or patterns (e.g., spoofed User-Agent).
>       - UserAgentFingerprint - Flag browser-based sessions
>       - NonBrowserProcessList - List of non-browser binaries expected not to initiate web requests (e.g., powershell.exe, cscript.exe)
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0082-network-connection-creation|Network Connection Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
> - NSM:Flow - log entries indicating network connection initiation on macOS
> - auditd:SYSCALL - connect
> - auditd:SYSCALL - execve: Execs of chromium, google-chrome, firefox, libreoffice with http(s) in cmdline
> - auditd:SYSCALL - connect/sendto
> - auditd:SYSCALL - open or connect syscalls on /tmp/ssh-* or $SSH_AUTH_SOCK
> - auditd:SYSCALL - socket/connect with TLS context by unexpected process
> - auditd:SYSCALL - socket/bind: New bind() to a previously closed port shortly after the sequence.
> - auditd:SYSCALL - sendto/connect
> - auditd:SYSCALL - outbound connections
> - auditd:SYSCALL - socket/bind: Process binds to a new local port shortly after knock
> - auditd:SYSCALL - socket/connect calls showing SSH processes forwarding arbitrary ports
> - auditd:SYSCALL - openat,connect -k discovery
> - AWS:VPCFlowLogs - Outbound connection to 169.254.169.254 from EC2 workload
> - AWS:VPCFlowLogs - Large transfer volume (>20MB) from RDS IP range to external public IPs
> - AWS:VPCFlowLogs - High outbound traffic from new region resource
> - AWS:VPCFlowLogs - Outbound connections to port 22, 3389
> - AWS:VPCFlowLogs - Traffic observed on mirror destination instance
> - cni:netflow - outbound connection to internal or external APIs
> - ebpf:syscalls - socket connect
> - esxi:esxupdate - /var/log/esxupdate.log or /var/log/vmksummary.log
> - esxi:hostd - System service interactions
> - esxi:hostd - Service initiated connections
> - esxi:hostd - Service-Based Network Connection
> - esxi:vmkernel - protocol egress
> - esxi:vmkernel - network activity
> - esxi:vmkernel - None
> - esxi:vmkernel - network session initiation with external HTTPS services
> - linux:osquery - family=AF_PACKET or protocol raw; process name not in allowlist.
> - linux:syslog - network
> - linux:syslog - postfix/smtpd
> - linux:syslog - New Wi-Fi connection established or repeated association failures
> - linux:syslog - None
> - linux:Sysmon - EventCode=3, 22
> - macos:endpointsecurity - ES_EVENT_TYPE_NOTIFY_CONNECT
> - macos:osquery - process_events/socket_events
> - macos:osquery - execution of trusted tools interacting with external endpoints
> - macos:osquery - launchd or network_events
> - macos:osquery - process_events + launchd
> - macos:osquery - process_events, socket_events
> - macos:osquery - CONNECT: Long-lived connections from remote-control parents to external IPs/domains
> - macos:osquery - None
> - macos:unifiedlog - connection attempts
> - macos:unifiedlog - connection open
> - macos:unifiedlog - network connection events
> - macos:unifiedlog - First outbound connection from the same PID/user shortly after an inbound trigger.
> - macos:unifiedlog - network sessions initiated by remote desktop apps
> - macos:unifiedlog - Inbound connections to VNC/SSH ports
> - macos:unifiedlog - network
> - macos:unifiedlog - Outbound Traffic
> - macos:unifiedlog - None
> - macos:unifiedlog - networkd or socket
> - macos:unifiedlog - log stream network activity
> - macos:unifiedlog - Association and authentication events including failures and new SSIDs
> - Network - None
> - Network Traffic - None
> - networkdevice:Flow - Traffic from mirrored interface to mirror target IP
> - networkdevice:syslog - Dynamic route changes
> - NSM:Connections - web domain alerts
> - NSM:Connections - New outbound connection from Safari/Chrome/Firefox/Word
> - NSM:Connections - Outbound connections from newly spawned child processes or from the browser to uncommon endpoints or on anomalous ports
> - NSM:Connections - Outbound connection after script or installer launch
> - NSM:Firewall - Outbound Connections
> - NSM:Firewall - proxy or TLS inspection logs
> - NSM:Flow - New TCP/443 or TCP/80 to domain not previously seen for the user/host
> - NSM:Flow - conn.log
> - NSM:Flow - Outbound connection to *.tunnels.api.visualstudio.com or *.devtunnels.ms
> - NSM:Flow - Connections to *.devtunnels.ms or tunnels.api.visualstudio.com
> - NSM:Flow - HTTPs connection to tunnels.api.visualstudio.com
> - NSM:Flow - Outbound or inbound TFTP file transfers of ROMMON or firmware binaries
> - NSM:Flow - connection: TCP connections to ports 139/445 to multiple hosts
> - NSM:Flow - connection: SMB connections to multiple internal hosts
> - NSM:Flow - Outbound HTTP/S initiated by newly installed interpreter process
> - NSM:Flow - outbound connections to RMM services or to unusual destination ports
> - NSM:Flow - Multiple failed connections (conn_state=REJ/S0 or history has 'R') across distinct ports from the same src_ip followed by success to a specific port.
> - NSM:Flow - Sequence of REJ/S0 then SF success from same src_ip within TimeWindow.
> - NSM:Flow - Series of denied/closed flows to distinct ports then success to mgmt port from same src_ip within TimeWindow.
> - NSM:Flow - Outbound traffic spike through formerly blocked ports/subnets following config change
> - NSM:Flow - New egress to Internet by the same UID/host shortly after terminal exec
> - NSM:Flow - connection: Inbound connections to SSH or VPN ports
> - NSM:Flow - External access to container ports (2375, 6443)
> - NSM:Flow - remote access
> - NSM:Flow - Outbound Connections
> - NSM:Flow - connection attempts
> - NSM:Flow - High-volume or repeated SNMP GETBULK/GETNEXT queries from untrusted or external IPs
> - NSM:Flow - outbound connections from host during or immediately after image build
> - NSM:Flow - new outbound connection from browser/office lineage
> - NSM:Flow - new outbound connection from exploited lineage
> - NSM:Flow - Multiple failed connections to closed ports (history contains 'R' or conn_state in {REJ, S0}) followed by a successful handshake to a new port from same src within TimeWindowKnock
> - NSM:Flow - Closed-port hits followed by success from same src_ip
> - NSM:Flow - Port-knock pattern from one src to device unicast,broadcast,network addresses on same port within TimeWindowKnock
> - NSM:Flow - Unexpected inbound/outbound TFTP traffic for device image files
> - NSM:Flow - Unexpected or unauthorized inbound connections to SNMP, NETCONF, or RESTCONF services
> - snmp:access - GETBULK/GETNEXT requests for OIDs associated with configuration parameters
> - WinEventLog:Microsoft-Windows-Bits-Client/Operational - BITS job lifecycle events such as job create/modify/transfer/complete and URL/remote name fields
> - WinEventLog:Microsoft-Windows-WLAN-AutoConfig - EventCode=8001, 8002, 8003
> - WinEventLog:Security - EventCode=5156, 5157
> - WinEventLog:Sysmon - EventCode=3, 22
> - WinEventLog:System - EventCode=8001
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0082
