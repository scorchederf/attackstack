---
aliases:
  - "DC0067"
  - "Logon Session Creation"
canonical_id: "mitre:data_component:DC0067"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0067"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0067"
generated: true
generated_at: "2026-05-04T11:23:39.013318+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0067-logon-session-creation.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.274Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0067"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "None"
    name: "Logon Session"
  -
    channel: "UserLoggedIn"
    name: "macos:unifiedlog"
  -
    channel: "ConsoleLogin, AssumeRole, ListResources"
    name: "AWS:CloudTrail"
  -
    channel: "UserLoginSuccess, TokenIssued"
    name: "azure:signin"
  -
    channel: "user.authentication.sso, app.oauth.grant"
    name: "Okta:SystemLog"
  -
    channel: "SignInSuccess, RoleAssignmentRead"
    name: "m365:signinlogs"
  -
    channel: "UserLoggedIn"
    name: "m365:unified"
  -
    channel: "LoginAudit, DriveAudit"
    name: "gcp:audit"
  -
    channel: "LoginSuccess, APIKeyUse, AdminAction"
    name: "saas:auth"
  -
    channel: "Abnormal sign-in from scripting tools (PowerShell, AADInternals)"
    name: "azure:signinlogs"
  -
    channel: "Suspicious login to cloud mailbox system"
    name: "azure:signinlogs"
  -
    channel: "Failed MFA attempts, unusual conditional access triggers, login attempts from unexpected IP ranges"
    name: "azure:signinlogs"
  -
    channel: "ConsoleLogin"
    name: "AWS:CloudTrail"
  -
    channel: "EventCode=4624, 4648"
    name: "WinEventLog:Security"
  -
    channel: "Mismatch between recorded user logon and active sessions (e.g., wtmp/utmp entries without corresponding authentication in auth.log)"
    name: "NSM:Connections"
  -
    channel: "Authentication inconsistencies where commands are executed without corresponding login events"
    name: "macos:unifiedlog"
  -
    channel: "SAML login without corresponding IdP authentication log"
    name: "CloudTrail:Signin"
  -
    channel: "File access with forged or anomalous SAML claims"
    name: "m365:sharepoint"
  -
    channel: "Web console logins using session cookies without corresponding MFA event"
    name: "AWS:CloudTrail"
  -
    channel: "Multiple concurrent logins using same cookie from different locations"
    name: "saas:access"
  -
    channel: "ConsoleLogin: If IdP backed by cloud provider, Console login from new IP/agent after correlated endpoint compromise"
    name: "AWS:CloudTrail"
  -
    channel: "authentication"
    name: "macos:unifiedlog"
  -
    channel: "SendSSHPublicKey, StartSession (SSM), EC2InstanceConnect"
    name: "AWS:CloudTrail"
  -
    channel: "Microsoft.Compute/virtualMachines/serialConsole/connect/action"
    name: "azure:signin"
  -
    channel: "cloud.ssh.publicKey.inserted, compute.instances.osLogin"
    name: "gcp:audit"
  -
    channel: "Missing new login event but session activity continues"
    name: "NSM:Connections"
  -
    channel: "Session reuse without new auth event"
    name: "macos:unifiedlog"
  -
    channel: "Temporary security credentials used to authenticate into management console or APIs"
    name: "AWS:CloudTrail"
  -
    channel: "Access to Keychain items or browser credential stores"
    name: "macos:unifiedlog"
  -
    channel: "Token usage events with device/user mismatch"
    name: "m365:signinlogs"
  -
    channel: "Login from unusual IP, device fingerprint, or location; access token creation from new client"
    name: "saas:github"
  -
    channel: "sshd: Accepted password/publickey"
    name: "linux:syslog"
  -
    channel: "eventMessage CONTAINS 'screensharingd' or 'AuthorizationRefCreate'"
    name: "macos:unifiedlog"
  -
    channel: "AWS ConsoleLogin, StartSession"
    name: "AWS:CloudTrail"
  -
    channel: "vim.fault.*, DCUI login, SSH shell"
    name: "esxi:vmkernel"
  -
    channel: "GetConsoleOutput"
    name: "AWS:CloudTrail"
  -
    channel: "user.session.start"
    name: "saas:okta"
  -
    channel: "ViewAdminReport"
    name: "m365:unified"
  -
    channel: "Zoom Admin Dashboard accessed from unfamiliar IP/device"
    name: "saas:zoom"
  -
    channel: "Anomalous logon without MFA enforcement"
    name: "WinEventLog:Security"
  -
    channel: "Login from untrusted IP, or new admin account accessing firewall console/API"
    name: "networkdevice:Firewall"
  -
    channel: "authentication success after file access"
    name: "linux:syslog"
  -
    channel: "Keychain or user login post-access"
    name: "macos:unifiedlog"
  -
    channel: "sudden role assumption after credential file access"
    name: "AWS:CloudTrail"
  -
    channel: "Accepted publickey for user from unusual IP or without tty"
    name: "NSM:Connections"
  -
    channel: "logon"
    name: "saas:confluence"
  -
    channel: "auth.log / secure.log"
    name: "linux:syslog"
  -
    channel: "Shell login or escalation"
    name: "esxi:auth"
  -
    channel: "User login event followed by unexpected process tree"
    name: "linux:auth"
  -
    channel: "InteractiveUserLogin: Discovery behavior linked to privileged logins from atypical IP ranges"
    name: "azure:signinlogs"
  -
    channel: "UserLogin: Discovery operations shortly after account logins from new geolocations"
    name: "m365:signinlogs"
  -
    channel: "Login, TokenGranted: Discovery actions tied to anomalous login sessions or tokens"
    name: "saas:auth"
  -
    channel: "simultaneous or anomalous logon sessions across multiple systems"
    name: "NSM:Connections"
  -
    channel: "authentication plugin load or modification events"
    name: "macos:unifiedlog"
  -
    channel: "SignInEvents"
    name: "azure:ad"
  -
    channel: "Accepted publickey/password for * from * port * ssh2"
    name: "linux:syslog"
  -
    channel: "loginwindow or sshd successful login events"
    name: "macos:unifiedlog"
  -
    channel: "InteractiveUser, ServicePrincipalSignIn"
    name: "azure:signinlogs"
  -
    channel: "AssumeRole,AssumeRoleWithSAML,AssumeRoleWithWebIdentity"
    name: "AWS:CloudTrail"
  -
    channel: "InteractiveUser, NonInteractiveUser"
    name: "azure:signinlogs"
  -
    channel: "UserLogin, ConditionalAccessPolicyEvaluated"
    name: "azure:signinlogs"
  -
    channel: "session.token.reuse"
    name: "saas:okta"
  -
    channel: "capset or setns"
    name: "auditd:SYSCALL"
  -
    channel: "admin.googleapis.com"
    name: "gcp:audit"
  -
    channel: "UserLoggedIn"
    name: "m365:signinlogs"
  -
    channel: "EventCode=4624"
    name: "WinEventLog:Security"
  -
    channel: "None"
    name: "linux:syslog"
mitre_mitigations: []
mitre_modified: "2025-11-12T22:03:39.105Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--9ce98c86-8d30-4043-ba54-0784d478d0b5"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0067"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0008"
  - "mitre:analytic:AN0017"
  - "mitre:analytic:AN0018"
  - "mitre:analytic:AN0019"
  - "mitre:analytic:AN0020"
  - "mitre:analytic:AN0131"
  - "mitre:analytic:AN0132"
  - "mitre:analytic:AN0147"
  - "mitre:analytic:AN0192"
  - "mitre:analytic:AN0199"
  - "mitre:analytic:AN0201"
  - "mitre:analytic:AN0203"
  - "mitre:analytic:AN0216"
  - "mitre:analytic:AN0217"
  - "mitre:analytic:AN0218"
  - "mitre:analytic:AN0286"
  - "mitre:analytic:AN0419"
  - "mitre:analytic:AN0420"
  - "mitre:analytic:AN0422"
  - "mitre:analytic:AN0444"
  - "mitre:analytic:AN0483"
  - "mitre:analytic:AN0484"
  - "mitre:analytic:AN0487"
  - "mitre:analytic:AN0498"
  - "mitre:analytic:AN0501"
  - "mitre:analytic:AN0504"
  - "mitre:analytic:AN0506"
  - "mitre:analytic:AN0594"
  - "mitre:analytic:AN0687"
  - "mitre:analytic:AN0710"
  - "mitre:analytic:AN0711"
  - "mitre:analytic:AN0717"
  - "mitre:analytic:AN0719"
  - "mitre:analytic:AN0721"
  - "mitre:analytic:AN0723"
  - "mitre:analytic:AN0732"
  - "mitre:analytic:AN0750"
  - "mitre:analytic:AN0751"
  - "mitre:analytic:AN0752"
  - "mitre:analytic:AN0753"
  - "mitre:analytic:AN0754"
  - "mitre:analytic:AN0757"
  - "mitre:analytic:AN0791"
  - "mitre:analytic:AN0792"
  - "mitre:analytic:AN0808"
  - "mitre:analytic:AN0809"
  - "mitre:analytic:AN0810"
  - "mitre:analytic:AN0811"
  - "mitre:analytic:AN0814"
  - "mitre:analytic:AN0855"
  - "mitre:analytic:AN0856"
  - "mitre:analytic:AN0857"
  - "mitre:analytic:AN0858"
  - "mitre:analytic:AN0860"
  - "mitre:analytic:AN0931"
  - "mitre:analytic:AN0954"
  - "mitre:analytic:AN0955"
  - "mitre:analytic:AN1000"
  - "mitre:analytic:AN1019"
  - "mitre:analytic:AN1081"
  - "mitre:analytic:AN1083"
  - "mitre:analytic:AN1096"
  - "mitre:analytic:AN1108"
  - "mitre:analytic:AN1128"
  - "mitre:analytic:AN1129"
  - "mitre:analytic:AN1130"
  - "mitre:analytic:AN1137"
  - "mitre:analytic:AN1144"
  - "mitre:analytic:AN1250"
  - "mitre:analytic:AN1251"
  - "mitre:analytic:AN1283"
  - "mitre:analytic:AN1305"
  - "mitre:analytic:AN1312"
  - "mitre:analytic:AN1313"
  - "mitre:analytic:AN1344"
  - "mitre:analytic:AN1345"
  - "mitre:analytic:AN1346"
  - "mitre:analytic:AN1347"
  - "mitre:analytic:AN1348"
  - "mitre:analytic:AN1350"
  - "mitre:analytic:AN1361"
  - "mitre:analytic:AN1380"
  - "mitre:analytic:AN1398"
  - "mitre:analytic:AN1406"
  - "mitre:analytic:AN1422"
  - "mitre:analytic:AN1468"
  - "mitre:analytic:AN1504"
  - "mitre:analytic:AN1520"
  - "mitre:analytic:AN1543"
  - "mitre:analytic:AN1551"
  - "mitre:analytic:AN1565"
  - "mitre:analytic:AN1566"
  - "mitre:analytic:AN1620"
  - "mitre:analytic:AN1638"
  - "mitre:analytic:AN2035"
  - "mitre:data_component:DC0067"
related_mitre_ids:
  - "DC0067"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T11:23:30.103481+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0067"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Logon Session Creation"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.0"
ws_path: "ws/mitre/data-components/DC0067-logon-session-creation.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> The successful establishment of a new user session following a successful authentication attempt. This typically signifies that a user has provided valid credentials or authentication tokens, and the system has initiated a session associated with that user account. This data is crucial for tracking authentication events and identifying potential unauthorized access. Examples: 
>
> - Windows Systems
>     - Event ID: 4624
>         - Logon Type: 2 (Interactive) or 10 (Remote Interactive via RDP).
>         - Account Name: JohnDoe
>         - Source Network Address: 192.168.1.100
>         - Authentication Package: NTLM
> - Linux Systems
>     - /var/log/utmp or /var/log/wtmp:
>         - Log format: login user [tty] from [source_ip]
>         - User: jane
>         - IP: 10.0.0.5
>         - Timestamp: 2024-12-28 08:30:00
> - macOS Systems
>     - /var/log/asl.log or unified logging framework:
>         - Log: com.apple.securityd: Authentication succeeded for user 'admin'
> - Cloud Environments
>     - Azure Sign-In Logs:
>         - Activity: Sign-in successful
>         - Client App: Browser
>         - Location: Unknown (Country: X)
> - Google Workspace
>     - Activity: Login
>         - Event Type: successful_login
>         - Source IP: 203.0.113.55

![[ws/mitre/data-components/DC0067-logon-session-creation]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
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
>   - [[kb/mitre/analytics/AN0018-analytic-0018|AN0018 - Federated login using SSO or OAuth grant to cloud control plane, followed by directory or permissions enumeration]]
>     - Log Sources
>       - Okta:SystemLog - user.authentication.sso, app.oauth.grant
>     - Mutable Elements
>       - SSOApplicationScope - Tune based on applications federated to high-priv cloud assets
>       - ClientIDScope - Filter based on expected OIDC clients used for login
>       - LoginVelocity - Track multiple geographic logins within short windows
>     - Data Components
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0019-analytic-0019|AN0019 - Login to M365 or Google Workspace from CLI tools or unexpected source IPs, followed by mailbox or document access]]
>     - Log Sources
>       - m365:unified - FileAccessed, MailboxAccessed
>       - m365:unified - UserLoggedIn
>     - Mutable Elements
>       - DevicePlatformMismatch - Raise alerts on login from CLI when user typically uses web-only
>       - SensitiveDocumentAccessPattern - Track access to documents labeled as internal/confidential
>       - AccessFrequencyThreshold - Tune for high-volume document reads post login
>     - Data Components
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0020-analytic-0020|AN0020 - Remote access to third-party SaaS with OAuth or API tokens post-initial compromise, followed by sensitive data access or configuration changes]]
>     - Log Sources
>       - saas:auth - LoginSuccess, APIKeyUse, AdminAction
>     - Mutable Elements
>       - OAuthTokenAge - Older tokens issued before password change may indicate compromise
>       - AppScope - Restrict detection to high-value or regulated SaaS apps
>     - Data Components
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0192-analytic-0192|AN0192 - Phishing attempts targeting IdPs often manifest as anomalous login attempts from suspicious email invitations or fake SSO prompts. Detection correlates login flows, MFA bypass a...]]
>     - Log Sources
>       - azure:signinlogs - Failed MFA attempts, unusual conditional access triggers, login attempts from unexpected IP ranges
>     - Mutable Elements
>       - GeoAnomalyThreshold - Allowed distance/time delta between user sign-ins.
>       - MFABypassIndicators - Signals of repeated or anomalous MFA failures linked to phishing campaigns.
>     - Data Components
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0201-analytic-0201|AN0201 - Anomalous access to cloud web applications using session tokens without corresponding MFA/credential validation, often from unusual locations or device fingerprints.]]
>     - Log Sources
>       - AWS:CloudTrail - SessionToken used without preceding MFA or login event
>       - AWS:CloudTrail - ConsoleLogin
>     - Mutable Elements
>       - TimeWindow - How far back to check for legitimate MFA or login events before token usage
>       - IPGeolocationDistance - Threshold for flagging geographically impossible logins
>     - Data Components
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0203-analytic-0203|AN0203 - Web session tokens reused in native Office apps (e.g., Outlook, Teams) without associated token refresh or login behavior on the endpoint.]]
>     - Log Sources
>       - m365:unified - UserLoggedIn
>     - Mutable Elements
>       - EndpointTokenSyncGap - Allowed delta between endpoint login and cloud token reuse
>     - Data Components
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0419-analytic-0419|AN0419 - Forged SAML tokens in IaaS environments often manifest as cross-cloud or cross-account authentication without matching STS events. Defenders may see AssumeRole or GetFederationT...]]
>     - Log Sources
>       - AWS:CloudTrail - AssumeRoleWithSAML
>       - CloudTrail:Signin - SAML login without corresponding IdP authentication log
>     - Mutable Elements
>       - CrossAccountUsage - Flag SAML tokens used across unexpected accounts or cloud tenants.
>     - Data Components
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0420-analytic-0420|AN0420 - Forged SAML tokens may be used on Windows systems to authenticate to federated apps without normal Kerberos activity. Defenders may detect anomalous event correlation, where acc...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:ADFS - Token issuance events showing anomalous claims or issuers
>     - Mutable Elements
>       - ClaimAnomalyThreshold - Number of unusual claims in a SAML token (e.g., excessive privileges).
>     - Data Components
>       - [[kb/mitre/data-components/DC0006-web-credential-creation|Web Credential Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0422-analytic-0422|AN0422 - Forged SAML tokens may be leveraged to access O365 apps such as Outlook or SharePoint. Defenders should monitor for token replay across multiple clients or access attempts to pr...]]
>     - Log Sources
>       - m365:exchange - Mailbox access using SAML token without corresponding MFA event
>       - m365:sharepoint - File access with forged or anomalous SAML claims
>     - Mutable Elements
>       - ReplayDetectionThreshold - Number of times a token is reused within short timeframe.
>     - Data Components
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0483-analytic-0483|AN0483 - Forged cookies in IaaS environments may appear as authentication attempts that bypass MFA, leveraging AssumeRole or session APIs with cookies that were never legitimately issued...]]
>     - Log Sources
>       - AWS:CloudTrail - Web console logins using session cookies without corresponding MFA event
>       - AWS:CloudTrail - GetSessionToken, AssumeRoleWithWebIdentity
>     - Mutable Elements
>       - GeoVelocityThreshold - Flag logins from geographically distant locations in a short timeframe.
>       - AuthorizedCookieIssuers - Expected systems and services that may legitimately mint session cookies.
>     - Data Components
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0484-analytic-0484|AN0484 - Forged web cookies on Windows endpoints can be detected by monitoring unusual modifications of browser cookie stores (e.g., Chrome SQLite DB, Edge cache) by processes outside of...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4624, 4648
>     - Mutable Elements
>       - BrowserCookiePaths - List of monitored cookie file paths on Windows systems.
>       - ProcessWhitelist - Approved processes allowed to write to browser cookie stores.
>     - Data Components
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0487-analytic-0487|AN0487 - Forged cookies in SaaS environments manifest as valid web sessions without matching login activity, MFA enforcement bypass, or cookies reused across multiple devices/IPs. Defend...]]
>     - Log Sources
>       - m365:unified - Session activity without correlated login event
>       - saas:access - Multiple concurrent logins using same cookie from different locations
>     - Mutable Elements
>       - TokenReplayThreshold - Number of concurrent uses of a cookie that should trigger an alert.
>       - GeoLocationAlerts - Unusual SaaS logins from geographically distant locations in short timeframes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0501-analytic-0501|AN0501 - Post-compromise identity & session anomalies that follow a drive-by compromise: token reuse from new/unfamiliar IPs, anomalous sign-in patterns for previously inactive users, un...]]
>     - Log Sources
>       - azure:signinlogs - SignIn: Sign-ins flagged as atypical (new geographic region, unfamiliar device id) shortly after correlated endpoint/browser compromise times
>       - m365:unified - Application Consent grants, new OAuth client registrations, or unusual admin-level activities executed by a user account shortly after suspected drive-by compromise
>       - saas:auth - Refresh token issuance or refresh token usage from new IPs or user agents
>       - AWS:CloudTrail - ConsoleLogin: If IdP backed by cloud provider, Console login from new IP/agent after correlated endpoint compromise
>     - Mutable Elements
>       - IdpAlertWindow - Time window to correlate IdP events to endpoint compromise alerts (default 30 minutes to 2 hours).
>       - HighRiskCountryList - List of countries/IP zones considered high risk for sign-ins; used to tune geo-anomalies.
>       - DeviceTrustLevel - Device trust scoring thresholds that influence whether a sign-in is considered suspicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0687-analytic-0687|AN0687 - Behavior chain involving unexpected API calls to capture keyboard input, driver loads for keyloggers, or remote use of smart card authentication via logon sessions not initiated...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - AccessMask - Tunable based on what memory-level access the keylogger uses (e.g., 0x10 for read)
>       - ProcessNameExclusions - Legitimate accessibility tools may use similar API calls (e.g., Magnifier.exe)
>       - TimeWindow - Define how quickly access + registry mod + smart card use must co-occur
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0717-analytic-0717|AN0717 - Defenders may detect adversaries forging web credentials in IaaS environments by monitoring for anomalous API activity such as AssumeRole or GetFederationToken being executed by...]]
>     - Log Sources
>       - AWS:CloudTrail - AssumeRole, GetFederationToken API calls by unusual or new entities
>       - AWS:CloudTrail - Temporary security credentials used to authenticate into management console or APIs
>     - Mutable Elements
>       - AuthorizedRoleMappings - Define expected users and roles allowed to use AssumeRole or federation APIs.
>       - GeoVelocityThreshold - Alert if the same user authenticates from geographically disparate locations within a short time.
>     - Data Components
>       - [[kb/mitre/data-components/DC0006-web-credential-creation|Web Credential Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0719-analytic-0719|AN0719 - Forged web credentials on Windows endpoints may be detected by anomalous browser cookie files, local token cache manipulations, or tools injecting tokens into sessions. Defender...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Security - EventCode=4624, 4648
>     - Mutable Elements
>       - ProcessWhitelist - Define expected processes that access LSASS or browser credential files.
>     - Data Components
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0721-analytic-0721|AN0721 - Forged credentials on macOS may be visible through Unified Logs showing abnormal access to Keychain or browser session files. Correlated with anomalous web session usage from Sa...]]
>     - Log Sources
>       - macos:unifiedlog - Access to Keychain items or browser credential stores
>       - macos:unifiedlog - Web sessions initiated with newly forged tokens
>     - Mutable Elements
>       - AuthorizedKeychainApps - List applications that normally request Keychain credentials.
>     - Data Components
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0723-analytic-0723|AN0723 - Forged web credentials in Office Suite contexts may appear as abnormal authentication headers in Outlook or Teams traffic, or unexplained OAuth grants in M365/Azure logs. Defend...]]
>     - Log Sources
>       - m365:oauth - OAuth grants or tokens issued without expected user consent
>       - m365:signinlogs - Token usage events with device/user mismatch
>     - Mutable Elements
>       - OAuthAppAllowlist - Approved OAuth apps and flows; flag unapproved or unexpected token grants.
>     - Data Components
>       - [[kb/mitre/data-components/DC0006-web-credential-creation|Web Credential Creation]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0732-analytic-0732|AN0732 - Anomalous or bulk download activity from private or restricted repositories by non-developer or privileged accounts, often preceded by unusual login behavior (e.g., unfamiliar g...]]
>     - Log Sources
>       - saas:github - repo.download, repo.clone, oauth.authorize, repo.getContent
>       - saas:github - Login from unusual IP, device fingerprint, or location; access token creation from new client
>       - saas:github - Bulk access to multiple files or large volume of repo requests within short time window
>     - Mutable Elements
>       - TimeWindow - Threshold for file access volume over short duration (e.g., 10+ repos accessed in <5 min)
>       - UserContext - Role or permission profile expected to interact with repositories (e.g., developers vs. admins)
>       - GeoAnomalyThreshold - Distance or variance allowed before a login is flagged as anomalous
>       - RepoSensitivityTag - Whether a repository is labeled sensitive or restricted
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0070-cloud-service-metadata|Cloud Service Metadata]]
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
>   - [[kb/mitre/analytics/AN0757-analytic-0757|AN0757 - Detects anomalous process access to LSASS on domain controllers, suspicious module loads of authentication DLLs, and registry or file modifications indicative of Skeleton Key–st...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:System - Unexpected modification to lsass.exe or cryptdll.dll
>     - Mutable Elements
>       - MonitoredDLLs - Specific authentication DLLs such as cryptdll.dll and samsrv.dll monitored for tampering.
>       - TimeWindow - Correlation window between LSASS memory access, module load, and suspicious logons.
>       - UserContext - Baseline expected accounts performing domain controller logon operations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0792-analytic-0792|AN0792 - Monitor for anomalous email activity originating from Windows-hosted applications (e.g., Outlook) where the sending account name or display name does not match the underlying SM...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>       - m365:unified - SendOnBehalf/SendAs: Emails sent where the sending identity mismatches account ownership
>     - Mutable Elements
>       - KeywordList - Adjust impersonation detection keywords based on local business risk terms (e.g., 'ACH', 'Invoice').
>       - GeoLocationBaseline - Define trusted geographic regions for normal user email activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0808-analytic-0808|AN0808 - Detects web console login events followed by read-only or metadata retrieval activity from GUI sources (e.g., browser session, mobile client) rather than API/CLI sources. Correl...]]
>     - Log Sources
>       - AWS:CloudTrail - ConsoleLogin
>       - AWS:CloudTrail - Post-authentication metadata enumeration from GUI session
>     - Mutable Elements
>       - UserAgentFilter - Allowlist/denylist of user agents to distinguish browser-based vs. CLI/API sessions
>       - TimeWindow - Maximum time delta between login and suspicious GUI activity
>       - PrivilegedSessionThreshold - Login attempts to dashboard using elevated IAM roles
>     - Data Components
>       - [[kb/mitre/data-components/DC0027-cloud-storage-metadata|Cloud Storage Metadata]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0809-analytic-0809|AN0809 - Detects successful login to cloud identity portals (e.g., Okta, Azure AD, Google Identity) from atypical geolocations, devices, or user agents immediately followed by dashboard/...]]
>     - Log Sources
>       - azure:signinlogs - Sign-in with unfamiliar location/device + portal navigation
>       - saas:okta - user.session.start
>       - saas:okta - WebUI access to administrator dashboard
>     - Mutable Elements
>       - GeoIPAnomalyThreshold - Threshold for location anomalies per user profile
>       - UserAgentReputation - Unknown browser/device fingerprint list
>       - PrivilegedPageAccess - List of sensitive dashboard views for alerting
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0810-analytic-0810|AN0810 - Detects login to admin consoles (e.g., Microsoft 365 Admin Center) from unrecognized users, devices, or geolocations followed by non-API data review or configuration read action...]]
>     - Log Sources
>       - m365:signinlogs - UserLoginSuccess
>       - m365:unified - ViewAdminReport
>       - m365:unified - Read-only configuration review from GUI
>     - Mutable Elements
>       - AdminRoleList - Roles allowed to access dashboard views
>       - DashboardNavigationSequence - Pageview paths or clickstreams indicating use of GUI admin console
>       - GeoLocationRisk - List of high-risk regions or unexpected geos
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0811-analytic-0811|AN0811 - Detects SaaS web login followed by dashboard or web GUI page views from unfamiliar locations, devices, or access patterns. Identifies use of sensitive reporting or configuration...]]
>     - Log Sources
>       - saas:zoom - Zoom Admin Dashboard accessed from unfamiliar IP/device
>       - saas:salesforce - Login
>       - saas:box - User navigated to admin interface
>     - Mutable Elements
>       - SaaSDashboardViewList - List of GUI pages or endpoints considered sensitive
>       - IPReputationThreshold - Reputation score or allowlist of source IPs
>       - LoginBehaviorBaseline - Typical user/device login pairings or login frequency
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN0814-analytic-0814|AN0814 - Detects injection or tampering of DLLs in hybrid identity agents (e.g., AzureADConnectAuthenticationAgentService), registry or configuration changes tied to PTA/AD FS, and anoma...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Security - EventCode=5136
>       - WinEventLog:Security - Anomalous logon without MFA enforcement
>     - Mutable Elements
>       - WatchedServices - Hybrid identity services monitored for tampering, e.g., PTA agent, AD FS.
>       - TimeWindow - Window correlating DLL/module load events with logon anomalies.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN0955-analytic-0955|AN0955 - Access tokens or SSH keys used without corresponding login shell or PAM module activity, particularly for remote execution.]]
>     - Log Sources
>       - auditd:SYSCALL - execution of ssh, scp, or sftp using previously unseen credentials or keys
>       - NSM:Connections - Accepted publickey for user from unusual IP or without tty
>     - Mutable Elements
>       - SourceIPWhitelist - Tune for approved jump boxes or bastion hosts
>       - AuthMethod - Filter on use of password vs publickey methods for better coverage
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN1000-analytic-1000|AN1000 - Detects unauthorized Kerberos ticket injection by correlating service ticket (TGS - 4769) requests with absent corresponding account logons (4624) and prior Ticket Granting Tick...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4769
>       - WinEventLog:Security - EventCode=4768
>       - WinEventLog:Security - EventCode=4624, 4648
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=7
>     - Mutable Elements
>       - TimeWindow - Defines the correlation window between TGT request (4768) and TGS request (4769)
>       - HostContextScope - Adjusts the host scoping for correlation of authentication chains and ticket injection
>       - LSASSAccessAnomalyThreshold - Allows tuning of alerts for ticket injection attempts via LSASS memory access
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0084-active-directory-credential-request|Active Directory Credential Request]]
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
>   - [[kb/mitre/analytics/AN1128-analytic-1128|AN1128 - Enumeration of directories, applications, or service principals through APIs such as Microsoft Graph or Okta API. Defender perspective includes unexpected listing of users, role...]]
>     - Log Sources
>       - azure:audit - ListApplications, ListServicePrincipals: Large-scale queries against identity or application objects
>       - azure:signinlogs - InteractiveUserLogin: Discovery behavior linked to privileged logins from atypical IP ranges
>     - Mutable Elements
>       - QueryVolumeThreshold - Threshold for number of object enumeration calls before triggering detection.
>       - PrivilegedRoleList - High-value identity roles (Global Admin, Application Admin) for targeted discovery monitoring.
>     - Data Components
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0083-cloud-service-enumeration|Cloud Service Enumeration]]
>   - [[kb/mitre/analytics/AN1129-analytic-1129|AN1129 - Discovery of SaaS services connected to productivity platforms (e.g., Microsoft 365, Google Workspace). Defender perspective includes unexpected enumeration of enabled services,...]]
>     - Log Sources
>       - m365:unified - Get-MsolServicePrincipal, ListAppRoles: Service discovery operations executed by accounts not normally performing administrative tasks
>       - m365:signinlogs - UserLogin: Discovery operations shortly after account logins from new geolocations
>     - Mutable Elements
>       - MonitoredAppIntegrations - Specific Office Suite applications or plugins that may be enumerated or targeted.
>       - GeoLocationDeviation - Geographic deviation threshold for discovery actions linked to recent logins.
>     - Data Components
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0083-cloud-service-enumeration|Cloud Service Enumeration]]
>   - [[kb/mitre/analytics/AN1130-analytic-1130|AN1130 - Discovery of connected SaaS applications, APIs, or configurations within platforms like Salesforce, Slack, or Zoom. Defender perspective includes enumeration of available integr...]]
>     - Log Sources
>       - saas:adminapi - ListIntegrations, ListServices: Repeated service discovery requests from accounts without administrative responsibilities
>       - saas:auth - Login, TokenGranted: Discovery actions tied to anomalous login sessions or tokens
>     - Mutable Elements
>       - IntegrationDiscoveryThreshold - Number of SaaS integrations enumerated before triggering detection.
>       - ServiceAccountScope - Expected permissions for service accounts to distinguish benign from malicious discovery.
>     - Data Components
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0083-cloud-service-enumeration|Cloud Service Enumeration]]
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
>   - [[kb/mitre/analytics/AN1251-analytic-1251|AN1251 - Detects suspicious changes to macOS authorization and PAM plugin files. Correlates file modifications under /etc/pam.d/ or /Library/Security/SecurityAgentPlugins with unexpected...]]
>     - Log Sources
>       - macos:unifiedlog - authentication plugin load or modification events
>       - macos:osquery - write
>     - Mutable Elements
>       - WatchedPlugins - Expected set of PAM and authorization plugins; unknown additions may indicate malicious insertion.
>       - CorrelatedSources - Cross-correlation with VPN/physical access logs to identify impossible or anomalous login patterns.
>     - Data Components
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN1283-analytic-1283|AN1283 - Detection of default account usage such as Guest or Administrator performing interactive or remote logons on systems outside of installation or maintenance windows.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4624, 4648
>     - Mutable Elements
>       - UserContext - Default usernames like 'Administrator' or 'Guest' may be renamed or disabled by the organization. Detection logic should account for name changes.
>       - TimeWindow - Restrict detection to unusual hours or outside of expected maintenance windows.
>     - Data Components
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN1350-analytic-1350|AN1350 - Behavioral chain: (1) delegated administration offers/relationships created or modified by partner tenants; (2) mailbox delegation/impersonation enabled; (3) follow-on access fr...]]
>     - Log Sources
>       - m365:unified - Add-DelegatedAdmin, Set-PartnerOfRecord, Add-MailboxPermission, Set-OrganizationRelationship
>       - azure:signinlogs - InteractiveUser, NonInteractiveUser
>     - Mutable Elements
>       - MailboxDelegateAllowList - Specific mailboxes third-parties may manage.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN1380-analytic-1380|AN1380 - Privileged or rarely used accounts performing bulk access to SharePoint files or metadata over a short time window, indicating potential scripted collection of sensitive interna...]]
>     - Log Sources
>       - m365:unified - FileAccessed, FileDownloaded, SearchQueried
>       - azure:signinlogs - UserLogin, ConditionalAccessPolicyEvaluated
>       - m365:sharepoint - Multiple file download operations on a site by a privileged account in a short time window
>     - Mutable Elements
>       - UserContext - Can be adjusted to focus on specific high-privilege or rarely-used service accounts
>       - TimeWindow - Defines the aggregation period for multiple download events (e.g., 10 minutes)
>       - DownloadThreshold - Minimum number of documents accessed/downloaded to trigger alert
>       - SiteScope - Limit detection to sensitive SharePoint sites such as HR, Finance, Engineering
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0070-cloud-service-metadata|Cloud Service Metadata]]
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
>   - [[kb/mitre/analytics/AN1406-analytic-1406|AN1406 - Detects use of session cookies or authentication tokens from unusual user agents or locations. Identifies token reuse without reauthentication or attempts to bypass MFA using pr...]]
>     - Log Sources
>       - saas:googleworkspace - login with reused session token and mismatched user agent or IP
>       - saas:okta - session.token.reuse
>     - Mutable Elements
>       - TokenReuseTimeWindow - Max allowed delta between token issuance and second use
>       - UserAgentAnomalyScore - Deviation score from normal browser/device fingerprint
>       - GeoLocationAnomalyScore - Deviation in IP region or ASN per user profile
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN1422-analytic-1422|AN1422 - Detects container breakout behavior via exploitation (e.g., DirtyPipe, CVE-2022-0847), followed by host OS interaction or escalated capability assignment.]]
>     - Log Sources
>       - auditd:SYSCALL - capset or setns
>       - containerd:runtime - e.g., containerd, Docker events
>     - Mutable Elements
>       - NamespaceEscapePattern - May vary with CVE technique or custom syscall wrapper.
>       - TimeWindow - Controls correlation of breakout → host interaction.
>     - Data Components
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>       - [[kb/mitre/data-components/DC0091-container-enumeration|Container Enumeration]]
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
>   - [[kb/mitre/analytics/AN1504-analytic-1504|AN1504 - Detects cloud account use for API calls that exceed normal scope, such as IAM changes or access to services never used before.]]
>     - Log Sources
>       - AWS:CloudTrail - ConsoleLogin, AssumeRole, ListAccessKeys, CreateUser
>       - gcp:audit - admin.googleapis.com
>     - Mutable Elements
>       - ServiceInteractionBaseline - Custom list of expected service interactions per user or role.
>       - RoleSwitchRateThreshold - Frequency of assume-role operations that triggers an alert.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN1520-analytic-1520|AN1520 - Anomalous high-volume access to customer records in CRM software by a non-CRM admin user account, especially following initial authentication from a rare location or device. Beh...]]
>     - Log Sources
>       - saas:salesforce - DataExport, RestAPI, Login, ReportExport
>       - m365:signinlogs - UserLoggedIn
>     - Mutable Elements
>       - TimeWindow - Duration over which bulk CRM queries occur (e.g., 1 minute, 5 minutes); varies by organization usage pattern
>       - UserContext - User's CRM role, department, or job function (e.g., non-sales user accessing customer PII)
>       - AnomalousExportThreshold - Number of CRM objects (contacts, deals, logs) accessed or exported above normal
>       - SourceLocation - Rare or impossible geolocation/IP address for legitimate CRM user access
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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
>   - [[kb/mitre/analytics/AN1565-analytic-1565|AN1565 - Atypical access to Slack or Teams conversations via APIs, automation tokens, or bulk message export functionality, particularly after an account takeover or rare sign-in pattern...]]
>     - Log Sources
>       - saas:slack - conversations.history, files.list, users.info, audit_logs
>       - m365:signinlogs - UserLoggedIn
>     - Mutable Elements
>       - TimeWindow - Time interval to observe post-login message scraping behavior
>       - MessageExportThreshold - Number of messages or files accessed/downloaded to flag for review
>       - UserContext - User privilege level, team membership, or role context to suppress false positives
>       - AccessMethod - Direct user access vs API token, OAuth app, or bot interaction
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN1566-analytic-1566|AN1566 - Suspicious access to Microsoft Teams chat messages via eDiscovery, Graph API, or export methods after rare or compromised sign-in. Often associated with excessive file access, s...]]
>     - Log Sources
>       - m365:unified - TeamsMessagesAccessedViaEDiscovery, TeamsGraphMessageExport
>       - m365:signinlogs - UserLoggedIn
>     - Mutable Elements
>       - UserRole - Whether user is part of InfoSec, Legal, or expected to use Teams eDiscovery tools
>       - GeoRiskScore - Unusual country/IP sign-in patterns prior to Teams data export
>       - AccessVolume - Message or file threshold for triggering alert
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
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

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - Logon Session - None
> - macos:unifiedlog - UserLoggedIn
> - AWS:CloudTrail - ConsoleLogin, AssumeRole, ListResources
> - azure:signin - UserLoginSuccess, TokenIssued
> - Okta:SystemLog - user.authentication.sso, app.oauth.grant
> - m365:signinlogs - SignInSuccess, RoleAssignmentRead
> - m365:unified - UserLoggedIn
> - gcp:audit - LoginAudit, DriveAudit
> - saas:auth - LoginSuccess, APIKeyUse, AdminAction
> - azure:signinlogs - Abnormal sign-in from scripting tools (PowerShell, AADInternals)
> - azure:signinlogs - Suspicious login to cloud mailbox system
> - azure:signinlogs - Failed MFA attempts, unusual conditional access triggers, login attempts from unexpected IP ranges
> - AWS:CloudTrail - ConsoleLogin
> - WinEventLog:Security - EventCode=4624, 4648
> - NSM:Connections - Mismatch between recorded user logon and active sessions (e.g., wtmp/utmp entries without corresponding authentication in auth.log)
> - macos:unifiedlog - Authentication inconsistencies where commands are executed without corresponding login events
> - CloudTrail:Signin - SAML login without corresponding IdP authentication log
> - m365:sharepoint - File access with forged or anomalous SAML claims
> - AWS:CloudTrail - Web console logins using session cookies without corresponding MFA event
> - saas:access - Multiple concurrent logins using same cookie from different locations
> - AWS:CloudTrail - ConsoleLogin: If IdP backed by cloud provider, Console login from new IP/agent after correlated endpoint compromise
> - macos:unifiedlog - authentication
> - AWS:CloudTrail - SendSSHPublicKey, StartSession (SSM), EC2InstanceConnect
> - azure:signin - Microsoft.Compute/virtualMachines/serialConsole/connect/action
> - gcp:audit - cloud.ssh.publicKey.inserted, compute.instances.osLogin
> - NSM:Connections - Missing new login event but session activity continues
> - macos:unifiedlog - Session reuse without new auth event
> - AWS:CloudTrail - Temporary security credentials used to authenticate into management console or APIs
> - macos:unifiedlog - Access to Keychain items or browser credential stores
> - m365:signinlogs - Token usage events with device/user mismatch
> - saas:github - Login from unusual IP, device fingerprint, or location; access token creation from new client
> - linux:syslog - sshd: Accepted password/publickey
> - macos:unifiedlog - eventMessage CONTAINS 'screensharingd' or 'AuthorizationRefCreate'
> - AWS:CloudTrail - AWS ConsoleLogin, StartSession
> - esxi:vmkernel - vim.fault.*, DCUI login, SSH shell
> - AWS:CloudTrail - GetConsoleOutput
> - saas:okta - user.session.start
> - m365:unified - ViewAdminReport
> - saas:zoom - Zoom Admin Dashboard accessed from unfamiliar IP/device
> - WinEventLog:Security - Anomalous logon without MFA enforcement
> - networkdevice:Firewall - Login from untrusted IP, or new admin account accessing firewall console/API
> - linux:syslog - authentication success after file access
> - macos:unifiedlog - Keychain or user login post-access
> - AWS:CloudTrail - sudden role assumption after credential file access
> - NSM:Connections - Accepted publickey for user from unusual IP or without tty
> - saas:confluence - logon
> - linux:syslog - auth.log / secure.log
> - esxi:auth - Shell login or escalation
> - linux:auth - User login event followed by unexpected process tree
> - azure:signinlogs - InteractiveUserLogin: Discovery behavior linked to privileged logins from atypical IP ranges
> - m365:signinlogs - UserLogin: Discovery operations shortly after account logins from new geolocations
> - saas:auth - Login, TokenGranted: Discovery actions tied to anomalous login sessions or tokens
> - NSM:Connections - simultaneous or anomalous logon sessions across multiple systems
> - macos:unifiedlog - authentication plugin load or modification events
> - azure:ad - SignInEvents
> - linux:syslog - Accepted publickey/password for * from * port * ssh2
> - macos:unifiedlog - loginwindow or sshd successful login events
> - azure:signinlogs - InteractiveUser, ServicePrincipalSignIn
> - AWS:CloudTrail - AssumeRole,AssumeRoleWithSAML,AssumeRoleWithWebIdentity
> - azure:signinlogs - InteractiveUser, NonInteractiveUser
> - azure:signinlogs - UserLogin, ConditionalAccessPolicyEvaluated
> - saas:okta - session.token.reuse
> - auditd:SYSCALL - capset or setns
> - gcp:audit - admin.googleapis.com
> - m365:signinlogs - UserLoggedIn
> - WinEventLog:Security - EventCode=4624
> - linux:syslog - None
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0067
