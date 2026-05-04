---
aliases:
  - "Cloud Service Modification"
  - "DC0069"
canonical_id: "mitre:data_component:DC0069"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0069"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0069"
generated: true
generated_at: "2026-05-04T08:12:46.337127+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0069-cloud-service-modification.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.274Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0069"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "CreateFunction"
    name: "AWS:CloudTrail"
  -
    channel: "Creation of Power Automate flow triggered by OneDrive or Exchange event"
    name: "m365:unified"
  -
    channel: "PutUserPolicy, PutGroupPolicy, PutRolePolicy, CreatePolicyVersion"
    name: "AWS:CloudTrail"
  -
    channel: "Condition block updated in IAM policy (e.g., aws:SourceIp, aws:RequestedRegion)"
    name: "AWS:CloudTrail"
  -
    channel: "operationName: Write, Access Review, RoleAssignment"
    name: "azure:activity"
  -
    channel: "UpdatePolicy"
    name: "azure:policy"
  -
    channel: "UpdateAccountPasswordPolicy"
    name: "AWS:CloudTrail"
  -
    channel: "PutIdentityPolicy"
    name: "AWS:CloudTrail"
  -
    channel: "LeaveOrganization: API calls severing accounts from AWS Organizations"
    name: "AWS:CloudTrail"
  -
    channel: "CreateAccount: API calls creating new accounts in AWS Organizations"
    name: "AWS:CloudTrail"
  -
    channel: "Tenant subscription transfers or new management group creation"
    name: "azure:audit"
  -
    channel: "UpdateIdentityPolicy or DisableMFA"
    name: "AWS:CloudTrail"
  -
    channel: "SendMessage"
    name: "m365:unified"
  -
    channel: "UpdateSink request modifying log export destinations"
    name: "gcp:config"
  -
    channel: "DisableAuditLogs or ConditionalAccess logging changes"
    name: "azure:policy"
  -
    channel: "UpdateFederationSettings or RegisterHybridConnector"
    name: "AWS:CloudTrail"
  -
    channel: "CreateTrafficMirrorSession / ModifyTrafficMirrorTarget"
    name: "AWS:CloudTrail"
  -
    channel: "Microsoft.Network/networkWatchers/flowLogSettings/write"
    name: "azure:activity"
  -
    channel: "compute.packetMirroring.insert"
    name: "gcp:audit"
  -
    channel: "CreateFunction / UpdateFunctionConfiguration: Function creation, role assignment, or configuration change events"
    name: "AWS:CloudTrail"
  -
    channel: "AddFlow / UpdateFlow: New automation or workflow creation events"
    name: "m365:unified"
  -
    channel: "Create / Update: Deployment of scripts with event-driven triggers"
    name: "saas:appsscript"
  -
    channel: "Exported file or accessed admin API"
    name: "saas:slack"
  -
    channel: "RequestServiceQuotaIncrease"
    name: "AWS:CloudTrail"
  -
    channel: "MICROSOFT.AUTHORIZATION/POLICIES/WRITE"
    name: "azure:activity"
  -
    channel: "projects.updateQuota or orgPolicies.updatePolicy"
    name: "gcp:audit"
  -
    channel: "Delete* / Stop*: DeleteAlarms, StopLogging, or DisableMonitoring API calls"
    name: "AWS:CloudTrail"
  -
    channel: "Use of temporary credentials issued from IMDS access"
    name: "AWS:CloudTrail"
  -
    channel: "Workflow triggered via pull_request_target from forked repo"
    name: "saas:github"
  -
    channel: "Consent to application: OAuth application consent granted to service principal"
    name: "azure:audit"
  -
    channel: "New or modified third-party application integrations with elevated permissions"
    name: "saas:integration"
mitre_mitigations: []
mitre_modified: "2025-11-12T22:03:39.105Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--e52d89f9-1710-4708-88a5-cbef77c4cd5e"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0069"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0027"
  - "mitre:analytic:AN0028"
  - "mitre:analytic:AN0087"
  - "mitre:analytic:AN0215"
  - "mitre:analytic:AN0290"
  - "mitre:analytic:AN0291"
  - "mitre:analytic:AN0417"
  - "mitre:analytic:AN0442"
  - "mitre:analytic:AN0545"
  - "mitre:analytic:AN0746"
  - "mitre:analytic:AN0801"
  - "mitre:analytic:AN0802"
  - "mitre:analytic:AN0816"
  - "mitre:analytic:AN0878"
  - "mitre:analytic:AN1053"
  - "mitre:analytic:AN1054"
  - "mitre:analytic:AN1055"
  - "mitre:analytic:AN1162"
  - "mitre:analytic:AN1356"
  - "mitre:analytic:AN1372"
  - "mitre:analytic:AN1424"
  - "mitre:analytic:AN1473"
  - "mitre:analytic:AN1487"
  - "mitre:analytic:AN1488"
  - "mitre:data_component:DC0069"
related_mitre_ids:
  - "DC0069"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T08:12:44.163959+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0069"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Cloud Service Modification"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.0"
ws_path: "ws/mitre/data-components/DC0069-cloud-service-modification.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Cloud service modification refers to changes made to the configuration, settings, or data of a cloud service. These modifications can include administrative changes such as enabling or disabling features, altering permissions, or deleting critical components. Monitoring these changes is critical to detect potential misconfigurations or malicious activity. Examples: 
>
> - AWS Cloud Service Modifications: A user disables AWS CloudTrail logging (StopLogging) or deletes a CloudWatch configuration rule (DeleteConfigRule).
> - Azure Cloud Service Modifications: Changes to Azure Role-Based Access Control (RBAC) roles, such as adding a new Contributor role to a sensitive resource.
> - Google Cloud Service Modifications: Deletion of a Google Cloud Storage bucket or disabling a Google Cloud Function.
> - Office 365 Cloud Service Modifications: Altering mailbox permissions or disabling auditing in Microsoft 365.

![[ws/mitre/data-components/DC0069-cloud-service-modification]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0027-analytic-0027|AN0027 - Monitors cloud function creation triggered by specific audit log events (e.g., IAM changes, object creation), followed by anomalous behavior from new service accounts.]]
>     - Log Sources
>       - AWS:CloudTrail - CreateFunction
>       - AWS:CloudTrail - InvokeFunction
>     - Mutable Elements
>       - TriggerEventType - Specific cloud event (e.g., PutObject, CreateRole) that causes function invocation
>       - ServiceAccountRole - Expected permissions for roles used in function execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN0028-analytic-0028|AN0028 - Correlates Power Automate or similar logic app workflows triggered by SaaS file uploads or email rules with data forwarding or anomalous access patterns.]]
>     - Log Sources
>       - m365:unified - Creation of Power Automate flow triggered by OneDrive or Exchange event
>       - m365:unified - Automated forwarding or file sync initiated by a logic app
>     - Mutable Elements
>       - TriggerCondition - Event types that initiate SaaS automation (e.g., file add, new email)
>       - AppIdentityScope - Scopes/permissions granted to automation app accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN0087-analytic-0087|AN0087 - Detects modifications to IAM conditions or policies that alter authentication behavior, such as adding permissive trusted IPs, removing MFA requirements, or changing regional ac...]]
>     - Log Sources
>       - AWS:CloudTrail - PutUserPolicy, PutGroupPolicy, PutRolePolicy, CreatePolicyVersion
>     - Mutable Elements
>       - MonitoredIAMConditions - Specific condition keys (SourceIp, RequestedRegion, MFAAuthenticated) tuned per environment.
>       - TimeWindow - Correlates policy modification with follow-on logins from newly permitted sources.
>       - PrivilegedAccounts - List of administrative accounts to prioritize when monitoring for conditional access changes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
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
>   - [[kb/mitre/analytics/AN0442-analytic-0442|AN0442 - Monitor for unauthorized or unusual modifications to cloud resource hierarchies such as AWS Organizations or Azure Management Groups. Defenders may observe anomalous calls to AP...]]
>     - Log Sources
>       - AWS:CloudTrail - LeaveOrganization: API calls severing accounts from AWS Organizations
>     - Mutable Elements
>       - TimeWindow - Threshold for correlating role elevation with hierarchy modification events.
>       - PrivilegedRoleList - List of high-privilege roles (e.g., Global Administrator, OrganizationAccountAccessRole) used to monitor sensitive modifications.
>       - SubscriptionTransferPatterns - Patterns of subscription changes that may indicate hijacking or unauthorized tenant transfers.
>     - Data Components
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN0545-analytic-0545|AN0545 - Detects API calls to cloud secrets/MFA configurations where MFA enforcement policies are disabled or bypassed.]]
>     - Log Sources
>       - AWS:CloudTrail - UpdateIdentityPolicy or DisableMFA
>     - Mutable Elements
>       - MonitoredServices - Specific cloud services or IAM policies relevant to MFA enforcement.
>     - Data Components
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN0746-analytic-0746|AN0746 - Abuse of cloud messaging platforms to send mass spam or consume quota-based resources.]]
>     - Log Sources
>       - m365:unified - SendMessage
>       - saas:application - High-volume API calls or traffic via messaging or webhook service
>     - Mutable Elements
>       - MessageRateThreshold - Max allowable outbound message rate per user/account
>       - APIKeyList - Known authorized API clients for messaging usage
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN0801-analytic-0801|AN0801 - Cloud API events where logging services are stopped, deleted, or modified in a way that disables audit visibility. Defender view: unauthorized StopLogging, DeleteTrail, or Updat...]]
>     - Log Sources
>       - AWS:CloudTrail - Stop logging for an existing CloudTrail
>       - gcp:config - UpdateSink request modifying log export destinations
>     - Mutable Elements
>       - AdminRoles - Define which roles are authorized to stop or modify logging.
>       - RegionScope - Adjust monitoring to ensure multi-region logging tampering is caught.
>     - Data Components
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>       - [[kb/mitre/data-components/DC0090-cloud-service-disable|Cloud Service Disable]]
>   - [[kb/mitre/analytics/AN0802-analytic-0802|AN0802 - Disabling or modifying sign-in or audit log collection for user activities. Defender view: policy or configuration updates removing logging coverage for critical accounts.]]
>     - Log Sources
>       - azure:policy - DisableAuditLogs or ConditionalAccess logging changes
>     - Mutable Elements
>       - CriticalAccounts - Tune to prioritize logging changes that affect administrative or high-value accounts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN0816-analytic-0816|AN0816 - Detects API calls registering or updating hybrid identity connectors, modification of cloud-to-on-premises federation trust, and unusual token issuance logs.]]
>     - Log Sources
>       - AWS:CloudTrail - UpdateFederationSettings or RegisterHybridConnector
>     - Mutable Elements
>       - MonitoredFederations - Federation trusts and connectors relevant to hybrid identity setup.
>     - Data Components
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN0878-analytic-0878|AN0878 - Detects creation of traffic mirroring sessions (e.g., AWS VPC Traffic Mirroring, Azure vTAP) that redirect traffic from critical assets to other virtual instances, often followe...]]
>     - Log Sources
>       - AWS:CloudTrail - CreateTrafficMirrorSession / ModifyTrafficMirrorTarget
>     - Mutable Elements
>       - MirrorSourceList - Identify VMs or containers where mirror sessions are abnormal or unexpected.
>       - TargetIAMRole - Monitor whether mirror target roles match administrative expectations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN1053-analytic-1053|AN1053 - Correlate creation or modification of serverless functions (e.g., AWS Lambda, GCP Cloud Functions, Azure Functions) with anomalous IAM role assignments or permissions escalation...]]
>     - Log Sources
>       - AWS:CloudTrail - CreateFunction / UpdateFunctionConfiguration: Function creation, role assignment, or configuration change events
>       - AWS:CloudTrail - InvokeFunction: Unexpected or repeated invocation of functions not tied to known workflows
>     - Mutable Elements
>       - RoleScope - Which IAM roles or privileges are considered sensitive when applied to functions
>       - AllowedFunctions - Known baseline list of approved serverless functions to reduce false positives
>       - TimeWindow - Temporal threshold for correlating function creation with anomalous execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN1054-analytic-1054|AN1054 - Monitor for creation of new Power Automate flows or equivalent automation scripts that trigger on user or file events. Detect anomalous actions performed by these automations, s...]]
>     - Log Sources
>       - m365:unified - AddFlow / UpdateFlow: New automation or workflow creation events
>       - m365:exchange - New-InboxRule: Automation that triggers abnormal forwarding or external link generation
>     - Mutable Elements
>       - UserContext - Business units or users where automation creation is expected (developers, admins)
>       - FlowActions - Specific automation actions (email forwarding, file sharing) that should be considered suspicious
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN1055-analytic-1055|AN1055 - Track creation or update of SaaS automation scripts (e.g., Google Workspace Apps Script). Detect when these scripts are bound to user events such as file opens or account modifi...]]
>     - Log Sources
>       - saas:appsscript - Create / Update: Deployment of scripts with event-driven triggers
>       - saas:googledrive - FileOpen / FileAccess: Event-driven script triggering on user file actions
>     - Mutable Elements
>       - ScriptScope - Which SaaS apps or APIs can be legitimately automated in the environment
>       - TriggerTypes - Event-driven triggers (e.g., on file open, on user creation) considered suspicious
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN1162-analytic-1162|AN1162 - Abuse of SaaS platforms such as Confluence, GitHub, SharePoint Online, or Slack to access excessive internal documentation or export source code/data. Includes use of tokens or...]]
>     - Log Sources
>       - saas:confluence - access.content
>       - saas:slack - Exported file or accessed admin API
>     - Mutable Elements
>       - APIUsageThreshold - Number of API calls or files accessed before triggering detection.
>       - KnownSafeIPs - Whitelist of internal IPs/users that may be excluded from detection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN1356-analytic-1356|AN1356 - Defenders should monitor for anomalous or unauthorized changes to cloud compute configurations that alter quotas, tenant-wide policies, subscription associations, or allowed dep...]]
>     - Log Sources
>       - AWS:CloudTrail - RequestServiceQuotaIncrease
>     - Mutable Elements
>       - UserContext - Identity performing the quota or configuration change; tuned to filter known admins or automation accounts.
>       - TimeWindow - Correlation period for configuration change followed by resource creation; tuned to environment norms.
>       - ChangeType - Type of configuration being modified (quota, policy, region); tuned to organization-specific risk thresholds.
>       - GeoLocation - Region where the configuration change originates; tuned to enterprise’s expected operational geography.
>     - Data Components
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN1372-analytic-1372|AN1372 - Correlates control-plane API actions disabling cloud-native monitoring or sensor agents (CloudTrail, GuardDuty, Security Hub, Defender, monitoring agents), role abuse preceding...]]
>     - Log Sources
>       - AWS:CloudTrail - Delete* / Stop*: DeleteAlarms, StopLogging, or DisableMonitoring API calls
>     - Mutable Elements
>       - APIActions - Customizable list of cloud provider API calls related to monitoring/alerting disablement.
>       - UserContext - Distinguishes adversary actions from authorized DevOps/CloudOps activities.
>     - Data Components
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN1424-analytic-1424|AN1424 - Token retrieval from instance metadata endpoints such as AWS IMDS or Azure IMDS, followed by API usage using the obtained token from non-standard applications.]]
>     - Log Sources
>       - AWS:CloudTrail - GetInstanceIdentityDocument or IMDSv2 token requests
>       - AWS:CloudTrail - Use of temporary credentials issued from IMDS access
>     - Mutable Elements
>       - UserAgent - May need tuning for known automation tools versus unexpected curl usage
>       - TimeWindow - Correlate retrieval and use of token within expected timeout window
>     - Data Components
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>       - [[kb/mitre/data-components/DC0083-cloud-service-enumeration|Cloud Service Enumeration]]
>   - [[kb/mitre/analytics/AN1473-analytic-1473|AN1473 - Detects anomalous CI/CD workflow execution originating from forked repositories, with pull request (PR) metadata or commit messages containing suspicious patterns (e.g., encoded...]]
>     - Log Sources
>       - saas:github - Workflow triggered via pull_request_target from forked repo
>       - saas:github - CI/CD secret accessed or exported
>       - saas:github - Artifact generated includes base64/encoded exfil payload or URL
>       - saas:RepoEvents - New file added or modified in PR targeting CI/CD or build config (e.g., `gitlab-ci.yml`, `build.gradle`, `pom.xml`, `.github/workflows/*.yml`)
>       - saas:PRMetadata - Commit message or branch name contains encoded strings or payload indicators
>     - Mutable Elements
>       - TimeWindow - Time delta between PR creation and workflow execution to flag rapid attempts
>       - UserContext - Forked or external user accounts triggering workflows; may differ across orgs
>       - TriggerTypeAllowlist - CI trigger types (e.g., `pull_request_target`) that should or shouldn't be used for forks
>       - ArtifactEntropyThreshold - Entropy threshold for detecting encoded payloads in artifacts
>       - SecretAccessRateThreshold - Rate of secret access in a single workflow run that might indicate abuse
>     - Data Components
>       - [[kb/mitre/data-components/DC0025-cloud-storage-access|Cloud Storage Access]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>       - [[kb/mitre/data-components/DC0070-cloud-service-metadata|Cloud Service Metadata]]
>   - [[kb/mitre/analytics/AN1487-analytic-1487|AN1487 - Detects suspicious OAuth application integrations within Office 365 or Google Workspace environments, such as new app registrations, unexpected consent grants, or privilege assi...]]
>     - Log Sources
>       - m365:unified - Add app role assignment grant to user: Consent to application by privileged or unexpected accounts
>       - azure:audit - Consent to application: OAuth application consent granted to service principal
>     - Mutable Elements
>       - PrivilegedUserList - Defines which accounts are authorized to consent or register applications; deviations indicate possible adversary persistence.
>       - ApplicationScopeThreshold - Defines which OAuth scopes are considered risky (e.g., Mail.ReadWrite, Files.ReadWrite.All).
>     - Data Components
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]
>   - [[kb/mitre/analytics/AN1488-analytic-1488|AN1488 - Detects anomalous SaaS application integration activity across environments such as Slack, Salesforce, or other enterprise SaaS services. Focus is on unauthorized app additions,...]]
>     - Log Sources
>       - saas:integration - New or modified third-party application integrations with elevated permissions
>       - saas:audit - Application added or consent granted: Integration persisting after original user disabled
>     - Mutable Elements
>       - AppWhitelist - Defines approved SaaS integrations for the enterprise; deviations indicate suspicious persistence.
>       - ConsentDelegationPolicy - Threshold for which users can self-consent integrations; lowering this may reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0069-cloud-service-modification|Cloud Service Modification]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - AWS:CloudTrail - CreateFunction
> - m365:unified - Creation of Power Automate flow triggered by OneDrive or Exchange event
> - AWS:CloudTrail - PutUserPolicy, PutGroupPolicy, PutRolePolicy, CreatePolicyVersion
> - AWS:CloudTrail - Condition block updated in IAM policy (e.g., aws:SourceIp, aws:RequestedRegion)
> - azure:activity - operationName: Write, Access Review, RoleAssignment
> - azure:policy - UpdatePolicy
> - AWS:CloudTrail - UpdateAccountPasswordPolicy
> - AWS:CloudTrail - PutIdentityPolicy
> - AWS:CloudTrail - LeaveOrganization: API calls severing accounts from AWS Organizations
> - AWS:CloudTrail - CreateAccount: API calls creating new accounts in AWS Organizations
> - azure:audit - Tenant subscription transfers or new management group creation
> - AWS:CloudTrail - UpdateIdentityPolicy or DisableMFA
> - m365:unified - SendMessage
> - gcp:config - UpdateSink request modifying log export destinations
> - azure:policy - DisableAuditLogs or ConditionalAccess logging changes
> - AWS:CloudTrail - UpdateFederationSettings or RegisterHybridConnector
> - AWS:CloudTrail - CreateTrafficMirrorSession / ModifyTrafficMirrorTarget
> - azure:activity - Microsoft.Network/networkWatchers/flowLogSettings/write
> - gcp:audit - compute.packetMirroring.insert
> - AWS:CloudTrail - CreateFunction / UpdateFunctionConfiguration: Function creation, role assignment, or configuration change events
> - m365:unified - AddFlow / UpdateFlow: New automation or workflow creation events
> - saas:appsscript - Create / Update: Deployment of scripts with event-driven triggers
> - saas:slack - Exported file or accessed admin API
> - AWS:CloudTrail - RequestServiceQuotaIncrease
> - azure:activity - MICROSOFT.AUTHORIZATION/POLICIES/WRITE
> - gcp:audit - projects.updateQuota or orgPolicies.updatePolicy
> - AWS:CloudTrail - Delete* / Stop*: DeleteAlarms, StopLogging, or DisableMonitoring API calls
> - AWS:CloudTrail - Use of temporary credentials issued from IMDS access
> - saas:github - Workflow triggered via pull_request_target from forked repo
> - azure:audit - Consent to application: OAuth application consent granted to service principal
> - saas:integration - New or modified third-party application integrations with elevated permissions
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0069
