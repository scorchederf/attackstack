---
aliases:
  - "DC0085"
  - "Network Traffic Content"
canonical_id: "mitre:data_component:DC0085"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0085"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0085"
generated: true
generated_at: "2026-05-04T11:23:39.013318+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0085-network-traffic-content.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.274Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0085"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "None"
    name: "Traffic"
  -
    channel: "AWS ALB/ELB/GCP/Azure Application Gateway HTTP logs with unusual methods, long URIs, serialized payloads, 4xx/5xx bursts"
    name: "ALB:HTTPLogs"
  -
    channel: "Unusual HTTP POST or PUT requests to paths such as '/uploads/', '/admin/', or CMS plugin folders"
    name: "apache:access_log"
  -
    channel: "Access to configuration repository endpoints, unusual enumeration requests or mass downloads"
    name: "API:ConfigRepoAudit"
  -
    channel: "setsockopt, ioctl modifying ARP entries"
    name: "auditd:SYSCALL"
  -
    channel: "Traffic between instances"
    name: "AWS:VPCFlowLogs"
  -
    channel: "Large volume of malformed or synthetic payloads to application endpoints prior to failure"
    name: "AWS:VPCFlowLogs"
  -
    channel: "Unusual volume of data transferred from S3 storage endpoints to non-corporate IPs"
    name: "AWS:VPCFlowLogs"
  -
    channel: "High volume internal-to-internal IP transfer or cross-account cloud transfer"
    name: "AWS:VPCFlowLogs"
  -
    channel: "networkInsightsLogs"
    name: "azure:activity"
  -
    channel: "HTTP requests to 169.254.169.254 or Azure Metadata endpoints"
    name: "azure:vpcflow"
  -
    channel: "outbound/inbound network activity from spawned pods"
    name: "container:proxy"
  -
    channel: "remote API calls to /containers/create or /containers/{id}/start"
    name: "docker:events"
  -
    channel: "unusual network TX/RX byte deltas"
    name: "docker:stats"
  -
    channel: "Process within container accesses link-local address 169.254.169.254"
    name: "ebpf:syscalls"
  -
    channel: "Advanced Hunting: DeviceProcessEvents + DeviceNetworkEvents"
    name: "EDR:hunting"
  -
    channel: "Socket sessions with randomized payloads inconsistent with TLS"
    name: "esxcli:network"
  -
    channel: "listening sockets bound to non-standard ports"
    name: "esxcli:network"
  -
    channel: "listening sockets bound with non-standard encapsulated protocols"
    name: "esxcli:network"
  -
    channel: "Socket inspection showing RSA key exchange outside baseline endpoints"
    name: "esxcli:network"
  -
    channel: "Network activity"
    name: "esxi:vmkernel"
  -
    channel: "Outbound traffic using encoded payloads post-login"
    name: "esxi:vmkernel"
  -
    channel: "HTTPS POST connections to webhook endpoints"
    name: "esxi:vmkernel"
  -
    channel: "Inspection of sockets showing encrypted sessions from non-baseline processes"
    name: "esxi:vmkernel"
  -
    channel: "HTTPS POST connections to pastebin-like domains"
    name: "esxi:vmkernel"
  -
    channel: "network stack module logs"
    name: "esxi:vmkernel"
  -
    channel: "Suspicious traffic filtered or redirected by VM networking stack"
    name: "esxi:vmkernel"
  -
    channel: "VMCI syslog entries"
    name: "esxi:vmkernel"
  -
    channel: "NFS/remote access logs"
    name: "esxi:vob"
  -
    channel: "TLS Handshake/Network Flow"
    name: "etw:Microsoft-Windows-NDIS-PacketCapture"
  -
    channel: "HTTPS Inspection"
    name: "etw:Microsoft-Windows-WinINet"
  -
    channel: "WinINet API telemetry"
    name: "etw:Microsoft-Windows-WinINet"
  -
    channel: "network.query*"
    name: "gcp:audit"
  -
    channel: "first 5m egress to unknown ASNs"
    name: "gcp:vpcflow"
  -
    channel: "Malformed certs, incomplete asymmetric handshakes, or invalid CAs"
    name: "IDS:TLSInspection"
  -
    channel: "Per-app VPN flow logging indicating opaque/archived payload transfer preceding local decode"
    name: "iOS:unifiedlog"
  -
    channel: "Per-App VPN flow with code-like content types (application/octet-stream, application/zip, text/javascript, application/x-mach-o)"
    name: "iOS:unifiedlog"
  -
    channel: "WKWebView navigation to domain visually similar to target brand (IDN/punycode/alike score)"
    name: "iOS:unifiedlog"
  -
    channel: "Query to suspicious domain with high entropy or low reputation"
    name: "linux:syslog"
  -
    channel: "curl|wget|python .*http"
    name: "linux:syslog"
  -
    channel: "Unexpected SQL or application log entries showing tampered or malformed data"
    name: "linux:syslog"
  -
    channel: "Integrity mismatch warnings or malformed packets detected"
    name: "linux:syslog"
  -
    channel: "DNS response IPs followed by connections to non-standard calculated ports"
    name: "linux:syslog"
  -
    channel: "Multiple NXDOMAIN responses and high entropy domains"
    name: "linux:syslog"
  -
    channel: "External HTTP/DNS connection from Office binary shortly after macro trigger"
    name: "m365:office"
  -
    channel: "process + network metrics correlation for bandwidth saturation"
    name: "macos:unifiedlog"
  -
    channel: "DNS query with pseudo-random subdomain patterns"
    name: "macos:unifiedlog"
  -
    channel: "network flow"
    name: "macos:unifiedlog"
  -
    channel: "curl|osascript.*open location"
    name: "macos:unifiedlog"
  -
    channel: "subsystem: com.apple.network"
    name: "macos:unifiedlog"
  -
    channel: "open URL|clicked link|LSQuarantineAttach"
    name: "macos:unifiedlog"
  -
    channel: "None"
    name: "macos:unifiedlog"
  -
    channel: "Connections to suspicious domains with mismatched certificate or unusual patterns"
    name: "macos:unifiedlog"
  -
    channel: "HTTP POST with encoded content in user-agent or cookie field"
    name: "macos:unifiedlog"
  -
    channel: "Suspicious outbound HTTPS requests to domains flagged as newly registered or untrusted after spearphishing message interaction"
    name: "macos:unifiedlog"
  -
    channel: "log stream (subsystem: com.apple.system.networking)"
    name: "macos:unifiedlog"
  -
    channel: "Encrypted connection with anomalous payload entropy"
    name: "macos:unifiedlog"
  -
    channel: "Rapid incoming TLS handshakes or HTTP requests in quick succession"
    name: "macos:unifiedlog"
  -
    channel: "network, socket, and http logs"
    name: "macos:unifiedlog"
  -
    channel: "DNS responses followed by connections to ports outside standard ranges"
    name: "macos:unifiedlog"
  -
    channel: "Persistent outbound traffic to mining domains"
    name: "macos:unifiedlog"
  -
    channel: "Encrypted session initiation by unexpected binary"
    name: "macos:unifiedlog"
  -
    channel: "eventMessage = 'promiscuous'"
    name: "macos:unifiedlog"
  -
    channel: "outbound HTTPS connections to code repository APIs"
    name: "macos:unifiedlog"
  -
    channel: "eventMessage = 'open', 'sendto', 'connect'"
    name: "macos:unifiedlog"
  -
    channel: "dns-sd, mDNSResponder, socket activity"
    name: "macos:unifiedlog"
  -
    channel: "process + network activity"
    name: "macos:unifiedlog"
  -
    channel: "subsystem=com.apple.WebKit"
    name: "macos:unifiedlog"
  -
    channel: "subsystem: com.apple.WebKit or com.apple.WebKit.Networking"
    name: "macos:unifiedlog"
  -
    channel: "encrypted outbound traffic carrying unexpected application data"
    name: "macos:unifiedlog"
  -
    channel: "Persistent outbound connections with consistent periodicity"
    name: "macos:unifiedlog"
  -
    channel: "TLS connections with abnormal handshake sequence or self-signed cert"
    name: "macos:unifiedlog"
  -
    channel: "Web server process initiating outbound TCP connections not tied to normal server traffic"
    name: "macos:unifiedlog"
  -
    channel: "outbound TLS connections to cloud storage providers"
    name: "macos:unifiedlog"
  -
    channel: "outbound HTTPS connections to cloud storage APIs"
    name: "macos:unifiedlog"
  -
    channel: "process, network"
    name: "macos:unifiedlog"
  -
    channel: "process = 'ssh' OR eventMessage CONTAINS 'ssh'"
    name: "macos:unifiedlog"
  -
    channel: "Forwarded packets log"
    name: "Netfilter/iptables"
  -
    channel: "None"
    name: "Network Traffic"
  -
    channel: "interface flag PROMISC, netstat | ip link | ethtool"
    name: "networkconfig "
  -
    channel: "NAT table modification (add/update/delete rule)"
    name: "networkdevice:config"
  -
    channel: "content inspection / PCAP / HTTP body"
    name: "networkdevice:IDS"
  -
    channel: "ACL/Firewall rule modification or new route injection"
    name: "networkdevice:syslog"
  -
    channel: "config change (e.g., logging buffered, pcap buffers)"
    name: "networkdevice:syslog"
  -
    channel: "Authentication failures, unexpected community string usage, or unauthorized SNMPv1/v2 requests"
    name: "networkdevice:syslog"
  -
    channel: "Authentication failures or unusual community string usage in SNMP queries"
    name: "networkdevice:syslog"
  -
    channel: "Symmetric encryption detected without TLS handshake sequence"
    name: "NSM:Connections"
  -
    channel: "TLS handshake + HTTP headers"
    name: "NSM:Connections"
  -
    channel: "Abnormal certificate chains or non-standard ports carrying TLS"
    name: "NSM:Connections"
  -
    channel: "Unusual POST requests to admin or upload endpoints"
    name: "NSM:Connections"
  -
    channel: "Outbound connections to internal enterprise services exhibiting anomalous protocol behavior, malformed sessions, or exploit-consistent traffic patterns"
    name: "NSM:Connections"
  -
    channel: "SSL Certificate Metadata"
    name: "NSM:Content"
  -
    channel: "HTTP Header Metadata"
    name: "NSM:Content"
  -
    channel: "TLS Fingerprint and Certificate Analysis"
    name: "NSM:Content"
  -
    channel: "Traffic on RPC DRSUAPI"
    name: "NSM:Content"
  -
    channel: "TLS/HTTP inspection"
    name: "NSM:Firewall"
  -
    channel: "High rate of inbound TCP SYN or ACK packets with missing 3-way handshake completion"
    name: "NSM:Firewall"
  -
    channel: "Anomalous TCP SYN or ACK spikes from specific source or interface"
    name: "NSM:Firewall"
  -
    channel: "Outbound encrypted traffic"
    name: "NSM:Firewall"
  -
    channel: "ICMP/UDP protocol anomaly"
    name: "NSM:Firewall"
  -
    channel: "mqtt.log / xmpp.log (custom log feeds)"
    name: "NSM:Flow"
  -
    channel: "mqtt.log or AMQP custom log"
    name: "NSM:Flow"
  -
    channel: "mqtt.log, xmpp.log, amqp.log"
    name: "NSM:Flow"
  -
    channel: "TCP/UDP"
    name: "NSM:Flow"
  -
    channel: "TCP session tracking"
    name: "NSM:Flow"
  -
    channel: "Captured packet payloads"
    name: "NSM:Flow"
  -
    channel: "session behavior"
    name: "NSM:Flow"
  -
    channel: "External C2 channel over TLS"
    name: "NSM:Flow"
  -
    channel: "http/file-xfer: Inbound/outbound transfer of ELF shared objects"
    name: "NSM:Flow"
  -
    channel: "http.log, files.log"
    name: "NSM:Flow"
  -
    channel: "unexpected network activity initiated shortly after shell session starts"
    name: "NSM:Flow"
  -
    channel: "HTTP/WebDAV requests that contain NTLMSSP or PROPFIND/MOVE/OPTIONS with Authorization: NTLM"
    name: "NSM:Flow"
  -
    channel: "http.log, ssl.log"
    name: "NSM:Flow"
  -
    channel: "http.log, conn.log"
    name: "NSM:Flow"
  -
    channel: "SPAN or port-mirrored HTTP/S"
    name: "NSM:Flow"
  -
    channel: "http.log, ssl.log, websocket.log"
    name: "NSM:Flow"
  -
    channel: "ssl.log"
    name: "NSM:Flow"
  -
    channel: "Browser connections to known C2 or dynamic DNS domains"
    name: "NSM:Flow"
  -
    channel: "Session History Reset"
    name: "NSM:Flow"
  -
    channel: "HTTP "
    name: "NSM:Flow"
  -
    channel: "query: High-volume LDAP traffic with filters targeting groupPolicyContainer attributes"
    name: "NSM:Flow"
  -
    channel: "HTTP/TLS Logs"
    name: "NSM:Flow"
  -
    channel: "Suspicious URL patterns, uncommon TLDs, short-lived domains, URL shorteners; HTTP method GET/POST"
    name: "NSM:Flow"
  -
    channel: "Suspicious URL patterns, uncommon TLDs, URL shorteners"
    name: "NSM:Flow"
  -
    channel: "Suspicious GET/POST; downloader patterns"
    name: "NSM:Flow"
  -
    channel: "SSH logins or scp activity"
    name: "NSM:Flow"
  -
    channel: "remote login and transfer"
    name: "NSM:Flow"
  -
    channel: "conn.log"
    name: "NSM:Flow"
  -
    channel: "Suspicious long-lived or reattached remote desktop sessions from unexpected IPs"
    name: "NSM:Flow"
  -
    channel: "HTTP payloads with SQLi/LFI/JNDI/deserialization indicators"
    name: "NSM:Flow"
  -
    channel: "outbound egress from web host after suspicious request"
    name: "NSM:Flow"
  -
    channel: "Requests towards cloud metadata or command & control from pod IPs"
    name: "NSM:Flow"
  -
    channel: "Connections to TCP 427 (SLP) or vCenter web services from untrusted sources"
    name: "NSM:Flow"
  -
    channel: "NetFlow/sFlow for odd egress to Internet from mgmt plane"
    name: "NSM:Flow"
  -
    channel: "packet capture or DPI logs"
    name: "NSM:Flow"
  -
    channel: "http.log"
    name: "NSM:Flow"
  -
    channel: "SMB2_LOGOFF/SMB_TREE_DISCONNECT"
    name: "NSM:Flow"
  -
    channel: "Unusual Base64-encoded content in URI, headers, or POST body"
    name: "NSM:Flow"
  -
    channel: "Base64 strings or gzip in URI, headers, or POST body"
    name: "NSM:Flow"
  -
    channel: "Inbound connections to 445, 3389, 5985-5986 with high error/connection-reset rate, followed by new outbound sessions from the same host to internal assets within short interval."
    name: "NSM:Flow"
  -
    channel: "Inbound connections to monitored service ports from external or unusual internal sources; rapid follow-on lateral connections from the same host."
    name: "NSM:Flow"
  -
    channel: "Inbound to tcp/427 (OpenSLP), tcp/443 (vSphere APIs), tcp/902, tcp/5989 followed by new unexpected outbound sessions from the ESXi/vCenter host."
    name: "NSM:Flow"
  -
    channel: "Inbound to 22/5900/8080 and follow-on internal connections."
    name: "NSM:Flow"
  -
    channel: "http: HTTP body or headers contain long Base64 sections; gzip/deflate + Base64"
    name: "NSM:Flow"
  -
    channel: "http: HTTP body contains long Base64 sections"
    name: "NSM:Flow"
  -
    channel: "http: Base64/MIME looking payloads from ESXi host IP"
    name: "NSM:Flow"
  -
    channel: "LDAP Bind/Search"
    name: "NSM:Flow"
  -
    channel: "LDAP Query"
    name: "NSM:Flow"
  -
    channel: "smtp.log"
    name: "NSM:Flow"
  -
    channel: "smtp.log, conn.log"
    name: "NSM:Flow"
  -
    channel: "remote CLI session detection"
    name: "NSM:Flow"
  -
    channel: "http.log, ftp.log"
    name: "NSM:Flow"
  -
    channel: "PCAP inspection"
    name: "NSM:Flow"
  -
    channel: "large HTTPS POST requests to webhook endpoints"
    name: "NSM:Flow"
  -
    channel: "Single, low-volume inbound packet (REJ/S0/OTH or uncommon dport/protocol) from src_ip followed by outbound SF connection to src_ip."
    name: "NSM:Flow"
  -
    channel: "Rare inbound packet characteristics (ICMP/UDP/TCP to uncommon port) from src_ip followed ≤TimeWindow by outbound SF from same host to src_ip."
    name: "NSM:Flow"
  -
    channel: "Inbound one-off packet to uncommon port → outbound SF to same src_ip within TimeWindow."
    name: "NSM:Flow"
  -
    channel: "large upload to firmware interface port or path"
    name: "NSM:Flow"
  -
    channel: "http.request: HTTP requests and responses for specific script resources, unexpected content-types (application/octet-stream for script URLs), suspicious referrers, or obfuscated javascript resources"
    name: "NSM:Flow"
  -
    channel: "http::response: HTTP responses with suspicious content-type for scripts, long obfuscated javascript bodies, or redirects to exploit kit domains"
    name: "NSM:Flow"
  -
    channel: "HTTP/HTTPS requests for script resources flagged by content inspection (excessive obfuscation, eval usage, unusual redirects)"
    name: "NSM:Flow"
  -
    channel: "ssl.log + http.log"
    name: "NSM:Flow"
  -
    channel: "http/file-xfer: Outbound transfer of large video-like MIME types soon after capture"
    name: "NSM:Flow"
  -
    channel: "Outbound SCP, TFTP, or FTP sessions carrying configuration file content"
    name: "NSM:Flow"
  -
    channel: "Session Transfer Content"
    name: "NSM:Flow"
  -
    channel: "Captured File Content"
    name: "NSM:Flow"
  -
    channel: "C2 exfiltration"
    name: "NSM:Flow"
  -
    channel: "Transferred file observations"
    name: "NSM:Flow"
  -
    channel: "http::post: Outbound HTTP POST from host shortly after DB export activity"
    name: "NSM:Flow"
  -
    channel: "HTTPS API requests to Dropbox, iCloud, Google Drive, OneDrive shortly after DB tool usage"
    name: "NSM:Flow"
  -
    channel: "Observed downgrade in negotiated cipher suites or TLS/SSH versions across sessions"
    name: "NSM:Flow"
  -
    channel: "New egress from container IP/namespace to Internet or non-approved CIDRs/ASNs"
    name: "NSM:Flow"
  -
    channel: "New VM egress to crypto-mining pools or non-approved Internet ranges within minutes of boot"
    name: "NSM:Flow"
  -
    channel: "http::request: Network connection to package registry or C2 from interpreter shortly after install"
    name: "NSM:Flow"
  -
    channel: "http::request: Outbound HTTP initiated by Python interpreter"
    name: "NSM:Flow"
  -
    channel: "DrsAddEntry, DrsReplicaAdd, GetNCChanges calls between non-DC and DCs."
    name: "NSM:Flow"
  -
    channel: "large HTTPS POST requests to text storage domains"
    name: "NSM:Flow"
  -
    channel: "Unexpected ARP replies or DNS responses inconsistent with authoritative servers"
    name: "NSM:Flow"
  -
    channel: "TLS downgrade or inconsistent DNS answers"
    name: "NSM:Flow"
  -
    channel: "Unusual request pattern leading up to service crash (e.g., malformed or oversized payload)"
    name: "NSM:Flow"
  -
    channel: "conn.log or http.log"
    name: "NSM:Flow"
  -
    channel: "http: HTTP bodies/headers contain long tokens with non-standard alphabets or constant-size periodic POSTs"
    name: "NSM:Flow"
  -
    channel: "dns: DNS labels with excessive length and restricted custom alphabets (e.g., base36 only) repeated frequently"
    name: "NSM:Flow"
  -
    channel: "http: suspicious long tokens with custom alphabets in body/headers"
    name: "NSM:Flow"
  -
    channel: "http: HTTP bodies from ESXi host IPs containing long, non-standard tokens"
    name: "NSM:Flow"
  -
    channel: "Traffic patterns showing downgrade from strong encryption (AES-256) to weaker or plaintext protocols"
    name: "NSM:Flow"
  -
    channel: "HTTP(S) requests with User-Agents typical of PowerShell or curl from desktop; or URIs matching paste-inspired payload hosts"
    name: "NSM:Flow"
  -
    channel: "Egress to non-approved networks from host after terminal exec"
    name: "NSM:Flow"
  -
    channel: "Flow/PCAP analysis for outbound payloads"
    name: "NSM:Flow"
  -
    channel: "conn.log + files.log + ssl.log"
    name: "NSM:Flow"
  -
    channel: "HTTPS or custom protocol traffic with large payloads"
    name: "NSM:Flow"
  -
    channel: "Unexpected script or binary content returned in HTTP response body"
    name: "NSM:Flow"
  -
    channel: "Injected content responses with unexpected script/malware signatures"
    name: "NSM:Flow"
  -
    channel: "Content injection observed in HTTPS responses with mismatched certificates or altered payloads"
    name: "NSM:Flow"
  -
    channel: "Relay patterns across IP hops"
    name: "NSM:Flow"
  -
    channel: "ldap.log"
    name: "NSM:Flow"
  -
    channel: "Probe responses from unauthorized APs responding to client probe requests"
    name: "NSM:Flow"
  -
    channel: "Excessive gratuitous ARP replies on local subnet"
    name: "NSM:Flow"
  -
    channel: "Inbound HTTP POST with suspicious payload size or user-agent"
    name: "NSM:Flow"
  -
    channel: "POST requests to .php, .jsp, .aspx files with high entropy body"
    name: "NSM:Flow"
  -
    channel: "dns.log"
    name: "NSM:Flow"
  -
    channel: "dns.log"
    name: "NSM:FLow"
  -
    channel: "Encrypted tunnels or proxy traffic to non-standard destinations"
    name: "NSM:Flow"
  -
    channel: "large transfer from management IPs to unauthorized host"
    name: "NSM:Flow"
  -
    channel: "Sustained abnormal inbound request rate targeting application ports (e.g., 80/443/25)"
    name: "NSM:Flow"
  -
    channel: "ftp.log, smb_files.log"
    name: "NSM:Flow"
  -
    channel: "ftp.log, conn.log"
    name: "NSM:Flow"
  -
    channel: "mirror/SPAN port"
    name: "NSM:Flow"
  -
    channel: "ftp.log, conn.log, smb_files.log"
    name: "NSM:Flow"
  -
    channel: "SSL/TLS Inspection or PCAP"
    name: "NSM:Flow"
  -
    channel: "conn.log, ssl.log"
    name: "NSM:Flow"
  -
    channel: "http, dns, smb, ssl logs"
    name: "NSM:Flow"
  -
    channel: "dns, ssl, conn"
    name: "NSM:Flow"
  -
    channel: "conn.log, http.log, dns.log, ssl.log"
    name: "NSM:Flow"
  -
    channel: "ICMP/UDP traffic (Wireshark, Suricata, Zeek)"
    name: "NSM:Flow"
  -
    channel: "icmp.log, weird.log"
    name: "NSM:Flow"
  -
    channel: "ICMP/UDP monitoring (tcpdump, Wireshark, Zeek)"
    name: "NSM:Flow"
  -
    channel: "Unusual responses to LLMNR (UDP 5355) or NBT-NS (UDP 137) queries from unauthorized hosts"
    name: "NSM:Flow"
  -
    channel: "DHCP OFFER or ACK with unauthorized DNS/gateway parameters"
    name: "NSM:Flow"
  -
    channel: "Multiple DHCP OFFER responses for a single DISCOVER"
    name: "NSM:Flow"
  -
    channel: "SSL/TLS Handshake Analysis"
    name: "NSM:Flow"
  -
    channel: "HTTP Header Metadata"
    name: "NSM:Flow"
  -
    channel: "Network Capture TLS/HTTP"
    name: "NSM:Flow"
  -
    channel: "container egress to unknown IPs/domains"
    name: "NSM:Flow"
  -
    channel: "HTTP Request Logging"
    name: "NSM:Flow"
  -
    channel: "ssh connections originating from third-party CIDRs"
    name: "NSM:Flow"
  -
    channel: "ssh/smb connections to internal resources from third-party devices"
    name: "NSM:Flow"
  -
    channel: "Degraded encryption throughput or switch to weaker cipher suites compared to historical baselines"
    name: "NSM:Flow"
  -
    channel: "ssl.log (for TLS handshake analysis), dns.log (tunneling indicators)"
    name: "NSM:Flow"
  -
    channel: "host switch egress data"
    name: "NSM:Flow"
  -
    channel: "Outbound HTTP/S"
    name: "NSM:Flow"
  -
    channel: "ssl.log - Certificate Analysis"
    name: "NSM:Flow"
  -
    channel: "ssl.log, conn.log"
    name: "NSM:Flow"
  -
    channel: "ssl.log, x509.log"
    name: "NSM:Flow"
  -
    channel: "Packets with unusual flags or payloads outside established flows (e.g., WoL magic FF×6 + 16×MAC)"
    name: "NSM:Flow"
  -
    channel: "Suspicious POSTs to upload endpoints"
    name: "NSM:Flow"
  -
    channel: "TLS/HTTP download with atypical MIME (application/octet-stream, application/x-zip, application/x-gzip) followed by local decode/write"
    name: "NSM:Flow"
  -
    channel: "HTTP(S)/QUIC media download with opaque content types (image/*, audio/*, video/*) from non-gallery domains or CDNs not previously used by the app"
    name: "NSM:Flow"
  -
    channel: "HTTP(S)/QUIC download of executable/opaque content (application/octet-stream, application/zip, application/java-archive, application/x-dex, application/x-sharedlib, text/javascript)"
    name: "NSM:Flow"
  -
    channel: "burst of DNS queries/connection attempts to RFC1918 or local gateway immediately after scans"
    name: "NSM:Flow"
  -
    channel: "HTTPS sessions exhibiting periodic request cadence or structured payload exchanges inconsistent with application baseline"
    name: "NSM:Flow"
  -
    channel: "Application-layer indicators observable via enterprise network controls (HTTP method, URI path pattern class, TLS SNI, JA3/ALPN when available, DNS qname/type) showing anomalous or low-and-slow command polling behavior"
    name: "NSM:Flow"
  -
    channel: "Near-term increase in traffic to identity endpoints associated with SMS MFA, account recovery, or OTP verification (IdP, banking, crypto), correlated to SIM/service loss"
    name: "NSM:Flow"
  -
    channel: "Abrupt shift from cellular egress to Wi-Fi-only egress, or new VPN/proxy session establishment following cellular service loss"
    name: "NSM:Flow"
  -
    channel: "Application-layer web traffic showing suspicious redirect chains, iframe/ad-tech cascades, user-agent or environment fingerprinting requests, or staged payload retrieval after page visit"
    name: "NSM:Flow"
  -
    channel: "Application initiates HTTPS connection with repeated certificate validation failure under enterprise proxy followed by direct network retry or stable opaque TLS communication to same endpoint within correlation window"
    name: "NSM:Flow"
  -
    channel: "App-destination pair shows consistent inspection bypass/refusal pattern followed by direct encrypted communication or repeated short-lived TLS sessions to same endpoint within correlation window"
    name: "NSM:Flow"
  -
    channel: "Application retrieves remote content from non-baselined domain or IP and the transfer direction is inbound to device during the file acquisition phase"
    name: "NSM:Flow"
  -
    channel: "Managed iOS app retrieves remote content from non-baselined domain or IP with inbound payload transfer during the acquisition phase"
    name: "NSM:Flow"
  -
    channel: "Device shows correlated inbound session establishment followed by outbound connections to separate external destinations with overlapping timing and relay-like byte symmetry"
    name: "NSM:Flow"
  -
    channel: "Traffic spike preceding control crash"
    name: "NSM:Flow"
  -
    channel: "TLS session from mobile app fails, resets, or refuses enterprise interception while same destination/app pair repeatedly establishes direct encrypted communication pattern consistent with pinned certificate/public-key validation"
    name: "NSM:Inspection"
  -
    channel: "TLS handshake from iOS app repeatedly fails or is rejected only when enterprise SSL inspection certificate is presented, indicating certificate or public-key pin validation effect"
    name: "NSM:Inspection"
  -
    channel: "API calls exceeding baseline thresholds"
    name: "saas:box"
  -
    channel: "REST API access from non-browser agents"
    name: "saas:confluence"
  -
    channel: "Subscriber information queries, routing requests, or location update messages with anomalous node identifiers or unexpected origin patterns"
    name: "TelecomLogs:SS7Signaling"
  -
    channel: "Location resolution, routing, or subscriber information exchanges with anomalous signaling paths or node identities"
    name: "TelecomLogs:SS7Signaling"
  -
    channel: "Supervised or newly activated device initiates outbound connections to destinations outside Apple, MDM, update, or enterprise-managed baselines while locked, with no recent user interaction, or before expected app enrollment completion"
    name: "VPN:MobileProxy"
  -
    channel: "Application or device component communicates with legitimate external web-service infrastructure such as cloud storage, social media, messaging, collaboration, paste, code-hosting, CDN-backed API, or generic HTTPS service in a pattern inconsistent with the app's approved network baseline, timing, or service class"
    name: "VPN:MobileProxy"
  -
    channel: "Supervised device or managed app communicates with legitimate external web-service infrastructure such as cloud storage, messaging, collaboration, social, paste, or generic HTTPS API platforms in a pattern inconsistent with expected service baseline, managed app role, or normal background refresh behavior"
    name: "VPN:MobileProxy"
  -
    channel: "App-attributed HTTP GET or HTTPS session to public web platform (social, paste, collaboration, cloud storage, code-hosting) returned content followed by outbound connection to a different domain or IP within TimeWindow"
    name: "VPN:MobileProxy"
  -
    channel: "DNS query or TLS SNI for previously unseen domain occurred within TimeWindow after session to legitimate web-service domain from same app identity"
    name: "VPN:MobileProxy"
  -
    channel: "Initial session to public web-service domain transferred small response payload followed by connection to new external endpoint with different ASN or domain category"
    name: "VPN:MobileProxy"
  -
    channel: "App-attributed session to public web-service domain included inbound content retrieval followed by outbound POST, PUT, upload, comment, message send, document update, or API write to same service class within TimeWindow"
    name: "VPN:MobileProxy"
  -
    channel: "Repeated alternating inbound and outbound sessions to same public web-service domain or API endpoint occurred from same app identity with stable recurrence interval"
    name: "VPN:MobileProxy"
  -
    channel: "Outbound write operation to public web-service domain occurred after small inbound response retrieval from same domain or service class without preceding user-visible foreground activity"
    name: "VPN:MobileProxy"
  -
    channel: "App-attributed HTTP GET, content fetch, sync pull, or inbound-oriented HTTPS session to public web-service domain recurred within TimeWindow without app-attributed POST, PUT, PATCH, upload, comment, message send, or API write to same service class"
    name: "VPN:MobileProxy"
  -
    channel: "Repeated app-attributed retrieval from same public web-service domain or API endpoint occurred at stable recurrence interval with low outbound volume relative to inbound content"
    name: "VPN:MobileProxy"
  -
    channel: "Inbound content retrieval from public web-service domain occurred without subsequent writeback to same service class and was followed by local or downstream activity outside normal app sync profile"
    name: "VPN:MobileProxy"
  -
    channel: "TLS handshake, HTTP method/header pattern, or WebSocket upgrade was observed on destination port outside approved port set for detected protocol during app-attributed outbound session"
    name: "VPN:MobileProxy"
  -
    channel: "Repeated app-attributed sessions to same destination or service class used non-standard destination port with stable recurrence interval or persistent connection behavior"
    name: "VPN:MobileProxy"
  -
    channel: "Destination port was not in approved protocol-to-port mapping for app identity or service class and session did not match known enterprise proxy, relay, or developer tooling exception"
    name: "VPN:MobileProxy"
  -
    channel: "Observed protocol-to-port pairing was outside approved mapping for managed bundle or service class and did not match enterprise proxy, relay, or developer tooling exception"
    name: "VPN:MobileProxy"
  -
    channel: "SSRF-like patterns accessing metadata endpoint through proxy (e.g., Host: 169.254.169.254)"
    name: "WebProxy:AccessLogs"
  -
    channel: "Unauthorized AP or anomalous MAC address connection attempts"
    name: "WIDS:AssociationLogs"
  -
    channel: "IIS Logs"
    name: "WinEventLog:iis"
  -
    channel: "Unusual external domain access"
    name: "WinEventLog:Microsoft-Windows-Windows Defender/Operational"
  -
    channel: "Outbound requests with forged tokens/cookies in headers"
    name: "WinEventLog:Sysmon"
  -
    channel: "EventCode=5005 (WLAN), EventCode=302 (Bluetooth)"
    name: "WinEventLog:System"
mitre_mitigations: []
mitre_modified: "2026-04-22T14:48:50.367Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--3772e279-27d6-477a-9fe3-c6beb363594c"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0085"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0001"
  - "mitre:analytic:AN0002"
  - "mitre:analytic:AN0003"
  - "mitre:analytic:AN0005"
  - "mitre:analytic:AN0015"
  - "mitre:analytic:AN0029"
  - "mitre:analytic:AN0030"
  - "mitre:analytic:AN0031"
  - "mitre:analytic:AN0032"
  - "mitre:analytic:AN0033"
  - "mitre:analytic:AN0053"
  - "mitre:analytic:AN0058"
  - "mitre:analytic:AN0059"
  - "mitre:analytic:AN0065"
  - "mitre:analytic:AN0075"
  - "mitre:analytic:AN0076"
  - "mitre:analytic:AN0078"
  - "mitre:analytic:AN0079"
  - "mitre:analytic:AN0082"
  - "mitre:analytic:AN0083"
  - "mitre:analytic:AN0100"
  - "mitre:analytic:AN0101"
  - "mitre:analytic:AN0110"
  - "mitre:analytic:AN0111"
  - "mitre:analytic:AN0122"
  - "mitre:analytic:AN0125"
  - "mitre:analytic:AN0136"
  - "mitre:analytic:AN0144"
  - "mitre:analytic:AN0146"
  - "mitre:analytic:AN0148"
  - "mitre:analytic:AN0149"
  - "mitre:analytic:AN0152"
  - "mitre:analytic:AN0158"
  - "mitre:analytic:AN0159"
  - "mitre:analytic:AN0160"
  - "mitre:analytic:AN0163"
  - "mitre:analytic:AN0172"
  - "mitre:analytic:AN0178"
  - "mitre:analytic:AN0179"
  - "mitre:analytic:AN0180"
  - "mitre:analytic:AN0195"
  - "mitre:analytic:AN0196"
  - "mitre:analytic:AN0197"
  - "mitre:analytic:AN0198"
  - "mitre:analytic:AN0205"
  - "mitre:analytic:AN0212"
  - "mitre:analytic:AN0214"
  - "mitre:analytic:AN0218"
  - "mitre:analytic:AN0220"
  - "mitre:analytic:AN0221"
  - "mitre:analytic:AN0222"
  - "mitre:analytic:AN0223"
  - "mitre:analytic:AN0224"
  - "mitre:analytic:AN0225"
  - "mitre:analytic:AN0246"
  - "mitre:analytic:AN0285"
  - "mitre:analytic:AN0286"
  - "mitre:analytic:AN0300"
  - "mitre:analytic:AN0302"
  - "mitre:analytic:AN0303"
  - "mitre:analytic:AN0304"
  - "mitre:analytic:AN0305"
  - "mitre:analytic:AN0322"
  - "mitre:analytic:AN0327"
  - "mitre:analytic:AN0328"
  - "mitre:analytic:AN0329"
  - "mitre:analytic:AN0330"
  - "mitre:analytic:AN0346"
  - "mitre:analytic:AN0347"
  - "mitre:analytic:AN0348"
  - "mitre:analytic:AN0363"
  - "mitre:analytic:AN0364"
  - "mitre:analytic:AN0369"
  - "mitre:analytic:AN0379"
  - "mitre:analytic:AN0380"
  - "mitre:analytic:AN0382"
  - "mitre:analytic:AN0399"
  - "mitre:analytic:AN0402"
  - "mitre:analytic:AN0403"
  - "mitre:analytic:AN0404"
  - "mitre:analytic:AN0423"
  - "mitre:analytic:AN0424"
  - "mitre:analytic:AN0425"
  - "mitre:analytic:AN0426"
  - "mitre:analytic:AN0427"
  - "mitre:analytic:AN0437"
  - "mitre:analytic:AN0439"
  - "mitre:analytic:AN0462"
  - "mitre:analytic:AN0463"
  - "mitre:analytic:AN0464"
  - "mitre:analytic:AN0465"
  - "mitre:analytic:AN0477"
  - "mitre:analytic:AN0491"
  - "mitre:analytic:AN0498"
  - "mitre:analytic:AN0499"
  - "mitre:analytic:AN0500"
  - "mitre:analytic:AN0564"
  - "mitre:analytic:AN0565"
  - "mitre:analytic:AN0566"
  - "mitre:analytic:AN0567"
  - "mitre:analytic:AN0569"
  - "mitre:analytic:AN0582"
  - "mitre:analytic:AN0636"
  - "mitre:analytic:AN0647"
  - "mitre:analytic:AN0651"
  - "mitre:analytic:AN0652"
  - "mitre:analytic:AN0653"
  - "mitre:analytic:AN0654"
  - "mitre:analytic:AN0663"
  - "mitre:analytic:AN0676"
  - "mitre:analytic:AN0678"
  - "mitre:analytic:AN0681"
  - "mitre:analytic:AN0691"
  - "mitre:analytic:AN0692"
  - "mitre:analytic:AN0693"
  - "mitre:analytic:AN0698"
  - "mitre:analytic:AN0703"
  - "mitre:analytic:AN0713"
  - "mitre:analytic:AN0720"
  - "mitre:analytic:AN0729"
  - "mitre:analytic:AN0730"
  - "mitre:analytic:AN0743"
  - "mitre:analytic:AN0761"
  - "mitre:analytic:AN0762"
  - "mitre:analytic:AN0763"
  - "mitre:analytic:AN0770"
  - "mitre:analytic:AN0788"
  - "mitre:analytic:AN0790"
  - "mitre:analytic:AN0824"
  - "mitre:analytic:AN0825"
  - "mitre:analytic:AN0851"
  - "mitre:analytic:AN0853"
  - "mitre:analytic:AN0872"
  - "mitre:analytic:AN0876"
  - "mitre:analytic:AN0877"
  - "mitre:analytic:AN0879"
  - "mitre:analytic:AN0897"
  - "mitre:analytic:AN0908"
  - "mitre:analytic:AN0922"
  - "mitre:analytic:AN0923"
  - "mitre:analytic:AN0928"
  - "mitre:analytic:AN0929"
  - "mitre:analytic:AN0930"
  - "mitre:analytic:AN0961"
  - "mitre:analytic:AN0962"
  - "mitre:analytic:AN0964"
  - "mitre:analytic:AN0988"
  - "mitre:analytic:AN0989"
  - "mitre:analytic:AN0990"
  - "mitre:analytic:AN0991"
  - "mitre:analytic:AN0992"
  - "mitre:analytic:AN0993"
  - "mitre:analytic:AN0994"
  - "mitre:analytic:AN1012"
  - "mitre:analytic:AN1014"
  - "mitre:analytic:AN1019"
  - "mitre:analytic:AN1021"
  - "mitre:analytic:AN1023"
  - "mitre:analytic:AN1024"
  - "mitre:analytic:AN1026"
  - "mitre:analytic:AN1059"
  - "mitre:analytic:AN1067"
  - "mitre:analytic:AN1069"
  - "mitre:analytic:AN1092"
  - "mitre:analytic:AN1093"
  - "mitre:analytic:AN1108"
  - "mitre:analytic:AN1109"
  - "mitre:analytic:AN1121"
  - "mitre:analytic:AN1122"
  - "mitre:analytic:AN1124"
  - "mitre:analytic:AN1125"
  - "mitre:analytic:AN1151"
  - "mitre:analytic:AN1152"
  - "mitre:analytic:AN1159"
  - "mitre:analytic:AN1166"
  - "mitre:analytic:AN1169"
  - "mitre:analytic:AN1170"
  - "mitre:analytic:AN1172"
  - "mitre:analytic:AN1173"
  - "mitre:analytic:AN1179"
  - "mitre:analytic:AN1189"
  - "mitre:analytic:AN1190"
  - "mitre:analytic:AN1191"
  - "mitre:analytic:AN1225"
  - "mitre:analytic:AN1226"
  - "mitre:analytic:AN1228"
  - "mitre:analytic:AN1249"
  - "mitre:analytic:AN1254"
  - "mitre:analytic:AN1255"
  - "mitre:analytic:AN1256"
  - "mitre:analytic:AN1257"
  - "mitre:analytic:AN1258"
  - "mitre:analytic:AN1274"
  - "mitre:analytic:AN1290"
  - "mitre:analytic:AN1292"
  - "mitre:analytic:AN1294"
  - "mitre:analytic:AN1295"
  - "mitre:analytic:AN1296"
  - "mitre:analytic:AN1297"
  - "mitre:analytic:AN1317"
  - "mitre:analytic:AN1318"
  - "mitre:analytic:AN1320"
  - "mitre:analytic:AN1321"
  - "mitre:analytic:AN1322"
  - "mitre:analytic:AN1328"
  - "mitre:analytic:AN1345"
  - "mitre:analytic:AN1346"
  - "mitre:analytic:AN1360"
  - "mitre:analytic:AN1390"
  - "mitre:analytic:AN1392"
  - "mitre:analytic:AN1408"
  - "mitre:analytic:AN1409"
  - "mitre:analytic:AN1413"
  - "mitre:analytic:AN1414"
  - "mitre:analytic:AN1415"
  - "mitre:analytic:AN1449"
  - "mitre:analytic:AN1479"
  - "mitre:analytic:AN1485"
  - "mitre:analytic:AN1486"
  - "mitre:analytic:AN1491"
  - "mitre:analytic:AN1498"
  - "mitre:analytic:AN1499"
  - "mitre:analytic:AN1500"
  - "mitre:analytic:AN1509"
  - "mitre:analytic:AN1513"
  - "mitre:analytic:AN1514"
  - "mitre:analytic:AN1573"
  - "mitre:analytic:AN1580"
  - "mitre:analytic:AN1599"
  - "mitre:analytic:AN1601"
  - "mitre:analytic:AN1622"
  - "mitre:analytic:AN1623"
  - "mitre:analytic:AN1630"
  - "mitre:analytic:AN1632"
  - "mitre:analytic:AN1639"
  - "mitre:analytic:AN1946"
  - "mitre:analytic:AN1949"
  - "mitre:analytic:AN1953"
  - "mitre:analytic:AN1955"
  - "mitre:analytic:AN1962"
  - "mitre:analytic:AN1973"
  - "mitre:analytic:AN1983"
  - "mitre:analytic:AN1997"
  - "mitre:analytic:AN1999"
  - "mitre:analytic:AN2000"
  - "mitre:analytic:AN2002"
  - "mitre:analytic:AN2005"
  - "mitre:analytic:AN2008"
  - "mitre:analytic:AN2010"
  - "mitre:analytic:AN2029"
  - "mitre:analytic:AN2031"
  - "mitre:analytic:AN2032"
  - "mitre:analytic:AN2040"
  - "mitre:data_component:DC0085"
related_mitre_ids:
  - "DC0085"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T11:23:30.103481+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0085"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Network Traffic Content"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.1"
ws_path: "ws/mitre/data-components/DC0085-network-traffic-content.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> The full packet capture (PCAP) or session data that logs both protocol headers and payload content. This allows analysts to inspect command and control (C2) traffic, exfiltration, and other suspicious activity within network communications. Unlike metadata-based logs, full content analysis enables deeper protocol inspection, payload decoding, and forensic investigations.
>
> *Data Collection Measures:*
>
> - Network Packet Capture (Full Content Logging)
>     - Wireshark / tcpdump / tshark
>         - Full packet captures (PCAP files) for manual analysis or IDS correlation. `tcpdump -i eth0 -w capture.pcap`
>     - Zeek (formerly Bro)
>         - Extracts protocol headers and payload details into structured logs. `echo "redef Log::default_store = Log::ASCII;" > local.zeek | zeek -Cr capture.pcap local.zeek`
>     - Suricata / Snort (IDS/IPS with PCAP Logging)
>         - Deep packet inspection (DPI) with signature-based and behavioral analysis. `suricata -c /etc/suricata/suricata.yaml -i eth0 -l /var/log/suricata`
> - Host-Based Collection
>     - Sysmon Event ID 22 – DNS Query Logging, Captures DNS requests made by processes, useful for detecting C2 domains.
>     - Sysmon Event ID 3 – Network Connection Initiated, Logs process-to-network connection relationships.
>     - AuditD (Linux) – syscall=connect, Monitors outbound network requests from processes. `auditctl -a always,exit -F arch=b64 -S connect -k network_activity`
> - Cloud & SaaS Traffic Collection
>     - AWS VPC Flow Logs / Azure NSG Flow Logs / Google VPC Flow Logs, Captures metadata about inbound/outbound network traffic.
>     - Cloud IDS (AWS GuardDuty, Azure Sentinel, Google Chronicle), Detects malicious activity in cloud environments by analyzing network traffic patterns.

![[ws/mitre/data-components/DC0085-network-traffic-content]]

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
>   - [[kb/mitre/analytics/AN0005-analytic-0005|AN0005 - Detects pub/sub traffic over unusual ports, high-frequency topic publications, and connections to known-bad or dynamic broker endpoints outside allowlisted infrastructure.]]
>     - Log Sources
>       - NSM:Flow - mqtt.log, xmpp.log, amqp.log
>     - Mutable Elements
>       - BrokerReputationList - Dynamic blocklist or threat intel feed for C2 brokers
>       - PayloadLengthThreshold - Exfil-style long topic messages vs telemetry-style short messages
>     - Data Components
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0029-analytic-0029|AN0029 - Detects macros or VBA triggers set to execute on document open or close events, often correlating with embedded payloads or C2 traffic shortly after execution.]]
>     - Log Sources
>       - m365:office - VBA auto_open, auto_close, or document_open events
>       - m365:office - External HTTP/DNS connection from Office binary shortly after macro trigger
>     - Mutable Elements
>       - MacroFunctionNames - Names of event-bound functions like Auto_Open that initiate execution
>       - TimeDeltaMacroToC2 - Time threshold to correlate macro execution with outbound connections
>     - Data Components
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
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
>   - [[kb/mitre/analytics/AN0058-analytic-0058|AN0058 - Inbound binary payloads transferred over HTTP/S with compressed or encoded headers, lacking signature markers or metadata indicative of compiler/toolchain.]]
>     - Log Sources
>       - NSM:Flow - http.log, files.log
>     - Mutable Elements
>       - MIMEType - Tune for octet-stream or mismatched Content-Type headers
>       - PayloadSize - Payload threshold for executable-sized artifacts
>       - TransferEncoding - Suspicious base64 or chunked encoding not matching normal app behavior
>     - Data Components
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0079-analytic-0079|AN0079 - Detects Web protocol misuse such as encoded HTTP headers, WebSocket upgrade requests with abnormal payloads, or TLS handshake anomalies suggesting embedded C2 channels.]]
>     - Log Sources
>       - NSM:Flow - http.log, ssl.log, websocket.log
>     - Mutable Elements
>       - HeaderEncodingPattern - Base64, hex, or UTF-16 encoding in URI, cookie, or host
>       - TLSFingerprintMismatch - JA3 hash deviation from known clients
>     - Data Components
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0122-analytic-0122|AN0122 - Detection of queries to instance metadata services (e.g., AWS IMDS, Azure Metadata Service) for availability zone, region, or network geolocation details. Correlation with non-m...]]
>     - Log Sources
>       - AWS:CloudTrail - GetMetadata, DescribeInstanceIdentity
>       - azure:vpcflow - HTTP requests to 169.254.169.254 or Azure Metadata endpoints
>     - Mutable Elements
>       - MetadataQueryAllowList - Expected services that query cloud metadata APIs. Any additional sources may be malicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0144-analytic-0144|AN0144 - Detects excessive outbound traffic to remote host over HTTP(S) from uncommon or previously unseen processes.]]
>     - Log Sources
>       - NSM:Flow - HTTP 
>     - Mutable Elements
>       - OutboundByteThreshold - Defines threshold ratio of outbound to inbound bytes that signals possible obfuscation
>       - ProcessAllowlist - List of known legitimate network clients to exclude from anomaly checks
>     - Data Components
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0146-analytic-0146|AN0146 - Flags unexpected user applications initiating long-lived HTTP(S) sessions with irregular traffic patterns.]]
>     - Log Sources
>       - macos:unifiedlog - network flow
>       - macos:unifiedlog - process
>     - Mutable Elements
>       - SessionDuration - Session length that exceeds average per-user expectations
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0224-analytic-0224|AN0224 - Adversary exploits exposed OpenSLP on ESXi or vCenter public endpoints. Chain: inbound request pattern to mgmt service → hostd/vpxd error/crash/restart → unexpected process beha...]]
>     - Log Sources
>       - esxi:hostd - /var/log/hostd.log anomalies (faults, crashes, restarts) around inbound connections
>       - NSM:Flow - Connections to TCP 427 (SLP) or vCenter web services from untrusted sources
>     - Mutable Elements
>       - MgmtCIDR - Only trusted admin networks should reach ESXi/vCenter.
>       - TimeWindow - Join errors and inbound flows.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0225-analytic-0225|AN0225 - Adversary exploits public admin services on routers/firewalls/switches. Chain: anomalous HTTP/SNMP/SmartInstall inputs → device syslog errors/restarts → config changes/CLI spawn...]]
>     - Log Sources
>       - networkdevice:controlplane - Syslog from edge devices with HTTP 500s on mgmt portal, SmartInstall events, unexpected CLI commands
>       - NSM:Flow - NetFlow/sFlow for odd egress to Internet from mgmt plane
>     - Mutable Elements
>       - MgmtPorts - List of admin services to watch (8443, 443, 161/udp, 4786, 22).
>       - TrustedAdmins - Admin source ranges to allow.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0246-analytic-0246|AN0246 - Keylogging on legacy network devices via unauthorized system image modification or remote capture of console keystrokes (telnet, SSH) through altered firmware or man-in-the-midd...]]
>     - Log Sources
>       - networkdevice:syslog - Image Upgrade / Configuration Change
>       - NSM:Flow - packet capture or DPI logs
>     - Mutable Elements
>       - FirmwareVersion - Baseline hash or expected version for config/image integrity
>       - Protocol - Scope to plaintext channels or low-assurance SSH versions
>     - Data Components
>       - [[kb/mitre/data-components/DC0004-firmware-modification|Firmware Modification]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0329-analytic-0329|AN0329 - Detects exploitation targeting ESXi/vCenter by correlating attempts to reach known exploitable endpoints (OpenSLP 427, CIM 5989, Hostd/Vpxa HTTPS 443, ESXi SOAP) with vmkernel/h...]]
>     - Log Sources
>       - esxi:hostd - Keywords: 'Backtrace','Signal 11','PANIC','hostd restarted','assert' or 'Service terminated unexpectedly' in /var/log/hostd.log, /var/log/vmkernel.log, /var/log/syslog.log.
>       - NSM:Flow - Inbound to tcp/427 (OpenSLP), tcp/443 (vSphere APIs), tcp/902, tcp/5989 followed by new unexpected outbound sessions from the ESXi/vCenter host.
>     - Mutable Elements
>       - ESXiServicePorts - 427, 443, 902, 5989; modify per version/hardening.
>       - MgmtCIDRs - Legit management networks for vCenter/ESXi.
>       - RestartKeywords - Crash/restart patterns to match in logs.
>     - Data Components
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
>   - [[kb/mitre/analytics/AN0382-analytic-0382|AN0382 - Detects hosts transmitting large volumes of SMTP, IMAP, or POP3 traffic to external IPs or relays that aren't associated with the enterprise mail infrastructure.]]
>     - Log Sources
>       - NSM:Flow - smtp.log, conn.log
>     - Mutable Elements
>       - ExternalMailRelayFilter - Dest IPs not matching sanctioned SMTP/IMAP relays
>       - OutflowToInflowRatio - Outbound email bytes vastly exceed response
>     - Data Components
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0403-analytic-0403|AN0403 - ESXi daemons (hostd, vpxa) unexpectedly using symmetric encryption routines for external connections. Defender identifies logs of service traffic with encrypted payloads inconsi...]]
>     - Log Sources
>       - esxi:vpxd - Symmetric crypto routines triggered for external session
>       - esxcli:network - Socket sessions with randomized payloads inconsistent with TLS
>     - Mutable Elements
>       - AllowedMgmtHosts - Baseline list of approved vCenter and update endpoints.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0439-analytic-0439|AN0439 - VMware services or management daemons generating HTTP POST requests to webhook endpoints, chained with unusual datastore or log access. Defender perspective: exfiltration from V...]]
>     - Log Sources
>       - esxi:hostd - datastore file access
>       - esxi:vmkernel - HTTPS POST connections to webhook endpoints
>     - Mutable Elements
>       - DatastoreExfilThreshold - Minimum data volume to flag exfiltration attempts from VM files.
>       - ApprovedIntegrations - Whitelisted CI/CD or automation webhooks tied to vSphere/ESXi.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0477-analytic-0477|AN0477 - Firmware image uploaded via TFTP/SCP or web interface followed by reboot or unexpected loss of connectivity.]]
>     - Log Sources
>       - NSM:Flow - large upload to firmware interface port or path
>       - networkdevice:firmware - Firmware update initiated or bootloader tampering detected
>     - Mutable Elements
>       - UploadSizeThreshold - Size of firmware images varies by vendor
>       - RebootWindow - Reboots outside of patch maintenance may be suspicious
>     - Data Components
>       - [[kb/mitre/data-components/DC0004-firmware-modification|Firmware Modification]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0582-analytic-0582|AN0582 - Detects abuse of container orchestration platforms (e.g., Kubernetes) where adversaries create CronJobs to maintain persistence or execute malicious Jobs across the cluster.]]
>     - Log Sources
>       - kubernetes:apiserver - verb=create, resource=cronjobs, group=batch
>       - kubernetes:events - container start/stop activity via Docker, containerd, or CRI-O
>       - container:proxy - outbound/inbound network activity from spawned pods
>     - Mutable Elements
>       - NamespaceScope - Kubernetes namespace the job is deployed to—scoping this to known trusted namespaces may reduce noise.
>       - ImageRepository - The container image registry or repository the job pulls from—can be filtered by trusted registries.
>       - ScheduleWindow - Time window or frequency of CronJob execution (e.g., ‘@hourly’)—jobs running at odd hours may be suspicious.
>       - ExecutionCommand - The command or entrypoint executed by the Job—unexpected shell commands or interpreters may warrant inspection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0072-container-creation|Container Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0636-analytic-0636|AN0636 - VM services or management daemons communicating on ports not defined by VMware defaults, such as vpxa or hostd processes initiating traffic over high-numbered or unexpected ports.]]
>     - Log Sources
>       - esxi:vpxd - ESXi service connections on unexpected ports
>       - esxcli:network - listening sockets bound to non-standard ports
>     - Mutable Elements
>       - ESXiAllowedPorts - Default VMware service ports that should not be flagged.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0703-analytic-0703|AN0703 - Detect alterations of transmitted data via monitoring syscalls (`send`, `recv`, `write`) or middleware interception. Identify mismatched file hashes when compared at origin vs....]]
>     - Log Sources
>       - auditd:SYSCALL - send, recv, write: Abnormal interception or alteration of transmitted data
>       - linux:syslog - Integrity mismatch warnings or malformed packets detected
>     - Mutable Elements
>       - WatchedProcesses - List of processes authorized to handle transmitted data (e.g., sshd, nginx).
>       - HashCheckInterval - Frequency of out-of-band integrity verification checks.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0720-analytic-0720|AN0720 - On Linux systems, forged credentials may be injected into browser session files, curl/wget headers, or token caches in memory. Detection can leverage auditd to track processes a...]]
>     - Log Sources
>       - auditd:SYSCALL - Processes reading credential or token cache files
>       - WinEventLog:Sysmon - Outbound requests with forged tokens/cookies in headers
>     - Mutable Elements
>       - CredentialFilePaths - Define which credential and session files should trigger monitoring.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0770-analytic-0770|AN0770 - Detection of rogue Domain Controller registration and Active Directory replication abuse by correlating: (1) creation/modification of nTDSDSA and server objects in the Configura...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4928
>       - WinEventLog:Security - EventCode=4929
>       - WinEventLog:Security - EventCode=4662
>       - m365:dirsync - Replication cookie changes involving Configuration partition with new server/nTDSDSA objects.
>       - NSM:Flow - DrsAddEntry, DrsReplicaAdd, GetNCChanges calls between non-DC and DCs.
>     - Mutable Elements
>       - TimeWindow - Window (seconds) between nTDSDSA object creation and subsequent replication traffic from same host (default 300s).
>       - AllowedReplicationPartners - List of legitimate DCs authorized for replication to reduce false positives.
>       - SuspiciousSPNs - SPNs indicating replication service usage (GC/, GUID E3514235-4B06-11D1-AB04-00C04FC2DCD2).
>       - NonDCObjectCreationAlert - Trigger alerts only when AD object creation is by accounts not in Domain Admins or Enterprise Admins groups.
>     - Data Components
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>       - [[kb/mitre/data-components/DC0071-active-directory-object-access|Active Directory Object Access]]
>       - [[kb/mitre/data-components/DC0084-active-directory-credential-request|Active Directory Credential Request]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>       - [[kb/mitre/data-components/DC0087-active-directory-object-creation|Active Directory Object Creation]]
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
>   - [[kb/mitre/analytics/AN0790-analytic-0790|AN0790 - ESXi services (vmx, hostd) generating outbound HTTPS POST requests to text storage sites. Defender perspective: anomalous datastore or log reads chained with traffic to pastebin...]]
>     - Log Sources
>       - esxi:hostd - datastore/log file access
>       - esxi:vmkernel - HTTPS POST connections to pastebin-like domains
>     - Mutable Elements
>       - DatastoreExfilThreshold - Threshold of bytes exfiltrated from ESXi datastore files.
>       - ApprovedDestinations - Whitelist of domains approved for API communication to prevent false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0825-analytic-0825|AN0825 - Detects unauthorized edits to system configuration profiles, unexpected certificate trust changes, or abnormal ARP/DNS patterns indicative of interception.]]
>     - Log Sources
>       - macos:unifiedlog - Configuration profile modified or new profile installed
>       - NSM:Flow - TLS downgrade or inconsistent DNS answers
>     - Mutable Elements
>       - ProfileIdentifiers - Known good vs suspicious configuration profiles per enterprise baseline.
>       - TLSVersionThreshold - Minimum TLS version accepted in network traffic inspection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0851-analytic-0851|AN0851 - User or remote input triggers application crash or segmentation fault (e.g., SIGSEGV) with service recovery attempts, observed via audit logs and systemd journaling.]]
>     - Log Sources
>       - auditd:SYSCALL - Process segfault or abnormal termination after invoking vulnerable syscall sequence
>       - journald:Application - Segfault or crash log entry associated with specific application binary
>       - NSM:Flow - Unusual request pattern leading up to service crash (e.g., malformed or oversized payload)
>     - Mutable Elements
>       - CrashPattern - Specific binary fault signature or stack trace identifiers unique to the application context
>       - ExploitSourceIP - Suspect source IPs for correlation across requests and service failure timing
>     - Data Components
>       - [[kb/mitre/data-components/DC0033-process-termination|Process Termination]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0853-analytic-0853|AN0853 - Cloud workload exploitation leads to repeated container, service, or VM termination/restart, typically associated with CVE-based crash triggers or fuzzed payloads.]]
>     - Log Sources
>       - AWS:CloudTrail - TerminateInstances
>       - AWS:CloudWatch - Repeated crash pattern within container or instance logs
>       - AWS:VPCFlowLogs - Large volume of malformed or synthetic payloads to application endpoints prior to failure
>     - Mutable Elements
>       - CrashThreshold - Number of repeated crashes or terminations observed before triggering alert
>       - ServiceID - Cloud service name, workload, or container ID to scope alerting
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>       - [[kb/mitre/data-components/DC0089-instance-stop|Instance Stop]]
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
>   - [[kb/mitre/analytics/AN0908-analytic-0908|AN0908 - Detects enumeration of cloud network interfaces, VPCs, subnets, or peer connections using CLI or SDKs (e.g., AWS CLI, Azure CLI, GCloud CLI).]]
>     - Log Sources
>       - AWS:CloudTrail - Describe* or List* API calls
>       - azure:activity - networkInsightsLogs
>     - Mutable Elements
>       - ServicePrincipalAllowlist - Allow certain automation roles to perform discovery during provisioning.
>       - BurstQueryThreshold - Unusual number of Describe* or List* network API calls in a short timeframe.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1019-analytic-1019|AN1019 - Detection of excessive or programmatic access to Confluence spaces or pages, particularly by privileged users, through a combination of access logs, API usage, and identity cont...]]
>     - Log Sources
>       - saas:confluence - access.content
>       - saas:confluence - logon
>       - saas:confluence - REST API access from non-browser agents
>     - Mutable Elements
>       - TimeWindow - Defines the time span (e.g., 5m, 1h) in which excessive access behavior becomes suspicious.
>       - UserContext - Privileged user roles (e.g., domain admins) should be excluded or flagged if found accessing documentation repositories.
>       - AccessThreshold - The number of pages viewed or exported by a single user before triggering detection logic.
>       - AgentFilter - User agent strings that may indicate scripted, automated, or non-interactive access methods.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1067-analytic-1067|AN1067 - Identifies transfer of base64, uuencoded, or high-entropy files over HTTP, FTP, or custom protocols in lateral movement or exfiltration streams.]]
>     - Log Sources
>       - networkdevice:IDS - content inspection / PCAP / HTTP body
>     - Mutable Elements
>       - EntropyThreshold - Adjust threshold to reduce false positives in compressed but benign data
>       - ProtocolScope - Refine by enabling inspection of specific exfil vectors (e.g., FTP, HTTP POST)
>     - Data Components
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1124-analytic-1124|AN1124 - Detects clients issuing DNS queries with high volume, long subdomain lengths, encoded payload patterns, or to known malicious infrastructure; indicative of DNS-based C2 channels.]]
>     - Log Sources
>       - NSM:Flow - dns.log
>     - Mutable Elements
>       - DomainReputationFeed - List of suspicious/malicious C2 domains
>       - QueryRatePerClient - Tunable burst rate per IP per second
>     - Data Components
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1151-analytic-1151|AN1151 - Inspect network telemetry for adversary attempts to blend malicious traffic with legitimate flows using VPNs, proxies, or geolocation spoofing. Defensive teams may observe anoma...]]
>     - Log Sources
>       - NSM:Flow - Encrypted tunnels or proxy traffic to non-standard destinations
>     - Mutable Elements
>       - GeoIPRanges - Regions to monitor for unexpected or mismatched geolocation activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1152-analytic-1152|AN1152 - Monitor VM-level DNS and network traffic logs for adversary-controlled domains or selective response behavior (e.g., dropped requests from security scanners).]]
>     - Log Sources
>       - esxi:vmkernel - DNS lookups resolving to domains with rapid changes in registration metadata
>       - esxi:vmkernel - Suspicious traffic filtered or redirected by VM networking stack
>     - Mutable Elements
>       - MonitoredVMs - Targeted virtual machines where adversaries may attempt to hide C2 traffic.
>     - Data Components
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>       - [[kb/mitre/data-components/DC0101-domain-registration|Domain Registration]]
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
>   - [[kb/mitre/analytics/AN1173-analytic-1173|AN1173 - Detects internal hosts generating large outbound FTP/TFTP/SMB sessions to external IPs, or file transfers using non-standard ports and application mismatches (e.g., FTP over por...]]
>     - Log Sources
>       - NSM:Flow - ftp.log, conn.log, smb_files.log
>     - Mutable Elements
>       - AppLayerProtocolMatch - e.g., FTP/SMB observed over uncommon ports
>       - OutboundDataRateThreshold - Bytes transferred outside trusted subnets >100MB
>     - Data Components
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1228-analytic-1228|AN1228 - Detects application-layer tunneling or unauthorized app protocols like DNS-over-HTTPS, embedded C2 in TLS/HTTP headers, or misused SMB traffic crossing VLANs.]]
>     - Log Sources
>       - NSM:Flow - conn.log, http.log, dns.log, ssl.log
>     - Mutable Elements
>       - AppProtocolAbusePattern - Detects DNS tunneling, encrypted HTTP C2, or malformed headers
>       - NorthSouthEgressFilter - Monitor internal hosts talking externally using internal protocols (e.g., SMB)
>     - Data Components
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1256-analytic-1256|AN1256 - Unsigned binaries or interpreted scripts initiating non-standard protocols (ICMP, UDP, SOCKS) outside of baseline network behavior.]]
>     - Log Sources
>       - macos:unifiedlog - com.apple.network
>       - NSM:Flow - ICMP/UDP monitoring (tcpdump, Wireshark, Zeek)
>     - Mutable Elements
>       - UnsignedBinaryNetworkUsage - Detection threshold for unsigned or transient binaries making ICMP/UDP calls.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1257-analytic-1257|AN1257 - VMCI (Virtual Machine Communication Interface) traffic between guest and host, or between VMs, originating from non-management tools or unauthorized binaries.]]
>     - Log Sources
>       - esxi:vmkernel - VMCI syslog entries
>     - Mutable Elements
>       - VMCIBackdoorProcess - Monitor for non-vSphere or VMware-native processes using VMCI.
>       - GuestToHostCommPattern - Baseline pattern of guest-to-host traffic vs anomaly (unexpected port, volume).
>     - Data Components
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
>   - [[kb/mitre/analytics/AN1290-analytic-1290|AN1290 - Detects rogue DHCP server activity and anomalous DHCP OFFER/ACK messages assigning unexpected DNS or gateway values. Detection correlates DHCP server role changes, DHCP exhausti...]]
>     - Log Sources
>       - WinEventLog:System - EventCode=1341, 1342, 1020, 1063
>       - NSM:Flow - DHCP OFFER or ACK with unauthorized DNS/gateway parameters
>     - Mutable Elements
>       - AuthorizedDHCPServers - List of known DHCP servers; unexpected sources are suspicious.
>       - TimeWindow - Interval to correlate DHCP OFFER/ACK anomalies with subsequent misconfigurations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1292-analytic-1292|AN1292 - Detects DHCP spoofing by monitoring unified logs for unexpected DHCP ACK/OFFER parameters and correlating with packet captures for multiple DHCP servers. Behavioral emphasis is...]]
>     - Log Sources
>       - macos:unifiedlog - new DHCP configuration with anomalous DNS or router values
>       - NSM:Flow - Multiple DHCP OFFER responses for a single DISCOVER
>     - Mutable Elements
>       - BaselineDNS - Expected DNS server list; deviations may indicate spoofing.
>       - AlertSensitivity - Threshold for number of anomalous DHCP responses before alerting.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1317-analytic-1317|AN1317 - Cause→effect chain in CI/dev desktops: (1) user triggers container run/pull after opening a doc/link/script, (2) newly created image/container uses unexpected external registry...]]
>     - Log Sources
>       - docker:events - created,started: new container from untrusted registry or unexpected entrypoint
>       - docker:events - start
>       - NSM:Flow - container egress to unknown IPs/domains
>     - Mutable Elements
>       - TrustedRegistries - Approved registries/namespaces.
>       - AllowedEntrypoints - Expected CMD/ENTRYPOINT for known images.
>       - TimeWindow - Correlate user action → docker/podman run within 10 minutes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0072-container-creation|Container Creation]]
>       - [[kb/mitre/data-components/DC0077-container-start|Container Start]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1318-analytic-1318|AN1318 - Cause→effect chain in cloud consoles: (1) user clicks link then invokes instance/image creation via API, (2) instance/image originates from external AMI or unknown image, (3) in...]]
>     - Log Sources
>       - AWS:CloudTrail - RunInstances,CreateImage
>       - AWS:CloudTrail - StartInstances
>       - gcp:vpcflow - first 5m egress to unknown ASNs
>     - Mutable Elements
>       - ApprovedImages - AMI/image allow-list with owners.
>       - UserContext - High-risk identities (federated, external IdP).
>       - TimeWindow - 5–30 minutes from console/API action to network egress.
>     - Data Components
>       - [[kb/mitre/data-components/DC0076-instance-creation|Instance Creation]]
>       - [[kb/mitre/data-components/DC0080-instance-start|Instance Start]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1328-analytic-1328|AN1328 - Spike in object access from new IAM user or role followed by data exfiltration to external IPs]]
>     - Log Sources
>       - AWS:CloudTrail - GetObject, CopyObject
>       - AWS:CloudTrail - AssumeRole
>       - AWS:VPCFlowLogs - Unusual volume of data transferred from S3 storage endpoints to non-corporate IPs
>     - Mutable Elements
>       - TimeWindow - Timeframe for data transfer correlation (e.g., 10 minutes)
>       - ExternalIPAllowList - Known list of corporate and expected outbound IP addresses
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0025-cloud-storage-access|Cloud Storage Access]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1345-analytic-1345|AN1345 - Behavioral chain: (1) sshd or federated SSO logins from third-party networks or identities; (2) rapid sudo/su privilege elevation; (3) access to sensitive paths or east-west SSH...]]
>     - Log Sources
>       - auditd:SYSCALL - execve,socket,connect,openat
>       - linux:syslog - Accepted publickey/password for * from * port * ssh2
>       - NSM:Flow - ssh connections originating from third-party CIDRs
>     - Mutable Elements
>       - ThirdPartyUsers - POSIX accounts assigned to vendors/partners.
>       - AllowedJumpHosts - Bastion hosts permitted for third-party access.
>       - MFAExpected - Flag indicating whether PAM/MFA should be present; used to score risk.
>     - Data Components
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1346-analytic-1346|AN1346 - Behavioral chain: (1) third-party interactive login or mobileconfig-based device enrollment; (2) privilege use or admin group change; (3) lateral movement mounts/ssh. Correlate...]]
>     - Log Sources
>       - macos:unifiedlog - loginwindow or sshd successful login events
>       - macos:unifiedlog - Group membership change for admin or wheel
>       - NSM:Flow - ssh/smb connections to internal resources from third-party devices
>     - Mutable Elements
>       - ManagedDeviceList - Known corp devices; treat unknown devices as higher risk.
>     - Data Components
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN1479-analytic-1479|AN1479 - Detects rogue or suspicious wireless access attempts by monitoring firewall, WIDS/WIPS, and controller logs. Focus is on firewall rule changes, rogue AP detection, and anomalous...]]
>     - Log Sources
>       - NSM:Firewall - rule_modification: New or modified firewall rules related to wireless interfaces
>       - WIDS:AssociationLogs - Unauthorized AP or anomalous MAC address connection attempts
>     - Mutable Elements
>       - AuthorizedAPList - Defines known access points and MAC addresses; deviations highlight rogue or unauthorized devices.
>     - Data Components
>       - [[kb/mitre/data-components/DC0051-firewall-rule-modification|Firewall Rule Modification]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1486-analytic-1486|AN1486 - VMware daemons or user processes encapsulating traffic (e.g., guest VMs tunneling via hostd). Defender sees network services inside ESXi creating flows inconsistent with managem...]]
>     - Log Sources
>       - esxi:vpxd - ESXi processes relaying traffic via SSH or unexpected ports
>       - esxcli:network - listening sockets bound with non-standard encapsulated protocols
>     - Mutable Elements
>       - ESXiServiceProfiles - Baseline allowed services and expected ports for ESXi management.
>     - Data Components
>       - [[kb/mitre/data-components/DC0078-network-traffic-flow|Network Traffic Flow]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1499-analytic-1499|AN1499 - VMware services (hostd, vpxa) unexpectedly negotiating asymmetric crypto sessions to external endpoints outside vCenter or update servers. Defender sees encrypted handshakes in...]]
>     - Log Sources
>       - esxi:vpxd - ESXi process initiating asymmetric handshake with external host
>       - esxcli:network - Socket inspection showing RSA key exchange outside baseline endpoints
>     - Mutable Elements
>       - BaselineMgmtHosts - Expected external endpoints (vCenter, update repos).
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1509-analytic-1509|AN1509 - Malicious use of webserver plugins (e.g., for nginx, PHP, Node.js) that execute AppleScript or open network sockets.]]
>     - Log Sources
>       - macos:unifiedlog - Script interpreter invoked by nginx/apache worker process
>       - macos:unifiedlog - Web server process initiating outbound TCP connections not tied to normal server traffic
>     - Mutable Elements
>       - ParentBinaryPath - If homebrew or manually compiled nginx/httpd used, baseline accordingly.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1514-analytic-1514|AN1514 - Abnormal API calls from user accounts invoking file upload endpoints outside normal baselines (M365, Google Drive, Box). Defender perspective: monitor unified audit logs for ele...]]
>     - Log Sources
>       - m365:unified - FileUploaded or FileCopied events
>       - saas:box - API calls exceeding baseline thresholds
>     - Mutable Elements
>       - APICallThreshold - Maximum number of API calls per user/session before triggering alert.
>       - UserBaselineProfiles - Baseline normal data transfer patterns by user/role.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1580-analytic-1580|AN1580 - Detects snapshot sharing, backup exports, or data object transfers from victim-owned cloud accounts to other cloud identities within the same provider (e.g., AWS, Azure) using s...]]
>     - Log Sources
>       - AWS:CloudTrail - ModifySnapshotAttribute
>       - AWS:CloudTrail - PutBucketPolicy
>       - AWS:CloudTrail - CreateSnapshot
>       - AWS:CloudTrail - CopySnapshot
>       - AWS:VPCFlowLogs - High volume internal-to-internal IP transfer or cross-account cloud transfer
>     - Mutable Elements
>       - CrossAccountIDList - List of external cloud accounts authorized for snapshot or bucket sharing
>       - Region - Geographic region in which the sharing occurs (may impact logging availability)
>       - VolumeSizeThresholdGB - Threshold to alert on snapshot size or object volume
>       - TimeWindow - Temporal window between snapshot creation and external sharing
>     - Data Components
>       - [[kb/mitre/data-components/DC0023-cloud-storage-modification|Cloud Storage Modification]]
>       - [[kb/mitre/data-components/DC0057-snapshot-creation|Snapshot Creation]]
>       - [[kb/mitre/data-components/DC0058-snapshot-modification|Snapshot Modification]]
>       - [[kb/mitre/data-components/DC0062-snapshot-metadata|Snapshot Metadata]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1632-analytic-1632|AN1632 - Detects unauthorized invocation of replication operations (DCSync) via Directory Replication Service (DRS), often executed by threat actors using Mimikatz or similar tools from...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4662
>       - WinEventLog:Security - EventCode=4929
>       - NSM:Content - Traffic on RPC DRSUAPI
>     - Mutable Elements
>       - TimeWindow - Defines the correlation window for unusual account access followed by DRSUAPI traffic.
>       - UserContext - Allows tuning for specific accounts known to legitimately request replication.
>       - SourceIP - Expected replication should only come from known DCs; this field allows excluding trusted DCs.
>     - Data Components
>       - [[kb/mitre/data-components/DC0068-active-directory-object-deletion|Active Directory Object Deletion]]
>       - [[kb/mitre/data-components/DC0071-active-directory-object-access|Active Directory Object Access]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1946-analytic-1946|AN1946 - Monitor for suspicious network traffic that could be indicative of probing for email addresses and/or usernames, such as large/iterative quantities of authentication requests or...]]
>     - Log Sources
>       - Network Traffic - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN1973-analytic-1973|AN1973 - Monitor for suspicious network traffic that could be indicative of probing for user information, such as large/iterative quantities of authentication requests originating from a...]]
>     - Log Sources
>       - Network Traffic - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1983-analytic-1983|AN1983 - Monitor and analyze traffic patterns and packet inspection associated to protocol(s) that do not follow the expected protocol standards and traffic flows (e.g extraneous packets...]]
>     - Log Sources
>       - Network Traffic - None
>       - Persona - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0052-social-media|Social Media]]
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
>   - [[kb/mitre/analytics/AN2000-analytic-2000|AN2000 - Monitor for suspicious network traffic that could be indicative of scanning, such as large quantities originating from a single source (especially if the source is known to be a...]]
>     - Log Sources
>       - Network Traffic - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN2002-analytic-2002|AN2002 - Consider monitoring social media activity related to your organization. Suspicious activity may include personas claiming to work for your organization or recently modified acco...]]
>     - Log Sources
>       - Persona - None
>       - Network Traffic - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0052-social-media|Social Media]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN2005-analytic-2005|AN2005 - Monitor and analyze traffic patterns and packet inspection associated to protocol(s) that do not follow the expected protocol standards and traffic flows (e.g extraneous packets...]]
>     - Log Sources
>       - Network Traffic - None
>       - Persona - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0052-social-media|Social Media]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN2008-analytic-2008|AN2008 - Consider monitoring social media activity related to your organization. Suspicious activity may include personas claiming to work for your organization or recently modified acco...]]
>     - Log Sources
>       - Persona - None
>       - Network Traffic - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0052-social-media|Social Media]]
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
>   - [[kb/mitre/analytics/AN2040-analytic-2040|AN2040 - Detects crafted activity resulting in crashes or impairment of endpoint security extensions, network filters, launch daemons, or telemetry agents. Correlates process activity, s...]]
>     - Log Sources
>       - macos:unifiedlog - Crash or abnormal termination of security agent or system extension host
>       - macos:unifiedlog - Extension disabled, unloaded, failed to start
>       - NSM:Flow - Traffic spike preceding control crash
>     - Mutable Elements
>       - ExtensionList - Protected security system extensions
>       - CrashBurstThreshold - Multiple failures in short interval
>     - Data Components
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0074-driver-metadata|Driver Metadata]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - Traffic - None
> - ALB:HTTPLogs - AWS ALB/ELB/GCP/Azure Application Gateway HTTP logs with unusual methods, long URIs, serialized payloads, 4xx/5xx bursts
> - apache:access_log - Unusual HTTP POST or PUT requests to paths such as '/uploads/', '/admin/', or CMS plugin folders
> - API:ConfigRepoAudit - Access to configuration repository endpoints, unusual enumeration requests or mass downloads
> - auditd:SYSCALL - setsockopt, ioctl modifying ARP entries
> - AWS:VPCFlowLogs - Traffic between instances
> - AWS:VPCFlowLogs - Large volume of malformed or synthetic payloads to application endpoints prior to failure
> - AWS:VPCFlowLogs - Unusual volume of data transferred from S3 storage endpoints to non-corporate IPs
> - AWS:VPCFlowLogs - High volume internal-to-internal IP transfer or cross-account cloud transfer
> - azure:activity - networkInsightsLogs
> - azure:vpcflow - HTTP requests to 169.254.169.254 or Azure Metadata endpoints
> - container:proxy - outbound/inbound network activity from spawned pods
> - docker:events - remote API calls to /containers/create or /containers/{id}/start
> - docker:stats - unusual network TX/RX byte deltas
> - ebpf:syscalls - Process within container accesses link-local address 169.254.169.254
> - EDR:hunting - Advanced Hunting: DeviceProcessEvents + DeviceNetworkEvents
> - esxcli:network - Socket sessions with randomized payloads inconsistent with TLS
> - esxcli:network - listening sockets bound to non-standard ports
> - esxcli:network - listening sockets bound with non-standard encapsulated protocols
> - esxcli:network - Socket inspection showing RSA key exchange outside baseline endpoints
> - esxi:vmkernel - Network activity
> - esxi:vmkernel - Outbound traffic using encoded payloads post-login
> - esxi:vmkernel - HTTPS POST connections to webhook endpoints
> - esxi:vmkernel - Inspection of sockets showing encrypted sessions from non-baseline processes
> - esxi:vmkernel - HTTPS POST connections to pastebin-like domains
> - esxi:vmkernel - network stack module logs
> - esxi:vmkernel - Suspicious traffic filtered or redirected by VM networking stack
> - esxi:vmkernel - VMCI syslog entries
> - esxi:vob - NFS/remote access logs
> - etw:Microsoft-Windows-NDIS-PacketCapture - TLS Handshake/Network Flow
> - etw:Microsoft-Windows-WinINet - HTTPS Inspection
> - etw:Microsoft-Windows-WinINet - WinINet API telemetry
> - gcp:audit - network.query*
> - gcp:vpcflow - first 5m egress to unknown ASNs
> - IDS:TLSInspection - Malformed certs, incomplete asymmetric handshakes, or invalid CAs
> - iOS:unifiedlog - Per-app VPN flow logging indicating opaque/archived payload transfer preceding local decode
> - iOS:unifiedlog - Per-App VPN flow with code-like content types (application/octet-stream, application/zip, text/javascript, application/x-mach-o)
> - iOS:unifiedlog - WKWebView navigation to domain visually similar to target brand (IDN/punycode/alike score)
> - linux:syslog - Query to suspicious domain with high entropy or low reputation
> - linux:syslog - curl|wget|python .*http
> - linux:syslog - Unexpected SQL or application log entries showing tampered or malformed data
> - linux:syslog - Integrity mismatch warnings or malformed packets detected
> - linux:syslog - DNS response IPs followed by connections to non-standard calculated ports
> - linux:syslog - Multiple NXDOMAIN responses and high entropy domains
> - m365:office - External HTTP/DNS connection from Office binary shortly after macro trigger
> - macos:unifiedlog - process + network metrics correlation for bandwidth saturation
> - macos:unifiedlog - DNS query with pseudo-random subdomain patterns
> - macos:unifiedlog - network flow
> - macos:unifiedlog - curl|osascript.*open location
> - macos:unifiedlog - subsystem: com.apple.network
> - macos:unifiedlog - open URL|clicked link|LSQuarantineAttach
> - macos:unifiedlog - None
> - macos:unifiedlog - Connections to suspicious domains with mismatched certificate or unusual patterns
> - macos:unifiedlog - HTTP POST with encoded content in user-agent or cookie field
> - macos:unifiedlog - Suspicious outbound HTTPS requests to domains flagged as newly registered or untrusted after spearphishing message interaction
> - macos:unifiedlog - log stream (subsystem: com.apple.system.networking)
> - macos:unifiedlog - Encrypted connection with anomalous payload entropy
> - macos:unifiedlog - Rapid incoming TLS handshakes or HTTP requests in quick succession
> - macos:unifiedlog - network, socket, and http logs
> - macos:unifiedlog - DNS responses followed by connections to ports outside standard ranges
> - macos:unifiedlog - Persistent outbound traffic to mining domains
> - macos:unifiedlog - Encrypted session initiation by unexpected binary
> - macos:unifiedlog - eventMessage = 'promiscuous'
> - macos:unifiedlog - outbound HTTPS connections to code repository APIs
> - macos:unifiedlog - eventMessage = 'open', 'sendto', 'connect'
> - macos:unifiedlog - dns-sd, mDNSResponder, socket activity
> - macos:unifiedlog - process + network activity
> - macos:unifiedlog - subsystem=com.apple.WebKit
> - macos:unifiedlog - subsystem: com.apple.WebKit or com.apple.WebKit.Networking
> - macos:unifiedlog - encrypted outbound traffic carrying unexpected application data
> - macos:unifiedlog - Persistent outbound connections with consistent periodicity
> - macos:unifiedlog - TLS connections with abnormal handshake sequence or self-signed cert
> - macos:unifiedlog - Web server process initiating outbound TCP connections not tied to normal server traffic
> - macos:unifiedlog - outbound TLS connections to cloud storage providers
> - macos:unifiedlog - outbound HTTPS connections to cloud storage APIs
> - macos:unifiedlog - process, network
> - macos:unifiedlog - process = 'ssh' OR eventMessage CONTAINS 'ssh'
> - Netfilter/iptables - Forwarded packets log
> - Network Traffic - None
> - networkconfig  - interface flag PROMISC, netstat | ip link | ethtool
> - networkdevice:config - NAT table modification (add/update/delete rule)
> - networkdevice:IDS - content inspection / PCAP / HTTP body
> - networkdevice:syslog - ACL/Firewall rule modification or new route injection
> - networkdevice:syslog - config change (e.g., logging buffered, pcap buffers)
> - networkdevice:syslog - Authentication failures, unexpected community string usage, or unauthorized SNMPv1/v2 requests
> - networkdevice:syslog - Authentication failures or unusual community string usage in SNMP queries
> - NSM:Connections - Symmetric encryption detected without TLS handshake sequence
> - NSM:Connections - TLS handshake + HTTP headers
> - NSM:Connections - Abnormal certificate chains or non-standard ports carrying TLS
> - NSM:Connections - Unusual POST requests to admin or upload endpoints
> - NSM:Connections - Outbound connections to internal enterprise services exhibiting anomalous protocol behavior, malformed sessions, or exploit-consistent traffic patterns
> - NSM:Content - SSL Certificate Metadata
> - NSM:Content - HTTP Header Metadata
> - NSM:Content - TLS Fingerprint and Certificate Analysis
> - NSM:Content - Traffic on RPC DRSUAPI
> - NSM:Firewall - TLS/HTTP inspection
> - NSM:Firewall - High rate of inbound TCP SYN or ACK packets with missing 3-way handshake completion
> - NSM:Firewall - Anomalous TCP SYN or ACK spikes from specific source or interface
> - NSM:Firewall - Outbound encrypted traffic
> - NSM:Firewall - ICMP/UDP protocol anomaly
> - NSM:Flow - mqtt.log / xmpp.log (custom log feeds)
> - NSM:Flow - mqtt.log or AMQP custom log
> - NSM:Flow - mqtt.log, xmpp.log, amqp.log
> - NSM:Flow - TCP/UDP
> - NSM:Flow - TCP session tracking
> - NSM:Flow - Captured packet payloads
> - NSM:Flow - session behavior
> - NSM:Flow - External C2 channel over TLS
> - NSM:Flow - http/file-xfer: Inbound/outbound transfer of ELF shared objects
> - NSM:Flow - http.log, files.log
> - NSM:Flow - unexpected network activity initiated shortly after shell session starts
> - NSM:Flow - HTTP/WebDAV requests that contain NTLMSSP or PROPFIND/MOVE/OPTIONS with Authorization: NTLM
> - NSM:Flow - http.log, ssl.log
> - NSM:Flow - http.log, conn.log
> - NSM:Flow - SPAN or port-mirrored HTTP/S
> - NSM:Flow - http.log, ssl.log, websocket.log
> - NSM:Flow - ssl.log
> - NSM:Flow - Browser connections to known C2 or dynamic DNS domains
> - NSM:Flow - Session History Reset
> - NSM:Flow - HTTP 
> - NSM:Flow - query: High-volume LDAP traffic with filters targeting groupPolicyContainer attributes
> - NSM:Flow - HTTP/TLS Logs
> - NSM:Flow - Suspicious URL patterns, uncommon TLDs, short-lived domains, URL shorteners; HTTP method GET/POST
> - NSM:Flow - Suspicious URL patterns, uncommon TLDs, URL shorteners
> - NSM:Flow - Suspicious GET/POST; downloader patterns
> - NSM:Flow - SSH logins or scp activity
> - NSM:Flow - remote login and transfer
> - NSM:Flow - conn.log
> - NSM:Flow - Suspicious long-lived or reattached remote desktop sessions from unexpected IPs
> - NSM:Flow - HTTP payloads with SQLi/LFI/JNDI/deserialization indicators
> - NSM:Flow - outbound egress from web host after suspicious request
> - NSM:Flow - Requests towards cloud metadata or command & control from pod IPs
> - NSM:Flow - Connections to TCP 427 (SLP) or vCenter web services from untrusted sources
> - NSM:Flow - NetFlow/sFlow for odd egress to Internet from mgmt plane
> - NSM:Flow - packet capture or DPI logs
> - NSM:Flow - http.log
> - NSM:Flow - SMB2_LOGOFF/SMB_TREE_DISCONNECT
> - NSM:Flow - Unusual Base64-encoded content in URI, headers, or POST body
> - NSM:Flow - Base64 strings or gzip in URI, headers, or POST body
> - NSM:Flow - Inbound connections to 445, 3389, 5985-5986 with high error/connection-reset rate, followed by new outbound sessions from the same host to internal assets within short interval.
> - NSM:Flow - Inbound connections to monitored service ports from external or unusual internal sources; rapid follow-on lateral connections from the same host.
> - NSM:Flow - Inbound to tcp/427 (OpenSLP), tcp/443 (vSphere APIs), tcp/902, tcp/5989 followed by new unexpected outbound sessions from the ESXi/vCenter host.
> - NSM:Flow - Inbound to 22/5900/8080 and follow-on internal connections.
> - NSM:Flow - http: HTTP body or headers contain long Base64 sections; gzip/deflate + Base64
> - NSM:Flow - http: HTTP body contains long Base64 sections
> - NSM:Flow - http: Base64/MIME looking payloads from ESXi host IP
> - NSM:Flow - LDAP Bind/Search
> - NSM:Flow - LDAP Query
> - NSM:Flow - smtp.log
> - NSM:Flow - smtp.log, conn.log
> - NSM:Flow - remote CLI session detection
> - NSM:Flow - http.log, ftp.log
> - NSM:Flow - PCAP inspection
> - NSM:Flow - large HTTPS POST requests to webhook endpoints
> - NSM:Flow - Single, low-volume inbound packet (REJ/S0/OTH or uncommon dport/protocol) from src_ip followed by outbound SF connection to src_ip.
> - NSM:Flow - Rare inbound packet characteristics (ICMP/UDP/TCP to uncommon port) from src_ip followed ≤TimeWindow by outbound SF from same host to src_ip.
> - NSM:Flow - Inbound one-off packet to uncommon port → outbound SF to same src_ip within TimeWindow.
> - NSM:Flow - large upload to firmware interface port or path
> - NSM:Flow - http.request: HTTP requests and responses for specific script resources, unexpected content-types (application/octet-stream for script URLs), suspicious referrers, or obfuscated javascript resources
> - NSM:Flow - http::response: HTTP responses with suspicious content-type for scripts, long obfuscated javascript bodies, or redirects to exploit kit domains
> - NSM:Flow - HTTP/HTTPS requests for script resources flagged by content inspection (excessive obfuscation, eval usage, unusual redirects)
> - NSM:Flow - ssl.log + http.log
> - NSM:Flow - http/file-xfer: Outbound transfer of large video-like MIME types soon after capture
> - NSM:Flow - Outbound SCP, TFTP, or FTP sessions carrying configuration file content
> - NSM:Flow - Session Transfer Content
> - NSM:Flow - Captured File Content
> - NSM:Flow - C2 exfiltration
> - NSM:Flow - Transferred file observations
> - NSM:Flow - http::post: Outbound HTTP POST from host shortly after DB export activity
> - NSM:Flow - HTTPS API requests to Dropbox, iCloud, Google Drive, OneDrive shortly after DB tool usage
> - NSM:Flow - Observed downgrade in negotiated cipher suites or TLS/SSH versions across sessions
> - NSM:Flow - New egress from container IP/namespace to Internet or non-approved CIDRs/ASNs
> - NSM:Flow - New VM egress to crypto-mining pools or non-approved Internet ranges within minutes of boot
> - NSM:Flow - http::request: Network connection to package registry or C2 from interpreter shortly after install
> - NSM:Flow - http::request: Outbound HTTP initiated by Python interpreter
> - NSM:Flow - DrsAddEntry, DrsReplicaAdd, GetNCChanges calls between non-DC and DCs.
> - NSM:Flow - large HTTPS POST requests to text storage domains
> - NSM:Flow - Unexpected ARP replies or DNS responses inconsistent with authoritative servers
> - NSM:Flow - TLS downgrade or inconsistent DNS answers
> - NSM:Flow - Unusual request pattern leading up to service crash (e.g., malformed or oversized payload)
> - NSM:Flow - conn.log or http.log
> - NSM:Flow - http: HTTP bodies/headers contain long tokens with non-standard alphabets or constant-size periodic POSTs
> - NSM:Flow - dns: DNS labels with excessive length and restricted custom alphabets (e.g., base36 only) repeated frequently
> - NSM:Flow - http: suspicious long tokens with custom alphabets in body/headers
> - NSM:Flow - http: HTTP bodies from ESXi host IPs containing long, non-standard tokens
> - NSM:Flow - Traffic patterns showing downgrade from strong encryption (AES-256) to weaker or plaintext protocols
> - NSM:Flow - HTTP(S) requests with User-Agents typical of PowerShell or curl from desktop; or URIs matching paste-inspired payload hosts
> - NSM:Flow - Egress to non-approved networks from host after terminal exec
> - NSM:Flow - Flow/PCAP analysis for outbound payloads
> - NSM:Flow - conn.log + files.log + ssl.log
> - NSM:Flow - HTTPS or custom protocol traffic with large payloads
> - NSM:Flow - Unexpected script or binary content returned in HTTP response body
> - NSM:Flow - Injected content responses with unexpected script/malware signatures
> - NSM:Flow - Content injection observed in HTTPS responses with mismatched certificates or altered payloads
> - NSM:Flow - Relay patterns across IP hops
> - NSM:Flow - ldap.log
> - NSM:Flow - Probe responses from unauthorized APs responding to client probe requests
> - NSM:Flow - Excessive gratuitous ARP replies on local subnet
> - NSM:Flow - Inbound HTTP POST with suspicious payload size or user-agent
> - NSM:Flow - POST requests to .php, .jsp, .aspx files with high entropy body
> - NSM:Flow - dns.log
> - NSM:FLow - dns.log
> - NSM:Flow - Encrypted tunnels or proxy traffic to non-standard destinations
> - NSM:Flow - large transfer from management IPs to unauthorized host
> - NSM:Flow - Sustained abnormal inbound request rate targeting application ports (e.g., 80/443/25)
> - NSM:Flow - ftp.log, smb_files.log
> - NSM:Flow - ftp.log, conn.log
> - NSM:Flow - mirror/SPAN port
> - NSM:Flow - ftp.log, conn.log, smb_files.log
> - NSM:Flow - SSL/TLS Inspection or PCAP
> - NSM:Flow - conn.log, ssl.log
> - NSM:Flow - http, dns, smb, ssl logs
> - NSM:Flow - dns, ssl, conn
> - NSM:Flow - conn.log, http.log, dns.log, ssl.log
> - NSM:Flow - ICMP/UDP traffic (Wireshark, Suricata, Zeek)
> - NSM:Flow - icmp.log, weird.log
> - NSM:Flow - ICMP/UDP monitoring (tcpdump, Wireshark, Zeek)
> - NSM:Flow - Unusual responses to LLMNR (UDP 5355) or NBT-NS (UDP 137) queries from unauthorized hosts
> - NSM:Flow - DHCP OFFER or ACK with unauthorized DNS/gateway parameters
> - NSM:Flow - Multiple DHCP OFFER responses for a single DISCOVER
> - NSM:Flow - SSL/TLS Handshake Analysis
> - NSM:Flow - HTTP Header Metadata
> - NSM:Flow - Network Capture TLS/HTTP
> - NSM:Flow - container egress to unknown IPs/domains
> - NSM:Flow - HTTP Request Logging
> - NSM:Flow - ssh connections originating from third-party CIDRs
> - NSM:Flow - ssh/smb connections to internal resources from third-party devices
> - NSM:Flow - Degraded encryption throughput or switch to weaker cipher suites compared to historical baselines
> - NSM:Flow - ssl.log (for TLS handshake analysis), dns.log (tunneling indicators)
> - NSM:Flow - host switch egress data
> - NSM:Flow - Outbound HTTP/S
> - NSM:Flow - ssl.log - Certificate Analysis
> - NSM:Flow - ssl.log, conn.log
> - NSM:Flow - ssl.log, x509.log
> - NSM:Flow - Packets with unusual flags or payloads outside established flows (e.g., WoL magic FF×6 + 16×MAC)
> - NSM:Flow - Suspicious POSTs to upload endpoints
> - NSM:Flow - TLS/HTTP download with atypical MIME (application/octet-stream, application/x-zip, application/x-gzip) followed by local decode/write
> - NSM:Flow - HTTP(S)/QUIC media download with opaque content types (image/*, audio/*, video/*) from non-gallery domains or CDNs not previously used by the app
> - NSM:Flow - HTTP(S)/QUIC download of executable/opaque content (application/octet-stream, application/zip, application/java-archive, application/x-dex, application/x-sharedlib, text/javascript)
> - NSM:Flow - burst of DNS queries/connection attempts to RFC1918 or local gateway immediately after scans
> - NSM:Flow - HTTPS sessions exhibiting periodic request cadence or structured payload exchanges inconsistent with application baseline
> - NSM:Flow - Application-layer indicators observable via enterprise network controls (HTTP method, URI path pattern class, TLS SNI, JA3/ALPN when available, DNS qname/type) showing anomalous or low-and-slow command polling behavior
> - NSM:Flow - Near-term increase in traffic to identity endpoints associated with SMS MFA, account recovery, or OTP verification (IdP, banking, crypto), correlated to SIM/service loss
> - NSM:Flow - Abrupt shift from cellular egress to Wi-Fi-only egress, or new VPN/proxy session establishment following cellular service loss
> - NSM:Flow - Application-layer web traffic showing suspicious redirect chains, iframe/ad-tech cascades, user-agent or environment fingerprinting requests, or staged payload retrieval after page visit
> - NSM:Flow - Application initiates HTTPS connection with repeated certificate validation failure under enterprise proxy followed by direct network retry or stable opaque TLS communication to same endpoint within correlation window
> - NSM:Flow - App-destination pair shows consistent inspection bypass/refusal pattern followed by direct encrypted communication or repeated short-lived TLS sessions to same endpoint within correlation window
> - NSM:Flow - Application retrieves remote content from non-baselined domain or IP and the transfer direction is inbound to device during the file acquisition phase
> - NSM:Flow - Managed iOS app retrieves remote content from non-baselined domain or IP with inbound payload transfer during the acquisition phase
> - NSM:Flow - Device shows correlated inbound session establishment followed by outbound connections to separate external destinations with overlapping timing and relay-like byte symmetry
> - NSM:Flow - Traffic spike preceding control crash
> - NSM:Inspection - TLS session from mobile app fails, resets, or refuses enterprise interception while same destination/app pair repeatedly establishes direct encrypted communication pattern consistent with pinned certificate/public-key validation
> - NSM:Inspection - TLS handshake from iOS app repeatedly fails or is rejected only when enterprise SSL inspection certificate is presented, indicating certificate or public-key pin validation effect
> - saas:box - API calls exceeding baseline thresholds
> - saas:confluence - REST API access from non-browser agents
> - TelecomLogs:SS7Signaling - Subscriber information queries, routing requests, or location update messages with anomalous node identifiers or unexpected origin patterns
> - TelecomLogs:SS7Signaling - Location resolution, routing, or subscriber information exchanges with anomalous signaling paths or node identities
> - VPN:MobileProxy - Supervised or newly activated device initiates outbound connections to destinations outside Apple, MDM, update, or enterprise-managed baselines while locked, with no recent user interaction, or before expected app enrollment completion
> - VPN:MobileProxy - Application or device component communicates with legitimate external web-service infrastructure such as cloud storage, social media, messaging, collaboration, paste, code-hosting, CDN-backed API, or generic HTTPS service in a pattern inconsistent with the app's approved network baseline, timing, or service class
> - VPN:MobileProxy - Supervised device or managed app communicates with legitimate external web-service infrastructure such as cloud storage, messaging, collaboration, social, paste, or generic HTTPS API platforms in a pattern inconsistent with expected service baseline, managed app role, or normal background refresh behavior
> - VPN:MobileProxy - App-attributed HTTP GET or HTTPS session to public web platform (social, paste, collaboration, cloud storage, code-hosting) returned content followed by outbound connection to a different domain or IP within TimeWindow
> - VPN:MobileProxy - DNS query or TLS SNI for previously unseen domain occurred within TimeWindow after session to legitimate web-service domain from same app identity
> - VPN:MobileProxy - Initial session to public web-service domain transferred small response payload followed by connection to new external endpoint with different ASN or domain category
> - VPN:MobileProxy - App-attributed session to public web-service domain included inbound content retrieval followed by outbound POST, PUT, upload, comment, message send, document update, or API write to same service class within TimeWindow
> - VPN:MobileProxy - Repeated alternating inbound and outbound sessions to same public web-service domain or API endpoint occurred from same app identity with stable recurrence interval
> - VPN:MobileProxy - Outbound write operation to public web-service domain occurred after small inbound response retrieval from same domain or service class without preceding user-visible foreground activity
> - VPN:MobileProxy - App-attributed HTTP GET, content fetch, sync pull, or inbound-oriented HTTPS session to public web-service domain recurred within TimeWindow without app-attributed POST, PUT, PATCH, upload, comment, message send, or API write to same service class
> - VPN:MobileProxy - Repeated app-attributed retrieval from same public web-service domain or API endpoint occurred at stable recurrence interval with low outbound volume relative to inbound content
> - VPN:MobileProxy - Inbound content retrieval from public web-service domain occurred without subsequent writeback to same service class and was followed by local or downstream activity outside normal app sync profile
> - VPN:MobileProxy - TLS handshake, HTTP method/header pattern, or WebSocket upgrade was observed on destination port outside approved port set for detected protocol during app-attributed outbound session
> - VPN:MobileProxy - Repeated app-attributed sessions to same destination or service class used non-standard destination port with stable recurrence interval or persistent connection behavior
> - VPN:MobileProxy - Destination port was not in approved protocol-to-port mapping for app identity or service class and session did not match known enterprise proxy, relay, or developer tooling exception
> - VPN:MobileProxy - Observed protocol-to-port pairing was outside approved mapping for managed bundle or service class and did not match enterprise proxy, relay, or developer tooling exception
> - WebProxy:AccessLogs - SSRF-like patterns accessing metadata endpoint through proxy (e.g., Host: 169.254.169.254)
> - WIDS:AssociationLogs - Unauthorized AP or anomalous MAC address connection attempts
> - WinEventLog:iis - IIS Logs
> - WinEventLog:Microsoft-Windows-Windows Defender/Operational - Unusual external domain access
> - WinEventLog:Sysmon - Outbound requests with forged tokens/cookies in headers
> - WinEventLog:System - EventCode=5005 (WLAN), EventCode=302 (Bluetooth)
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0085
