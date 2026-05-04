---
aliases:
  - "DC0088"
  - "Logon Session Metadata"
canonical_id: "mitre:data_component:DC0088"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0088"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0088"
generated: true
generated_at: "2026-05-04T11:23:39.013318+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0088-logon-session-metadata.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.274Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0088"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "None"
    name: "Logon Session"
  -
    channel: "EventCode=4672"
    name: "WinEventLog:Security"
  -
    channel: "LoginWindow context with associated PID linked to reopened plist paths"
    name: "macos:unifiedlog"
  -
    channel: "EventCode=4672, 4634"
    name: "WinEventLog:Security"
  -
    channel: "SAML-based login with anomalous issuer or NotOnOrAfter lifetime"
    name: "azure:signinlogs"
  -
    channel: "Abnormal user claims or unexpected elevated role assignment in SAML assertion"
    name: "m365:unified"
  -
    channel: "authd generating multiple MFA token requests"
    name: "macos:unifiedlog"
  -
    channel: "None"
    name: "linux:syslog"
  -
    channel: "EventCode=4624, 4625, 4768, 4769"
    name: "WinEventLog:Security"
  -
    channel: "sssd / sudo logs"
    name: "linux:syslog"
  -
    channel: "/var/log/hostd.log"
    name: "esxi:hostd"
  -
    channel: "EventCode=4778, EventCode=4779"
    name: "WinEventLog:Security"
  -
    channel: "ssh logins or execve of remote commands"
    name: "auditd:SYSCALL"
  -
    channel: "Remote login (ssh) or screen sharing authentication attempts"
    name: "macos:unifiedlog"
  -
    channel: "Unauthorized container creation or kubelet exec logs"
    name: "kubernetes:audit"
  -
    channel: "USER_LOGIN"
    name: "auditd:USER_LOGIN"
  -
    channel: "loginwindow or sshd"
    name: "macos:unifiedlog"
  -
    channel: "EventCode=4800, 4801"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=4776, 4771, 4770"
    name: "WinEventLog:Security"
  -
    channel: "execve,socket,connect,openat"
    name: "auditd:SYSCALL"
  -
    channel: "Group membership change for admin or wheel"
    name: "macos:unifiedlog"
  -
    channel: "Add delegated admin / Assign admin roles / Update application consent"
    name: "azure:audit"
  -
    channel: "user.session.start, app.oauth2.as.authorize, policy.mfa.bypass"
    name: "saas:okta"
  -
    channel: "google.iam.credentials.generateAccessToken / serviceAccountTokenCreator"
    name: "gcp:audit"
  -
    channel: "ConnectedApp OAuth policy change / Login as user"
    name: "saas:salesforce"
  -
    channel: "Unusual Kerberos TGS-REQ without TGT or anomalous ticket lifetime"
    name: "macos:unifiedlog"
  -
    channel: "user.authentication.sso"
    name: "saas:okta"
  -
    channel: "FileAccessed, SharingSet"
    name: "m365:unified"
  -
    channel: "UserLogin"
    name: "m365:signinlogs"
  -
    channel: "loginwindow, sshd"
    name: "macos:unifiedlog"
  -
    channel: "Successful sudo or ssh from unknown IPs"
    name: "NSM:Connections"
  -
    channel: "loginwindow or sshd events with external IP"
    name: "macos:unifiedlog"
  -
    channel: "process = 'sshd'"
    name: "macos:unifiedlog"
  -
    channel: "None"
    name: "esxi:auth"
mitre_mitigations: []
mitre_modified: "2025-11-12T22:03:39.105Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--39b9db72-8b48-4595-a18d-db5bbba3091b"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0088"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0061"
  - "mitre:analytic:AN0147"
  - "mitre:analytic:AN0170"
  - "mitre:analytic:AN0349"
  - "mitre:analytic:AN0405"
  - "mitre:analytic:AN0418"
  - "mitre:analytic:AN0421"
  - "mitre:analytic:AN0444"
  - "mitre:analytic:AN0454"
  - "mitre:analytic:AN0505"
  - "mitre:analytic:AN0590"
  - "mitre:analytic:AN0591"
  - "mitre:analytic:AN0593"
  - "mitre:analytic:AN0675"
  - "mitre:analytic:AN0786"
  - "mitre:analytic:AN0871"
  - "mitre:analytic:AN0931"
  - "mitre:analytic:AN0975"
  - "mitre:analytic:AN1005"
  - "mitre:analytic:AN1006"
  - "mitre:analytic:AN1007"
  - "mitre:analytic:AN1094"
  - "mitre:analytic:AN1137"
  - "mitre:analytic:AN1138"
  - "mitre:analytic:AN1139"
  - "mitre:analytic:AN1182"
  - "mitre:analytic:AN1253"
  - "mitre:analytic:AN1284"
  - "mitre:analytic:AN1344"
  - "mitre:analytic:AN1345"
  - "mitre:analytic:AN1346"
  - "mitre:analytic:AN1347"
  - "mitre:analytic:AN1348"
  - "mitre:analytic:AN1349"
  - "mitre:analytic:AN1375"
  - "mitre:analytic:AN1398"
  - "mitre:analytic:AN1419"
  - "mitre:analytic:AN1443"
  - "mitre:analytic:AN1445"
  - "mitre:analytic:AN1503"
  - "mitre:analytic:AN1505"
  - "mitre:analytic:AN1506"
  - "mitre:analytic:AN1545"
  - "mitre:analytic:AN1623"
  - "mitre:analytic:AN1624"
  - "mitre:analytic:AN1639"
  - "mitre:analytic:AN1640"
  - "mitre:data_component:DC0088"
related_mitre_ids:
  - "DC0088"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T11:23:30.103481+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0088"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Logon Session Metadata"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.0"
ws_path: "ws/mitre/data-components/DC0088-logon-session-metadata.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Contextual data about a logon session, such as username, logon type, access tokens (security context, user SIDs, logon identifiers, and logon SID), and any activity associated within it

![[ws/mitre/data-components/DC0088-logon-session-metadata]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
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
>   - [[kb/mitre/analytics/AN0405-analytic-0405|AN0405 - Detects forged Kerberos Golden Tickets by correlating anomalous Kerberos ticket lifetimes, unexpected encryption types (e.g., RC4 in modern domains), malformed fields in logon/l...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4672, 4634
>       - WinEventLog:Security - EventCode=4769
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - TicketLifetimeThreshold - Kerberos TGT ticket lifetime exceeding default domain duration; tunable to environment-specific policies.
>       - AllowedEncryptionTypes - Valid encryption algorithms for Kerberos tickets; anomalies (e.g., RC4) may indicate forgery.
>       - PrivilegedAccountPatterns - Baseline of privileged accounts expected to perform Kerberos operations; deviations indicate suspicious activity.
>       - ProcessAllowlist - Expected processes interacting with lsass.exe; deviations may indicate credential dumping.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0084-active-directory-credential-request|Active Directory Credential Request]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0418-analytic-0418|AN0418 - Forged SAML tokens can be observed as authentication attempts with valid signatures but missing expected preceding Kerberos or authentication events. Defenders may correlate SAM...]]
>     - Log Sources
>       - azure:signinlogs - SAML-based login with anomalous issuer or NotOnOrAfter lifetime
>       - WinEventLog:Security - EventCode=4769, 1200, 1202
>     - Mutable Elements
>       - TokenLifetimeThreshold - Defines the maximum expected lifetime of a SAML token (e.g., >1 hour considered anomalous).
>       - TrustedIssuerList - List of approved SAML issuers and certificate thumbprints.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0421-analytic-0421|AN0421 - Forged SAML tokens can appear as SaaS logins where authentication succeeded without MFA, or where tokens contain claims inconsistent with the user profile. Look for concurrent s...]]
>     - Log Sources
>       - saas:access - SAML token accepted without preceding login challenge
>       - m365:unified - Abnormal user claims or unexpected elevated role assignment in SAML assertion
>     - Mutable Elements
>       - GeoVelocityThreshold - Triggers when same SAML token used in different geographies within short timeframe.
>     - Data Components
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0444-analytic-0444|AN0444 - Detects Kerberoasting attempts by monitoring for anomalous Kerberos TGS requests (Event ID 4769) with RC4 encryption (etype 0x17), accounts requesting an unusual number of servi...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4769
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Security - EventCode=4672
>     - Mutable Elements
>       - TGSRequestThreshold - Number of TGS requests per account within a defined window; higher than baseline may indicate Kerberoasting.
>       - AllowedEncryptionTypes - Permitted Kerberos encryption algorithms; RC4 (etype 0x17) usage in modern environments is suspicious.
>       - ServiceAccountBaselines - Expected SPNs requested by specific accounts; anomalies may indicate adversarial targeting.
>       - TimeWindow - Correlation window for bursts of TGS requests; adjustable to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0084-active-directory-credential-request|Active Directory Credential Request]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0454-analytic-0454|AN0454 - Detect user account logon attempts that trigger multiple MFA challenges through enterprise identity integrations, especially if MFA push requests are generated without successfu...]]
>     - Log Sources
>       - macos:unifiedlog - authd generating multiple MFA token requests
>     - Mutable Elements
>       - DeviceEnrollmentStatus - Exclude unmanaged macOS devices that use different MFA providers
>     - Data Components
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN0591-analytic-0591|AN0591 - Use of domain accounts via sssd or winbind for logon activity outside of typical patterns, especially on sensitive systems or with lateral movement tools.]]
>     - Log Sources
>       - auditd:SYSCALL - pam_authenticate, sshd
>       - linux:syslog - sssd / sudo logs
>     - Mutable Elements
>       - HostnameScope - Filter to high-value systems (e.g., domain-joined servers).
>       - AccountDomain - Identify trusted domains versus external or misconfigured domains.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0593-analytic-0593|AN0593 - Login to vSphere or ESXi hosts using domain accounts, especially those associated with vpxuser or unexpected group memberships.]]
>     - Log Sources
>       - esxi:vpxd - /var/log/vmware/vpxd.log
>       - esxi:hostd - /var/log/hostd.log
>     - Mutable Elements
>       - AccountType - Prioritize detection on accounts with elevated access.
>       - LoginInterface - Distinguish interactive UI login from API or SSH access.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN0675-analytic-0675|AN0675 - Detects forged Kerberos Silver Tickets by identifying anomalous Kerberos service ticket activity such as malformed fields in logon events, TGS requests without interaction with...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4672, 4634
>       - WinEventLog:Kerberos - Kerberos TGS-REQ anomalies without KDC validation (Silver Ticket behavior)
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - ServiceAccountScope - Expected mapping of service accounts to specific resources; deviations may indicate Silver Ticket use.
>       - TicketValidationBaseline - Expected TGS issuance patterns including KDC validation; anomalies may signal forged tickets.
>       - ProcessAllowlist - Known processes that legitimately interact with LSASS; others may indicate dumping attempts.
>       - TimeWindow - Correlate Kerberos requests within a tunable timeframe to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0084-active-directory-credential-request|Active Directory Credential Request]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN1137-analytic-1137|AN1137 - Detects anomalous usage of local accounts to log into a system, especially accounts not typically used interactively or outside business hours.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Security - EventCode=4672
>     - Mutable Elements
>       - TimeWindow - Tune for normal business hours to reduce false positives from legitimate after-hours work.
>       - UserContext - Define list of legitimate local users for interactive access.
>     - Data Components
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1138-analytic-1138|AN1138 - Detects interactive or service logins from local accounts outside expected operational context or at anomalous times.]]
>     - Log Sources
>       - auditd:USER_LOGIN - USER_LOGIN
>       - linux:auth - sshd login
>     - Mutable Elements
>       - TimeWindow - Define operational hours or expected login times per host.
>       - HostRole - Differentiate expected behavior for server vs. workstation.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1139-analytic-1139|AN1139 - Detects abnormal or rare logins via local accounts through system or remote mechanisms such as SSH.]]
>     - Log Sources
>       - macos:unifiedlog - loginwindow or sshd
>     - Mutable Elements
>       - UserContext - Restrict expected local users by device owner or role.
>       - TimeWindow - Set appropriate bounds based on endpoint usage patterns.
>     - Data Components
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN1284-analytic-1284|AN1284 - Monitoring for SSH logins from default accounts such as 'root', especially when login is via password and not key-based authentication.]]
>     - Log Sources
>       - auditd:USER_LOGIN - USER_LOGIN
>     - Mutable Elements
>       - SSHMethod - Environments using passwordless SSH should not have password logins enabled for root or other default accounts.
>       - RemoteIPWhitelist - Logins from jump boxes may be whitelisted depending on environment policies.
>     - Data Components
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN1347-analytic-1347|AN1347 - Behavioral chain: (1) delegated admin or external identity establishes session (e.g., partner/reseller DAP, B2B guest, SAML/OAuth trust); (2) role elevation or app consent/permi...]]
>     - Log Sources
>       - azure:signinlogs - InteractiveUser, ServicePrincipalSignIn
>       - azure:audit - Add delegated admin / Assign admin roles / Update application consent
>       - m365:unified - Set-PartnerOfRecord / CompanyAdministrator role assignments / New-DelegatedAdminRelationship
>     - Mutable Elements
>       - TrustedPartnerTenantIDs - Tenant IDs of approved partners; any others are suspicious.
>       - RequiredMFA - Require MFA for partner sessions; alert on bypass or step-up failure.
>       - RoleScopeAllowList - Roles third-parties may hold (e.g., Helpdesk Admin); flag broader scopes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1348-analytic-1348|AN1348 - Behavioral chain: (1) cross-account or third-party principal assumes a role into the tenant/subscription/project; (2) privileged API calls are made in short succession; (3) acce...]]
>     - Log Sources
>       - AWS:CloudTrail - AssumeRole,AssumeRoleWithSAML,AssumeRoleWithWebIdentity
>       - AWS:CloudTrail - CreateUser|AttachRolePolicy|CreateAccessKey|UpdateAssumeRolePolicy|CreateLoginProfile
>       - gcp:audit - google.iam.credentials.generateAccessToken / serviceAccountTokenCreator
>     - Mutable Elements
>       - ExternalAccountAllowList - Cross-account principals permitted to assume roles; used for allow-listing.
>       - SensitiveAPIs - Provider-specific list of risky APIs for scoring.
>       - GeoVelocityThreshold - Detect impossible travel between partner and tenant actions.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1349-analytic-1349|AN1349 - Behavioral chain: (1) third-party app or admin connects via OAuth/marketplace install; (2) high-privilege scopes granted; (3) anomalous actions (mass read/exports, admin changes).]]
>     - Log Sources
>       - saas:googleworkspace - OAuth2 authorization grants / Admin role assignments
>       - saas:salesforce - ConnectedApp OAuth policy change / Login as user
>     - Mutable Elements
>       - ApprovedApps - Catalog of sanctioned third-party apps and scopes.
>       - ExportVolumeThreshold - Data export size/rate baselines to detect abnormal partner activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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
>   - [[kb/mitre/analytics/AN1443-analytic-1443|AN1443 - Detects anomalous Kerberos activity such as forged or stolen tickets by correlating malformed fields in logon events, RC4-encrypted TGTs, or TGS requests without corresponding T...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4672, 4634
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - TicketLifetimeThreshold - Threshold for Kerberos TGT lifetimes deviating from domain defaults.
>       - EncryptionTypes - Monitor for downgraded encryption types (e.g., RC4) in Kerberos tickets.
>       - ProcessAllowlist - List of expected processes accessing LSASS; deviations may be suspicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1445-analytic-1445|AN1445 - Detects attempts to forge or replay Kerberos tickets by monitoring Unified Logs for anomalous kinit/klist activity and correlating unusual authentication sequences.]]
>     - Log Sources
>       - macos:unifiedlog - Unusual Kerberos TGS-REQ without TGT or anomalous ticket lifetime
>     - Mutable Elements
>       - TicketRequestPatterns - Expected sequence of TGT followed by TGS requests; deviations may indicate forgery.
>       - TicketLifetime - Expected ticket lifetimes; anomalies may indicate Golden or Silver Tickets.
>     - Data Components
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1503-analytic-1503|AN1503 - Detects anomalous authentication activity such as sign-ins from impossible geolocations or legacy protocols from high-privileged accounts.]]
>     - Log Sources
>       - azure:signinlogs - Sign-in activity
>       - saas:okta - user.authentication.sso
>     - Mutable Elements
>       - AnomalousLocationThreshold - Defines geographic separation (e.g., impossible travel) considered suspicious.
>       - ProtocolType - Filter based on legacy or deprecated authentication mechanisms.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1505-analytic-1505|AN1505 - Detects unexpected access or usage of cloud productivity tools (e.g., downloading large numbers of files, creating external shares) by internal users.]]
>     - Log Sources
>       - m365:unified - FileAccessed, SharingSet
>       - gcp:audit - drive.activity
>     - Mutable Elements
>       - FileDownloadThreshold - Defines excessive access based on number or size of downloads.
>       - SharingPolicyViolationThreshold - Defines external sharing behaviors that violate policy.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
>   - [[kb/mitre/analytics/AN1506-analytic-1506|AN1506 - Detects login and usage patterns deviating from typical Microsoft 365 or Google Workspace user profiles.]]
>     - Log Sources
>       - m365:signinlogs - UserLogin
>       - gcp:audit - login.event
>     - Mutable Elements
>       - BusinessHours - Used to identify logins outside of expected work times.
>       - OfficeProductivityToolBaseline - Defines expected application usage per department or role.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0088-logon-session-metadata|Logon Session Metadata]]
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

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - Logon Session - None
> - WinEventLog:Security - EventCode=4672
> - macos:unifiedlog - LoginWindow context with associated PID linked to reopened plist paths
> - WinEventLog:Security - EventCode=4672, 4634
> - azure:signinlogs - SAML-based login with anomalous issuer or NotOnOrAfter lifetime
> - m365:unified - Abnormal user claims or unexpected elevated role assignment in SAML assertion
> - macos:unifiedlog - authd generating multiple MFA token requests
> - linux:syslog - None
> - WinEventLog:Security - EventCode=4624, 4625, 4768, 4769
> - linux:syslog - sssd / sudo logs
> - esxi:hostd - /var/log/hostd.log
> - WinEventLog:Security - EventCode=4778, EventCode=4779
> - auditd:SYSCALL - ssh logins or execve of remote commands
> - macos:unifiedlog - Remote login (ssh) or screen sharing authentication attempts
> - kubernetes:audit - Unauthorized container creation or kubelet exec logs
> - auditd:USER_LOGIN - USER_LOGIN
> - macos:unifiedlog - loginwindow or sshd
> - WinEventLog:Security - EventCode=4800, 4801
> - WinEventLog:Security - EventCode=4776, 4771, 4770
> - auditd:SYSCALL - execve,socket,connect,openat
> - macos:unifiedlog - Group membership change for admin or wheel
> - azure:audit - Add delegated admin / Assign admin roles / Update application consent
> - saas:okta - user.session.start, app.oauth2.as.authorize, policy.mfa.bypass
> - gcp:audit - google.iam.credentials.generateAccessToken / serviceAccountTokenCreator
> - saas:salesforce - ConnectedApp OAuth policy change / Login as user
> - macos:unifiedlog - Unusual Kerberos TGS-REQ without TGT or anomalous ticket lifetime
> - saas:okta - user.authentication.sso
> - m365:unified - FileAccessed, SharingSet
> - m365:signinlogs - UserLogin
> - macos:unifiedlog - loginwindow, sshd
> - NSM:Connections - Successful sudo or ssh from unknown IPs
> - macos:unifiedlog - loginwindow or sshd events with external IP
> - macos:unifiedlog - process = 'sshd'
> - esxi:auth - None
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0088
