---
aliases:
  - "DC0013"
  - "User Account Metadata"
canonical_id: "mitre:data_component:DC0013"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0013"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/data-components/DC0013"
generated: true
generated_at: "2026-05-04T11:23:39.013318+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0013-user-account-metadata.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.271Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0013"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "EventCode=4720, 4738"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=4673"
    name: "WinEventLog:Security"
  -
    channel: "AssumeRole"
    name: "AWS:CloudTrail"
  -
    channel: "open,openat,read"
    name: "auditd:SYSCALL"
  -
    channel: "profiles -P|getaccountpolicies"
    name: "macos:MDM"
  -
    channel: "GetAccountPasswordPolicy"
    name: "AWS:CloudTrail"
  -
    channel: "operation contains 'Get*Password*Policy' OR 'List*Authentication*Policy' OR 'Get-ADDefaultDomainPasswordPolicy'"
    name: "azure:audit"
  -
    channel: "Workload=AzureActiveDirectory OR Exchange AND (Operation=Cmdlet AND Parameters contains 'Password' AND (CmdletName='Get-*' OR CmdletName='Get-OrganizationConfig'))"
    name: "m365:unified"
  -
    channel: "Refresh token issuance or refresh token usage from new IPs or user agents"
    name: "saas:auth"
  -
    channel: "Directory API Access: users.list or groups.list"
    name: "gcp:audit"
  -
    channel: "GetCallerIdentity"
    name: "CloudTrail:GetCallerIdentity"
  -
    channel: "vCenter Management"
    name: "vpxd.log"
  -
    channel: "Creation of user account with UID <500"
    name: "macos:unifiedlog"
  -
    channel: "EventCode=4674"
    name: "WinEventLog:Security"
  -
    channel: "User enumeration with creation/last modified timestamps"
    name: "windows:osquery"
  -
    channel: "Listing of /etc/passwd and /etc/shadow metadata"
    name: "linux:osquery"
  -
    channel: "User lifecycle events"
    name: "saas:okta"
  -
    channel: "RoleManagement.Read.Directory or Directory.Read.All"
    name: "Microsoft Entra ID Audit Logs"
  -
    channel: "Azure CLI Operation: Microsoft.Graph/users/read"
    name: "azure:activity"
  -
    channel: "IAM API call: serviceAccounts.list or projects.getIamPolicy"
    name: "gcp:audit"
  -
    channel: "users.list, directoryObjects.getByIds"
    name: "Microsoft Graph API Logs"
  -
    channel: "Suspicious Enumeration of Cloud Directory"
    name: "Defender for Identity"
  -
    channel: "users.list, groups.list"
    name: "Google Admin Audit"
  -
    channel: "PassRole"
    name: "AWS:CloudTrail"
  -
    channel: "PrincipalEmail with serviceAccountTokenCreator impersonating new identity"
    name: "gcp:iam"
  -
    channel: "AssumeRole: Discovery actions tied to assumed identities outside of normal context"
    name: "AWS:CloudTrail"
  -
    channel: "User Enumeration Events"
    name: "saas:okta"
  -
    channel: "Directory API Access"
    name: "gcp:audit"
  -
    channel: "DirectoryService queries retrieving account information"
    name: "macos:unifiedlog"
mitre_mitigations: []
mitre_modified: "2026-03-13T22:24:06.660Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--b5d0492b-cda4-421c-8e51-ed2b8d85c5d0"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/data-components/DC0013"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0383"
  - "mitre:analytic:AN0384"
  - "mitre:analytic:AN0417"
  - "mitre:analytic:AN0456"
  - "mitre:analytic:AN0457"
  - "mitre:analytic:AN0458"
  - "mitre:analytic:AN0459"
  - "mitre:analytic:AN0460"
  - "mitre:analytic:AN0501"
  - "mitre:analytic:AN0642"
  - "mitre:analytic:AN0690"
  - "mitre:analytic:AN0827"
  - "mitre:analytic:AN0849"
  - "mitre:analytic:AN0882"
  - "mitre:analytic:AN0958"
  - "mitre:analytic:AN0960"
  - "mitre:analytic:AN1003"
  - "mitre:analytic:AN1030"
  - "mitre:analytic:AN1077"
  - "mitre:analytic:AN1078"
  - "mitre:analytic:AN1079"
  - "mitre:analytic:AN1087"
  - "mitre:analytic:AN1088"
  - "mitre:analytic:AN1089"
  - "mitre:analytic:AN1090"
  - "mitre:analytic:AN1105"
  - "mitre:analytic:AN1106"
  - "mitre:analytic:AN1127"
  - "mitre:analytic:AN1328"
  - "mitre:analytic:AN1398"
  - "mitre:analytic:AN1614"
  - "mitre:analytic:AN1616"
  - "mitre:analytic:AN1618"
  - "mitre:data_component:DC0013"
related_mitre_ids:
  - "DC0013"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T11:23:30.103481+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/data-components/DC0013"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "User Account Metadata"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.1"
ws_path: "ws/mitre/data-components/DC0013-user-account-metadata.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Contextual data about an account, which may include a username, user ID, environmental data, etc.

![[ws/mitre/data-components/DC0013-user-account-metadata]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0383-analytic-0383|AN0383 - Detection of unauthorized modification of Active Directory SID-History attributes to escalate privileges. This chain involves: (1) privileged operations or API calls to DsAddSid...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=5136
>       - WinEventLog:Security - EventCode=4720, 4738
>       - etw:Microsoft-Windows-Directory-Services-SAM - api_call: Calls to DsAddSidHistory or related RPC operations
>     - Mutable Elements
>       - AllowedSIDHistoryChanges - Approved migration windows or known SID-History population events.
>       - TimeWindow - Correlation window between attribute change and suspicious logon activity (default 15–30 minutes).
>       - PrivilegedSIDList - List of sensitive SIDs (e.g., Enterprise Admins, Domain Admins) that should never appear in SID-History.
>       - UserContextFilter - Exclude trusted migration service accounts or pre-approved administrative tasks.
>       - AnomalousSIDCountThreshold - Raise alerts when a token contains more than X SID-History entries (default X=2).
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>   - [[kb/mitre/analytics/AN0384-analytic-0384|AN0384 - Unusual direct disk access attempts (e.g., use of \\.\PhysicalDrive notation), abnormal writes to MBR/boot sectors, and installation of kernel drivers that grant raw disk access...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4673
>       - WinEventLog:Sysmon - Raw disk write access via \\.\PhysicalDrive* or \\.\C:
>       - WinEventLog:Sysmon - EventCode=6
>     - Mutable Elements
>       - ProcessWhitelist - Legitimate disk imaging or backup tools may trigger raw disk access — must be excluded per environment.
>       - TimeWindow - Correlate disk access, driver load, and process execution within a short timeframe to minimize false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0046-drive-modification|Drive Modification]]
>       - [[kb/mitre/data-components/DC0079-driver-load|Driver Load]]
>   - [[kb/mitre/analytics/AN0417-analytic-0417|AN0417 - Adversary gains access to cloud-hosted services such as AWS SES, SNS, or OpenAI API, enables or modifies usage policies, and initiates resource-intensive actions (e.g., mass ema...]]
>     - Log Sources
>       - AWS:CloudTrail - PutIdentityPolicy
>       - AWS:CloudTrail - SendEmail
>       - AWS:CloudTrail - AssumeRole
>     - Mutable Elements
>       - TimeWindow - Define threshold period over which request spikes are measured. E.g., 10 min or 1 hour windows.
>       - UserContext - Alert only if role/user is outside expected automation identity list.
>       - RequestVolumeThreshold - Customize the number of emails/SMS or API calls considered anomalous.
>       - GeoVelocityThreshold - Tune geolocation jump logic (e.g., login from US, then use service in Asia within minutes).
>       - ModelUsageQuotaSpike - Set maximum allowable deviation from past 7-day average OpenAI/GPT token usage.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN0456-analytic-0456|AN0456 - Chain: (1) interactive/non-interactive `chage -l`, `grep`/`cat` of PAM config (e.g., `/etc/pam.d/common-password`, `/etc/security/pwquality.conf`); (2) optional reads of `/etc/l...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - open,openat,read
>       - linux:syslog - sudo chage|grep pam_pwquality|cat /etc/login.defs
>     - Mutable Elements
>       - MonitoredPaths - Exact PAM/QoP config files used by your distro (Debian vs. RHEL paths differ).
>       - ServiceAccountsExclude - System daemons that legitimately parse policies on boot.
>       - TerminalType - TTY vs. non-interactive—raise risk for non-interactive remote execution.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0457-analytic-0457|AN0457 - Chain: (1) execution of `pwpolicy` or MDM/DirectoryService reads of account policies; (2) optional read of `/Library/Preferences/com.apple.loginwindow` or config profiles; (3) f...]]
>     - Log Sources
>       - macos:unifiedlog - pwpolicy|PasswordPolicy
>       - macos:unifiedlog - exec /usr/bin/pwpolicy
>       - macos:MDM - profiles -P|getaccountpolicies
>     - Mutable Elements
>       - MDMProfileIDs - Approved profiles reading/updating auth policies.
>       - AdminConsoleHosts - Jamf or management hosts where queries are expected.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0458-analytic-0458|AN0458 - Chain: (1) cloud API calls that fetch tenant/organization password policy (e.g., AWS `GetAccountPasswordPolicy`, GCP/OCI equivalents or IAM settings reads); (2) within a short w...]]
>     - Log Sources
>       - AWS:CloudTrail - GetAccountPasswordPolicy
>     - Mutable Elements
>       - CloudReadOnlyApps - Approved security tooling principals that routinely read policy.
>       - ApiClientIPAllowList - Corporate egress IPs for administrative API access.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>   - [[kb/mitre/analytics/AN0459-analytic-0459|AN0459 - Chain: (1) IdP policy/read operations by a principal (e.g., Microsoft Entra/Graph requests to read password or authentication policies); (2) adjacent risky changes (role assignm...]]
>     - Log Sources
>       - azure:audit - operation contains 'Get*Password*Policy' OR 'List*Authentication*Policy' OR 'Get-ADDefaultDomainPasswordPolicy'
>     - Mutable Elements
>       - TrustedPartnerAppIds - Legitimate partner apps that enumerate policies.
>       - GeoRiskTolerance - Raise risk for unusual geo or TOR/VPN egress.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>   - [[kb/mitre/analytics/AN0460-analytic-0460|AN0460 - Chain: (1) SaaS admin API or PowerShell remote session reads tenant password/authentication settings (e.g., M365 Unified Audit Log ‘Cmdlet’ with `Get-MsolPasswordPolicy`/`Get-Or...]]
>     - Log Sources
>       - m365:unified - Workload=AzureActiveDirectory OR Exchange AND (Operation=Cmdlet AND Parameters contains 'Password' AND (CmdletName='Get-*' OR CmdletName='Get-OrganizationConfig'))
>     - Mutable Elements
>       - SaaSAdminGroup - Known admin groups or break-glass accounts.
>       - SessionAnomalyThreshold - Rate/volume of read operations per session considered anomalous.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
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
>   - [[kb/mitre/analytics/AN0827-analytic-0827|AN0827 - Processes attempting raw disk access to overwrite sensitive structures such as the MBR or partition table using \\.\PhysicalDrive notation. Detection relies on correlating proce...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4673
>       - WinEventLog:Sysmon - Raw write attempts targeting \\.\PhysicalDrive0 or sector 0 (MBR/partition table)
>       - WinEventLog:Sysmon - EventCode=6
>     - Mutable Elements
>       - SectorRange - Specify which sectors are considered critical (MBR, partition table) to reduce noise.
>       - ProcessWhitelist - Exclude legitimate low-level disk management or imaging tools used by administrators.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0046-drive-modification|Drive Modification]]
>       - [[kb/mitre/data-components/DC0079-driver-load|Driver Load]]
>   - [[kb/mitre/analytics/AN0849-analytic-0849|AN0849 - Enumeration of local ESXi accounts using esxcli or vSphere API from unauthorized sessions.]]
>     - Log Sources
>       - vpxd.log - vCenter Management
>       - esxi:shell - Shell Execution
>     - Mutable Elements
>       - CommandPattern - Look for 'esxcli system account list' and API calls from unusual sources.
>       - SessionType - Restrict detection to interactive sessions vs. maintenance/automation jobs.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0882-analytic-0882|AN0882 - Processes attempting raw disk access via \\.\PhysicalDrive paths, abnormal file I/O to MBR/boot sectors, or loading of third-party drivers (e.g., RawDisk) that enable disk overw...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4673
>       - WinEventLog:Sysmon - Raw disk writes targeting \\.\PhysicalDrive* or MBR locations
>       - WinEventLog:Sysmon - EventCode=6
>     - Mutable Elements
>       - ProcessWhitelist - Backup, forensics, or imaging tools may perform legitimate raw disk access — requires tuning per environment.
>       - TimeWindow - Correlation threshold for process execution, driver load, and raw disk writes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0046-drive-modification|Drive Modification]]
>       - [[kb/mitre/data-components/DC0079-driver-load|Driver Load]]
>   - [[kb/mitre/analytics/AN0958-analytic-0958|AN0958 - Container process uses mounted cloud credentials or token cache to authenticate without known orchestration.]]
>     - Log Sources
>       - docker:runtime - execution of cloud CLI tool (e.g., aws, az) inside container
>       - AWS:CloudTrail - AssumeRole
>     - Mutable Elements
>       - ContainerLabel - Restrict to prod workloads or certain namespaces
>       - CredentialPath - Path used to mount sensitive tokens (e.g., /.aws/credentials)
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0960-analytic-0960|AN0960 - Use of instance metadata tokens across instances or misuse of short-lived tokens issued for different roles.]]
>     - Log Sources
>       - AWS:CloudTrail - GetCallerIdentity
>       - AWS:CloudTrail - AssumeRole
>     - Mutable Elements
>       - TokenReuseWindow - Time window where token reuse is suspicious
>       - RoleMismatchAlerting - Enable if tokens for RoleA are used in resources only RoleB should access
>     - Data Components
>       - [[kb/mitre/data-components/DC0007-web-credential-usage|Web Credential Usage]]
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>   - [[kb/mitre/analytics/AN1003-analytic-1003|AN1003 - User creation or modification via dscl with IsHidden=1, UID<500, or plist edits to com.apple.loginwindow Hide500Users flag. Defender view: correlation of hidden account attribut...]]
>     - Log Sources
>       - macos:unifiedlog - Execution of dscl . create with IsHidden=1
>       - macos:unifiedlog - Modification of /Library/Preferences/com.apple.loginwindow plist
>       - macos:unifiedlog - Creation of user account with UID <500
>     - Mutable Elements
>       - UIDThreshold - Tune detection based on acceptable UID ranges for hidden/system accounts.
>       - PlistScope - Restrict plist monitoring to com.apple.loginwindow to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1030-analytic-1030|AN1030 - A non-privileged or abnormal process attempts to open a handle with full access (0x1F0FFF) to lsass.exe and subsequently invokes memory dump, file creation, or registry modifica...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Security - EventCode=4673
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - AccessMask - Set to 0x1F0FFF to detect full memory access attempts; can be scoped down to reduce noise.
>       - TimeWindow - Defines time between LSASS access and dump file creation or registry modification (e.g., 5 minutes).
>       - ParentProcessName - Allowlist known legitimate tools (e.g., AV/EDR) accessing lsass.exe.
>       - DumpFilePath - Paths where memory dumps are written, e.g., %TEMP%, C:\Windows\Temp.
>       - CommandLinePattern - Common dumping syntax like rundll32, procdump, comsvcs.dll, Invoke-Mimikatz.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN1077-analytic-1077|AN1077 - Detects adversary behavior where a newly created or renamed user account closely resembles existing service or administrator accounts to blend in and avoid detection. Common pat...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4720
>       - windows:osquery - User enumeration with creation/last modified timestamps
>     - Mutable Elements
>       - SimilarityThreshold - Defines how close in Levenshtein or visual distance an account name must be to a legitimate one to raise an alert.
>       - MonitoredAccountList - Set of known legitimate accounts to compare new account names against.
>       - TimeWindow - Period within which anomalous account creation or renaming is evaluated in relation to discovery or deletion activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0014-user-account-creation|User Account Creation]]
>   - [[kb/mitre/analytics/AN1078-analytic-1078|AN1078 - Detects creation or renaming of accounts with names that closely match known service, root, or admin accounts. Behavior often follows account discovery or deletion, attempting t...]]
>     - Log Sources
>       - auditd:SYSCALL - adduser
>       - auditd:SYSCALL - usermod, or account rename system calls
>       - linux:osquery - Listing of /etc/passwd and /etc/shadow metadata
>     - Mutable Elements
>       - AllowedSystemAccounts - Whitelist of legitimate service accounts used for validation.
>       - LevenshteinThreshold - Edit distance sensitivity between created account and existing account names.
>       - ScriptInitiatorDetection - Whether to flag account creation events triggered from suspicious scripts or shell histories.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0014-user-account-creation|User Account Creation]]
>   - [[kb/mitre/analytics/AN1079-analytic-1079|AN1079 - Detects adversary creation of cloud or IdP accounts whose names resemble existing privileged or service accounts. May indicate preparation for privilege escalation or defense ev...]]
>     - Log Sources
>       - azure:audit - Add user
>       - azure:audit - Rename user
>       - saas:okta - User lifecycle events
>     - Mutable Elements
>       - RoleScope - Whether created users have privileged or scoped roles assigned at creation.
>       - NamingHeuristics - Regex patterns or heuristics for detecting suspicious naming conventions (e.g., helpdesk_support_, root-admin).
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0014-user-account-creation|User Account Creation]]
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
>   - [[kb/mitre/analytics/AN1089-analytic-1089|AN1089 - Bulk enumeration of cloud user email identities through `Get-Recipient`, `Get-Mailbox`, `Get-User`, or Graph API directory listings by abnormal accounts or suspicious sessions.]]
>     - Log Sources
>       - WinEventLog:PowerShell - CmdletName: Get-Recipient, Get-User
>       - Microsoft Graph API Logs - users.list, directoryObjects.getByIds
>     - Mutable Elements
>       - CmdletVolume - Tune threshold for recipient/mailbox queries by volume per hour.
>       - UserAgent - Match known admin consoles and exclude sanctioned tools like MSOL PowerShell.
>       - SessionContext - Elevate sessions from unmanaged or external endpoints.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1090-analytic-1090|AN1090 - Access to organizational directories via Google Workspace Directory API, Slack SCIM, or Okta SCIM by apps or identities outside normal roles.]]
>     - Log Sources
>       - Google Admin Audit - users.list, groups.list
>       - saas:okta - System API Call: user.read, group.read
>     - Mutable Elements
>       - APIRequestRate - Detect rapid enumeration attempts or recursive group expansion.
>       - AppIntegrationID - Tag expected SCIM clients and suppress false positives from enterprise sync tools.
>       - GeoContext - Trigger alerts if enumeration occurs from anomalous IPs or regions.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1105-analytic-1105|AN1105 - Multiple AWS CloudTrail events indicating temporary privilege escalation via PassRole and AssumeRole targeting newly created services or non-interactive infrastructure.]]
>     - Log Sources
>       - AWS:CloudTrail - PassRole
>     - Mutable Elements
>       - targetRoleName - Define which roles are allowed to be assumed or passed; restrict highly privileged roles.
>       - TimeWindow - Time range between PassRole and AssumeRole events to link the privilege chain.
>       - invokingService - Restrict which services are authorized to invoke role passing (e.g., Lambda, EC2).
>     - Data Components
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
>   - [[kb/mitre/analytics/AN1127-analytic-1127|AN1127 - Unusual enumeration of services and resources through cloud APIs such as AWS CLI `describe-*`, Azure Resource Manager queries, or GCP project listings. Defender perspective incl...]]
>     - Log Sources
>       - AWS:CloudTrail - DescribeInstances, DescribeServices, ListFunctions: High frequency enumeration calls or unusual user agents performing discovery
>       - AWS:CloudTrail - AssumeRole: Discovery actions tied to assumed identities outside of normal context
>     - Mutable Elements
>       - EnumerationRateThreshold - Rate of API calls used to enumerate services; tuned to reduce noise from automated inventory tools.
>       - UserAgentFilter - Expected user agents for cloud management tools; deviations may indicate adversarial tools.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0083-cloud-service-enumeration|Cloud Service Enumeration]]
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
>   - [[kb/mitre/analytics/AN1614-analytic-1614|AN1614 - Detection of account enumeration through directory service queries or system utilities accessing account metadata stores, followed by structured enumeration output.]]
>     - Log Sources
>       - macos:unifiedlog - process event
>       - macos:unifiedlog - DirectoryService queries retrieving account information
>     - Mutable Elements
>       - CommandLine - Tune for dscl -list, dscacheutil -q user, id -un, etc.
>       - ExecutionContext - Alert if enumeration is performed in non-console session or by unusual users.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1616-analytic-1616|AN1616 - Detection of identity directory enumeration through API calls or administrative queries retrieving multiple account objects within a short interval.]]
>     - Log Sources
>       - azure:signinlogs - Graph API Query
>       - saas:okta - User Enumeration Events
>     - Mutable Elements
>       - QueryType - Detect user vs role enumeration. Tune based on query scope.
>       - AppContext - Correlate enumeration with unexpected app registrations or identities.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]
>       - [[kb/mitre/data-components/DC0083-cloud-service-enumeration|Cloud Service Enumeration]]
>   - [[kb/mitre/analytics/AN1618-analytic-1618|AN1618 - Account enumeration via bulk access to user directory features or hidden APIs.]]
>     - Log Sources
>       - gcp:audit - Directory API Access
>     - Mutable Elements
>       - EndpointURL - Tune based on enumeration from directory endpoints such as /users, /groups.
>       - UserAgent - Detect scripted enumeration via curl/wget or unknown tools.
>     - Data Components
>       - [[kb/mitre/data-components/DC0013-user-account-metadata|User Account Metadata]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - WinEventLog:Security - EventCode=4720, 4738
> - WinEventLog:Security - EventCode=4673
> - AWS:CloudTrail - AssumeRole
> - auditd:SYSCALL - open,openat,read
> - macos:MDM - profiles -P|getaccountpolicies
> - AWS:CloudTrail - GetAccountPasswordPolicy
> - azure:audit - operation contains 'Get*Password*Policy' OR 'List*Authentication*Policy' OR 'Get-ADDefaultDomainPasswordPolicy'
> - m365:unified - Workload=AzureActiveDirectory OR Exchange AND (Operation=Cmdlet AND Parameters contains 'Password' AND (CmdletName='Get-*' OR CmdletName='Get-OrganizationConfig'))
> - saas:auth - Refresh token issuance or refresh token usage from new IPs or user agents
> - gcp:audit - Directory API Access: users.list or groups.list
> - CloudTrail:GetCallerIdentity - GetCallerIdentity
> - vpxd.log - vCenter Management
> - macos:unifiedlog - Creation of user account with UID <500
> - WinEventLog:Security - EventCode=4674
> - windows:osquery - User enumeration with creation/last modified timestamps
> - linux:osquery - Listing of /etc/passwd and /etc/shadow metadata
> - saas:okta - User lifecycle events
> - Microsoft Entra ID Audit Logs - RoleManagement.Read.Directory or Directory.Read.All
> - azure:activity - Azure CLI Operation: Microsoft.Graph/users/read
> - gcp:audit - IAM API call: serviceAccounts.list or projects.getIamPolicy
> - Microsoft Graph API Logs - users.list, directoryObjects.getByIds
> - Defender for Identity - Suspicious Enumeration of Cloud Directory
> - Google Admin Audit - users.list, groups.list
> - AWS:CloudTrail - PassRole
> - gcp:iam - PrincipalEmail with serviceAccountTokenCreator impersonating new identity
> - AWS:CloudTrail - AssumeRole: Discovery actions tied to assumed identities outside of normal context
> - saas:okta - User Enumeration Events
> - gcp:audit - Directory API Access
> - macos:unifiedlog - DirectoryService queries retrieving account information
>
> **References:**
> - https://attack.mitre.org/data-components/DC0013
