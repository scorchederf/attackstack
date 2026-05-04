---
aliases:
  - "DC0078"
  - "Network Traffic Flow"
canonical_id: "mitre:data_component:DC0078"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0078"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/data-components/DC0078"
generated: true
generated_at: "2026-05-04T08:12:46.337127+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0078-network-traffic-flow.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.274Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0078"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "None"
    name: "Network Traffic"
  -
    channel: "socket_events"
    name: "macos:osquery"
  -
    channel: "Unexpected flows between segmented networks or prohibited ports"
    name: "NSM:Flow"
  -
    channel: "Configuration change traps or policy enforcement failures"
    name: "snmp:config"
  -
    channel: "First-time outbound connections to package registries or unknown hosts immediately after restore/build"
    name: "NSM:Flow"
  -
    channel: "First-time egress to new registries/CDNs post-install/build"
    name: "NSM:Flow"
  -
    channel: "First-time egress to non-approved registries after dependency install"
    name: "NSM:Flow"
  -
    channel: "Outbound connections to TCP 139,445 and HTTP/HTTPS to WebDAV endpoints from workstation subnets"
    name: "NSM:Flow"
  -
    channel: "large outbound data flows or long-duration connections"
    name: "NSM:Flow"
  -
    channel: "egress > 90th percentile or frequent connection reuse"
    name: "AWS:VPCFlowLogs"
  -
    channel: "conn.log"
    name: "NSM:Flow"
  -
    channel: "socket/connect"
    name: "auditd:SYSCALL"
  -
    channel: "esxcli network vswitch or DNS resolver configuration updates"
    name: "esxi:syslog"
  -
    channel: "Network Events"
    name: "esxi:vobd"
  -
    channel: "TCP connections"
    name: "iptables:LOG"
  -
    channel: "connection metadata"
    name: "NSM:Flow"
  -
    channel: "DHCP Lease Granted"
    name: "wineventlog:dhcp"
  -
    channel: "LEASE_GRANTED"
    name: "NSM:Flow"
  -
    channel: "MAC not in allow-list acquiring IP (DHCP)"
    name: "NSM:Flow"
  -
    channel: "SMB over high port"
    name: "Windows Firewall Log"
  -
    channel: "Internal connection logging"
    name: "NSM:Connections"
  -
    channel: "pf firewall logs"
    name: "NSM:Flow"
  -
    channel: "/var/log/vmkernel.log"
    name: "esxi:vmkernel"
  -
    channel: "Inter-segment traffic"
    name: "NSM:Flow"
  -
    channel: "None"
    name: "NSM:Flow"
  -
    channel: "Long-lived or hijacked SSH sessions maintained with no active user activity"
    name: "NSM:Flow"
  -
    channel: "VPC/NSG flow logs for pod/instance egress to Internet or metadata"
    name: "AWS:VPCFlowLogs"
  -
    channel: "Suspicious outbound traffic from browser binary to non-standard domains"
    name: "macos:unifiedlog"
  -
    channel: "Abnormal browser traffic volume or destination"
    name: "NSM:Flow"
  -
    channel: "Outbound requests to domains not previously resolved or associated with phishing campaigns"
    name: "NSM:Flow"
  -
    channel: "Outbound traffic to domains/IPs not previously resolved, occurring shortly after attachment download or link click"
    name: "NSM:Flow"
  -
    channel: "NetworkConnection: bytes_sent >> bytes_received anomaly"
    name: "M365Defender:DeviceNetworkEvents"
  -
    channel: "outbound flows with bytes_out >> bytes_in"
    name: "PF:Logs"
  -
    channel: "network_flow: bytes_out >> bytes_in to external"
    name: "NSX:FlowLogs"
  -
    channel: "NetFlow/Zeek conn.log"
    name: "NSM:Flow"
  -
    channel: "Outbound data flows"
    name: "AWS:VPCFlowLogs"
  -
    channel: "Flow records with entropy signatures resembling symmetric encryption"
    name: "NSM:Flow"
  -
    channel: "flow records"
    name: "NSM:Flow"
  -
    channel: "flow records"
    name: "networkdevice:syslog"
  -
    channel: "HTTPS POST to known webhook URLs"
    name: "macos:unifiedlog"
  -
    channel: "Webhook registrations or repeated POST activity"
    name: "saas:api"
  -
    channel: "Source/destination IP translation inconsistent with intended policy"
    name: "NSM:Flow"
  -
    channel: "Unexpected NAT translation statistics or rule insertion events"
    name: "SNMP:DeviceLogs"
  -
    channel: "Sudden spike in incoming flows to web service ports from single/multiple IPs"
    name: "NSM:Flow"
  -
    channel: "Unusual volume of inbound packets from single source across short time interval"
    name: "AWS:VPCFlowLogs"
  -
    channel: "port 5900 inbound"
    name: "NSM:Flow"
  -
    channel: "TCP port 5900 open"
    name: "NSM:Flow"
  -
    channel: "inbound connection to port 5900"
    name: "NSM:firewall"
  -
    channel: "Outbound connections to 139/445 to multiple destinations"
    name: "NSM:Firewall"
  -
    channel: "High volume internal traffic with low entropy indicating looped or malicious DoS script"
    name: "VPCFlowLogs:All"
  -
    channel: "NetFlow/sFlow/PCAP"
    name: "NSM:Flow"
  -
    channel: "Outbound Network Flow"
    name: "NSM:Flow"
  -
    channel: "com.apple.network"
    name: "macos:unifiedlog"
  -
    channel: "Device-to-Device Deployment Flows"
    name: "NSM:Flow"
  -
    channel: "socket/connect syscalls"
    name: "auditd:SYSCALL"
  -
    channel: "outbound TCP/UDP traffic over unexpected port"
    name: "macos:unifiedlog"
  -
    channel: "ESXi service connections on unexpected ports"
    name: "esxi:vpxd"
  -
    channel: "OUTBOUND"
    name: "iptables:LOG"
  -
    channel: "tcp/udp"
    name: "macos:unifiedlog"
  -
    channel: "CLI network calls"
    name: "esxi:hostd"
  -
    channel: "Outbound traffic from suspicious new processes post-attachment execution"
    name: "NSM:Flow"
  -
    channel: "Suspicious anomalies in transmitted data integrity during application network operations"
    name: "macos:unifiedlog"
  -
    channel: "DNS resolution events leading to outbound traffic on unexpected ports"
    name: "esxi:syslog"
  -
    channel: "Outbound traffic to mining pools or proxies"
    name: "NSM:Flow"
  -
    channel: "Outbound flow logs to known mining pools"
    name: "AWS:VPCFlowLogs"
  -
    channel: "Outbound network traffic to mining proxies"
    name: "container:cni"
  -
    channel: "TLS session established by ESXi service to unapproved endpoint"
    name: "esxi:vpxd"
  -
    channel: "Session records with TLS-like byte patterns"
    name: "NSM:Flow"
  -
    channel: "HTTPS POST requests to pastebin.com or similar"
    name: "macos:unifiedlog"
  -
    channel: "new outbound connections from exploited process tree"
    name: "NetFlow:Flow"
  -
    channel: "new connections from exploited lineage"
    name: "NSM:Connections"
  -
    channel: "Unexpected route changes or duplicate gateway advertisements"
    name: "NSM:Flow"
  -
    channel: "EventCode=2004, 2005, 2006"
    name: "WinEventLog:Microsoft-Windows-Windows Firewall With Advanced Security/Firewall"
  -
    channel: "Knock pattern: repeated REJ/S0 across ≥MinSequenceLen ports from same src_ip then SF success."
    name: "NSM:Flow"
  -
    channel: "Firewall/PF anchor load or rule change events."
    name: "macos:unifiedlog"
  -
    channel: "Config/ACL changes, line vty transport input changes, telnet/ssh/http(s) enable, image/feature module changes."
    name: "networkdevice:syslog"
  -
    channel: "First-time egress to non-approved update hosts right after install/update"
    name: "NSM:Flow"
  -
    channel: "New outbound flows to non-approved vendor hosts post install"
    name: "NSM:Flow"
  -
    channel: "New/rare egress to non-approved update hosts after install"
    name: "NSM:Flow"
  -
    channel: "large outbound HTTPS uploads to repo domains"
    name: "NSM:Flow"
  -
    channel: "HTTPS traffic to repository domains"
    name: "esxi:vmkernel"
  -
    channel: "alert log"
    name: "NSM:Flow"
  -
    channel: "None"
    name: "esxi:vmkernel"
  -
    channel: "Outbound flow records"
    name: "NSM:Flow"
  -
    channel: "NetworkConnection: high out:in ratio, periodic beacons, protocol mismatch"
    name: "m365:defender"
  -
    channel: "high out:in ratio or fixed-size periodic flows"
    name: "PF:Logs"
  -
    channel: "network_flow: bytes_out >> bytes_in, fixed packet sizes/intervals to non-approved CIDRs"
    name: "NSM:Flow"
  -
    channel: "connect or sendto system call with burst pattern"
    name: "auditd:SYSCALL"
  -
    channel: "sudden burst in outgoing packets from same PID"
    name: "macos:unifiedlog"
  -
    channel: "source instance sends large volume of traffic in short window"
    name: "AWS:VPCFlowLogs"
  -
    channel: "session stats with bytes_out > bytes_in"
    name: "NSM:Flow"
  -
    channel: "session stats with bytes_out > bytes_in"
    name: "NIDS:Flow"
  -
    channel: "connection attempts and data transmission logs"
    name: "esxi:vpxa"
  -
    channel: "External traffic to remote access services"
    name: "PF:Logs"
  -
    channel: "High volumes of SYN/ACK packets with unacknowledged TCP handshakes"
    name: "NSM:Flow"
  -
    channel: "Outbound resolution to hidden service domains (e.g., `.onion`)"
    name: "dns:query"
  -
    channel: "conn.log + ssl.log with Tor fingerprinting"
    name: "NSM:Flow"
  -
    channel: "forwarded encrypted traffic"
    name: "macos:unifiedlog"
  -
    channel: "Relayed session pathing (multi-hop)"
    name: "NSM:Flow"
  -
    channel: "Outbound TCP SYN or UDP to multiple ports/hosts"
    name: "NSM:Flow"
  -
    channel: "container-level outbound traffic events"
    name: "containerd:runtime"
  -
    channel: "Multiple APs advertising the same SSID but with different BSSID/MAC or encryption type"
    name: "WLANLogs:Association"
  -
    channel: "socket_events"
    name: "linux:osquery"
  -
    channel: "ARP cache modification attempts observed through event tracing or security baselines"
    name: "WinEventLog:Security"
  -
    channel: "Gratuitous ARP replies with mismatched IP-MAC binding"
    name: "NSM:Flow"
  -
    channel: "ARP table updates inconsistent with expected gateway or DHCP lease assignments"
    name: "macos:unifiedlog"
  -
    channel: "networkd or com.apple.network"
    name: "macos:unifiedlog"
  -
    channel: "log stream 'eventMessage contains \"dns_request\"'"
    name: "macos:unifiedlog"
  -
    channel: "/var/log/syslog.log"
    name: "esxi:syslog"
  -
    channel: "CreateTrafficMirrorSession or ModifyTrafficMirrorTarget"
    name: "AWS:CloudTrail"
  -
    channel: "Config change: CLI/NETCONF/SNMP – 'monitor session', 'mirror port'"
    name: "networkdevice:syslog"
  -
    channel: "Outbound UDP floods targeting common reflection services with spoofed IP headers"
    name: "NSM:Flow"
  -
    channel: "Outbound UDP spikes to external reflector IPs"
    name: "macos:unifiedlog"
  -
    channel: "Large outbound UDP traffic to multiple public reflector IPs"
    name: "AWS:VPCFlowLogs"
  -
    channel: "High entropy domain queries with multiple NXDOMAINs"
    name: "macos:unifiedlog"
  -
    channel: "Frequent DNS queries with high entropy names or NXDOMAIN results"
    name: "esxi:syslog"
  -
    channel: "API communication"
    name: "vpxd.log"
  -
    channel: "Outbound Connection"
    name: "NSM:Connections"
  -
    channel: "Connection Tracking"
    name: "NSM:Flow"
  -
    channel: "pf firewall logs"
    name: "NSM:Firewall"
  -
    channel: "Flow Creation (NetFlow/sFlow)"
    name: "NSM:Flow"
  -
    channel: "conn.log, icmp.log"
    name: "NSM:Flow"
  -
    channel: "Abnormal SMB authentication attempts correlated with poisoned LLMNR/NBT-NS sessions"
    name: "NSM:Flow"
  -
    channel: "Gratuitous or duplicate DHCP OFFER packets from non-legitimate servers"
    name: "NSM:Flow"
  -
    channel: "Inbound on ports 5985/5986"
    name: "NSM:Connections"
  -
    channel: "Multiple IP addresses assigned to the same domain in rapid sequence"
    name: "linux:syslog"
  -
    channel: "Rapid domain-to-IP resolution changes for same domain"
    name: "macos:unifiedlog"
  -
    channel: "Frequent DNS resolution of same domain with rotating IPs"
    name: "esxi:syslog"
  -
    channel: "uncommon ports"
    name: "NSM:Flow"
  -
    channel: "alternate ports"
    name: "NSM:Flow"
  -
    channel: "None"
    name: "esxi:vpxd"
  -
    channel: "conn.log or flow data"
    name: "NSM:Flow"
  -
    channel: "egress log analysis"
    name: "esxi:vmkernel"
  -
    channel: "egress logs"
    name: "esxi:vmkernel"
  -
    channel: "High volume flows with incomplete TCP sessions or single-packet bursts"
    name: "NSM:Flow"
  -
    channel: "Knock pattern: multiple REJ/S0 to distinct closed ports then successful connection to service_port"
    name: "NSM:Flow"
  -
    channel: "Firewall rule enable/disable or listen socket changes"
    name: "macos:unifiedlog"
  -
    channel: "Config/ACL/line vty changes, service enable (telnet/ssh/http(s)), module reloads"
    name: "networkdevice:syslog"
  -
    channel: "ioctl: Changes to wireless network interfaces (up, down, reassociate)"
    name: "auditd:SYSCALL"
  -
    channel: "query: Historical list of associated SSIDs compared against baseline"
    name: "macos:osquery"
  -
    channel: "First-time egress from host after new install to unknown update endpoints"
    name: "NSM:Flow"
  -
    channel: "First-time egress to unknown registries/mirrors immediately after install"
    name: "NSM:Flow"
  -
    channel: "New egress from app just installed to unknown update endpoints"
    name: "NSM:Flow"
  -
    channel: "ESXi processes relaying traffic via SSH or unexpected ports"
    name: "esxi:vpxd"
  -
    channel: "Outbound connection to mining pool port (3333, 4444, 5555)"
    name: "NSM:Flow"
  -
    channel: "Outbound traffic to mining pool upon container launch"
    name: "NSM:Flow"
  -
    channel: "Flow records with RSA key exchange on unexpected port"
    name: "NSM:Flow"
  -
    channel: "Outbound connections from web server binaries (apache2, nginx, php-fpm) to unknown external IPs"
    name: "NSM:Flow"
  -
    channel: "sustained outbound HTTPS sessions with high data volume"
    name: "NSM:Flow"
  -
    channel: "Connections from IDE hosts to marketplace/tunnel domains"
    name: "NSM:Flow"
  -
    channel: "Outbound connections from IDE processes to marketplace/tunnel domains"
    name: "macos:unifiedlog"
  -
    channel: "large HTTPS outbound uploads"
    name: "NSM:Flow"
  -
    channel: "network flows to external cloud services"
    name: "esxi:vmkernel"
  -
    channel: "TCP port 22 traffic"
    name: "NSM:Flow"
  -
    channel: "port 22 access"
    name: "esxi:vmkernel"
  -
    channel: "Unexpected location resolution events or abnormal subscriber tracking requests"
    name: "TelecomLogs:MobilityEvents"
  -
    channel: "Unexpected subscriber tracking or abnormal mobility/location resolution activity"
    name: "TelecomLogs:MobilityEvents"
  -
    channel: "Application-layer protocol traffic exhibiting beacon-like periodicity, anomalous session structure, or protocol misuse patterns"
    name: "NSM:Flow"
  -
    channel: "App-attributed traffic exhibits multi-destination fan-out, sustained session bridging, or SOCKS-like relay behavior inconsistent with normal client-only mobile communication"
    name: "NSM:Flow"
mitre_mitigations: []
mitre_modified: "2026-04-09T17:32:30.362Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--a7f22107-02e5-4982-9067-6625d4a1765a"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/data-components/DC0078"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0004"
  - "mitre:analytic:AN0015"
  - "mitre:analytic:AN0021"
  - "mitre:analytic:AN0022"
  - "mitre:analytic:AN0023"
  - "mitre:analytic:AN0065"
  - "mitre:analytic:AN0077"
  - "mitre:analytic:AN0081"
  - "mitre:analytic:AN0084"
  - "mitre:analytic:AN0101"
  - "mitre:analytic:AN0110"
  - "mitre:analytic:AN0112"
  - "mitre:analytic:AN0161"
  - "mitre:analytic:AN0166"
  - "mitre:analytic:AN0169"
  - "mitre:analytic:AN0185"
  - "mitre:analytic:AN0186"
  - "mitre:analytic:AN0187"
  - "mitre:analytic:AN0204"
  - "mitre:analytic:AN0205"
  - "mitre:analytic:AN0206"
  - "mitre:analytic:AN0207"
  - "mitre:analytic:AN0208"
  - "mitre:analytic:AN0213"
  - "mitre:analytic:AN0217"
  - "mitre:analytic:AN0223"
  - "mitre:analytic:AN0252"
  - "mitre:analytic:AN0253"
  - "mitre:analytic:AN0299"
  - "mitre:analytic:AN0321"
  - "mitre:analytic:AN0345"
  - "mitre:analytic:AN0347"
  - "mitre:analytic:AN0348"
  - "mitre:analytic:AN0368"
  - "mitre:analytic:AN0370"
  - "mitre:analytic:AN0381"
  - "mitre:analytic:AN0404"
  - "mitre:analytic:AN0424"
  - "mitre:analytic:AN0425"
  - "mitre:analytic:AN0426"
  - "mitre:analytic:AN0427"
  - "mitre:analytic:AN0438"
  - "mitre:analytic:AN0440"
  - "mitre:analytic:AN0465"
  - "mitre:analytic:AN0490"
  - "mitre:analytic:AN0492"
  - "mitre:analytic:AN0504"
  - "mitre:analytic:AN0505"
  - "mitre:analytic:AN0506"
  - "mitre:analytic:AN0515"
  - "mitre:analytic:AN0587"
  - "mitre:analytic:AN0596"
  - "mitre:analytic:AN0597"
  - "mitre:analytic:AN0598"
  - "mitre:analytic:AN0627"
  - "mitre:analytic:AN0634"
  - "mitre:analytic:AN0635"
  - "mitre:analytic:AN0636"
  - "mitre:analytic:AN0638"
  - "mitre:analytic:AN0639"
  - "mitre:analytic:AN0640"
  - "mitre:analytic:AN0656"
  - "mitre:analytic:AN0704"
  - "mitre:analytic:AN0731"
  - "mitre:analytic:AN0742"
  - "mitre:analytic:AN0744"
  - "mitre:analytic:AN0745"
  - "mitre:analytic:AN0762"
  - "mitre:analytic:AN0763"
  - "mitre:analytic:AN0789"
  - "mitre:analytic:AN0798"
  - "mitre:analytic:AN0799"
  - "mitre:analytic:AN0826"
  - "mitre:analytic:AN0842"
  - "mitre:analytic:AN0843"
  - "mitre:analytic:AN0844"
  - "mitre:analytic:AN0845"
  - "mitre:analytic:AN0862"
  - "mitre:analytic:AN0863"
  - "mitre:analytic:AN0864"
  - "mitre:analytic:AN0896"
  - "mitre:analytic:AN0898"
  - "mitre:analytic:AN0923"
  - "mitre:analytic:AN0924"
  - "mitre:analytic:AN0925"
  - "mitre:analytic:AN0926"
  - "mitre:analytic:AN0927"
  - "mitre:analytic:AN0929"
  - "mitre:analytic:AN0930"
  - "mitre:analytic:AN0970"
  - "mitre:analytic:AN0971"
  - "mitre:analytic:AN0972"
  - "mitre:analytic:AN0989"
  - "mitre:analytic:AN0990"
  - "mitre:analytic:AN0991"
  - "mitre:analytic:AN1006"
  - "mitre:analytic:AN1013"
  - "mitre:analytic:AN1020"
  - "mitre:analytic:AN1021"
  - "mitre:analytic:AN1022"
  - "mitre:analytic:AN1023"
  - "mitre:analytic:AN1024"
  - "mitre:analytic:AN1058"
  - "mitre:analytic:AN1060"
  - "mitre:analytic:AN1069"
  - "mitre:analytic:AN1081"
  - "mitre:analytic:AN1091"
  - "mitre:analytic:AN1092"
  - "mitre:analytic:AN1093"
  - "mitre:analytic:AN1120"
  - "mitre:analytic:AN1123"
  - "mitre:analytic:AN1125"
  - "mitre:analytic:AN1131"
  - "mitre:analytic:AN1132"
  - "mitre:analytic:AN1141"
  - "mitre:analytic:AN1142"
  - "mitre:analytic:AN1143"
  - "mitre:analytic:AN1171"
  - "mitre:analytic:AN1179"
  - "mitre:analytic:AN1180"
  - "mitre:analytic:AN1181"
  - "mitre:analytic:AN1192"
  - "mitre:analytic:AN1227"
  - "mitre:analytic:AN1229"
  - "mitre:analytic:AN1230"
  - "mitre:analytic:AN1231"
  - "mitre:analytic:AN1232"
  - "mitre:analytic:AN1233"
  - "mitre:analytic:AN1256"
  - "mitre:analytic:AN1258"
  - "mitre:analytic:AN1274"
  - "mitre:analytic:AN1291"
  - "mitre:analytic:AN1313"
  - "mitre:analytic:AN1332"
  - "mitre:analytic:AN1333"
  - "mitre:analytic:AN1334"
  - "mitre:analytic:AN1376"
  - "mitre:analytic:AN1377"
  - "mitre:analytic:AN1378"
  - "mitre:analytic:AN1379"
  - "mitre:analytic:AN1390"
  - "mitre:analytic:AN1391"
  - "mitre:analytic:AN1392"
  - "mitre:analytic:AN1415"
  - "mitre:analytic:AN1416"
  - "mitre:analytic:AN1435"
  - "mitre:analytic:AN1448"
  - "mitre:analytic:AN1449"
  - "mitre:analytic:AN1450"
  - "mitre:analytic:AN1451"
  - "mitre:analytic:AN1477"
  - "mitre:analytic:AN1478"
  - "mitre:analytic:AN1480"
  - "mitre:analytic:AN1481"
  - "mitre:analytic:AN1482"
  - "mitre:analytic:AN1486"
  - "mitre:analytic:AN1490"
  - "mitre:analytic:AN1492"
  - "mitre:analytic:AN1500"
  - "mitre:analytic:AN1508"
  - "mitre:analytic:AN1512"
  - "mitre:analytic:AN1549"
  - "mitre:analytic:AN1550"
  - "mitre:analytic:AN1572"
  - "mitre:analytic:AN1574"
  - "mitre:analytic:AN1600"
  - "mitre:analytic:AN1602"
  - "mitre:analytic:AN1638"
  - "mitre:analytic:AN1640"
  - "mitre:analytic:AN1949"
  - "mitre:analytic:AN1953"
  - "mitre:analytic:AN1955"
  - "mitre:analytic:AN1962"
  - "mitre:analytic:AN1997"
  - "mitre:analytic:AN1999"
  - "mitre:analytic:AN2010"
  - "mitre:data_component:DC0078"
related_mitre_ids:
  - "DC0078"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T08:12:44.163959+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/data-components/DC0078"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Network Traffic Flow"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.1"
ws_path: "ws/mitre/data-components/DC0078-network-traffic-flow.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Summarized network packet data that captures session-level details such as source/destination IPs, ports, protocol types, timestamps, and data volume, without storing full packet payloads. This is commonly used for traffic analysis, anomaly detection, and network performance monitoring.

![[ws/mitre/data-components/DC0078-network-traffic-flow]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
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
>   - [[kb/mitre/analytics/AN0015-analytic-0015|AN0015 - From a defender’s perspective, suspicious bridging is observed when network devices begin allowing traffic that contradicts existing segmentation or access policies. Observable...]]
>     - Log Sources
>       - NSM:Flow - Unexpected flows between segmented networks or prohibited ports
>       - networkdevice:syslog - ACL/Firewall rule modification or new route injection
>     - Mutable Elements
>       - TimeWindow - Correlation window between configuration changes and abnormal traffic; tuned to match expected administrative change cycles.
>       - ApprovedChangeList - Known authorized ACL/firewall changes; suppresses noise from legitimate maintenance.
>       - GeoLocation - Geographic origin of new traffic patterns; helps distinguish benign remote offices from suspicious foreign access.
>       - TrafficVolumeThreshold - Volume of cross-segment traffic; tuned to detect large-scale lateral flows without flagging small test connections.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0084-analytic-0084|AN0084 - Virtual instances or workloads generating sustained outbound data rates, often to TOR, VPN, or proxy endpoints. Often coincides with unusual IAM usage or deployed scripts (e.g.,...]]
>     - Log Sources
>       - AWS:CloudTrail - StartInstances
>       - AWS:VPCFlowLogs - egress > 90th percentile or frequent connection reuse
>     - Mutable Elements
>       - InstanceType - High-throughput instance types are more likely to be targeted for hijacking.
>       - TrafficEgressThreshold - Customize detection thresholds based on cloud provider quotas or billing alerts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0080-instance-start|Instance Start]]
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
>   - [[kb/mitre/analytics/AN0110-analytic-0110|AN0110 - Monitor /var/log/audit/audit.log and DNS resolver logs for repeated failed lookups or connections to high-entropy domain names. Correlate suspicious DNS queries with process lin...]]
>     - Log Sources
>       - auditd:SYSCALL - socket/connect
>       - linux:syslog - Query to suspicious domain with high entropy or low reputation
>     - Mutable Elements
>       - DomainReputationFeed - Whitelist/blacklist tuned with external threat intel sources
>       - ProcessWhitelist - Known safe daemons that frequently query domains
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0112-analytic-0112|AN0112 - Monitor esxcli and syslog records for DNS resolver changes or repeated queries to unusual external domains by management agents. Detect unauthorized changes to VM or host networ...]]
>     - Log Sources
>       - esxi:syslog - esxcli network vswitch or DNS resolver configuration updates
>     - Mutable Elements
>       - ResolverConfigPaths - Expected resolvers or DNS forwarders in ESXi configurations
>       - ExternalDomainWhitelist - Set of trusted external domains expected for ESXi host activity
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0186-analytic-0186|AN0186 - Chain: (1) udev / kernel logs show hot-plug (USB/Thunderbolt/PCIe); (2) block device created by udisks/diskarbitration; (3) optional: new network interface or DHCP lease observe...]]
>     - Log Sources
>       - auditd:SYSCALL - mknod,open,openat
>       - linux:syslog - usb * new|thunderbolt|pci .* added|block.*: new .* device
>       - NSM:Flow - LEASE_GRANTED
>     - Mutable Elements
>       - BlocklistDeviceStrings - Indicators such as 'RubberDucky', 'BadUSB', unfamiliar USB-NIC chipsets.
>       - ServerClassesNoUSB - Hosts where any USB attach should alert (DCs, hypervisors).
>       - DHCPVlanScopes - Scopes allowed to issue leases for corp endpoints vs. guest/IoT.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0187-analytic-0187|AN0187 - Chain: (1) unified logs report IOUSBHost/IOThunderbolt device arrival; (2) diskarbitrationd attaches a new volume; (3) optional: config profile manipulation or new network inter...]]
>     - Log Sources
>       - macos:unifiedlog - Device attached|enumerated VID/PID
>       - macos:unifiedlog - mounted|appeared|DA: disk* attached
>       - NSM:Flow - MAC not in allow-list acquiring IP (DHCP)
>     - Mutable Elements
>       - ManagedUSBPolicy - MDM profile expectations for external media and Thunderbolt mode; deviations alert.
>       - KnownAppleAccessories - VID/PID for corporate-issued docks/keyboards.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0042-drive-creation|Drive Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0223-analytic-0223|AN0223 - Adversary targets cloud-hosted public endpoints. Chain: (1) ALB/ELB/Cloud LB logs show exploit-like inputs or error spikes → (2) workload spawns shell or reaches metadata API →...]]
>     - Log Sources
>       - ALB:HTTPLogs - AWS ALB/ELB/GCP/Azure Application Gateway HTTP logs with unusual methods, long URIs, serialized payloads, 4xx/5xx bursts
>       - AWS:VPCFlowLogs - VPC/NSG flow logs for pod/instance egress to Internet or metadata
>     - Mutable Elements
>       - LBProjects - Cloud accounts/subscriptions/regions to include.
>       - ErrorBurst - 5xx/4xx per client threshold.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0370-analytic-0370|AN0370 - Detects access to cloud APIs or CLI tools to move or sync files from sensitive buckets to external endpoints using protocols like HTTPS or S3 APIs.]]
>     - Log Sources
>       - AWS:CloudTrail - GetObject, CopyObject
>       - AWS:VPCFlowLogs - Outbound data flows
>     - Mutable Elements
>       - IAMRoleContext - Detect unauthorized use of roles for cloud storage manipulation.
>       - GeoDestinationThreshold - Alert on outbound flows to geo-locations not seen in training baseline.
>     - Data Components
>       - [[kb/mitre/data-components/DC0025-cloud-storage-access|Cloud Storage Access]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0404-analytic-0404|AN0404 - Flows showing encrypted payloads with high entropy not matching TLS handshake patterns, particularly when occurring on non-standard ports. Defender observes NetFlow/IPFIX byte d...]]
>     - Log Sources
>       - NSM:Flow - Flow records with entropy signatures resembling symmetric encryption
>       - NSM:Connections - Symmetric encryption detected without TLS handshake sequence
>     - Mutable Elements
>       - PortProfiles - Baseline expected encryption by port/protocol.
>       - TrafficVolumeThreshold - Volume thresholds for distinguishing benign VPN traffic from hidden C2.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0440-analytic-0440|AN0440 - Suspicious SaaS tenant activity involving webhook configurations pointing to external or untrusted domains. Defender perspective: repeated automated exports or suspicious webhoo...]]
>     - Log Sources
>       - m365:unified - Set-Mailbox, Add-InboxRule, RegisterWebhook
>       - saas:api - Webhook registrations or repeated POST activity
>     - Mutable Elements
>       - WebhookRegistrations - Monitor new webhook creation events in SaaS environments.
>       - ExternalDomains - Flag webhooks pointing to domains not owned by the enterprise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0465-analytic-0465|AN0465 - Defenders may observe unauthorized or anomalous changes to NAT configurations, including the addition of new translation rules or modifications to existing ones. Suspicious beha...]]
>     - Log Sources
>       - networkdevice:config - NAT table modification (add/update/delete rule)
>       - NSM:Flow - Source/destination IP translation inconsistent with intended policy
>     - Mutable Elements
>       - TimeWindow - Time correlation window between NAT rule change and unexpected traffic; adjustable to align with change management practices.
>       - AuthorizedNATRules - Whitelist of approved NAT policies and rules; prevents false positives from legitimate operations.
>       - TrafficVolumeThreshold - Threshold for abnormal traffic across NAT; tuned to differentiate testing from large-scale exfiltration or bridging.
>       - InterfaceScope - Specific interfaces or zones monitored for NAT translation; allows tuning for internal vs. external-facing boundaries.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0490-analytic-0490|AN0490 - Excessive inbound HTTP or TLS connections to services such as Apache or Nginx, causing worker thread exhaustion or segmentation faults.]]
>     - Log Sources
>       - auditd:SYSCALL - High frequency of accept(), read(), or SSL_read() syscalls tied to nginx/apache processes
>       - NSM:Flow - Sudden spike in incoming flows to web service ports from single/multiple IPs
>       - linux:syslog - Repetitive HTTP 408, 500, or 503 errors logged within short timeframe
>     - Mutable Elements
>       - ErrorCodeWindow - Tunable count of specific HTTP error codes in timeframe
>       - ConnectionRateThreshold - Defines number of connections per second considered anomalous
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0627-analytic-0627|AN0627 - Detects central router or switch config management tools (e.g., FortiManager, Cisco Prime) triggering device reboots or config pushes using abnormal accounts or IPs.]]
>     - Log Sources
>       - networkdevice:syslog - config push events
>       - NSM:Flow - Device-to-Device Deployment Flows
>     - Mutable Elements
>       - PushSourceAllowList - Devices or IPs allowed to push firmware or scripts
>       - AuthUserPattern - Expected CLI or API user performing configuration
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0636-analytic-0636|AN0636 - VM services or management daemons communicating on ports not defined by VMware defaults, such as vpxa or hostd processes initiating traffic over high-numbered or unexpected ports.]]
>     - Log Sources
>       - esxi:vpxd - ESXi service connections on unexpected ports
>       - esxcli:network - listening sockets bound to non-standard ports
>     - Mutable Elements
>       - ESXiAllowedPorts - Default VMware service ports that should not be flagged.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0704-analytic-0704|AN0704 - Monitor system APIs such as CFNetwork and SecureTransport for anomalies in transmitted data streams. Detect mismatches in file hashes or SSL/TLS downgrade attempts that enable m...]]
>     - Log Sources
>       - macos:unifiedlog - Suspicious anomalies in transmitted data integrity during application network operations
>       - macos:osquery - CALCULATE: Integrity validation of transmitted data via hash checks
>     - Mutable Elements
>       - TLSValidationRules - Custom rules for enforcing HTTPS/TLS integrity checks to prevent downgrade manipulation.
>       - AllowedApps - Whitelisted macOS apps permitted to transmit critical data.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN0731-analytic-0731|AN0731 - Analyze ESXi syslogs for management agents or VMs making outbound connections to dynamically calculated ports derived from DNS responses. Cross-check with VM traffic baselines t...]]
>     - Log Sources
>       - esxi:syslog - DNS resolution events leading to outbound traffic on unexpected ports
>     - Mutable Elements
>       - ManagementPlaneIPs - Known trusted ESXi management plane IPs to exclude from alerts
>       - DomainReputationFeed - Integrate external feeds for reputation context on DNS-derived domains
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0762-analytic-0762|AN0762 - VMware management daemons or guest processes initiating encrypted connections outside expected vCenter, update servers, or internal comms. Defender identifies hostd or vpxa init...]]
>     - Log Sources
>       - esxi:vpxd - TLS session established by ESXi service to unapproved endpoint
>       - esxi:vmkernel - Inspection of sockets showing encrypted sessions from non-baseline processes
>     - Mutable Elements
>       - AllowedMgmtHosts - Baseline approved endpoints for vCenter or update services.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0763-analytic-0763|AN0763 - Unusual TLS tunnels through ports not normally encrypted (e.g., TLS on port 8080, 53). Defender sees NetFlow/IPFIX or packet inspection indicating high-entropy traffic volumes a...]]
>     - Log Sources
>       - NSM:Flow - Session records with TLS-like byte patterns
>       - NSM:Connections - Abnormal certificate chains or non-standard ports carrying TLS
>     - Mutable Elements
>       - PortProfiles - Define expected TLS port usage to flag anomalies.
>       - TrafficAsymmetryRatio - Sent/received byte thresholds to catch hidden C2.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN0898-analytic-0898|AN0898 - ESXi host processes (vmx, hostd) initiating HTTPS sessions toward external code repositories. Defender perspective: detect datastore reads followed by outbound web traffic incon...]]
>     - Log Sources
>       - esxi:hostd - datastore file access
>       - esxi:vmkernel - HTTPS traffic to repository domains
>     - Mutable Elements
>       - DatastoreTransferThreshold - Amount of data moved from datastore to external services before raising alert.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1024-analytic-1024|AN1024 - Encrypted traffic or ICMP tunneling from border routers to internal routers or unknown external IPs. Forwarded traffic shows consistent hop-to-hop relaying without matching conf...]]
>     - Log Sources
>       - NSM:Flow - Relayed session pathing (multi-hop)
>       - NSM:Firewall - Outbound encrypted traffic
>       - networkdevice:syslog - Custom firmware or routing changes
>     - Mutable Elements
>       - VPNConfigWhitelist - Define allowed internal router communication paths.
>       - ICMPPayloadEntropy - High entropy ICMP payloads may indicate tunneling activity.
>       - RelayChainSignature - Track known multi-hop pattern signatures or port hopping techniques.
>     - Data Components
>       - [[kb/mitre/data-components/DC0004-firmware-modification|Firmware Modification]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1069-analytic-1069|AN1069 - Detects rogue Wi-Fi access points broadcasting the same SSID as legitimate APs with stronger signal strength, unexpected MAC/BSSID values, or inconsistent encryption settings. C...]]
>     - Log Sources
>       - WLANLogs:Association - Multiple APs advertising the same SSID but with different BSSID/MAC or encryption type
>       - NSM:Flow - Probe responses from unauthorized APs responding to client probe requests
>       - networkdevice:syslog - Failed authentication requests redirected to non-standard portals
>     - Mutable Elements
>       - KnownSSIDs - Baseline of authorized SSIDs; deviations may indicate rogue AP.
>       - AllowedBSSIDs - Whitelist of BSSID/MAC addresses mapped to corporate SSIDs.
>       - SignalStrengthThreshold - Used to flag unusually strong signals from unexpected APs.
>       - CaptivePortalDomains - Trusted login domains; unrecognized portals may be malicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1092-analytic-1092|AN1092 - Detects suspicious gratuitous ARP responses or inconsistent IP-to-MAC mappings using auditd and packet capture. Behavioral focus is on unsolicited replies overriding legitimate...]]
>     - Log Sources
>       - auditd:SYSCALL - setsockopt, ioctl modifying ARP entries
>       - NSM:Flow - Gratuitous ARP replies with mismatched IP-MAC binding
>     - Mutable Elements
>       - AllowedARPUpdates - Expected legitimate IP-to-MAC updates for servers or virtual routers.
>       - AlertThreshold - Number of anomalous ARP packets per second before triggering detection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1093-analytic-1093|AN1093 - Detects anomalous ARP cache changes and unsolicited ARP broadcasts using unified logs and packet capture. Behavioral detection includes multiple IP addresses mapped to the same...]]
>     - Log Sources
>       - macos:unifiedlog - ARP table updates inconsistent with expected gateway or DHCP lease assignments
>       - NSM:Flow - Excessive gratuitous ARP replies on local subnet
>     - Mutable Elements
>       - GatewayMACBaseline - Known MAC addresses for gateways or DHCP servers; used to detect spoofed ARP entries.
>       - CorrelationDepth - How many ARP inconsistencies to tolerate before escalating detection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1123-analytic-1123|AN1123 - Detects scripting environments (AppleScript, osascript, curl) or non-native tools performing DNS queries with encoded subdomains, often used for data exfiltration or beaconing.]]
>     - Log Sources
>       - macos:unifiedlog - log stream 'eventMessage contains "dns_request"'
>     - Mutable Elements
>       - EntropyThreshold - Tunable threshold for randomness in subdomain labels
>       - UncommonProcessContext - Filters on user-launched or cron-based queries
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>   - [[kb/mitre/analytics/AN1125-analytic-1125|AN1125 - Detects unusual outbound DNS traffic from ESXi hosts, often from shell scripts, custom daemons, or malicious VIBs interacting with external DNS infrastructure outside the manage...]]
>     - Log Sources
>       - esxi:syslog - /var/log/syslog.log
>       - NSM:FLow - dns.log
>     - Mutable Elements
>       - OutboundDNSVolume - Threshold for data volume and frequency from ESXi IPs
>       - KnownGoodVIBs - Baseline known packages for allowlist comparison
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1179-analytic-1179|AN1179 - Identify processes issuing repeated DNS queries to random-looking domains with abnormal entropy or word concatenations. Correlate resolver logs with high NXDOMAIN rates and audi...]]
>     - Log Sources
>       - auditd:SYSCALL - socket/connect
>       - linux:syslog - Multiple NXDOMAIN responses and high entropy domains
>     - Mutable Elements
>       - NXDOMAINThreshold - Ratio of failed queries triggering alert (e.g., >40%)
>       - DomainAge - Flag queries to domains registered in last 7–30 days
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1181-analytic-1181|AN1181 - Use ESXi syslogs to track abnormal DNS query patterns from management agents or VMs. Identify high-frequency, low-TTL, or unresolvable domains as suspicious. Correlate with unus...]]
>     - Log Sources
>       - esxi:syslog - Frequent DNS queries with high entropy names or NXDOMAIN results
>     - Mutable Elements
>       - ResolverConfigPaths - Expected resolver settings for ESXi hosts
>       - DomainWhitelist - Trusted external domains for hypervisor operations
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1256-analytic-1256|AN1256 - Unsigned binaries or interpreted scripts initiating non-standard protocols (ICMP, UDP, SOCKS) outside of baseline network behavior.]]
>     - Log Sources
>       - macos:unifiedlog - com.apple.network
>       - NSM:Flow - ICMP/UDP monitoring (tcpdump, Wireshark, Zeek)
>     - Mutable Elements
>       - UnsignedBinaryNetworkUsage - Detection threshold for unsigned or transient binaries making ICMP/UDP calls.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1258-analytic-1258|AN1258 - Non-standard port/protocol pairings or low-entropy ICMP traffic resembling tunneling patterns (e.g., fixed-size pings with delays).]]
>     - Log Sources
>       - NSM:Firewall - ICMP/UDP protocol anomaly
>       - NSM:Flow - conn.log, icmp.log
>     - Mutable Elements
>       - ProtocolEntropyThreshold - ICMP/UDP packet content entropy filter to identify encoded payloads.
>       - SessionDurationThreshold - Long ICMP/UDP sessions beyond expected limits (e.g., >5min).
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1274-analytic-1274|AN1274 - Detects anomalous network traffic on UDP 5355 (LLMNR) and UDP 137 (NBT-NS) combined with unauthorized SMB relay attempts, registry modifications re-enabling multicast name resol...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4697
>       - WinEventLog:Security - Registry key modification HKLM\Software\Policies\Microsoft\Windows NT\DNSClient\EnableMulticast
>       - NSM:Flow - Unusual responses to LLMNR (UDP 5355) or NBT-NS (UDP 137) queries from unauthorized hosts
>       - NSM:Flow - Abnormal SMB authentication attempts correlated with poisoned LLMNR/NBT-NS sessions
>     - Mutable Elements
>       - TrustedResponderList - Defines expected LLMNR/NBT-NS responders to tune out legitimate services.
>       - TimeWindow - Correlation period for linking poisoned name resolution with SMB relay attempts.
>       - SMBServiceBaseline - Normal services and SMB relay patterns in the enterprise environment.
>     - Data Components
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1291-analytic-1291|AN1291 - Detects rogue DHCP activity by monitoring syslog for dhclient messages assigning unauthorized DNS/gateway values. Packet capture or IDS can detect multiple competing DHCP OFFERs...]]
>     - Log Sources
>       - linux:syslog - suspicious DHCP lease assignment with unexpected DNS or gateway
>       - NSM:Flow - Gratuitous or duplicate DHCP OFFER packets from non-legitimate servers
>     - Mutable Elements
>       - AllowedDHCPMACs - Expected MAC addresses of DHCP servers on subnet.
>       - DHCPLeaseChangeThreshold - Number of suspicious DHCP leases before raising an alert.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1332-analytic-1332|AN1332 - Monitor resolver logs and auditd events for domains resolving to a rotating set of IPs within very short TTL intervals. Correlate high query rates from non-browser applications...]]
>     - Log Sources
>       - auditd:SYSCALL - socket/connect
>     - Mutable Elements
>       - TTLThreshold - Minimum TTL value considered suspicious (e.g., < 60 seconds)
>       - DomainReputationFeed - External TI feed to exclude benign CDN or load balancer behavior
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1334-analytic-1334|AN1334 - Monitor ESXi syslog and esxcli outputs for abnormal DNS resolver behavior, such as frequent domain-to-IP changes or unauthorized modifications of DNS settings used by management...]]
>     - Log Sources
>       - esxi:syslog - Frequent DNS resolution of same domain with rotating IPs
>     - Mutable Elements
>       - ResolverConfigPaths - Whitelist of expected DNS resolvers configured on ESXi
>       - ExternalDomainWhitelist - Known trusted external domains for hypervisor services
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1435-analytic-1435|AN1435 - Flooding tools like hping3 or nping sending large volumes of packets across multiple ports or IPs]]
>     - Log Sources
>       - auditd:SYSCALL - Execution of network stress tools or anomalies in socket/syscall behavior
>       - NSM:Flow - High volume flows with incomplete TCP sessions or single-packet bursts
>     - Mutable Elements
>       - PacketRateThreshold - Packets per second beyond normal behavior
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1486-analytic-1486|AN1486 - VMware daemons or user processes encapsulating traffic (e.g., guest VMs tunneling via hostd). Defender sees network services inside ESXi creating flows inconsistent with managem...]]
>     - Log Sources
>       - esxi:vpxd - ESXi processes relaying traffic via SSH or unexpected ports
>       - esxcli:network - listening sockets bound with non-standard encapsulated protocols
>     - Mutable Elements
>       - ESXiServiceProfiles - Baseline allowed services and expected ports for ESXi management.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1500-analytic-1500|AN1500 - Encrypted sessions detected with asymmetric key exchange anomalies on non-standard ports or with invalid/malformed certs. Defender correlates NetFlow/IPFIX with IDS/IPS detectin...]]
>     - Log Sources
>       - NSM:Flow - Flow records with RSA key exchange on unexpected port
>       - IDS:TLSInspection - Malformed certs, incomplete asymmetric handshakes, or invalid CAs
>     - Mutable Elements
>       - PortProfiles - Define expected ports for asymmetric cryptography (e.g., 443, 993).
>       - CertValidationPolicy - Thresholds for rejecting untrusted/self-signed certs.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1602-analytic-1602|AN1602 - ESXi shell or scheduled tasks initiating outbound HTTPS to known public services without inbound return or loggable response, used to fetch instructions.]]
>     - Log Sources
>       - esxi:hostd - CLI network calls
>     - Mutable Elements
>       - ScheduledTaskName - Can tune for task names used to execute curl-based outbound requests
>       - DestinationIP - Scoped by environment to exclude known legitimate CDNs
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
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
>   - [[kb/mitre/analytics/AN1949-analytic-1949|AN1949 - Monitoring the content of network traffic can help detect patterns associated with active scanning activities. This can include identifying repeated connection attempts, unusual...]]
>     - Log Sources
>       - Network Traffic - None
>       - Network Traffic - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1953-analytic-1953|AN1953 - Monitor social media traffic for suspicious activity, including messages requesting information as well as abnormal file or data transfers (especially those involving unknown, o...]]
>     - Log Sources
>       - Application Log - None
>       - Network Traffic - None
>       - Network Traffic - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1955-analytic-1955|AN1955 - Monitor and analyze traffic patterns and packet inspection associated to protocol(s) that do not follow the expected protocol standards and traffic flows (e.g extraneous packets...]]
>     - Log Sources
>       - Network Traffic - None
>       - Application Log - None
>       - Network Traffic - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1962-analytic-1962|AN1962 - Monitor network data for uncommon data flows. Processes utilizing the network that do not normally have network communication or have never been seen before are suspicious. Moni...]]
>     - Log Sources
>       - Network Traffic - None
>       - Network Traffic - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1997-analytic-1997|AN1997 - Monitor network data for uncommon data flows. Processes utilizing the network that do not normally have network communication or have never been seen before are suspicious. Moni...]]
>     - Log Sources
>       - Network Traffic - None
>       - Application Log - None
>       - Network Traffic - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1999-analytic-1999|AN1999 - Monitor and analyze traffic patterns and packet inspection associated to protocol(s) that do not follow the expected protocol standards and traffic flows (e.g extraneous packets...]]
>     - Log Sources
>       - Network Traffic - None
>       - Network Traffic - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN2010-analytic-2010|AN2010 - Monitor for suspicious email activity, such as numerous accounts receiving messages from a single unusual/unknown sender. Filtering based on DKIM+SPF or header analysis can help...]]
>     - Log Sources
>       - Application Log - None
>       - Network Traffic - None
>       - Network Traffic - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - Network Traffic - None
> - macos:osquery - socket_events
> - NSM:Flow - Unexpected flows between segmented networks or prohibited ports
> - snmp:config - Configuration change traps or policy enforcement failures
> - NSM:Flow - First-time outbound connections to package registries or unknown hosts immediately after restore/build
> - NSM:Flow - First-time egress to new registries/CDNs post-install/build
> - NSM:Flow - First-time egress to non-approved registries after dependency install
> - NSM:Flow - Outbound connections to TCP 139,445 and HTTP/HTTPS to WebDAV endpoints from workstation subnets
> - NSM:Flow - large outbound data flows or long-duration connections
> - AWS:VPCFlowLogs - egress > 90th percentile or frequent connection reuse
> - NSM:Flow - conn.log
> - auditd:SYSCALL - socket/connect
> - esxi:syslog - esxcli network vswitch or DNS resolver configuration updates
> - esxi:vobd - Network Events
> - iptables:LOG - TCP connections
> - NSM:Flow - connection metadata
> - wineventlog:dhcp - DHCP Lease Granted
> - NSM:Flow - LEASE_GRANTED
> - NSM:Flow - MAC not in allow-list acquiring IP (DHCP)
> - Windows Firewall Log - SMB over high port
> - NSM:Connections - Internal connection logging
> - NSM:Flow - pf firewall logs
> - esxi:vmkernel - /var/log/vmkernel.log
> - NSM:Flow - Inter-segment traffic
> - NSM:Flow - None
> - NSM:Flow - Long-lived or hijacked SSH sessions maintained with no active user activity
> - AWS:VPCFlowLogs - VPC/NSG flow logs for pod/instance egress to Internet or metadata
> - macos:unifiedlog - Suspicious outbound traffic from browser binary to non-standard domains
> - NSM:Flow - Abnormal browser traffic volume or destination
> - NSM:Flow - Outbound requests to domains not previously resolved or associated with phishing campaigns
> - NSM:Flow - Outbound traffic to domains/IPs not previously resolved, occurring shortly after attachment download or link click
> - M365Defender:DeviceNetworkEvents - NetworkConnection: bytes_sent >> bytes_received anomaly
> - PF:Logs - outbound flows with bytes_out >> bytes_in
> - NSX:FlowLogs - network_flow: bytes_out >> bytes_in to external
> - NSM:Flow - NetFlow/Zeek conn.log
> - AWS:VPCFlowLogs - Outbound data flows
> - NSM:Flow - Flow records with entropy signatures resembling symmetric encryption
> - NSM:Flow - flow records
> - networkdevice:syslog - flow records
> - macos:unifiedlog - HTTPS POST to known webhook URLs
> - saas:api - Webhook registrations or repeated POST activity
> - NSM:Flow - Source/destination IP translation inconsistent with intended policy
> - SNMP:DeviceLogs - Unexpected NAT translation statistics or rule insertion events
> - NSM:Flow - Sudden spike in incoming flows to web service ports from single/multiple IPs
> - AWS:VPCFlowLogs - Unusual volume of inbound packets from single source across short time interval
> - NSM:Flow - port 5900 inbound
> - NSM:Flow - TCP port 5900 open
> - NSM:firewall - inbound connection to port 5900
> - NSM:Firewall - Outbound connections to 139/445 to multiple destinations
> - VPCFlowLogs:All - High volume internal traffic with low entropy indicating looped or malicious DoS script
> - NSM:Flow - NetFlow/sFlow/PCAP
> - NSM:Flow - Outbound Network Flow
> - macos:unifiedlog - com.apple.network
> - NSM:Flow - Device-to-Device Deployment Flows
> - auditd:SYSCALL - socket/connect syscalls
> - macos:unifiedlog - outbound TCP/UDP traffic over unexpected port
> - esxi:vpxd - ESXi service connections on unexpected ports
> - iptables:LOG - OUTBOUND
> - macos:unifiedlog - tcp/udp
> - esxi:hostd - CLI network calls
> - NSM:Flow - Outbound traffic from suspicious new processes post-attachment execution
> - macos:unifiedlog - Suspicious anomalies in transmitted data integrity during application network operations
> - esxi:syslog - DNS resolution events leading to outbound traffic on unexpected ports
> - NSM:Flow - Outbound traffic to mining pools or proxies
> - AWS:VPCFlowLogs - Outbound flow logs to known mining pools
> - container:cni - Outbound network traffic to mining proxies
> - esxi:vpxd - TLS session established by ESXi service to unapproved endpoint
> - NSM:Flow - Session records with TLS-like byte patterns
> - macos:unifiedlog - HTTPS POST requests to pastebin.com or similar
> - NetFlow:Flow - new outbound connections from exploited process tree
> - NSM:Connections - new connections from exploited lineage
> - NSM:Flow - Unexpected route changes or duplicate gateway advertisements
> - WinEventLog:Microsoft-Windows-Windows Firewall With Advanced Security/Firewall - EventCode=2004, 2005, 2006
> - NSM:Flow - Knock pattern: repeated REJ/S0 across ≥MinSequenceLen ports from same src_ip then SF success.
> - macos:unifiedlog - Firewall/PF anchor load or rule change events.
> - networkdevice:syslog - Config/ACL changes, line vty transport input changes, telnet/ssh/http(s) enable, image/feature module changes.
> - NSM:Flow - First-time egress to non-approved update hosts right after install/update
> - NSM:Flow - New outbound flows to non-approved vendor hosts post install
> - NSM:Flow - New/rare egress to non-approved update hosts after install
> - NSM:Flow - large outbound HTTPS uploads to repo domains
> - esxi:vmkernel - HTTPS traffic to repository domains
> - NSM:Flow - alert log
> - esxi:vmkernel - None
> - NSM:Flow - Outbound flow records
> - m365:defender - NetworkConnection: high out:in ratio, periodic beacons, protocol mismatch
> - PF:Logs - high out:in ratio or fixed-size periodic flows
> - NSM:Flow - network_flow: bytes_out >> bytes_in, fixed packet sizes/intervals to non-approved CIDRs
> - auditd:SYSCALL - connect or sendto system call with burst pattern
> - macos:unifiedlog - sudden burst in outgoing packets from same PID
> - AWS:VPCFlowLogs - source instance sends large volume of traffic in short window
> - NSM:Flow - session stats with bytes_out > bytes_in
> - NIDS:Flow - session stats with bytes_out > bytes_in
> - esxi:vpxa - connection attempts and data transmission logs
> - PF:Logs - External traffic to remote access services
> - NSM:Flow - High volumes of SYN/ACK packets with unacknowledged TCP handshakes
> - dns:query - Outbound resolution to hidden service domains (e.g., `.onion`)
> - NSM:Flow - conn.log + ssl.log with Tor fingerprinting
> - macos:unifiedlog - forwarded encrypted traffic
> - NSM:Flow - Relayed session pathing (multi-hop)
> - NSM:Flow - Outbound TCP SYN or UDP to multiple ports/hosts
> - containerd:runtime - container-level outbound traffic events
> - WLANLogs:Association - Multiple APs advertising the same SSID but with different BSSID/MAC or encryption type
> - linux:osquery - socket_events
> - WinEventLog:Security - ARP cache modification attempts observed through event tracing or security baselines
> - NSM:Flow - Gratuitous ARP replies with mismatched IP-MAC binding
> - macos:unifiedlog - ARP table updates inconsistent with expected gateway or DHCP lease assignments
> - macos:unifiedlog - networkd or com.apple.network
> - macos:unifiedlog - log stream 'eventMessage contains "dns_request"'
> - esxi:syslog - /var/log/syslog.log
> - AWS:CloudTrail - CreateTrafficMirrorSession or ModifyTrafficMirrorTarget
> - networkdevice:syslog - Config change: CLI/NETCONF/SNMP – 'monitor session', 'mirror port'
> - NSM:Flow - Outbound UDP floods targeting common reflection services with spoofed IP headers
> - macos:unifiedlog - Outbound UDP spikes to external reflector IPs
> - AWS:VPCFlowLogs - Large outbound UDP traffic to multiple public reflector IPs
> - macos:unifiedlog - High entropy domain queries with multiple NXDOMAINs
> - esxi:syslog - Frequent DNS queries with high entropy names or NXDOMAIN results
> - vpxd.log - API communication
> - NSM:Connections - Outbound Connection
> - NSM:Flow - Connection Tracking
> - NSM:Firewall - pf firewall logs
> - NSM:Flow - Flow Creation (NetFlow/sFlow)
> - NSM:Flow - conn.log, icmp.log
> - NSM:Flow - Abnormal SMB authentication attempts correlated with poisoned LLMNR/NBT-NS sessions
> - NSM:Flow - Gratuitous or duplicate DHCP OFFER packets from non-legitimate servers
> - NSM:Connections - Inbound on ports 5985/5986
> - linux:syslog - Multiple IP addresses assigned to the same domain in rapid sequence
> - macos:unifiedlog - Rapid domain-to-IP resolution changes for same domain
> - esxi:syslog - Frequent DNS resolution of same domain with rotating IPs
> - NSM:Flow - uncommon ports
> - NSM:Flow - alternate ports
> - esxi:vpxd - None
> - NSM:Flow - conn.log or flow data
> - esxi:vmkernel - egress log analysis
> - esxi:vmkernel - egress logs
> - NSM:Flow - High volume flows with incomplete TCP sessions or single-packet bursts
> - NSM:Flow - Knock pattern: multiple REJ/S0 to distinct closed ports then successful connection to service_port
> - macos:unifiedlog - Firewall rule enable/disable or listen socket changes
> - networkdevice:syslog - Config/ACL/line vty changes, service enable (telnet/ssh/http(s)), module reloads
> - auditd:SYSCALL - ioctl: Changes to wireless network interfaces (up, down, reassociate)
> - macos:osquery - query: Historical list of associated SSIDs compared against baseline
> - NSM:Flow - First-time egress from host after new install to unknown update endpoints
> - NSM:Flow - First-time egress to unknown registries/mirrors immediately after install
> - NSM:Flow - New egress from app just installed to unknown update endpoints
> - esxi:vpxd - ESXi processes relaying traffic via SSH or unexpected ports
> - NSM:Flow - Outbound connection to mining pool port (3333, 4444, 5555)
> - NSM:Flow - Outbound traffic to mining pool upon container launch
> - NSM:Flow - Flow records with RSA key exchange on unexpected port
> - NSM:Flow - Outbound connections from web server binaries (apache2, nginx, php-fpm) to unknown external IPs
> - NSM:Flow - sustained outbound HTTPS sessions with high data volume
> - NSM:Flow - Connections from IDE hosts to marketplace/tunnel domains
> - macos:unifiedlog - Outbound connections from IDE processes to marketplace/tunnel domains
> - NSM:Flow - large HTTPS outbound uploads
> - esxi:vmkernel - network flows to external cloud services
> - NSM:Flow - TCP port 22 traffic
> - esxi:vmkernel - port 22 access
> - TelecomLogs:MobilityEvents - Unexpected location resolution events or abnormal subscriber tracking requests
> - TelecomLogs:MobilityEvents - Unexpected subscriber tracking or abnormal mobility/location resolution activity
> - NSM:Flow - Application-layer protocol traffic exhibiting beacon-like periodicity, anomalous session structure, or protocol misuse patterns
> - NSM:Flow - App-attributed traffic exhibits multi-destination fan-out, sustained session bridging, or SOCKS-like relay behavior inconsistent with normal client-only mobile communication
>
> **References:**
> - https://attack.mitre.org/data-components/DC0078
