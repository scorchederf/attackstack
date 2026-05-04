---
aliases:
  - "DC0002"
  - "User Account Authentication"
canonical_id: "mitre:data_component:DC0002"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0002"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0002"
generated: true
generated_at: "2026-05-04T11:23:39.013318+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0002-user-account-authentication.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.271Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0002"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "pam_unix or pam_google_authenticator invoked repeatedly within short interval"
    name: "auditd:AUTH"
  -
    channel: "pam_authenticate, sshd"
    name: "auditd:SYSCALL"
  -
    channel: "execution of ssh, scp, or sftp using previously unseen credentials or keys"
    name: "auditd:SYSCALL"
  -
    channel: "USER_AUTH"
    name: "auditd:USER_LOGIN"
  -
    channel: "AssumeRole or ConsoleLogin with repeated MFA failures followed by repeated MFA requests"
    name: "AWS:CloudTrail"
  -
    channel: "sts:GetFederationToken"
    name: "AWS:CloudTrail"
  -
    channel: "AssumeRoleWithWebIdentity"
    name: "AWS:CloudTrail"
  -
    channel: "AWS IAM: ListUsers, ListRoles"
    name: "AWS:CloudTrail"
  -
    channel: "eventName=ConsoleLogin | eventType=AwsConsoleSignIn"
    name: "AWS:CloudTrail"
  -
    channel: "ConsoleLogin or AssumeRole"
    name: "AWS:CloudTrail"
  -
    channel: "ConsoleLogin, AssumeRole, ListAccessKeys, CreateUser"
    name: "AWS:CloudTrail"
  -
    channel: "Success logs from high-risk accounts"
    name: "azure:signinlogs"
  -
    channel: "Multiple MFA challenge requests without successful primary login"
    name: "azure:signinlogs"
  -
    channel: "TokenIssued, TokenRenewed: Unexpected or anomalous token issuance events"
    name: "azure:signinlogs"
  -
    channel: "SignIn: Sign-ins flagged as atypical (new geographic region, unfamiliar device id) shortly after correlated endpoint/browser compromise times"
    name: "azure:signinlogs"
  -
    channel: "Operation=UserLogin"
    name: "azure:signinlogs"
  -
    channel: "Unusual Token Usage or Application Consent"
    name: "azure:signinlogs"
  -
    channel: "OperationName=SetDomainAuthentication OR Set-FederatedDomain"
    name: "azure:signinlogs"
  -
    channel: "Sign-in with unfamiliar location/device + portal navigation"
    name: "azure:signinlogs"
  -
    channel: "Login from newly created account"
    name: "azure:signinlogs"
  -
    channel: "Interactive/Non-Interactive Sign-In"
    name: "azure:signinlogs"
  -
    channel: "Reset password or download key from portal"
    name: "azure:signinlogs"
  -
    channel: "status = failure"
    name: "azure:signinlogs"
  -
    channel: "Sign-in logs"
    name: "azure:signinlogs"
  -
    channel: "SigninSuccess"
    name: "azure:signinlogs"
  -
    channel: "Failure Reason + UserPrincipalName"
    name: "azure:signinlogs"
  -
    channel: "Sign-in activity"
    name: "azure:signinlogs"
  -
    channel: "Sign-in logs / audit events"
    name: "azure:signinlogs"
  -
    channel: "interactive shell or SSH access preceding storage enumeration"
    name: "esxi:auth"
  -
    channel: "/var/log/auth.log"
    name: "esxi:auth"
  -
    channel: "SSH session/login"
    name: "esxi:auth"
  -
    channel: "user login from unexpected IP or non-admin user role"
    name: "esxi:vpxa"
  -
    channel: "/var/log/vmware/vpxd.log"
    name: "esxi:vpxd"
  -
    channel: "Unexpected login followed by encoding commands"
    name: "ESXiLogs:authlog"
  -
    channel: "drive.activity"
    name: "gcp:audit"
  -
    channel: "login.event"
    name: "gcp:audit"
  -
    channel: "Sign-in logs / audit events"
    name: "gcp:audit"
  -
    channel: "Token Generation via Domain Delegation"
    name: "gcp:workspaceaudit"
  -
    channel: "Failed sign-in events"
    name: "GCPAuditLogs:login.googleapis.com"
  -
    channel: "get/list requests to /api/v1/secrets or /api/v1/namespaces/*/serviceaccounts"
    name: "kubernetes:apiserver"
  -
    channel: "authentication.k8s.io/v1beta1"
    name: "kubernetes:apiserver"
  -
    channel: "Failed login"
    name: "kubernetes:audit"
  -
    channel: "authentication.k8s.io"
    name: "kubernetes:audit"
  -
    channel: "sshd login"
    name: "linux:auth"
  -
    channel: "sudo/date/timedatectl execution by non-standard users"
    name: "linux:syslog"
  -
    channel: "SSH failed login"
    name: "linux:syslog"
  -
    channel: "Failed password for invalid user"
    name: "linux:syslog"
  -
    channel: "sshd[pid]: Failed password"
    name: "linux:syslog"
  -
    channel: "authentication and authorization events during environmental validation phase"
    name: "linux:syslog"
  -
    channel: "Logon failure"
    name: "m365:exchange"
  -
    channel: "FailedLogin"
    name: "m365:exchange"
  -
    channel: "Sign-in from anomalous location or impossible travel condition"
    name: "m365:signinlogs"
  -
    channel: "UserLoginSuccess"
    name: "m365:signinlogs"
  -
    channel: "Unusual sign-in from service principal to user mailbox"
    name: "m365:signinlogs"
  -
    channel: "Delegated permission grants without user login event"
    name: "m365:unified"
  -
    channel: "login using refresh_token with no preceding authentication context"
    name: "m365:unified"
  -
    channel: "Sign-in logs"
    name: "m365:unified"
  -
    channel: "successful sudo or authentication for account not normally associated with admin actions"
    name: "macos:unifiedlog"
  -
    channel: "Login success without MFA step"
    name: "macos:unifiedlog"
  -
    channel: "log show --predicate 'eventMessage contains \"Authentication\"'"
    name: "macos:unifiedlog"
  -
    channel: "User credential prompt events without associated trusted installer package"
    name: "macos:unifiedlog"
  -
    channel: "Login failure / authorization denied"
    name: "macos:unifiedlog"
  -
    channel: "auth"
    name: "macos:unifiedlog"
  -
    channel: "Login Window and Authd errors"
    name: "macos:unifiedlog"
  -
    channel: "authd"
    name: "macos:unifiedlog"
  -
    channel: "repeated successful authentications with previously unknown accounts or anomalous password acceptance"
    name: "network:auth"
  -
    channel: "config access, authentication logs"
    name: "networkdevice:syslog"
  -
    channel: "User privilege escalation to level 15/root prior to destructive commands"
    name: "networkdevice:syslog"
  -
    channel: "authorization/accounting logs"
    name: "networkdevice:syslog"
  -
    channel: "Failed and successful logins to network devices outside approved admin IP ranges"
    name: "networkdevice:syslog"
  -
    channel: "Privileged login followed by destructive format command"
    name: "networkdevice:syslog"
  -
    channel: "admin login events"
    name: "networkdevice:syslog"
  -
    channel: "Privileged login followed by destructive command sequence"
    name: "networkdevice:syslog"
  -
    channel: "AAA, RADIUS, or TACACS authentication"
    name: "networkdevice:syslog"
  -
    channel: "authentication logs"
    name: "networkdevice:syslog"
  -
    channel: "AAA or TACACS authentication failures"
    name: "networkdevice:syslog"
  -
    channel: "authentication & authorization"
    name: "networkdevice:syslog"
  -
    channel: "login failed"
    name: "networkdevice:syslog"
  -
    channel: "Accepted password or publickey for user from remote IP"
    name: "NSM:Connections"
  -
    channel: "Repeated failed authentication attempts or replay patterns"
    name: "NSM:Connections"
  -
    channel: "Successful login without expected MFA challenge"
    name: "NSM:Connections"
  -
    channel: "sshd or PAM logins"
    name: "NSM:Connections"
  -
    channel: "TGS-REQ and AS-REQ seen for new user shortly after domain-modifying process"
    name: "NSM:Flow"
  -
    channel: "authentication_failure"
    name: "Okta:authn"
  -
    channel: "eventType: user.authentication.sso, app.oauth2.token.grant"
    name: "Okta:SystemLog"
  -
    channel: "login_failure"
    name: "saas-app:auth"
  -
    channel: "Repeated requests to SMS-generating endpoints using anomalous or new user agents, IP ranges, or geographies."
    name: "saas:audit"
  -
    channel: "signin_failed"
    name: "saas:auth"
  -
    channel: "API access without user login"
    name: "saas:googleworkspace"
  -
    channel: "Accessed third-party credential management service"
    name: "saas:googleworkspace"
  -
    channel: "login with reused session token and mismatched user agent or IP"
    name: "saas:googleworkspace"
  -
    channel: "Access via OAuth credentials with unusual scopes or from anomalous IPs"
    name: "saas:googleworkspace"
  -
    channel: "Authentication events to device management or enterprise mobility management consoles"
    name: "saas:MDM"
  -
    channel: "Authentication events to Apple iCloud or enterprise device management services"
    name: "saas:MDM"
  -
    channel: "session.impersonation.start"
    name: "saas:okta"
  -
    channel: "Unusual OAuth app requesting message-read scopes for Slack/Teams/Jira"
    name: "saas:okta"
  -
    channel: "authentication_failure"
    name: "saas:okta"
  -
    channel: "Sign-in logs / audit events"
    name: "saas:okta"
  -
    channel: "user.account.reset_password; user.mfa.factor.activate; app.oauth2.authorize"
    name: "saas:okta"
  -
    channel: "API login using access_token without login history"
    name: "saas:salesforce"
  -
    channel: "Login"
    name: "saas:salesforce"
  -
    channel: "None"
    name: "User Account"
  -
    channel: "EventCode=4625"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=4769, 1200, 1202"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=4768, 4769, 4770"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=4769"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=4776, 4625"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=4625, 4771, 4648"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=4648"
    name: "WinEventLog:Security"
mitre_mitigations: []
mitre_modified: "2026-04-24T19:47:33.610Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--a953ca55-921a-44f7-9b8d-3d40141aa17e"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0002"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0007"
  - "mitre:analytic:AN0147"
  - "mitre:analytic:AN0202"
  - "mitre:analytic:AN0215"
  - "mitre:analytic:AN0295"
  - "mitre:analytic:AN0296"
  - "mitre:analytic:AN0305"
  - "mitre:analytic:AN0310"
  - "mitre:analytic:AN0335"
  - "mitre:analytic:AN0336"
  - "mitre:analytic:AN0337"
  - "mitre:analytic:AN0338"
  - "mitre:analytic:AN0387"
  - "mitre:analytic:AN0399"
  - "mitre:analytic:AN0418"
  - "mitre:analytic:AN0431"
  - "mitre:analytic:AN0443"
  - "mitre:analytic:AN0449"
  - "mitre:analytic:AN0450"
  - "mitre:analytic:AN0451"
  - "mitre:analytic:AN0452"
  - "mitre:analytic:AN0493"
  - "mitre:analytic:AN0494"
  - "mitre:analytic:AN0496"
  - "mitre:analytic:AN0501"
  - "mitre:analytic:AN0526"
  - "mitre:analytic:AN0527"
  - "mitre:analytic:AN0528"
  - "mitre:analytic:AN0530"
  - "mitre:analytic:AN0534"
  - "mitre:analytic:AN0539"
  - "mitre:analytic:AN0546"
  - "mitre:analytic:AN0547"
  - "mitre:analytic:AN0571"
  - "mitre:analytic:AN0591"
  - "mitre:analytic:AN0592"
  - "mitre:analytic:AN0593"
  - "mitre:analytic:AN0642"
  - "mitre:analytic:AN0647"
  - "mitre:analytic:AN0756"
  - "mitre:analytic:AN0758"
  - "mitre:analytic:AN0809"
  - "mitre:analytic:AN0810"
  - "mitre:analytic:AN0811"
  - "mitre:analytic:AN0830"
  - "mitre:analytic:AN0879"
  - "mitre:analytic:AN0885"
  - "mitre:analytic:AN0899"
  - "mitre:analytic:AN0955"
  - "mitre:analytic:AN0956"
  - "mitre:analytic:AN0957"
  - "mitre:analytic:AN1000"
  - "mitre:analytic:AN1004"
  - "mitre:analytic:AN1087"
  - "mitre:analytic:AN1088"
  - "mitre:analytic:AN1106"
  - "mitre:analytic:AN1107"
  - "mitre:analytic:AN1111"
  - "mitre:analytic:AN1138"
  - "mitre:analytic:AN1156"
  - "mitre:analytic:AN1157"
  - "mitre:analytic:AN1262"
  - "mitre:analytic:AN1263"
  - "mitre:analytic:AN1264"
  - "mitre:analytic:AN1265"
  - "mitre:analytic:AN1266"
  - "mitre:analytic:AN1267"
  - "mitre:analytic:AN1268"
  - "mitre:analytic:AN1269"
  - "mitre:analytic:AN1270"
  - "mitre:analytic:AN1275"
  - "mitre:analytic:AN1276"
  - "mitre:analytic:AN1277"
  - "mitre:analytic:AN1278"
  - "mitre:analytic:AN1279"
  - "mitre:analytic:AN1285"
  - "mitre:analytic:AN1286"
  - "mitre:analytic:AN1287"
  - "mitre:analytic:AN1330"
  - "mitre:analytic:AN1336"
  - "mitre:analytic:AN1337"
  - "mitre:analytic:AN1338"
  - "mitre:analytic:AN1339"
  - "mitre:analytic:AN1340"
  - "mitre:analytic:AN1341"
  - "mitre:analytic:AN1342"
  - "mitre:analytic:AN1343"
  - "mitre:analytic:AN1406"
  - "mitre:analytic:AN1427"
  - "mitre:analytic:AN1432"
  - "mitre:analytic:AN1476"
  - "mitre:analytic:AN1503"
  - "mitre:analytic:AN1504"
  - "mitre:analytic:AN1505"
  - "mitre:analytic:AN1506"
  - "mitre:analytic:AN1521"
  - "mitre:analytic:AN1522"
  - "mitre:analytic:AN1523"
  - "mitre:analytic:AN1524"
  - "mitre:analytic:AN1525"
  - "mitre:analytic:AN1526"
  - "mitre:analytic:AN1537"
  - "mitre:analytic:AN1543"
  - "mitre:analytic:AN1544"
  - "mitre:analytic:AN1546"
  - "mitre:analytic:AN1547"
  - "mitre:analytic:AN1551"
  - "mitre:analytic:AN1552"
  - "mitre:analytic:AN2034"
  - "mitre:data_component:DC0002"
related_mitre_ids:
  - "DC0002"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T11:23:30.103481+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0002"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "User Account Authentication"
unsafe_content_notes: []
unsafe_content_removed: false
version: "3.0"
ws_path: "ws/mitre/data-components/DC0002-user-account-authentication.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> An attempt (successful and failed login attempts) by a user, service, or application to gain access to a network, system, or cloud-based resource. This typically involves credentials such as passwords, tokens, multi-factor authentication (MFA), or biometric validation.

![[ws/mitre/data-components/DC0002-user-account-authentication]]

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
>   - [[kb/mitre/analytics/AN0202-analytic-0202|AN0202 - Session cookie reuse on unmanaged browsers, devices, or client types deviating from user baseline (e.g., switching from Chrome to curl).]]
>     - Log Sources
>       - m365:unified - SessionId reused from different device/browser fingerprint
>       - saas:okta - session.impersonation.start
>     - Mutable Elements
>       - BrowserFingerprintMatch - Tolerance for accepting small differences in user-agent headers
>       - SessionReuseTimeout - Time gap threshold between valid session creation and reuse
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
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
>   - [[kb/mitre/analytics/AN0295-analytic-0295|AN0295 - Sudden valid logins from accounts that previously had credentials dumped but had not authenticated successfully in the past; correlated with timeline of suspected hash cracking]]
>     - Log Sources
>       - azure:signinlogs - Success logs from high-risk accounts
>     - Mutable Elements
>       - PostDumpTimeWindow - Detection window after credential dumping to watch for successful logins
>       - LoginLocationRisk - Use IP/geolocation risk scoring to flag unusual access
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN0296-analytic-0296|AN0296 - Offline cracking inferred by subsequent successful CLI or web-based authentications into routers or switches from previously dumped accounts]]
>     - Log Sources
>       - networkdevice:syslog - config access, authentication logs
>     - Mutable Elements
>       - LogonTimeCorrelation - Window to link credential theft and reuse
>       - SourceDeviceTag - Filters based on where cracking may have occurred externally
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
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
>   - [[kb/mitre/analytics/AN0310-analytic-0310|AN0310 - Detection monitors SaaS collaboration tools (e.g., Slack, Zoom, Jira) for messages or files containing credential-like patterns, or for suspicious API calls retrieving bulk chat...]]
>     - Log Sources
>       - saas:slack - chat.postMessage, files.upload, or discovery API calls involving token/credential regex
>       - saas:okta - Unusual OAuth app requesting message-read scopes for Slack/Teams/Jira
>     - Mutable Elements
>       - IntegrationScope - Tune to ignore known enterprise bots with message-read access (e.g., DLP scanners)
>       - RegexPatterns - Customizable regex for detecting secret formats (JWT, OAuth tokens, SSH keys)
>       - UserContext - Correlate with user role to filter developers vs standard users
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0335-analytic-0335|AN0335 - Password changes or account deletions via 'passwd', 'userdel', or 'chage' preceded by interactive shell or remote command execution from non-privileged accounts.]]
>     - Log Sources
>       - auditd:SYSCALL - SYSCALL record where exe contains passwd/userdel/chage and auid != root
>       - NSM:Connections - Accepted password or publickey for user from remote IP
>     - Mutable Elements
>       - ExecPath - Binary path for passwd or userdel, which may vary by distro
>       - NonRootUIDThreshold - Alert only if auid != root or expected service account
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0337-analytic-0337|AN0337 - Invocation of esxcli 'system account remove' from vCLI, SSH, or vSphere API with anomalous user access or outside maintenance windows.]]
>     - Log Sources
>       - esxi:hostd - method=RemoveUser or esxcli system account remove invocation
>       - esxi:vpxa - user login from unexpected IP or non-admin user role
>     - Mutable Elements
>       - RemoteUserRole - ESXi role triggering the change (e.g., Administrator vs. Viewer)
>       - ExpectedIPs - IP ranges authorized to conduct admin-level actions
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0009-user-account-deletion|User Account Deletion]]
>   - [[kb/mitre/analytics/AN0338-analytic-0338|AN0338 - O365 UnifiedAuditLog entries for Remove-Mailbox or Set-Mailbox with account disable or delete actions correlated with suspicious login locations or MFA bypass.]]
>     - Log Sources
>       - m365:unified - Remove-Mailbox, Set-Mailbox
>       - m365:signinlogs - Sign-in from anomalous location or impossible travel condition
>     - Mutable Elements
>       - RoleAssignment - Determine if operation was delegated to expected admin group
>       - GeoThreshold - Trigger on unusual geographic login sources
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0009-user-account-deletion|User Account Deletion]]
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
>   - [[kb/mitre/analytics/AN0431-analytic-0431|AN0431 - A process (often spawned by a shell, interpreter, or malware implant) executes time discovery via commands (date, timedatectl, hwclock, cat /etc/timezone, /proc/uptime) or direc...]]
>     - Log Sources
>       - auditd:SYSCALL - type=EXECVE or SYSCALL for /bin/date, /usr/bin/timedatectl, /sbin/hwclock, /bin/cat /etc/timezone, /bin/cat /proc/uptime
>       - auditd:SYSCALL - Rules capturing clock_gettime, time, gettimeofday syscalls when enabled
>       - linux:syslog - sudo/date/timedatectl execution by non-standard users
>       - linux:cron - cron activity
>     - Mutable Elements
>       - AuditRulesSyscalls - Scope of syscalls (time, clock_gettime, gettimeofday) monitored; may be performance-sensitive.
>       - AllowedBinaries - List of legitimate automation/orchestration tools frequently querying time.
>       - TimeWindow - Correlation window (e.g., 5–20 minutes) to link time discovery to follow-on cron/at changes.
>       - UserContextScope - Ignore root-owned maintenance agents if desired; focus on interactive or newly created users.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0005-scheduled-job-metadata|Scheduled Job Metadata]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0443-analytic-0443|AN0443 - Automated and repetitive triggering of SMS messages through OTP/account verification fields on SaaS platforms, leveraging background messaging APIs such as Twilio, AWS SNS, or A...]]
>     - Log Sources
>       - saas:application - High-frequency invocation of SMS-related API endpoints from publicly accessible OTP or verification forms (e.g., Twilio: SendMessage, Cognito: AdminCreateUser) with irregular destination patterns.
>       - saas:audit - Repeated requests to SMS-generating endpoints using anomalous or new user agents, IP ranges, or geographies.
>     - Mutable Elements
>       - TimeWindow - Defines the rolling window over which SMS API invocation frequency is measured. Tunable based on average platform traffic.
>       - SMSFrequencyThreshold - Number of SMS requests per endpoint or per user that should trigger investigation. Should align with business logic and user behavior.
>       - DestinationCountryCodeFilter - Monitors if requests target known high-risk, revenue-sharing regions. Tunable to reflect SMS tariff rates or abuse history.
>       - UserAgentAnomalyThreshold - Defines outlier score or list of unknown/automated user agents submitting forms.
>       - IPGeoVarianceScore - Tracks abnormal geographic spread of traffic sourcing OTP triggers.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0449-analytic-0449|AN0449 - Monitor for excessive or anomalous MFA push notifications or token requests, especially when login attempts originate from unusual IPs or geolocations and do not correspond to l...]]
>     - Log Sources
>       - azure:signinlogs - Multiple MFA challenge requests without successful primary login
>       - NSM:Connections - PushNotificationSent
>     - Mutable Elements
>       - TimeWindow - Threshold of MFA prompts per user within a short time period
>       - GeoIPAllowList - Expected login locations for workforce; deviations can be tuned
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0450-analytic-0450|AN0450 - Detect abnormal MFA activity within cloud service provider logs, such as repeated generation of MFA challenges for the same user session or mismatched MFA device and login origin.]]
>     - Log Sources
>       - AWS:CloudTrail - AssumeRole or ConsoleLogin with repeated MFA failures followed by repeated MFA requests
>     - Mutable Elements
>       - FailedLoginThreshold - Number of failed logins before raising detection
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN0451-analytic-0451|AN0451 - Detect repeated failed login events followed by MFA challenges triggered in rapid succession, especially if originating from service accounts or anomalous IP addresses.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4625
>     - Mutable Elements
>       - ServiceAccountExclusion - Exclude specific accounts where automated MFA requests are legitimate
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN0452-analytic-0452|AN0452 - Monitor PAM and syslog entries for unusual frequency of login attempts that trigger MFA prompts, particularly when MFA challenges do not match expected user behavior.]]
>     - Log Sources
>       - auditd:AUTH - pam_unix or pam_google_authenticator invoked repeatedly within short interval
>     - Mutable Elements
>       - AuthRetryThreshold - Number of retries per user allowed before detection is triggered
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN0493-analytic-0493|AN0493 - Detects adversary exploitation of authentication mechanisms or credential validation processes. Defender perspective includes forged Kerberos tickets (e.g., MS14-068), abnormal...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4768, 4769, 4770
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - MonitoredAccounts - High-value accounts (e.g., Domain Admins) for anomalous ticket issuance or replay activity.
>       - ReplayDetectionWindow - Time window for correlating duplicate or replayed Kerberos authentications.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0494-analytic-0494|AN0494 - Detects exploitation of authentication daemons or PAM modules. Defender perspective includes failed or anomalous PAM authentications, abnormal segfaults in authentication servic...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Suspicious binaries or scripts interacting with authentication binaries (sshd, gdm, login)
>       - NSM:Connections - Repeated failed authentication attempts or replay patterns
>     - Mutable Elements
>       - AuthServiceList - List of monitored authentication services (e.g., sshd, gdm, PAM modules).
>       - FailureThreshold - Number of failed authentications within a window before escalating to replay suspicion.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0496-analytic-0496|AN0496 - Detects exploitation of vulnerabilities in cloud identity providers (IdPs) such as Azure AD or Okta for credential access. Defender perspective includes anomalous token creation...]]
>     - Log Sources
>       - azure:signinlogs - TokenIssued, TokenRenewed: Unexpected or anomalous token issuance events
>       - m365:unified - ConsentGranted: Abuse of application integrations to mint tokens bypassing MFA
>     - Mutable Elements
>       - TokenAnomalyThreshold - Threshold for anomalous token creation or renewal before alerting.
>       - MonitoredAppIntegrations - Applications with privileged access that should be tightly monitored for misuse.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0526-analytic-0526|AN0526 - Use of AWS STS or GCP IAM APIs to request temporary tokens or federation sessions inconsistent with normal account activity, including from unexpected principals or regions.]]
>     - Log Sources
>       - AWS:CloudTrail - AssumeRole, GetFederationToken, GetSessionToken
>       - AWS:CloudTrail - sts:GetFederationToken
>     - Mutable Elements
>       - GeoIPDistanceThreshold - Distance between token creation and resource use locations
>       - RoleScope - Limit scope of acceptable role assumptions by account type
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
>   - [[kb/mitre/analytics/AN0527-analytic-0527|AN0527 - OAuth or SAML access tokens reused across multiple sessions or clients without corresponding MFA or login activity.]]
>     - Log Sources
>       - azure:signinlogs - TokenIssued, RefreshTokenUsed
>       - m365:unified - Delegated permission grants without user login event
>     - Mutable Elements
>       - MFAEnforcement - Ensure MFA context exists prior to token issuance
>       - TokenReuseWindow - Maximum acceptable window for refresh token reuse
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
>   - [[kb/mitre/analytics/AN0528-analytic-0528|AN0528 - Application access tokens used to call APIs (e.g., Google Workspace, Salesforce) without interactive logins, often with unusual scopes or elevated permissions.]]
>     - Log Sources
>       - saas:googleworkspace - OAuthTokenGranted, APIRequest
>       - saas:salesforce - API login using access_token without login history
>     - Mutable Elements
>       - ApplicationScopeAllowlist - Restrict allowed API scopes for enterprise applications
>       - TokenLifetime - Threshold for detecting unusually long-lived tokens
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
>   - [[kb/mitre/analytics/AN0530-analytic-0530|AN0530 - Compromised service account tokens mounted inside containers and reused for external API calls or lateral movement across services.]]
>     - Log Sources
>       - kubernetes:apiserver - serviceAccount token used in API requests not tied to workload identity
>       - AWS:CloudTrail - AssumeRoleWithWebIdentity
>     - Mutable Elements
>       - NamespaceScope - Restrict token use to specific namespaces or workloads
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
>   - [[kb/mitre/analytics/AN0534-analytic-0534|AN0534 - Suspicious sign-ins to Graph API or sensitive resources using non-browser scripting agents (e.g., Python, PowerShell), often for programmatic access to mailbox or OneDrive content.]]
>     - Log Sources
>       - azure:signinlogs - Operation=UserLogin
>     - Mutable Elements
>       - UserAgentFilter - Filter for scripting agents (e.g., Python, PowerShell) which may vary by org.
>       - ExpectedClientIPList - Set of known internal or managed IPs to filter benign automation.
>       - DeviceProperties - Expected managed device profiles used to detect unmanaged devices.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN0539-analytic-0539|AN0539 - Use of `esxcli storage` or `vim-cmd vmsvc/getallvms` by unusual sessions or through interactive shells unrelated to administrative maintenance tasks.]]
>     - Log Sources
>       - esxi:hostd - execution of esxcli with args matching 'storage', 'filesystem', 'core device list'
>       - esxi:auth - interactive shell or SSH access preceding storage enumeration
>     - Mutable Elements
>       - ssh_source_ip - Restrict alerts to unexpected remote sessions accessing host storage commands
>       - esxcli_command_scope - Tailor detection based on subcommands more likely to be abused
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0546-analytic-0546|AN0546 - Detects PAM module modifications or removal of MFA hooks in /etc/pam.d/ configurations, correlated with successful authentications lacking MFA prompts.]]
>     - Log Sources
>       - auditd:SYSCALL - open/write to /etc/pam.d/*
>       - NSM:Connections - Successful login without expected MFA challenge
>     - Mutable Elements
>       - MFAHooks - Paths to organization-specific PAM modules enforcing MFA.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0547-analytic-0547|AN0547 - Detects modifications to authorization plugins responsible for MFA enforcement and correlates with suspicious login sessions missing MFA prompts.]]
>     - Log Sources
>       - macos:unifiedlog - Modification of /Library/Security/SecurityAgentPlugins
>       - macos:unifiedlog - Login success without MFA step
>     - Mutable Elements
>       - WatchedPluginPaths - Paths to organization-deployed MFA authorization plugins.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0592-analytic-0592|AN0592 - Domain logins using network accounts or mobile accounts via Open Directory or Active Directory plugins, especially outside business hours or on atypical endpoints.]]
>     - Log Sources
>       - macos:unifiedlog - log show --predicate 'eventMessage contains "Authentication"'
>     - Mutable Elements
>       - UserLocation - Geo-IP or VPN source context for abnormal remote access.
>       - LogonMethod - Control for expected services (e.g., GUI login vs. SSH).
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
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
>   - [[kb/mitre/analytics/AN0642-analytic-0642|AN0642 - Suspicious querying of organization-wide directory data via Google Workspace Directory API or Outlook GAL sync in high volume from abnormal users, service accounts, or unknown d...]]
>     - Log Sources
>       - gcp:audit - Directory API Access: users.list or groups.list
>       - m365:unified - GAL Lookup or Address Book download
>       - azure:signinlogs - Unusual Token Usage or Application Consent
>     - Mutable Elements
>       - APIQueryVolume - Set thresholds for excessive use of 'users.list' or recursive group enumerations.
>       - UserContext - Flag non-admin or previously unseen user agents requesting directory information.
>       - AppSource - Distinguish between sanctioned sync tools and unauthorized scripts or OAuth tokens.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0756-analytic-0756|AN0756 - Adversary modifies tenant policy through changes to federation configuration, trust settings, or identity provider additions in Microsoft 365/AzureAD via Portal, PowerShell, or...]]
>     - Log Sources
>       - m365:unified - Set federation settings on domain|Set domain authentication|Add federated identity provider
>       - azure:signinlogs - OperationName=SetDomainAuthentication OR Set-FederatedDomain
>     - Mutable Elements
>       - OperationName - Identify rare modification operations that are not part of standard admin lifecycle.
>       - InitiatedBy - Filter by known administrators or service principals. Flag unknown initiators.
>       - UserAgent - Detect scripted modifications (e.g., PowerShell/Graph API vs Azure Portal).
>       - TimeWindow - Correlate tenant policy changes with new sign-ins or token forgery attempts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0758-analytic-0758|AN0758 - Detects unauthorized modification of network device authentication by correlating OS image file changes, checksum mismatches, or memory verification failures with anomalous auth...]]
>     - Log Sources
>       - networkconfig - unexpected OS image file upload or modification events
>       - network:auth - repeated successful authentications with previously unknown accounts or anomalous password acceptance
>     - Mutable Elements
>       - BaselineChecksums - Trusted baseline cryptographic hashes for OS images, used to detect unauthorized modifications.
>       - AuthFailureThreshold - Threshold for correlating unusual authentication successes following failed attempts or unknown account use.
>       - VerificationInterval - Frequency of runtime OS image and memory integrity checks.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0899-analytic-0899|AN0899 - Adversaries create user accounts via identity provider APIs or admin portals (e.g., Azure AD, Okta). These accounts may be assigned elevated privileges or used in chained authen...]]
>     - Log Sources
>       - azure:audit - Add user
>       - azure:audit - Add member to role
>       - azure:signinlogs - Login from newly created account
>     - Mutable Elements
>       - IPAddress - Filter on IPs outside known admin networks or geographies
>       - RoleThreshold - Raise alert if total admins exceeds historical baseline
>       - ServicePrincipalFlag - Differentiate between user and service principal creation
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0014-user-account-creation|User Account Creation]]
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
>   - [[kb/mitre/analytics/AN0956-analytic-0956|AN0956 - Token replay or impersonation in federated logins without interactive browser session or MFA prompts.]]
>     - Log Sources
>       - azure:signinlogs - TokenIssuanceStart, TokenIssuanceSuccess
>       - m365:unified - login using refresh_token with no preceding authentication context
>     - Mutable Elements
>       - MFAContextRequired - Customize for accounts where MFA must always precede token issuance
>       - RefreshTokenReuseThreshold - Threshold for number of times a refresh token is reused without re-auth
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
>   - [[kb/mitre/analytics/AN0957-analytic-0957|AN0957 - Unusual reuse of OAuth access tokens from different geographic regions, without full login events.]]
>     - Log Sources
>       - saas:googleworkspace - access_token issued
>       - saas:googleworkspace - API access without user login
>     - Mutable Elements
>       - GeoIPDistanceThreshold - Minimum distance between token reuse events to trigger detection
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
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
>   - [[kb/mitre/analytics/AN1088-analytic-1088|AN1088 - Use of AWS CLI (`aws iam list-users`, `list-roles`), Azure CLI (`az ad user list`), or GCP CLI (`gcloud iam service-accounts list`) from endpoints or cloud shells where such act...]]
>     - Log Sources
>       - AWS:CloudTrail - AWS IAM: ListUsers, ListRoles
>       - azure:activity - Azure CLI Operation: Microsoft.Graph/users/read
>     - Mutable Elements
>       - CallerType - Suppress known admin accounts and alert on developer/test/service identities.
>       - CLIUserAgent - Correlate unexpected CLI user-agents and geolocation anomalies.
>       - CloudRegion - Suppress noise from known IP ranges or whitelisted accounts per region.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>   - [[kb/mitre/analytics/AN1106-analytic-1106|AN1106 - Token creation or access delegation where a user impersonates a higher-privileged service account or performs domain-wide delegation actions, such as GCP's serviceAccountTokenCr...]]
>     - Log Sources
>       - gcp:iam - PrincipalEmail with serviceAccountTokenCreator impersonating new identity
>       - gcp:workspaceaudit - Token Generation via Domain Delegation
>     - Mutable Elements
>       - userEmailFilter - Tune based on legitimate service accounts allowed to impersonate user accounts.
>       - delegatedScope - Limit delegated access to specific scopes relevant to business functions.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>   - [[kb/mitre/analytics/AN1107-analytic-1107|AN1107 - Detection of ApplicationImpersonation role assignment or delegated mailbox access to service principals or rarely used users, especially outside of normal hours or geographic no...]]
>     - Log Sources
>       - m365:unified - Add-MailboxPermission or Set-ManagementRoleAssignment
>       - m365:signinlogs - Unusual sign-in from service principal to user mailbox
>     - Mutable Elements
>       - TargetMailbox - Mailbox of interest where impersonation or access delegation occurs.
>       - UserAgent - Tune based on expected application or script-based mailbox access.
>       - GeoLocation - Restrict based on corporate geography or travel expectations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1111-analytic-1111|AN1111 - Detects abuse of AuthorizationExecuteWithPrivileges API to gain elevated privileges via user credential prompts, typically through invocation of /usr/libexec/security_authtrampo...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of /usr/libexec/security_authtrampoline or child processes originating from non-trusted binaries triggering credential prompts
>       - macos:unifiedlog - Calls to AuthorizationExecuteWithPrivileges() observed via Apple System Logger or security_auditing tools
>       - macos:unifiedlog - User credential prompt events without associated trusted installer package
>     - Mutable Elements
>       - BinaryReputationList - Allow list of trusted binaries invoking elevation prompts
>       - TimeWindow - Temporal correlation threshold between API call and credential prompt
>       - PromptContextValidation - Heuristic filters to determine whether a prompt context matches known legitimate installers
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN1156-analytic-1156|AN1156 - Unusual web-based access or API scraping of password managers, single sign-on sessions, or credential sync services via browser automation or anomalous API tokens.]]
>     - Log Sources
>       - saas:googleworkspace - Accessed third-party credential management service
>       - saas:zoom - unusual web session tokens and automation patterns during login
>     - Mutable Elements
>       - TokenAnomalyThreshold - Scoring threshold for access token entropy, reuse, or bot-like patterns
>       - AccessGeoLocation - Region anomalies in SaaS portal access
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1157-analytic-1157|AN1157 - Unauthorized API or console calls to retrieve or reset password credentials, download key material, or modify SSO settings.]]
>     - Log Sources
>       - azure:signinlogs - Reset password or download key from portal
>       - AWS:CloudTrail - GetSecretValue
>     - Mutable Elements
>       - SSOSettingScope - Subset of IdP settings monitored for unauthorized changes
>       - SecretType - Which secrets (passwords, keys, tokens) are monitored
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0070-cloud-service-metadata|Cloud Service Metadata]]
>   - [[kb/mitre/analytics/AN1262-analytic-1262|AN1262 - Multiple failed authentication attempts using distinct username/password pairs from a single IP address or session within a short time window, targeting common services like RDP...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4625
>     - Mutable Elements
>       - UsernameUniquenessThreshold - Minimum number of unique usernames in failed login attempts before triggering alert
>       - TimeWindow - Duration (e.g., 5 minutes) to observe the behavior chain of rapid login attempts
>       - SourceIPScope - Whether to group by full IP or CIDR block for bursty behavior from botnets
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1263-analytic-1263|AN1263 - Rapid login failures across different users from a single IP address, targeting SSH or PAM login with distinct username-password pairs]]
>     - Log Sources
>       - linux:syslog - SSH failed login
>     - Mutable Elements
>       - LoginFailureRatio - Ratio of failed logins per unique user attempted
>       - AuthServiceFilter - Restrict detection to certain protocols (e.g., sshd, login, su)
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1264-analytic-1264|AN1264 - Burst of failed authentications with rotating usernames against loginwindow or remote management service using reused breached credentials]]
>     - Log Sources
>       - macos:unifiedlog - Login failure / authorization denied
>     - Mutable Elements
>       - DistinctUsernameCount - Tunable threshold for number of attempted usernames in a time window
>       - RemoteAccessFilter - Restrict behavior detection to remote login interfaces
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1265-analytic-1265|AN1265 - Same source IP performing multiple authentication attempts using known breached username/password combinations across different identities in Azure AD, Okta, or Duo]]
>     - Log Sources
>       - azure:signinlogs - status = failure
>     - Mutable Elements
>       - BreachedCredentialSourceMatch - Optional enrichment using known leaked credentials database
>       - SSOServiceScope - Targeting only federated or hybrid identity auth flows
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1266-analytic-1266|AN1266 - Multiple sign-in failures against cloud-based applications using username/password combinations leaked from unrelated domains]]
>     - Log Sources
>       - saas-app:auth - login_failure
>     - Mutable Elements
>       - UserAccountOverlap - Correlate credentials reused across multiple SaaS platforms
>       - FailedAttemptsPerIP - Number of failed logins from same IP before alerting
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1267-analytic-1267|AN1267 - Router/firewall/syslog logs showing authentication failures with unique usernames and reused credentials from same source IP]]
>     - Log Sources
>       - networkdevice:syslog - AAA, RADIUS, or TACACS authentication
>     - Mutable Elements
>       - AuthProtocolFilter - Limit detection to interactive logins rather than SNMP/RPC
>       - FailedAuthBurst - Detection trigger when failure rate exceeds normal profile
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1268-analytic-1268|AN1268 - Credential stuffing attempts against Kubernetes API or containerized login shells using stolen or leaked user credentials]]
>     - Log Sources
>       - kubernetes:apiserver - authentication.k8s.io/v1beta1
>     - Mutable Elements
>       - PodAccessScope - Detect attempts across multiple pods/namespaces using same IP
>       - CredentialSetSize - Number of username/password pairs used in attack attempt
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1269-analytic-1269|AN1269 - Use of leaked credential pairs against Outlook Web Access (OWA), Microsoft 365, or Exchange from a single client IP with multiple failures]]
>     - Log Sources
>       - m365:exchange - Logon failure
>     - Mutable Elements
>       - PasswordSourceMatch - Optional: cross-reference to haveibeenpwned or internal credential dumps
>       - MailboxLoginThreshold - Tunable value for how many unique mailbox attempts trigger alert
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1270-analytic-1270|AN1270 - Burst of failed login attempts across VM instances using leaked credential pairs from single IP in public cloud environments]]
>     - Log Sources
>       - AWS:CloudTrail - eventName=ConsoleLogin | eventType=AwsConsoleSignIn
>     - Mutable Elements
>       - InstanceIDScope - Define if detection should group logins per host or across cluster
>       - IPBehaviorHistory - Correlate against past IP reputation or behavioral profiles
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1275-analytic-1275|AN1275 - High volume of failed logon attempts followed by a successful one from a suspicious user, host, or timeframe]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4776, 4625
>     - Mutable Elements
>       - TimeWindow - Adjustable window to correlate failed logons, e.g., 5-10 minutes
>       - UserContext - Define scope of monitored users (e.g., service accounts, admins)
>       - FailureThreshold - Count of failed logons before raising an alert (e.g., 10-15)
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1276-analytic-1276|AN1276 - Multiple authentication failures for valid or invalid users followed by success from same IP/user]]
>     - Log Sources
>       - auditd:USER_LOGIN - USER_AUTH
>     - Mutable Elements
>       - TimeWindow - Period of brute force activity correlation (e.g., 5 mins)
>       - IPWhitelist - Exclude known monitoring IPs or jump boxes
>       - LoginSource - Filter SSH vs. local logins
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1277-analytic-1277|AN1277 - Password spraying or brute force attempts across user pool within short time intervals]]
>     - Log Sources
>       - azure:signinlogs - Sign-in logs
>     - Mutable Elements
>       - UsernameSprayThreshold - Max number of accounts targeted from a single IP
>       - GeoAnomaly - Mismatch between user location and request location
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1278-analytic-1278|AN1278 - Multiple failed authentications in unified logs (e.g., loginwindow or sshd)]]
>     - Log Sources
>       - macos:unifiedlog - auth
>     - Mutable Elements
>       - TimeWindow - Scope of authentication failures (e.g., 10-15 mins)
>       - TargetUser - Filter known service or decoy accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1279-analytic-1279|AN1279 - Excessive login attempts followed by success from SaaS apps like O365, Dropbox, etc.]]
>     - Log Sources
>       - m365:unified - Sign-in logs
>     - Mutable Elements
>       - AppName - Detect brute force attempts targeting specific apps
>       - UserGroup - Limit alert scope to high-value user groups
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1285-analytic-1285|AN1285 - Use of known default service accounts or root-level cloud accounts performing authentication or changes to IAM policy.]]
>     - Log Sources
>       - AWS:CloudTrail - ConsoleLogin or AssumeRole
>     - Mutable Elements
>       - AccountList - Organizations may rename or rotate default IAM accounts; detection logic should be updated with any renamed or aliased default identities.
>       - GeoLocation - Authentication attempts from unusual geographic regions should trigger anomaly detection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1286-analytic-1286|AN1286 - Abuse of system-generated or default privileged accounts such as 'root' or 'vpxuser' logging into ESXi hosts.]]
>     - Log Sources
>       - esxi:auth - /var/log/auth.log
>     - Mutable Elements
>       - AccountName - If 'vpxuser' is replaced or configured differently, detection logic must reflect the change.
>       - IPRange - Legitimate vCenter IP ranges may be whitelisted to avoid false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1287-analytic-1287|AN1287 - Login activity from default admin credentials (e.g., 'admin', 'cisco') on routers, firewalls, and switches.]]
>     - Log Sources
>       - networkdevice:syslog - authentication logs
>     - Mutable Elements
>       - Username - Default usernames vary by vendor; defenders should adapt logic to their specific appliance list.
>       - InterfaceType - Telnet and HTTP-based access to network devices should be blocked and monitored if enabled.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1330-analytic-1330|AN1330 - Internal user account accesses shared links outside org followed by mass file download]]
>     - Log Sources
>       - m365:sharepoint - AnonymousLinkCreated, FileDownloaded
>       - azure:signinlogs - SigninSuccess
>     - Mutable Elements
>       - LinkVisibilityScope - Whether links allow anonymous/external access
>       - DownloadBurstThreshold - # of files downloaded within <5 mins (e.g., >50 files)
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0025-cloud-storage-access|Cloud Storage Access]]
>   - [[kb/mitre/analytics/AN1336-analytic-1336|AN1336 - A high volume of authentication failures using a single password (or small set) across many different user accounts within a defined time window]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4625, 4771, 4648
>     - Mutable Elements
>       - PasswordReuseThreshold - Number of distinct accounts a password is used against before alerting
>       - TimeWindow - Window over which the correlation is measured (e.g., 10 mins)
>       - TargetGroupFilter - Limit detection to sensitive or monitored user groups (e.g., Admins)
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1337-analytic-1337|AN1337 - Authentication failures across different accounts using a repeated or similar password via SSH or PAM stack within a short window]]
>     - Log Sources
>       - linux:syslog - Failed password for invalid user
>     - Mutable Elements
>       - PasswordReusePattern - Repetition or minor variation of the same password across user attempts
>       - IPAggregationWindow - Length of time to observe distributed spray attempts from single source
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1338-analytic-1338|AN1338 - Multiple failed login attempts across different users using common password patterns (e.g., 'Welcome2023')]]
>     - Log Sources
>       - macos:unifiedlog - Login Window and Authd errors
>     - Mutable Elements
>       - RetryCountThreshold - Total number of attempts before alerting
>       - CommonPasswordList - List of passwords considered suspicious due to widespread use
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1339-analytic-1339|AN1339 - Sign-in failures across enterprise SSO applications or SaaS platforms from same IP address using the same password against multiple user identities]]
>     - Log Sources
>       - azure:signinlogs - Failure Reason + UserPrincipalName
>     - Mutable Elements
>       - GeoIPAnomalyCheck - Use geolocation mismatches to strengthen signal
>       - FailedUserRatio - Proportion of total user base affected to filter noise
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1340-analytic-1340|AN1340 - Authentication failure logs on routers/switches showing repeated use of default or common passwords across multiple accounts]]
>     - Log Sources
>       - networkdevice:syslog - AAA or TACACS authentication failures
>     - Mutable Elements
>       - AuthFailureBurst - Cluster of failed attempts in short period indicating spray
>       - InterfaceFilter - Limit detection to console/SSH vs web UI interfaces
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1341-analytic-1341|AN1341 - Repeated failed authentication attempts to container APIs, control planes, or login shells across many user names using same password]]
>     - Log Sources
>       - kubernetes:audit - Failed login
>     - Mutable Elements
>       - OrchestrationScope - Detect spray attempts scoped to single pod vs full cluster
>       - ServiceAccountFilter - Limit detection to non-service accounts to reduce noise
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1342-analytic-1342|AN1342 - Failed authentication attempts across user mailboxes using identical or common passwords (e.g., OWA brute attempts)]]
>     - Log Sources
>       - m365:exchange - FailedLogin
>     - Mutable Elements
>       - MailboxAccessAttempts - Threshold on mailbox login failures by same IP
>       - EmailPatternAnalysis - Match target usernames to common spray dictionaries
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1343-analytic-1343|AN1343 - SaaS applications receiving authentication failures for dozens of accounts using same password or login signature]]
>     - Log Sources
>       - saas:auth - signin_failed
>     - Mutable Elements
>       - CloudAppScope - Restrict detection to identity providers or select high-risk SaaS platforms
>       - UserPopulationSensitivity - Adjust based on size and role of account pool
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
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
>   - [[kb/mitre/analytics/AN1427-analytic-1427|AN1427 - Programmatic access to user content via stolen access tokens in platforms like Slack, GitHub, Google Workspace — especially from new IPs, apps, or excessive resource access.]]
>     - Log Sources
>       - saas:googleworkspace - Access via OAuth credentials with unusual scopes or from anomalous IPs
>       - saas:slack - OAuth token use by unknown app client_id accessing private channels or files
>     - Mutable Elements
>       - GeoVelocity - Flag when token use appears across geographically distant logins
>       - OAuthScopeSensitivity - Weight certain scopes (admin, file.read) as higher risk
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN1521-analytic-1521|AN1521 - Series of authentication failures (Event ID 4625) targeting the same or similar user accounts over time from one or more remote IPs]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4625
>     - Mutable Elements
>       - TimeWindow - Defines the period in which multiple failed attempts are aggregated (e.g., 10 minutes)
>       - UsernamePattern - Filter for common account naming conventions, e.g., service accounts or administrator variants
>       - SourceIPThreshold - Limit on unique IPs trying to authenticate against a single account
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1522-analytic-1522|AN1522 - Repeated failed SSH login attempts followed by a possible success from the same remote host]]
>     - Log Sources
>       - linux:syslog - sshd[pid]: Failed password
>     - Mutable Elements
>       - PortScope - Can be tuned to non-standard ports if SSH is moved from default
>       - UserScope - Filter high-value or restricted users (e.g., root, service)
>       - AttemptThreshold - Number of consecutive failures before flagging (e.g., >5 in 2 minutes)
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1523-analytic-1523|AN1523 - Series of failed logins from loginwindow or sshd with repeated usernames or password prompts]]
>     - Log Sources
>       - macos:unifiedlog - authd
>     - Mutable Elements
>       - AuthMechanism - Local console vs. SSH vs. remote Apple Admin tools
>       - FailurePattern - Use regex to isolate brute force messages among other log noise
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1524-analytic-1524|AN1524 - Multiple failed sign-in attempts from external sources across many users followed by success from the same IP]]
>     - Log Sources
>       - azure:signinlogs - Sign-in logs
>     - Mutable Elements
>       - GeoRiskScore - Elevate anomalies from uncommon geolocations
>       - MFAStatus - Elevate logins missing MFA on high-value accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1525-analytic-1525|AN1525 - Login attempt failures over SNMP, Telnet, or SSH interface, often reflected in logs or syslog events]]
>     - Log Sources
>       - networkdevice:syslog - login failed
>     - Mutable Elements
>       - InterfaceType - Specify monitoring of Telnet/SSH/SNMP for login activity
>       - FailedAttemptThreshold - How many failures in short succession should trigger alerting
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1526-analytic-1526|AN1526 - Password guessing attempts against web-based apps (e.g., Dropbox, Google Workspace) reflected in API or sign-in logs]]
>     - Log Sources
>       - GCPAuditLogs:login.googleapis.com - Failed sign-in events
>     - Mutable Elements
>       - AppContext - Which SaaS apps should be monitored for brute force attempts
>       - EmailPattern - Limit scope to enterprise domains or service accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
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
>   - [[kb/mitre/analytics/AN1544-analytic-1544|AN1544 - Detection of valid account misuse through SSH logins, sudo/su abuse, and service account anomalies outside expected patterns.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - NSM:Connections - sshd or PAM logins
>     - Mutable Elements
>       - UserContext - Identify logins to root or sudoers not aligned with normal usage profiles.
>       - HostDensityThreshold - Number of unique systems a user authenticates to in a time window.
>       - LoginMethod - Trigger on rarely used access methods such as password instead of SSH key.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1546-analytic-1546|AN1546 - Detection of valid account abuse in IdP logs via geographic anomalies, impossible travel, risky sign-ins, and multiple MFA attempts or failures.]]
>     - Log Sources
>       - saas:okta - Sign-in logs / audit events
>     - Mutable Elements
>       - MFAFailureCount - Threshold of failed MFA attempts before alerting.
>       - RiskScoreThreshold - Custom threshold based on calculated identity risk.
>       - IPGeoVelocity - Detect impossible travel (logins from two distant geolocations within short time).
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>   - [[kb/mitre/analytics/AN1547-analytic-1547|AN1547 - Detection of containerized service accounts or compromised kubeconfigs being used for cluster access from unexpected nodes or IPs.]]
>     - Log Sources
>       - kubernetes:audit - authentication.k8s.io
>     - Mutable Elements
>       - ServiceAccountScope - Validate access from expected namespaces only.
>       - ClusterIPWhitelist - Permit kubeconfig usage from a limited set of IPs.
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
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
>   - [[kb/mitre/analytics/AN2034-analytic-2034|AN2034 - Detects consent grants, password resets, role changes, external sharing, or token creation shortly after user interaction with messages, invites, or help desk workflows. Emphasi...]]
>     - Log Sources
>       - saas:okta - user.account.reset_password; user.mfa.factor.activate; app.oauth2.authorize
>       - saas:slack - xternal DM or workspace invite preceding credential or approval actions
>       - saas:zoom - Unexpected contact interaction preceding follow-on admin requests
>     - Mutable Elements
>       - RequesterNoveltyDays - How long since requestor last interacted with user
>       - GeoVelocityThreshold - Distance/time anomaly for follow-on login
>       - AfterHoursDefinition - Organization-specific off-hours period
>     - Data Components
>       - [[kb/mitre/data-components/DC0002-user-account-authentication|User Account Authentication]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - auditd:AUTH - pam_unix or pam_google_authenticator invoked repeatedly within short interval
> - auditd:SYSCALL - pam_authenticate, sshd
> - auditd:SYSCALL - execution of ssh, scp, or sftp using previously unseen credentials or keys
> - auditd:USER_LOGIN - USER_AUTH
> - AWS:CloudTrail - AssumeRole or ConsoleLogin with repeated MFA failures followed by repeated MFA requests
> - AWS:CloudTrail - sts:GetFederationToken
> - AWS:CloudTrail - AssumeRoleWithWebIdentity
> - AWS:CloudTrail - AWS IAM: ListUsers, ListRoles
> - AWS:CloudTrail - eventName=ConsoleLogin | eventType=AwsConsoleSignIn
> - AWS:CloudTrail - ConsoleLogin or AssumeRole
> - AWS:CloudTrail - ConsoleLogin, AssumeRole, ListAccessKeys, CreateUser
> - azure:signinlogs - Success logs from high-risk accounts
> - azure:signinlogs - Multiple MFA challenge requests without successful primary login
> - azure:signinlogs - TokenIssued, TokenRenewed: Unexpected or anomalous token issuance events
> - azure:signinlogs - SignIn: Sign-ins flagged as atypical (new geographic region, unfamiliar device id) shortly after correlated endpoint/browser compromise times
> - azure:signinlogs - Operation=UserLogin
> - azure:signinlogs - Unusual Token Usage or Application Consent
> - azure:signinlogs - OperationName=SetDomainAuthentication OR Set-FederatedDomain
> - azure:signinlogs - Sign-in with unfamiliar location/device + portal navigation
> - azure:signinlogs - Login from newly created account
> - azure:signinlogs - Interactive/Non-Interactive Sign-In
> - azure:signinlogs - Reset password or download key from portal
> - azure:signinlogs - status = failure
> - azure:signinlogs - Sign-in logs
> - azure:signinlogs - SigninSuccess
> - azure:signinlogs - Failure Reason + UserPrincipalName
> - azure:signinlogs - Sign-in activity
> - azure:signinlogs - Sign-in logs / audit events
> - esxi:auth - interactive shell or SSH access preceding storage enumeration
> - esxi:auth - /var/log/auth.log
> - esxi:auth - SSH session/login
> - esxi:vpxa - user login from unexpected IP or non-admin user role
> - esxi:vpxd - /var/log/vmware/vpxd.log
> - ESXiLogs:authlog - Unexpected login followed by encoding commands
> - gcp:audit - drive.activity
> - gcp:audit - login.event
> - gcp:audit - Sign-in logs / audit events
> - gcp:workspaceaudit - Token Generation via Domain Delegation
> - GCPAuditLogs:login.googleapis.com - Failed sign-in events
> - kubernetes:apiserver - get/list requests to /api/v1/secrets or /api/v1/namespaces/*/serviceaccounts
> - kubernetes:apiserver - authentication.k8s.io/v1beta1
> - kubernetes:audit - Failed login
> - kubernetes:audit - authentication.k8s.io
> - linux:auth - sshd login
> - linux:syslog - sudo/date/timedatectl execution by non-standard users
> - linux:syslog - SSH failed login
> - linux:syslog - Failed password for invalid user
> - linux:syslog - sshd[pid]: Failed password
> - linux:syslog - authentication and authorization events during environmental validation phase
> - m365:exchange - Logon failure
> - m365:exchange - FailedLogin
> - m365:signinlogs - Sign-in from anomalous location or impossible travel condition
> - m365:signinlogs - UserLoginSuccess
> - m365:signinlogs - Unusual sign-in from service principal to user mailbox
> - m365:unified - Delegated permission grants without user login event
> - m365:unified - login using refresh_token with no preceding authentication context
> - m365:unified - Sign-in logs
> - macos:unifiedlog - successful sudo or authentication for account not normally associated with admin actions
> - macos:unifiedlog - Login success without MFA step
> - macos:unifiedlog - log show --predicate 'eventMessage contains "Authentication"'
> - macos:unifiedlog - User credential prompt events without associated trusted installer package
> - macos:unifiedlog - Login failure / authorization denied
> - macos:unifiedlog - auth
> - macos:unifiedlog - Login Window and Authd errors
> - macos:unifiedlog - authd
> - network:auth - repeated successful authentications with previously unknown accounts or anomalous password acceptance
> - networkdevice:syslog - config access, authentication logs
> - networkdevice:syslog - User privilege escalation to level 15/root prior to destructive commands
> - networkdevice:syslog - authorization/accounting logs
> - networkdevice:syslog - Failed and successful logins to network devices outside approved admin IP ranges
> - networkdevice:syslog - Privileged login followed by destructive format command
> - networkdevice:syslog - admin login events
> - networkdevice:syslog - Privileged login followed by destructive command sequence
> - networkdevice:syslog - AAA, RADIUS, or TACACS authentication
> - networkdevice:syslog - authentication logs
> - networkdevice:syslog - AAA or TACACS authentication failures
> - networkdevice:syslog - authentication & authorization
> - networkdevice:syslog - login failed
> - NSM:Connections - Accepted password or publickey for user from remote IP
> - NSM:Connections - Repeated failed authentication attempts or replay patterns
> - NSM:Connections - Successful login without expected MFA challenge
> - NSM:Connections - sshd or PAM logins
> - NSM:Flow - TGS-REQ and AS-REQ seen for new user shortly after domain-modifying process
> - Okta:authn - authentication_failure
> - Okta:SystemLog - eventType: user.authentication.sso, app.oauth2.token.grant
> - saas-app:auth - login_failure
> - saas:audit - Repeated requests to SMS-generating endpoints using anomalous or new user agents, IP ranges, or geographies.
> - saas:auth - signin_failed
> - saas:googleworkspace - API access without user login
> - saas:googleworkspace - Accessed third-party credential management service
> - saas:googleworkspace - login with reused session token and mismatched user agent or IP
> - saas:googleworkspace - Access via OAuth credentials with unusual scopes or from anomalous IPs
> - saas:MDM - Authentication events to device management or enterprise mobility management consoles
> - saas:MDM - Authentication events to Apple iCloud or enterprise device management services
> - saas:okta - session.impersonation.start
> - saas:okta - Unusual OAuth app requesting message-read scopes for Slack/Teams/Jira
> - saas:okta - authentication_failure
> - saas:okta - Sign-in logs / audit events
> - saas:okta - user.account.reset_password; user.mfa.factor.activate; app.oauth2.authorize
> - saas:salesforce - API login using access_token without login history
> - saas:salesforce - Login
> - User Account - None
> - WinEventLog:Security - EventCode=4625
> - WinEventLog:Security - EventCode=4769, 1200, 1202
> - WinEventLog:Security - EventCode=4768, 4769, 4770
> - WinEventLog:Security - EventCode=4769
> - WinEventLog:Security - EventCode=4776, 4625
> - WinEventLog:Security - EventCode=4625, 4771, 4648
> - WinEventLog:Security - EventCode=4648
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0002
