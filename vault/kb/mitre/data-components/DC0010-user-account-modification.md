---
aliases:
  - "DC0010"
  - "User Account Modification"
canonical_id: "mitre:data_component:DC0010"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0010"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0010"
generated: true
generated_at: "2026-05-04T11:23:39.013318+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0010-user-account-modification.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.271Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0010"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "Operation IN (\"Add device\", \"Add registered users to device\", \"Add registered owner to device\")"
    name: "azure:audit"
  -
    channel: "sudo or su access prior to content change"
    name: "linux:syslog"
  -
    channel: "EventCode=4738, 4728, 4670"
    name: "WinEventLog:Security"
  -
    channel: "usermod, groupmod, passwd"
    name: "auditd:SYSCALL"
  -
    channel: "com.apple.accountsd, com.apple.opendirectoryd"
    name: "macos:unifiedlog"
  -
    channel: "User Attribute Modified / Role Assignment Changed"
    name: "saas:okta"
  -
    channel: "Admin Activity > Role Change or Sharing Change"
    name: "m365:unified"
  -
    channel: "Admin Activity > Role Change or Sharing Change"
    name: "gcp:audit"
  -
    channel: "Set-ADUser OR Set-ADAccountControl"
    name: "m365:unified"
  -
    channel: "UpdateLoginProfile"
    name: "AWS:CloudTrail"
  -
    channel: "EventCode=4723, 4724, 4740"
    name: "WinEventLog:Security"
  -
    channel: "user.lifecycle.delete, user.account.lock"
    name: "saas:okta"
  -
    channel: "User excluded from MFA or MFA method registered"
    name: "m365:unified"
  -
    channel: "DisableMFA or RegisterNewFactor"
    name: "saas:zoom"
  -
    channel: "AttachUserPolicy, CreatePolicyVersion, PutRolePolicy"
    name: "AWS:CloudTrail"
  -
    channel: "google.iam.admin.v1.RoleAssignment"
    name: "gcp:audit"
  -
    channel: "Add member to role, Add app role assignment"
    name: "m365:audit"
  -
    channel: "user.account.privilege.grant"
    name: "Okta:SystemLog"
  -
    channel: "Add member to role, Set-Mailbox"
    name: "m365:unified"
  -
    channel: "Set-MailboxAuditBypassAssociation or disabling Advanced Auditing"
    name: "m365:unified"
  -
    channel: "New agent registration by non-admin user"
    name: "m365:unified"
  -
    channel: "EventCode=4704"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=4728, 4729, 4732, 4733, 4756, 4757"
    name: "WinEventLog:Security"
  -
    channel: "SYSCALL for usermod or /etc/group file modification"
    name: "auditd:SYSCALL"
  -
    channel: "Process execution or directory service changes"
    name: "macos:unifiedlog"
  -
    channel: "DisableMfaPolicy or change to ConditionalAccess rules"
    name: "azure:policy"
  -
    channel: "Add member to role"
    name: "azure:audit"
  -
    channel: "AttachUserPolicy"
    name: "AWS:CloudTrail"
  -
    channel: "CreateAccessKey"
    name: "AWS:CloudTrail"
  -
    channel: "unusual role assumption or elevation path"
    name: "azure:signinlogs"
  -
    channel: "admin role granted outside approved workflows"
    name: "saas:okta"
  -
    channel: "role privilege expansion detected"
    name: "AWS:CloudTrail"
  -
    channel: "Add-MailboxPermission, UpdateFolderPermissions"
    name: "m365:unified"
  -
    channel: "Set Gmail Delegation"
    name: "gcp:audit"
  -
    channel: "usermod, or account rename system calls"
    name: "auditd:SYSCALL"
  -
    channel: "Rename user"
    name: "azure:audit"
  -
    channel: "Set-Mailbox, Set-InboxRule, Set-MailboxFolderPermission"
    name: "m365:unified"
  -
    channel: "Add service principal credentials, app password added, app role assignment"
    name: "azure:audit"
  -
    channel: "iam.serviceAccounts.keys.create, os-login.sshPublicKeys.add"
    name: "gcp:audit"
  -
    channel: "API Key Created, OAuth Client Registered"
    name: "gcp:audit"
  -
    channel: "create or update events for RoleBinding or ClusterRoleBinding objects"
    name: "kubernetes:audit"
mitre_mitigations: []
mitre_modified: "2025-11-12T22:03:39.105Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--d27b0089-2c39-4b6c-84ff-303e48657e77"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0010"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0103"
  - "mitre:analytic:AN0230"
  - "mitre:analytic:AN0265"
  - "mitre:analytic:AN0266"
  - "mitre:analytic:AN0267"
  - "mitre:analytic:AN0268"
  - "mitre:analytic:AN0270"
  - "mitre:analytic:AN0290"
  - "mitre:analytic:AN0291"
  - "mitre:analytic:AN0334"
  - "mitre:analytic:AN0339"
  - "mitre:analytic:AN0544"
  - "mitre:analytic:AN0548"
  - "mitre:analytic:AN0771"
  - "mitre:analytic:AN0772"
  - "mitre:analytic:AN0773"
  - "mitre:analytic:AN0803"
  - "mitre:analytic:AN0815"
  - "mitre:analytic:AN0854"
  - "mitre:analytic:AN0865"
  - "mitre:analytic:AN0866"
  - "mitre:analytic:AN0867"
  - "mitre:analytic:AN0892"
  - "mitre:analytic:AN0899"
  - "mitre:analytic:AN0900"
  - "mitre:analytic:AN0978"
  - "mitre:analytic:AN0979"
  - "mitre:analytic:AN1051"
  - "mitre:analytic:AN1078"
  - "mitre:analytic:AN1079"
  - "mitre:analytic:AN1117"
  - "mitre:analytic:AN1259"
  - "mitre:analytic:AN1469"
  - "mitre:analytic:AN1470"
  - "mitre:analytic:AN1471"
  - "mitre:analytic:AN1579"
  - "mitre:analytic:AN1608"
  - "mitre:data_component:DC0010"
related_mitre_ids:
  - "DC0010"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T11:23:30.103481+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0010"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "User Account Modification"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.0"
ws_path: "ws/mitre/data-components/DC0010-user-account-modification.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Changes made to an existing user, service, or machine account, including alterations to attributes, permissions, roles, authentication methods, or group memberships.

![[ws/mitre/data-components/DC0010-user-account-modification]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0103-analytic-0103|AN0103 - Adversary registers new devices to compromised user accounts to bypass MFA or conditional access policies via Azure Entra ID, Okta, or Duo self-enrollment portals.]]
>     - Log Sources
>       - azure:audit - Operation IN ("Add device", "Add registered users to device", "Add registered owner to device")
>       - ApplicationLog:EntraIDPortal - DeviceRegistration events
>       - azure:audit - New device object creation
>     - Mutable Elements
>       - ActorUserPrincipalName - Define expected admin users to exclude known enrollment behavior
>       - IP Address - Scope internal vs. external device enrollment sources
>       - TimeWindow - Adjust for expected hours of legitimate self-enrollment
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0087-active-directory-object-creation|Active Directory Object Creation]]
>   - [[kb/mitre/analytics/AN0230-analytic-0230|AN0230 - Adversary leverages root or sudo access to alter system banners, web content directories (e.g., /var/www/html), or login configurations (/etc/issue). File creation or overwrites...]]
>     - Log Sources
>       - auditd:SYSCALL - open/write/unlink
>       - auditd:SYSCALL - execve
>       - linux:syslog - sudo or su access prior to content change
>     - Mutable Elements
>       - TargetDirectories - Paths like /var/www/html, /etc/issue, or /etc/motd may vary across distros
>       - UserContext - Non-web-admin users modifying site content or banners should be rare
>       - TimeWindow - Defacement often happens outside normal maintenance hours
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0265-analytic-0265|AN0265 - Account attribute changes (e.g., password set, group membership, servicePrincipalName, logon hours) correlated with unusual process lineage or timing, indicating privilege escal...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4738, 4728, 4670
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TimeWindow - Time between suspicious process and account change (e.g., 5m).
>       - HighPrivilegeGroupList - Customize group list (e.g., Domain Admins, Enterprise Admins) to monitor.
>       - SubjectTargetMismatch - Flag if account modifier != modified user (potential hijack).
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0266-analytic-0266|AN0266 - Use of native tools or scripting (e.g., `usermod`, `passwd`, `groupmod`) to escalate permissions or persist access on existing users, correlated with login or process events.]]
>     - Log Sources
>       - auditd:SYSCALL - usermod, groupmod, passwd
>       - auditd:PATH - /etc/passwd or /etc/group file write
>     - Mutable Elements
>       - SudoPath - Common sudo or privilege escalation paths (e.g., `/usr/bin/passwd`).
>       - ModifiedShellList - Detect if user shell is changed to unusual one (e.g., /bin/sh -> /bin/bash).
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0267-analytic-0267|AN0267 - Modifications to user accounts via `dscl`, `pwpolicy`, or System Preferences CLI (`sysadminctl`) that alter user groups, enable root, or bypass MDM restrictions.]]
>     - Log Sources
>       - macos:unifiedlog - com.apple.accountsd, com.apple.opendirectoryd
>     - Mutable Elements
>       - ModifiedUserList - Track known non-system user UIDs or service accounts.
>       - GroupMembershipChanges - List of sensitive groups (admin, _developer, _analyticsd).
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN0268-analytic-0268|AN0268 - Modifications to SSO/SAML user attributes (e.g., `isAdmin`, `role`, MFA bypass, App assignments) often through CLI, API, or rogue IdP apps.]]
>     - Log Sources
>       - saas:okta - User Attribute Modified / Role Assignment Changed
>     - Mutable Elements
>       - RoleAssignmentBaseline - Expected user-role pairings per app or org unit.
>       - APIUsageContext - Caller identity or IP address ranges for identity admin actions.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN0270-analytic-0270|AN0270 - Role escalation (e.g., Editor → Owner) in cloud collaboration tools (Google Workspace, O365) or file sharing apps to maintain elevated access.]]
>     - Log Sources
>       - m365:unified - Admin Activity > Role Change or Sharing Change
>     - Mutable Elements
>       - SharingSensitivityLabel - Threshold for labeling sensitive document access escalation.
>       - CrossOrgChanges - Track changes made across organizational boundaries (e.g., guest users).
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN0290-analytic-0290|AN0290 - Detects suspicious configuration changes in IdP authentication flows such as enabling reversible password encryption, MFA bypass, or policy weakening. Correlates policy modifica...]]
>     - Log Sources
>       - azure:policy - UpdatePolicy
>       - m365:unified - Set-ADUser OR Set-ADAccountControl
>     - Mutable Elements
>       - PolicyBaseline - Expected authentication-related policy configurations to compare against.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN0291-analytic-0291|AN0291 - Detects unauthorized changes to IAM authentication configurations such as disabling MFA, creating backdoor access keys, or altering trust policies. Correlates identity policy up...]]
>     - Log Sources
>       - AWS:CloudTrail - UpdateLoginProfile
>       - AWS:CloudTrail - UpdateAccountPasswordPolicy
>     - Mutable Elements
>       - ApprovedAccounts - Baseline list of service accounts expected to modify IAM authentication policies.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN0334-analytic-0334|AN0334 - Correlated user account modification (reset, disable, deletion) events with anomalous process lineage (e.g., PowerShell or net.exe from an interactive session), especially outsi...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4723, 4724, 4740
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - UserContext - Account performing the operation (e.g., Domain Admins vs. local users)
>       - TimeWindow - Alert only on actions outside of maintenance windows
>       - ParentProcessName - Detect suspicious process lineage (e.g., powershell.exe launching net.exe)
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0339-analytic-0339|AN0339 - Deletion or disablement of user accounts in platforms like Okta, Salesforce, or Zoom with anomalies in admin session attributes or mass actions within short duration.]]
>     - Log Sources
>       - saas:okta - user.lifecycle.delete, user.account.lock
>     - Mutable Elements
>       - BulkActionThreshold - Trigger if multiple deletions occur within a short period
>       - SessionDeviceType - Alert on deletions initiated from unfamiliar device contexts
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN0544-analytic-0544|AN0544 - Detects conditional access policy changes, exclusion of accounts from MFA enforcement, or registration of new MFA factors by non-admin or anomalous users.]]
>     - Log Sources
>       - azure:signinlogs - Modify Conditional Access Policy
>       - m365:unified - User excluded from MFA or MFA method registered
>     - Mutable Elements
>       - PrivilegedRoles - Roles permitted to modify MFA settings in IdP; helps tune detection of unauthorized changes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0548-analytic-0548|AN0548 - Detects suspicious MFA method changes, such as registration of weaker factors (e.g., SMS), or removal of MFA requirements for specific accounts or groups.]]
>     - Log Sources
>       - saas:zoom - DisableMFA or RegisterNewFactor
>     - Mutable Elements
>       - AcceptedFactors - Configured MFA factors allowed in SaaS environment; tuned to organizational policies.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN0771-analytic-0771|AN0771 - Detection of new IAM roles or policies attached to a user/service in AWS/GCP/Azure outside normal patterns or hours, often following account compromise.]]
>     - Log Sources
>       - AWS:CloudTrail - AttachUserPolicy, CreatePolicyVersion, PutRolePolicy
>     - Mutable Elements
>       - RoleScope - IAM Role type or privilege level assigned (e.g., Admin, Billing, Viewer)
>       - UserContext - User, service account, or external federated identity context performing the action
>       - PolicyChangeTimeWindow - How quickly multiple roles or policies are added after initial access
>       - ExternalRoleOrigin - Cross-account roles from outside trusted tenant list
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN0772-analytic-0772|AN0772 - Behavioral chain of a user being granted elevated privileges or roles in Entra ID or Okta following suspicious login or account creation activity.]]
>     - Log Sources
>       - m365:audit - Add member to role, Add app role assignment
>     - Mutable Elements
>       - AdminRoleThreshold - Number of accounts allowed to hold sensitive roles like Global Admin
>       - RoleAssignmentMethod - Mechanism by which role was added (PowerShell, API, UI)
>       - GrantContext - Expected user-to-role mapping defined by org policy
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN0773-analytic-0773|AN0773 - Detection of new admin or role assignment actions within Microsoft 365/O365 environments to elevate access for persistence or lateral movement.]]
>     - Log Sources
>       - m365:unified - Add member to role, Set-Mailbox
>     - Mutable Elements
>       - OfficeRoleType - Admin role type or application role granted
>       - TimeWindow - Time between initial login and privilege change
>       - ActionOrigin - Was the role assignment local or via federated SSO account
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN0803-analytic-0803|AN0803 - Disabling mailbox or tenant-level audit logging, often using Set-MailboxAuditBypassAssociation or downgrading license tiers. Defender view: sudden absence of mailbox activity lo...]]
>     - Log Sources
>       - m365:unified - Set-MailboxAuditBypassAssociation or disabling Advanced Auditing
>     - Mutable Elements
>       - UserScope - Tune alerts for users where mailbox auditing should always remain enabled.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN0815-analytic-0815|AN0815 - Detects registration of new PTA agents, conditional access changes disabling hybrid MFA enforcement, or suspicious updates to AD FS token-signing configurations.]]
>     - Log Sources
>       - azure:signinlogs - Register PTA Agent or Modify AD FS trust
>       - m365:unified - New agent registration by non-admin user
>     - Mutable Elements
>       - PrivilegedRoles - Roles authorized to configure PTA/AD FS integrations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0854-analytic-0854|AN0854 - Adversary modifies GPO containers or files under SYSVOL using LDAP, ADSI, PowerShell (e.g., New-GPOImmediateTask) or GUI tools. This includes directory object changes (e.g., gPC...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=5136
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Security - EventCode=4704
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - ObjectDN - Focus detection on AD paths like CN=Policies,CN=System,DC=domain,DC=com.
>       - TargetFilename - Target specific files like ScheduledTasks.xml or GptTmpl.inf in SYSVOL.
>       - TimeWindow - Correlate GPO object change and SYSVOL file modification within N seconds.
>       - UserContext - Alert on unexpected modification by non-admins or uncommon accounts.
>       - CommandLine - Flag usage of GPO manipulation tools like Set-GPRegistryValue, New-GPOImmediateTask.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>   - [[kb/mitre/analytics/AN0865-analytic-0865|AN0865 - Detects unauthorized additions of users or machine accounts to privileged local or domain groups (e.g., Administrators, Remote Desktop Users).]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4728, 4729, 4732, 4733, 4756, 4757
>     - Mutable Elements
>       - TargetGroup - Set to detect high-privileged groups like 'Administrators', 'Domain Admins', or 'Remote Desktop Users'
>       - TimeWindow - Restrict detections to business hours or approved maintenance windows
>       - UserContext - Filter out known automated processes or provisioning systems
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN0866-analytic-0866|AN0866 - Detects unexpected use of usermod, gpasswd, or direct modification of /etc/group to elevate user group membership.]]
>     - Log Sources
>       - auditd:SYSCALL - SYSCALL for usermod or /etc/group file modification
>     - Mutable Elements
>       - GroupName - Focus on 'sudo', 'wheel', or custom high-privilege groups
>       - UserContext - Account that initiated the change (e.g., service account or unrecognized user)
>       - TimeWindow - Detect elevation outside change windows
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN0867-analytic-0867|AN0867 - Detects use of `dseditgroup` or `dscl` to add users to privileged macOS groups (e.g., admin).]]
>     - Log Sources
>       - macos:unifiedlog - Process execution or directory service changes
>     - Mutable Elements
>       - GroupName - Focus on 'admin' or 'com.apple.access_ssh'
>       - UserContext - Detect unknown or transient users making group changes
>       - TimeWindow - Detect group modifications at suspicious times
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN0892-analytic-0892|AN0892 - Changes to security configurations such as disabling MFA requirements, reducing session token lifetimes, or turning off risk-based policies. Correlate admin logins with sudden p...]]
>     - Log Sources
>       - azure:policy - DisableMfaPolicy or change to ConditionalAccess rules
>     - Mutable Elements
>       - PolicyList - Adjust for the critical identity provider security policies to monitor.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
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
>   - [[kb/mitre/analytics/AN0900-analytic-0900|AN0900 - Adversaries use cloud API, CLI, or console to create IAM users or roles. Initial CreateUser is followed by policy/role attachment. Detection monitors temporal chains involving I...]]
>     - Log Sources
>       - AWS:CloudTrail - CreateUser
>       - AWS:CloudTrail - AttachUserPolicy
>     - Mutable Elements
>       - Region - Alert when creation happens in unexpected regions
>       - TimeWindow - Chain CreateUser → AttachPolicy → AccessKey within short timeframe
>       - UserAgent - Monitor API calls from non-console or automation tools
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0014-user-account-creation|User Account Creation]]
>   - [[kb/mitre/analytics/AN0978-analytic-0978|AN0978 - Monitor for unexpected privilege elevation operations via SAML assertion manipulation, role injection, or changes to identity mappings that result in access escalation.]]
>     - Log Sources
>       - azure:signinlogs - unusual role assumption or elevation path
>     - Mutable Elements
>       - AuthorizedRoleMappings - Roles or groups that should never be assumed outside designated paths
>       - TimeWindow - Time between assertion issuance and critical privilege use
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN0979-analytic-0979|AN0979 - Detect sudden privilege escalations such as IAM role changes, user-assigned privilege boundaries, or elevation via assumed roles beyond normal behavior.]]
>     - Log Sources
>       - AWS:CloudTrail - role privilege expansion detected
>       - AWS:CloudTrail - cross-account or unexpected assume role
>     - Mutable Elements
>       - PermittedRoleTransitions - Define valid transitions between IAM roles
>       - CrossAccountBoundary - Should flag if assumption crosses trust boundary
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>   - [[kb/mitre/analytics/AN1051-analytic-1051|AN1051 - Detection of anomalous or unauthorized mailbox delegation activity (e.g., Add-MailboxPermission, Default/Anonymous mailbox permissions, Gmail delegation setup).]]
>     - Log Sources
>       - m365:unified - Add-MailboxPermission, UpdateFolderPermissions
>     - Mutable Elements
>       - DelegatePermissionLevel - Threshold for unexpected delegate roles such as FullAccess or SendAs.
>       - FolderTargetScope - Mailbox folder targeted by delegation (Inbox, Root, Calendar, etc.).
>       - DelegatorToDelegatePairing - Pairings of delegate and delegator users that are expected.
>       - MailflowAnomalyThreshold - Spike in outbound mail after delegate addition, used to catch phishing or mass exfil.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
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
>   - [[kb/mitre/analytics/AN1117-analytic-1117|AN1117 - Startup-based persistence mechanisms within Microsoft Office Suite like template macros and home page redirects being configured through internal automation or client-side setti...]]
>     - Log Sources
>       - m365:unified - Set-Mailbox, Set-InboxRule, Set-MailboxFolderPermission
>       - m365:mailboxaudit - Outlook rule creation or custom form deployment
>     - Mutable Elements
>       - RuleAction - Identify rule actions that execute scripts, forward emails externally, or start external content
>       - MailboxTarget - Focus on users with sensitive roles or shared mailboxes
>       - TimeWindow - Detect persistence artifacts created shortly after credential access or login from an unusual location
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1259-analytic-1259|AN1259 - Adversary modifies Active Directory domain trust settings via `netdom`, `nltest`, or PowerShell to add new domain trust or alter federation. Modifications occur in AD object att...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=5136
>       - WinEventLog:Security - EventCode=4704
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - ObjectType - Focus on `trustedDomain` or `foreignSecurityPrincipal` AD objects in trust containers.
>       - AttributeModified - Monitor attributes like `trustPartner`, `trustDirection`, `trustType`, `msDS-TrustForestTrustInfo`.
>       - TimeWindow - Correlate trust creation with unusual logon events or certificate modifications.
>       - UserContext - Flag rare accounts or non-standard admin users performing trust changes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>   - [[kb/mitre/analytics/AN1469-analytic-1469|AN1469 - Addition of credentials (keys, app passwords, x.509 certs) to existing cloud accounts, service principals, or OAuth apps via portal or API by non-standard identities or IP ranges.]]
>     - Log Sources
>       - azure:audit - Add service principal credentials, app password added, app role assignment
>     - Mutable Elements
>       - MFABypassMechanism - App password or legacy auth activity bypassing MFA policies.
>       - SourceIPAllowlist - Expected IPs allowed to perform admin identity operations.
>       - ApplicationCredentialType - Track types like `client_secret`, `certificate`, `password`, `federated`.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN1470-analytic-1470|AN1470 - Cloud API usage to create/import SSH keys or generate new access keys (CreateAccessKey, ImportKeyPair, CreateLoginProfile) from non-console access or unusual principals.]]
>     - Log Sources
>       - AWS:CloudTrail - CreateAccessKey, ImportKeyPair, CreateLoginProfile, CreateKeyPair
>       - gcp:audit - iam.serviceAccounts.keys.create, os-login.sshPublicKeys.add
>     - Mutable Elements
>       - CallerIdentityContext - Track root, federated identities, and STS tokens separately.
>       - NewCredentialUsageWindow - Time between key creation and first use (default: 5 min).
>       - IAMRoleBaseline - Expected services/accounts allowed to create keys.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0087-active-directory-object-creation|Active Directory Object Creation]]
>   - [[kb/mitre/analytics/AN1471-analytic-1471|AN1471 - Credential-related configuration changes in productivity apps, such as API key creation in Google Workspace, app tokens in Slack, or user-level OAuth credentials in M365.]]
>     - Log Sources
>       - gcp:audit - API Key Created, OAuth Client Registered
>       - m365:unified - Set-Mailbox, Set-AppPassword, Add-MailboxPermission
>     - Mutable Elements
>       - OAuthClientRedirectURIBaseline - Detect suspicious redirect URI mismatches in new clients.
>       - TokenScopeSensitivity - Highlight credentials granting excessive read/write org-wide.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>   - [[kb/mitre/analytics/AN1579-analytic-1579|AN1579 - Detects assignment of high-privilege roles to user or service accounts via Kubernetes RoleBinding or ClusterRoleBinding objects, especially outside of CI/CD automation or from u...]]
>     - Log Sources
>       - kubernetes:audit - create or update events for RoleBinding or ClusterRoleBinding objects
>     - Mutable Elements
>       - UserAgent - Filter expected sources of automated role assignment (e.g., CI/CD tooling)
>       - RoleName - Scope to privileged roles like cluster-admin, edit, admin
>       - TimeWindow - Detect after-hours or irregular-time assignments
>       - UserContext - Define known service accounts and privileged operators to reduce noise
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>   - [[kb/mitre/analytics/AN1608-analytic-1608|AN1608 - Account creation via cloud service APIs or CLI, often associated with key generation. Monitored via CloudTrail or equivalent audit logs.]]
>     - Log Sources
>       - AWS:CloudTrail - CreateUser
>       - AWS:CloudTrail - AttachUserPolicy
>     - Mutable Elements
>       - Region - Alert on account creation outside expected geographies
>       - ServiceScope - Filter on creation of users scoped to sensitive services
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0014-user-account-creation|User Account Creation]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - azure:audit - Operation IN ("Add device", "Add registered users to device", "Add registered owner to device")
> - linux:syslog - sudo or su access prior to content change
> - WinEventLog:Security - EventCode=4738, 4728, 4670
> - auditd:SYSCALL - usermod, groupmod, passwd
> - macos:unifiedlog - com.apple.accountsd, com.apple.opendirectoryd
> - saas:okta - User Attribute Modified / Role Assignment Changed
> - m365:unified - Admin Activity > Role Change or Sharing Change
> - gcp:audit - Admin Activity > Role Change or Sharing Change
> - m365:unified - Set-ADUser OR Set-ADAccountControl
> - AWS:CloudTrail - UpdateLoginProfile
> - WinEventLog:Security - EventCode=4723, 4724, 4740
> - saas:okta - user.lifecycle.delete, user.account.lock
> - m365:unified - User excluded from MFA or MFA method registered
> - saas:zoom - DisableMFA or RegisterNewFactor
> - AWS:CloudTrail - AttachUserPolicy, CreatePolicyVersion, PutRolePolicy
> - gcp:audit - google.iam.admin.v1.RoleAssignment
> - m365:audit - Add member to role, Add app role assignment
> - Okta:SystemLog - user.account.privilege.grant
> - m365:unified - Add member to role, Set-Mailbox
> - m365:unified - Set-MailboxAuditBypassAssociation or disabling Advanced Auditing
> - m365:unified - New agent registration by non-admin user
> - WinEventLog:Security - EventCode=4704
> - WinEventLog:Security - EventCode=4728, 4729, 4732, 4733, 4756, 4757
> - auditd:SYSCALL - SYSCALL for usermod or /etc/group file modification
> - macos:unifiedlog - Process execution or directory service changes
> - azure:policy - DisableMfaPolicy or change to ConditionalAccess rules
> - azure:audit - Add member to role
> - AWS:CloudTrail - AttachUserPolicy
> - AWS:CloudTrail - CreateAccessKey
> - azure:signinlogs - unusual role assumption or elevation path
> - saas:okta - admin role granted outside approved workflows
> - AWS:CloudTrail - role privilege expansion detected
> - m365:unified - Add-MailboxPermission, UpdateFolderPermissions
> - gcp:audit - Set Gmail Delegation
> - auditd:SYSCALL - usermod, or account rename system calls
> - azure:audit - Rename user
> - m365:unified - Set-Mailbox, Set-InboxRule, Set-MailboxFolderPermission
> - azure:audit - Add service principal credentials, app password added, app role assignment
> - gcp:audit - iam.serviceAccounts.keys.create, os-login.sshPublicKeys.add
> - gcp:audit - API Key Created, OAuth Client Registered
> - kubernetes:audit - create or update events for RoleBinding or ClusterRoleBinding objects
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0010
