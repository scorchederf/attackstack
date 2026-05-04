---
aliases:
  - "Application Log Content"
  - "DC0038"
canonical_id: "mitre:data_component:DC0038"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0038"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0038"
generated: true
generated_at: "2026-05-04T08:12:46.337127+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0038-application-log-content.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.272Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0038"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "Default IME active or bound to <pkg> (InputMethodManager reports imeId=<pkg>)"
    name: "android:logcat"
  -
    channel: "Default IME changed/active: imeId=<pkg>, onStartInput/onFinishInput high frequency. TYPE_APPLICATION_OVERLAY|addView .* showing on top of package <otherPkg>"
    name: "android:logcat"
  -
    channel: "Default IME active imeId=<pkg>; frequent onStartInput/commitText calls"
    name: "android:logcat"
  -
    channel: "addView TYPE_APPLICATION_OVERLAY|TYPE_APPLICATION_ATTACHED_DIALOG shown over <target_pkg>"
    name: "android:logcat"
  -
    channel: "Secure/Global reads of device_policy_manager, accessibility_enabled, default_vpn, always_on_vpn"
    name: "android:logcat"
  -
    channel: "Task switch from browser/custom tab to handler immediately after OAuth return"
    name: "android:logcat"
  -
    channel: "ACTION_OPEN_DOCUMENT_TREE / ACTION_OPEN_DOCUMENT invoked without user gesture or repeatedly in background"
    name: "android:logcat"
  -
    channel: "None"
    name: "Application Log"
  -
    channel: "smtpd$.*$: .*from=[.*@internaldomain.com](mailto:.*@internaldomain.com) to=[.*@internaldomain.com](mailto:.*@internaldomain.com)"
    name: "Application:Mail"
  -
    channel: "Inbound messages with anomalous headers, spoofed SPF/DKIM failures"
    name: "Application:Mail"
  -
    channel: "Inbound emails containing hyperlinks from suspicious sources"
    name: "Application:Mail"
  -
    channel: "Inbound email attachments logged from MTAs with suspicious metadata"
    name: "Application:Mail"
  -
    channel: "Mismatch between authenticated username and From header in email"
    name: "Application:Mail"
  -
    channel: "High-frequency inbound mail activity to a specific recipient address"
    name: "Application:Mail"
  -
    channel: "Docker/Kubernetes API access from external sources"
    name: "ApplicationLog:API"
  -
    channel: "Outbound or inbound calls to high-risk or blocklisted numbers"
    name: "ApplicationLog:CallRecords"
  -
    channel: "DeviceRegistration events"
    name: "ApplicationLog:EntraIDPortal"
  -
    channel: "IIS W3C logs in C:\\inetpub\\logs\\LogFiles\\W3SVC* (spikes in 5xx, RCE/SQLi/path traversal/JNDI patterns)"
    name: "ApplicationLog:IIS"
  -
    channel: "Kubernetes NGINX/Envoy ingress controller logs with anomalous payloads and 5xx spikes"
    name: "ApplicationLog:Ingress"
  -
    channel: "Enrollment events (e.g., MDMDeviceRegistration)"
    name: "ApplicationLog:Intune/MDM Logs"
  -
    channel: "Unexpected additions of sieve rules or filtering directives"
    name: "ApplicationLog:MailServer"
  -
    channel: "Outlook client-level rule creation actions not consistent with normal user activity"
    name: "ApplicationLog:Outlook"
  -
    channel: "/var/log/httpd/access_log, /var/log/apache2/access.log, /var/log/nginx/access.log with exploit indicators and burst errors"
    name: "ApplicationLog:WebServer"
  -
    channel: "SendEmail"
    name: "AWS:CloudTrail"
  -
    channel: "InvokeModel"
    name: "AWS:CloudTrail"
  -
    channel: "InvokeFunction: Unexpected or repeated invocation of functions not tied to known workflows"
    name: "AWS:CloudTrail"
  -
    channel: "CreateUser|AttachRolePolicy|CreateAccessKey|UpdateAssumeRolePolicy|CreateLoginProfile"
    name: "AWS:CloudTrail"
  -
    channel: "StopLogging, DeleteTrail, UpdateTrail: API calls that disable or modify logging services"
    name: "AWS:CloudTrail"
  -
    channel: "Repeated crash pattern within container or instance logs"
    name: "AWS:CloudWatch"
  -
    channel: "Elevated 5xx response rates in application logs or gateway layer"
    name: "AWS:CloudWatch"
  -
    channel: "Add role assignment / ElevateAccess / Create service principal"
    name: "azure:activity"
  -
    channel: "App registrations or consent grants by abnormal users or at unusual times"
    name: "azure:audit"
  -
    channel: "ConsentGrant: Suspicious consent grants to non-approved or unknown applications"
    name: "azure:signinlogs"
  -
    channel: "Modify Conditional Access Policy"
    name: "azure:signinlogs"
  -
    channel: "Register PTA Agent or Modify AD FS trust"
    name: "azure:signinlogs"
  -
    channel: "Resource access initiated using application credentials, not user accounts"
    name: "azure:signinlogs"
  -
    channel: "container_create,container_start"
    name: "docker:daemon"
  -
    channel: "Container exited with non-zero code repeatedly in short period"
    name: "docker:events"
  -
    channel: "execution of cloud CLI tool (e.g., aws, az) inside container"
    name: "docker:runtime"
  -
    channel: "ThreatDetected, QuarantineLog"
    name: "EDR:detection"
  -
    channel: "ThreatLog"
    name: "EDR:detection"
  -
    channel: "/var/log/esxupdate.log contains VIB installed with `--force` or `--no-sig-check` and non-standard acceptance levels"
    name: "esxi:esxupdate"
  -
    channel: "/var/log/hostd.log anomalies (faults, crashes, restarts) around inbound connections"
    name: "esxi:hostd"
  -
    channel: "Keywords: 'Backtrace','Signal 11','PANIC','hostd restarted','assert' or 'Service terminated unexpectedly' in /var/log/hostd.log, /var/log/vmkernel.log, /var/log/syslog.log."
    name: "esxi:hostd"
  -
    channel: "unexpected script/command invocations via hostd"
    name: "esxi:hostd"
  -
    channel: "Guest Operations API invocation: StartProgramInGuest, ListProcessesInGuest, ListFileInGuest, InitiateFileTransferFromGuest"
    name: "esxi:hostd"
  -
    channel: "unexpected script invocations producing long encoded strings"
    name: "esxi:hostd"
  -
    channel: "Host daemon command log entries related to vib enumeration"
    name: "esxi:hostd"
  -
    channel: "New extension/module install with unknown vendor ID"
    name: "esxi:hostd"
  -
    channel: "vmkernel / OpenSLP logs for malformed requests"
    name: "esxi:vmkernel"
  -
    channel: "Symmetric crypto routines triggered for external session"
    name: "esxi:vpxd"
  -
    channel: "ESXi process initiating asymmetric handshake with external host"
    name: "esxi:vpxd"
  -
    channel: "SendAs: Outbound messages with alias identities that differ from primary account"
    name: "gcp:workspaceaudit"
  -
    channel: "Repeated or large UIPasteboard reads; background pasteboard access shortly before packaging"
    name: "iOS:unifiedlog"
  -
    channel: "UIPasteboard read (general/string/data) by <bundle_id>; repeated reads or background access"
    name: "iOS:unifiedlog"
  -
    channel: "UIWindow/UIView events indicating secure text entry focus, editingChanged bursts, unexpected firstResponder cycling"
    name: "iOS:unifiedlog"
  -
    channel: "Secure text entry focus and editingChanged bursts not typical for the app"
    name: "iOS:unifiedlog"
  -
    channel: "Presentation of credential-like view (UIAlertController with text fields / custom modal) not backed by system auth controller; frequent editingChanged in secureTextEntry fields"
    name: "iOS:unifiedlog"
  -
    channel: "Repeated canOpenURL checks across diverse schemes (≥N within short window)"
    name: "iOS:unifiedlog"
  -
    channel: "UIDocumentPickerViewController presented repeatedly without foreground interaction or with short dwell time"
    name: "iOS:unifiedlog"
  -
    channel: "repeated sandbox denials related to restricted process/system interfaces consistent with process-table querying attempts"
    name: "iOS:unifiedlog"
  -
    channel: "security-relevant kernel log messages indicating restricted system interface access attempts by app process (device-dependent visibility)"
    name: "iOS:unifiedlog"
  -
    channel: "Segfault or crash log entry associated with specific application binary"
    name: "journald:Application"
  -
    channel: "Repeated service restart attempts or unit failures"
    name: "journald:systemd"
  -
    channel: "Access to orchestrator logs containing credentials (Docker/Kubernetes logs)"
    name: "kubernetes:orchestrator"
  -
    channel: "cleared or truncated .bash_history"
    name: "linux:cli"
  -
    channel: "usb * new|thunderbolt|pci .* added|block.*: new .* device"
    name: "linux:syslog"
  -
    channel: "Inbound messages from webmail services containing attachments or URLs"
    name: "linux:syslog"
  -
    channel: "kernel|systemd messages indicating 'segmentation fault'|'core dumped'|'service terminated unexpectedly' for sshd, smbd, vsftpd, mysqld, httpd, etc."
    name: "linux:syslog"
  -
    channel: "System daemons initiating encrypted sessions with unexpected destinations"
    name: "linux:syslog"
  -
    channel: "milter configuration updated, transport rule initialized, unexpected script execution"
    name: "linux:syslog"
  -
    channel: "Repetitive HTTP 408, 500, or 503 errors logged within short timeframe"
    name: "linux:syslog"
  -
    channel: "Application or browser logs (webview errors, plugin enumerations) indicating suspicious script evaluation or plugin loads"
    name: "linux:syslog"
  -
    channel: "processes binding to non-standard ports or sshd configured on unexpected port"
    name: "linux:syslog"
  -
    channel: "system daemons initiating TLS sessions outside expected services"
    name: "linux:syslog"
  -
    channel: "browser/office crash, segfault, abnormal termination"
    name: "linux:syslog"
  -
    channel: "Error/warning logs from services indicating load spike or worker exhaustion"
    name: "linux:syslog"
  -
    channel: "SPF fail OR DKIM fail OR DMARC fail OR mismatched from_domain vs return_path_domain"
    name: "linux:syslog"
  -
    channel: "suspicious DHCP lease assignment with unexpected DNS or gateway"
    name: "linux:syslog"
  -
    channel: "opened document|clicked link|segfault|abnormal termination|sandbox"
    name: "linux:syslog"
  -
    channel: "Authentication attempts into finance-related servers from unusual IPs or times"
    name: "linux:syslog"
  -
    channel: "sshd sessions with unusual port forwarding parameters"
    name: "linux:syslog"
  -
    channel: "Non-standard processes negotiating SSL/TLS key exchanges"
    name: "linux:syslog"
  -
    channel: "Module registration or stacktrace logs indicating segmentation faults or unknown module errors"
    name: "linux:syslog"
  -
    channel: "Segfaults, kernel oops, or crashes in security software processes"
    name: "linux:syslog"
  -
    channel: "Emails containing cleartext secrets (password=, api_key=, token=) shared across internal/external domains"
    name: "m365:exchange"
  -
    channel: "Transport Rule Modification"
    name: "m365:exchange"
  -
    channel: "Admin Audit Logs, Transport Rules"
    name: "m365:exchange"
  -
    channel: "MailDelivery: High-frequency delivery of messages or attachments to a single recipient"
    name: "m365:exchange"
  -
    channel: "New-InboxRule: Automation that triggers abnormal forwarding or external link generation"
    name: "m365:exchange"
  -
    channel: "MessageTrace logs"
    name: "m365:exchange"
  -
    channel: "External sender message followed by user action involving links or attachments"
    name: "m365:exchange"
  -
    channel: "Outlook rule creation or custom form deployment"
    name: "m365:mailboxaudit"
  -
    channel: "AuthenticationDetails=fail OR SPF=fail OR DKIM=fail OR DMARC=fail"
    name: "m365:messagetrace"
  -
    channel: "X-MS-Exchange-Organization-AutoForwarded"
    name: "m365:messagetrace"
  -
    channel: "MailItemsAccessed & Exchange Audit"
    name: "m365:purview"
  -
    channel: "MailItemsAccessed, Search-Mailbox events"
    name: "m365:purview"
  -
    channel: "External chat request or new tenant communication preceding approval activity"
    name: "m365:teams"
  -
    channel: "Unusual form activity within Outlook client, including load of non-default forms"
    name: "m365:unified"
  -
    channel: "SendOnBehalf, MessageSend, ClickThrough, MailItemsAccessed"
    name: "m365:unified"
  -
    channel: "SendOnBehalf, MessageSend, AttachmentPreviewed"
    name: "m365:unified"
  -
    channel: "Send/Receive: Emails with suspicious sender domains, spoofed headers, or anomalous attachment types"
    name: "m365:unified"
  -
    channel: "FileAccessed: Access of email attachments by Office applications"
    name: "m365:unified"
  -
    channel: "Creation or modification of inbox rule outside of normal user behavior"
    name: "m365:unified"
  -
    channel: "Send/Receive: Inbound emails containing embedded or shortened URLs"
    name: "m365:unified"
  -
    channel: "AppRegistration: Unexpected application registration or OAuth authorization"
    name: "m365:unified"
  -
    channel: "MessageSend, MessageRead, or FileAttached events containing credential-like patterns"
    name: "m365:unified"
  -
    channel: "Set-Mailbox, Add-InboxRule, RegisterWebhook"
    name: "m365:unified"
  -
    channel: "ConsentGranted: Abuse of application integrations to mint tokens bypassing MFA"
    name: "m365:unified"
  -
    channel: "Application Consent grants, new OAuth client registrations, or unusual admin-level activities executed by a user account shortly after suspected drive-by compromise"
    name: "m365:unified"
  -
    channel: "Folder configuration updated with external or HTML-formatted Home Page via Set-MailboxFolder"
    name: "m365:unified"
  -
    channel: "PurgeAuditLogs, Remove-MailboxAuditLog"
    name: "m365:unified"
  -
    channel: "Set-CsOnlineUser or UpdateAuthPolicy"
    name: "m365:unified"
  -
    channel: "New-InboxRule or Set-InboxRule events recorded in Exchange Online"
    name: "m365:unified"
  -
    channel: "Transport rule or inbox rule creation events"
    name: "m365:unified"
  -
    channel: "GAL Lookup or Address Book download"
    name: "m365:unified"
  -
    channel: "Send/Receive: Inbound emails with attachments from suspicious or spoofed senders"
    name: "m365:unified"
  -
    channel: "certificate added or modified in application credentials"
    name: "m365:unified"
  -
    channel: "Unusual MFA requests or OAuth consent events temporally aligned with user-reported vishing call"
    name: "m365:unified"
  -
    channel: "Set federation settings on domain|Set domain authentication|Add federated identity provider"
    name: "m365:unified"
  -
    channel: "SendOnBehalf/SendAs: Emails sent where the sending identity mismatches account ownership"
    name: "m365:unified"
  -
    channel: "Set-MailboxAutoReplyConfiguration: Unexpected rule changes creating impersonated replies"
    name: "m365:unified"
  -
    channel: "SendOnBehalf/SendAs: Office Suite initiated messages using impersonated identities"
    name: "m365:unified"
  -
    channel: "Read-only configuration review from GUI"
    name: "m365:unified"
  -
    channel: "Modify Federation Settings or Update Authentication Policy"
    name: "m365:unified"
  -
    channel: "Send/Receive: Unusual spikes in inbound messages to a single recipient"
    name: "m365:unified"
  -
    channel: "PowerShell: Add-MailboxPermission"
    name: "m365:unified"
  -
    channel: "Add-MailboxPermission or Set-ManagementRoleAssignment"
    name: "m365:unified"
  -
    channel: "Set-PartnerOfRecord / CompanyAdministrator role assignments / New-DelegatedAdminRelationship"
    name: "m365:unified"
  -
    channel: "Add-DelegatedAdmin, Set-PartnerOfRecord, Add-MailboxPermission, Set-OrganizationRelationship"
    name: "m365:unified"
  -
    channel: "MailSend: Outlook messages with suspicious subject/body terms (e.g., urgent payment, wire transfer) targeting finance teams"
    name: "m365:unified"
  -
    channel: "FileAccessed, FileDownloaded, SearchQueried"
    name: "m365:unified"
  -
    channel: "Detection of hidden macro streams or SetHiddenAttribute actions"
    name: "m365:unified"
  -
    channel: "RunMacro"
    name: "m365:unified"
  -
    channel: "FileUploaded or FileCopied events"
    name: "m365:unified"
  -
    channel: "TeamsMessageAccess, TeamsExport, ExternalAppAccess"
    name: "m365:unified"
  -
    channel: "TeamsMessagesAccessedViaEDiscovery, TeamsGraphMessageExport"
    name: "m365:unified"
  -
    channel: "FileAccessed"
    name: "m365:unified"
  -
    channel: "ApplicationModified, ConsentGranted: Unexpected app consent or modification events linked to security evasion"
    name: "m365:unified"
  -
    channel: "MailItemsAccessed; AddedInboxRule; ConsentToApplication; SharingSet"
    name: "m365:unified"
  -
    channel: "Set-AdminAuditLogConfig;New-ApplicationAccessPolicy;ConsentToApplication"
    name: "m365:unified"
  -
    channel: "RemoteCommandExecution"
    name: "macos:jamf"
  -
    channel: "Device attached|enumerated VID/PID"
    name: "macos:unifiedlog"
  -
    channel: "Inbound email activity with suspicious domains or mismatched sender information"
    name: "macos:unifiedlog"
  -
    channel: "App/web server logs ingested via unified logging or filebeat (nginx/apache/node)."
    name: "macos:unifiedlog"
  -
    channel: "Received messages with embedded or shortened URLs"
    name: "macos:unifiedlog"
  -
    channel: "Received messages containing embedded links or attachments from non-enterprise services"
    name: "macos:unifiedlog"
  -
    channel: "process 'crashed'|'EXC_BAD_ACCESS' for sshd, screensharingd, httpd; launchd restarts of these daemons."
    name: "macos:unifiedlog"
  -
    channel: "opendirectoryd crashes or abnormal authentication errors"
    name: "macos:unifiedlog"
  -
    channel: "Logs from unifiedlogging that show browser crashes, plugin enumerations, extension installs or errors around the same time as suspicious network fetches"
    name: "macos:unifiedlog"
  -
    channel: "log stream cleared or truncated"
    name: "macos:unifiedlog"
  -
    channel: "quarantine or AV-related subsystem"
    name: "macos:unifiedlog"
  -
    channel: "Repeated process crashes logged by CrashReporter or system instability logs in com.apple.console"
    name: "macos:unifiedlog"
  -
    channel: "Inbound messages with attachments from suspicious domains"
    name: "macos:unifiedlog"
  -
    channel: "Outgoing or incoming calls with non-standard caller IDs or unusual metadata"
    name: "macos:unifiedlog"
  -
    channel: "Mail.app or third-party clients sending messages with mismatched From headers"
    name: "macos:unifiedlog"
  -
    channel: "process crash, abort, code signing violations"
    name: "macos:unifiedlog"
  -
    channel: "Configuration profile modified or new profile installed"
    name: "macos:unifiedlog"
  -
    channel: "Crash log entries for a process receiving malformed input or known exploit patterns"
    name: "macos:unifiedlog"
  -
    channel: "Repetitive inbound email delivery activity logged within a short time window"
    name: "macos:unifiedlog"
  -
    channel: "Application errors or resource contention from excessive frontend or script invocation"
    name: "macos:unifiedlog"
  -
    channel: "SPF fail OR DKIM fail OR DMARC fail OR mismatched header vs envelope domains"
    name: "macos:unifiedlog"
  -
    channel: "new DHCP configuration with anomalous DNS or router values"
    name: "macos:unifiedlog"
  -
    channel: "Mail or AppleScript subsystem"
    name: "macos:unifiedlog"
  -
    channel: "opened document|clicked link|EXC_BAD_ACCESS|abort|LSQuarantine"
    name: "macos:unifiedlog"
  -
    channel: "Anomalous keychain access attempts targeting payment credentials"
    name: "macos:unifiedlog"
  -
    channel: "Abnormal terminations of com.apple.security.* or 3rd-party security daemons"
    name: "macos:unifiedlog"
  -
    channel: "Syslog from edge devices with HTTP 500s on mgmt portal, SmartInstall events, unexpected CLI commands"
    name: "networkdevice:controlplane"
  -
    channel: "config push events"
    name: "networkdevice:syslog"
  -
    channel: "SIP REGISTER, INVITE, or unusual call destination metadata"
    name: "networkdevice:syslog"
  -
    channel: "Failed authentication requests redirected to non-standard portals"
    name: "networkdevice:syslog"
  -
    channel: "PushNotificationSent"
    name: "NSM:Connections"
  -
    channel: "Failed password or accepted password for SSH users"
    name: "NSM:Connections"
  -
    channel: "EXPORT: User-triggered data export via GUI or API"
    name: "saas:Airtable"
  -
    channel: "High-frequency invocation of SMS-related API endpoints from publicly accessible OTP or verification forms (e.g., Twilio: SendMessage, Cognito: AdminCreateUser) with irregular destination patterns."
    name: "saas:application"
  -
    channel: "High-volume API calls or traffic via messaging or webhook service"
    name: "saas:application"
  -
    channel: "Rule/ConfigChange: Auto-forward rules, delegate assignments, or changes to financial approval workflows"
    name: "saas:audit"
  -
    channel: "Application added or consent granted: Integration persisting after original user disabled"
    name: "saas:audit"
  -
    channel: "User navigated to admin interface"
    name: "saas:box"
  -
    channel: "MessagePosted: Suspicious links or attachment delivery via collaboration tools (Slack, Teams, Zoom)"
    name: "saas:collaboration"
  -
    channel: "access.content"
    name: "saas:confluence"
  -
    channel: "AuthenticationFailures (SPF/DKIM/DMARC) OR Domain Mismatch"
    name: "saas:email"
  -
    channel: "Transaction/Transfer: Unusual or large transactions initiated outside business hours or by unusual accounts"
    name: "saas:finance"
  -
    channel: "Bulk access to multiple files or large volume of repo requests within short time window"
    name: "saas:github"
  -
    channel: "SendEmail, OpenAttachment, ClickLink"
    name: "saas:gmail"
  -
    channel: "FileOpen / FileAccess: Event-driven script triggering on user file actions"
    name: "saas:googledrive"
  -
    channel: "OAuth2 authorization grants / Admin role assignments"
    name: "saas:googleworkspace"
  -
    channel: "contact_viewed, contact_exported, login"
    name: "saas:hubspot"
  -
    channel: "Conditional Access policy rule modified or MFA requirement disabled"
    name: "saas:okta"
  -
    channel: "MFAChallengeIssued"
    name: "saas:okta"
  -
    channel: "WebUI access to administrator dashboard"
    name: "saas:okta"
  -
    channel: "Federation configuration update or signing certificate change"
    name: "saas:okta"
  -
    channel: "System API Call: user.read, group.read"
    name: "saas:okta"
  -
    channel: "policy.rule.update;system.log.disable;admin.role.assign"
    name: "saas:okta"
  -
    channel: "High volume of requests to /v1/chat/completions or /v1/images/generations"
    name: "saas:openai"
  -
    channel: "DataExport, RestAPI, Login, ReportExport"
    name: "saas:salesforce"
  -
    channel: "file_upload, message_send, message_click"
    name: "saas:slack"
  -
    channel: "chat.postMessage, files.upload, or discovery API calls involving token/credential regex"
    name: "saas:slack"
  -
    channel: "OAuth token use by unknown app client_id accessing private channels or files"
    name: "saas:slack"
  -
    channel: "conversations.history, files.list, users.info, audit_logs"
    name: "saas:slack"
  -
    channel: "xternal DM or workspace invite preceding credential or approval actions"
    name: "saas:slack"
  -
    channel: "QUERY: Large or repeated SELECT * queries to sensitive tables"
    name: "saas:Snowflake"
  -
    channel: "ChatMessageSent, ChatMessageEdited, LinkClick"
    name: "saas:teams"
  -
    channel: "unusual web session tokens and automation patterns during login"
    name: "saas:zoom"
  -
    channel: "Unexpected contact interaction preceding follow-on admin requests"
    name: "saas:zoom"
  -
    channel: "Outlook errors loading or processing custom form templates"
    name: "WinEventLog:Application"
  -
    channel: "Office Add-in load errors, abnormal loading context, or unsigned add-in warnings"
    name: "WinEventLog:Application"
  -
    channel: "Outlook rule execution failure or abnormal rule execution context"
    name: "WinEventLog:Application"
  -
    channel: "Exchange Transport Service loads unusual .NET assembly or errors upon transport agent execution"
    name: "WinEventLog:Application"
  -
    channel: "Unexpected spikes in request volume, application-level errors, or thread pool exhaustion in web or API logs"
    name: "WinEventLog:Application"
  -
    channel: "Browser or plugin/application logs showing script errors, plugin enumerations, or unusual extension load events"
    name: "WinEventLog:Application"
  -
    channel: "Outlook logs indicating failure to load or render HTML page in Home Page view"
    name: "WinEventLog:Application"
  -
    channel: "EventCode=1000"
    name: "WinEventLog:Application"
  -
    channel: "Service crash, unhandled exception, or application hang warnings for critical services (e.g., IIS, DNS, SQL Server)"
    name: "WinEventLog:Application"
  -
    channel: "SCCM, Intune logs"
    name: "WinEventLog:Application"
  -
    channel: "Unexpected web application errors or CMS logs showing modification to index.html, default.aspx, or other public-facing files"
    name: "WinEventLog:Application"
  -
    channel: "VPN, Citrix, or remote access gateway logs showing external IP addresses"
    name: "WinEventLog:Application"
  -
    channel: "Outlook rule creation, form load, or homepage redirection"
    name: "WinEventLog:Application"
  -
    channel: "High-frequency errors or hangs from resource-intensive application components (e.g., .NET, IIS, Office Suite)"
    name: "WinEventLog:Application"
  -
    channel: "Exchange logs or header artifacts"
    name: "WinEventLog:Application"
  -
    channel: "Unusual DLL/plugin registration for IIS/SQL/Apache or unexpected error logs"
    name: "WinEventLog:Application"
  -
    channel: "EventCode=6416"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=1102"
    name: "WinEventLog:Security"
  -
    channel: "EventCode=4663, 4670, 4656"
    name: "WinEventLog:Security"
  -
    channel: "Changes to applicationhost.config or DLLs loaded by w3wp.exe"
    name: "WinEventLog:System"
  -
    channel: "Device started/installed (UMDF) GUIDs"
    name: "WinEventLog:System"
  -
    channel: "EventCode=1000"
    name: "WinEventLog:System"
  -
    channel: "EventCode=104"
    name: "WinEventLog:System"
  -
    channel: "EventCode=1341, 1342, 1020, 1063"
    name: "WinEventLog:System"
mitre_mitigations: []
mitre_modified: "2026-04-24T19:46:47.171Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--9c2fa0ae-7abc-485a-97f6-699e3b6cf9fa"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0038"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0085"
  - "mitre:analytic:AN0086"
  - "mitre:analytic:AN0088"
  - "mitre:analytic:AN0103"
  - "mitre:analytic:AN0104"
  - "mitre:analytic:AN0131"
  - "mitre:analytic:AN0132"
  - "mitre:analytic:AN0138"
  - "mitre:analytic:AN0147"
  - "mitre:analytic:AN0148"
  - "mitre:analytic:AN0150"
  - "mitre:analytic:AN0151"
  - "mitre:analytic:AN0184"
  - "mitre:analytic:AN0185"
  - "mitre:analytic:AN0186"
  - "mitre:analytic:AN0187"
  - "mitre:analytic:AN0188"
  - "mitre:analytic:AN0189"
  - "mitre:analytic:AN0190"
  - "mitre:analytic:AN0191"
  - "mitre:analytic:AN0193"
  - "mitre:analytic:AN0219"
  - "mitre:analytic:AN0220"
  - "mitre:analytic:AN0221"
  - "mitre:analytic:AN0222"
  - "mitre:analytic:AN0224"
  - "mitre:analytic:AN0225"
  - "mitre:analytic:AN0263"
  - "mitre:analytic:AN0264"
  - "mitre:analytic:AN0298"
  - "mitre:analytic:AN0299"
  - "mitre:analytic:AN0300"
  - "mitre:analytic:AN0301"
  - "mitre:analytic:AN0309"
  - "mitre:analytic:AN0310"
  - "mitre:analytic:AN0321"
  - "mitre:analytic:AN0322"
  - "mitre:analytic:AN0327"
  - "mitre:analytic:AN0328"
  - "mitre:analytic:AN0329"
  - "mitre:analytic:AN0330"
  - "mitre:analytic:AN0348"
  - "mitre:analytic:AN0401"
  - "mitre:analytic:AN0403"
  - "mitre:analytic:AN0417"
  - "mitre:analytic:AN0440"
  - "mitre:analytic:AN0443"
  - "mitre:analytic:AN0449"
  - "mitre:analytic:AN0453"
  - "mitre:analytic:AN0472"
  - "mitre:analytic:AN0473"
  - "mitre:analytic:AN0489"
  - "mitre:analytic:AN0490"
  - "mitre:analytic:AN0495"
  - "mitre:analytic:AN0496"
  - "mitre:analytic:AN0498"
  - "mitre:analytic:AN0499"
  - "mitre:analytic:AN0500"
  - "mitre:analytic:AN0501"
  - "mitre:analytic:AN0502"
  - "mitre:analytic:AN0503"
  - "mitre:analytic:AN0520"
  - "mitre:analytic:AN0521"
  - "mitre:analytic:AN0522"
  - "mitre:analytic:AN0525"
  - "mitre:analytic:AN0535"
  - "mitre:analytic:AN0540"
  - "mitre:analytic:AN0541"
  - "mitre:analytic:AN0542"
  - "mitre:analytic:AN0544"
  - "mitre:analytic:AN0549"
  - "mitre:analytic:AN0551"
  - "mitre:analytic:AN0553"
  - "mitre:analytic:AN0554"
  - "mitre:analytic:AN0571"
  - "mitre:analytic:AN0584"
  - "mitre:analytic:AN0585"
  - "mitre:analytic:AN0586"
  - "mitre:analytic:AN0588"
  - "mitre:analytic:AN0623"
  - "mitre:analytic:AN0625"
  - "mitre:analytic:AN0627"
  - "mitre:analytic:AN0634"
  - "mitre:analytic:AN0642"
  - "mitre:analytic:AN0646"
  - "mitre:analytic:AN0655"
  - "mitre:analytic:AN0656"
  - "mitre:analytic:AN0657"
  - "mitre:analytic:AN0662"
  - "mitre:analytic:AN0674"
  - "mitre:analytic:AN0680"
  - "mitre:analytic:AN0683"
  - "mitre:analytic:AN0684"
  - "mitre:analytic:AN0685"
  - "mitre:analytic:AN0686"
  - "mitre:analytic:AN0693"
  - "mitre:analytic:AN0732"
  - "mitre:analytic:AN0737"
  - "mitre:analytic:AN0740"
  - "mitre:analytic:AN0746"
  - "mitre:analytic:AN0756"
  - "mitre:analytic:AN0760"
  - "mitre:analytic:AN0792"
  - "mitre:analytic:AN0793"
  - "mitre:analytic:AN0794"
  - "mitre:analytic:AN0795"
  - "mitre:analytic:AN0796"
  - "mitre:analytic:AN0797"
  - "mitre:analytic:AN0798"
  - "mitre:analytic:AN0799"
  - "mitre:analytic:AN0809"
  - "mitre:analytic:AN0810"
  - "mitre:analytic:AN0811"
  - "mitre:analytic:AN0815"
  - "mitre:analytic:AN0817"
  - "mitre:analytic:AN0818"
  - "mitre:analytic:AN0825"
  - "mitre:analytic:AN0850"
  - "mitre:analytic:AN0851"
  - "mitre:analytic:AN0852"
  - "mitre:analytic:AN0853"
  - "mitre:analytic:AN0930"
  - "mitre:analytic:AN0958"
  - "mitre:analytic:AN1004"
  - "mitre:analytic:AN1005"
  - "mitre:analytic:AN1007"
  - "mitre:analytic:AN1008"
  - "mitre:analytic:AN1009"
  - "mitre:analytic:AN1010"
  - "mitre:analytic:AN1011"
  - "mitre:analytic:AN1019"
  - "mitre:analytic:AN1052"
  - "mitre:analytic:AN1053"
  - "mitre:analytic:AN1054"
  - "mitre:analytic:AN1055"
  - "mitre:analytic:AN1069"
  - "mitre:analytic:AN1090"
  - "mitre:analytic:AN1104"
  - "mitre:analytic:AN1107"
  - "mitre:analytic:AN1116"
  - "mitre:analytic:AN1117"
  - "mitre:analytic:AN1156"
  - "mitre:analytic:AN1162"
  - "mitre:analytic:AN1165"
  - "mitre:analytic:AN1166"
  - "mitre:analytic:AN1167"
  - "mitre:analytic:AN1168"
  - "mitre:analytic:AN1202"
  - "mitre:analytic:AN1203"
  - "mitre:analytic:AN1204"
  - "mitre:analytic:AN1205"
  - "mitre:analytic:AN1260"
  - "mitre:analytic:AN1290"
  - "mitre:analytic:AN1291"
  - "mitre:analytic:AN1292"
  - "mitre:analytic:AN1309"
  - "mitre:analytic:AN1311"
  - "mitre:analytic:AN1312"
  - "mitre:analytic:AN1314"
  - "mitre:analytic:AN1315"
  - "mitre:analytic:AN1316"
  - "mitre:analytic:AN1344"
  - "mitre:analytic:AN1347"
  - "mitre:analytic:AN1348"
  - "mitre:analytic:AN1349"
  - "mitre:analytic:AN1350"
  - "mitre:analytic:AN1362"
  - "mitre:analytic:AN1363"
  - "mitre:analytic:AN1364"
  - "mitre:analytic:AN1365"
  - "mitre:analytic:AN1380"
  - "mitre:analytic:AN1388"
  - "mitre:analytic:AN1405"
  - "mitre:analytic:AN1425"
  - "mitre:analytic:AN1427"
  - "mitre:analytic:AN1472"
  - "mitre:analytic:AN1475"
  - "mitre:analytic:AN1484"
  - "mitre:analytic:AN1488"
  - "mitre:analytic:AN1497"
  - "mitre:analytic:AN1499"
  - "mitre:analytic:AN1507"
  - "mitre:analytic:AN1508"
  - "mitre:analytic:AN1510"
  - "mitre:analytic:AN1514"
  - "mitre:analytic:AN1520"
  - "mitre:analytic:AN1565"
  - "mitre:analytic:AN1566"
  - "mitre:analytic:AN1581"
  - "mitre:analytic:AN1591"
  - "mitre:analytic:AN1634"
  - "mitre:analytic:AN1635"
  - "mitre:analytic:AN1636"
  - "mitre:analytic:AN1637"
  - "mitre:analytic:AN1942"
  - "mitre:analytic:AN1953"
  - "mitre:analytic:AN1955"
  - "mitre:analytic:AN1997"
  - "mitre:analytic:AN2010"
  - "mitre:analytic:AN2018"
  - "mitre:analytic:AN2033"
  - "mitre:analytic:AN2034"
  - "mitre:analytic:AN2042"
  - "mitre:data_component:DC0038"
related_mitre_ids:
  - "DC0038"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T08:12:44.163959+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0038"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "Application Log Content"
unsafe_content_notes: []
unsafe_content_removed: false
version: "3.0"
ws_path: "ws/mitre/data-components/DC0038-application-log-content.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Application Log Content refers to logs generated by applications or services, providing a record of their activity. These logs may include metrics, errors, performance data, and operational alerts from web, mail, or other applications. These logs are vital for monitoring application behavior and detecting malicious activities or anomalies. Examples: 
>
> - Web Application Logs: These logs include information about requests, responses, errors, and security events (e.g., unauthorized access attempts).
> - Email Application Logs: Logs contain metadata about emails sent, received, or blocked (e.g., sender/receiver addresses, message IDs).
> - SaaS Application Logs: Activity logs include user logins, configuration changes, and access to sensitive resources.
> - Cloud Application Logs: Logs detail control plane activities, including API calls, instance modifications, and network changes.
> - System/Application Monitoring Logs: Logs provide insights into application performance, errors, and anomalies.

![[ws/mitre/data-components/DC0038-application-log-content]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0085-analytic-0085|AN0085 - Adversary uses a tool like Ruler to insert a malicious custom form into the user's Outlook mailbox. The form is designed to auto-execute on Outlook startup or on receipt of a sp...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Application - Outlook errors loading or processing custom form templates
>       - WinEventLog:PowerShell - Execution of Microsoft script to enumerate custom forms in Outlook mailbox
>     - Mutable Elements
>       - FormStorageLocation - Malicious forms may be stored in various user-specific locations in the Outlook mailbox (e.g., IPM.Note class)
>       - ChildProcessName - Child process spawned by outlook.exe may vary (e.g., powershell.exe, rundll32.exe, mshta.exe)
>       - TimeWindow - Form-triggered execution may happen immediately upon Outlook startup or with delay after crafted message arrival
>       - OutlookVersion - Form behavior and error logs may vary across Outlook 2013, 2016, and M365 builds
>       - UserContext - Attack may target only specific users; contextual correlation needed for account baselining
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0086-analytic-0086|AN0086 - Outlook form execution upon message receipt or client launch results in automated code execution within user session. Form definitions deviate from standard templates and includ...]]
>     - Log Sources
>       - m365:unified - Unusual form activity within Outlook client, including load of non-default forms
>       - m365:messagetrace - Inbound email triggers execution of mailbox-stored custom form
>     - Mutable Elements
>       - AuditPolicyScope - Not all tenants may enable audit logs of custom form activity or COM component usage in Office
>       - MessageSenderAnomalyThreshold - Ruler-style delivery may come from external accounts with forged headers or low reputation
>       - FormExecutionRate - Frequency of form triggers may be anomalously high compared to baseline Outlook usage
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0088-analytic-0088|AN0088 - Detects suspicious updates to conditional access or MFA enforcement policies in identity providers such as Entra ID, Okta, or JumpCloud. Focus is on removal of policy blocks, ad...]]
>     - Log Sources
>       - azure:activity - Update conditionalAccessPolicy
>       - saas:okta - Conditional Access policy rule modified or MFA requirement disabled
>     - Mutable Elements
>       - TargetedApplications - Specific SaaS or cloud apps most sensitive to conditional access changes.
>       - RiskThresholds - Risk scores or signals that may be tuned for anomaly detection in login behavior.
>       - UserContext - Business roles or expected MFA patterns per user/group to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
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
>   - [[kb/mitre/analytics/AN0104-analytic-0104|AN0104 - Adversary registers a Windows device to Entra ID or bypasses conditional access by adding device via Intune registration pipeline using stolen credentials.]]
>     - Log Sources
>       - WinEventLog:Security - Device Object Creation
>       - ApplicationLog:Intune/MDM Logs - Enrollment events (e.g., MDMDeviceRegistration)
>     - Mutable Elements
>       - DeviceNamePattern - Adjust pattern matching logic for unusual or non-corporate device names
>       - UserContext - Correlate with prior logon location or device usage behavior
>       - EnrollmentMethod - Distinguish between MDM vs manual onboarding vs automated scripts
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0087-active-directory-object-creation|Active Directory Object Creation]]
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
>   - [[kb/mitre/analytics/AN0138-analytic-0138|AN0138 - Malicious Office add-ins loaded via VSTO, COM, or VBA auto-load paths. Upon launch of Word/Excel/Outlook, the add-in executes code without user action. Add-in resides in trusted...]]
>     - Log Sources
>       - WinEventLog:Application - Office Add-in load errors, abnormal loading context, or unsigned add-in warnings
>       - WinEventLog:Microsoft-Office/OutlookAddinMonitor - Outlook loading add-in via unexpected load path or non-default profile context
>     - Mutable Elements
>       - UnsignedAddInBehavior - Admins may allow or block unsigned add-ins depending on GPO configuration
>       - OfficeProductVersion - Different Office versions store trusted paths and add-in configs in version-specific locations
>       - AddInTrigger - Some add-ins only load on specific actions (new document, open file, etc.)
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0150-analytic-0150|AN0150 - Internal spearphishing via SaaS applications (e.g., Slack, Teams, Gmail): message sent from compromised user with attachment or URL, followed by click and credential access beha...]]
>     - Log Sources
>       - saas:slack - file_upload, message_send, message_click
>     - Mutable Elements
>       - UserAnomalyThreshold - Volume or timing of messages sent after compromise
>       - FileRiskScoring - Whether SaaS DLP assigns risk scores to attachments
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0151-analytic-0151|AN0151 - Outlook or Word used to forward suspicious internal attachments with macro content. Defender observes attachment forwarding, auto-opening behaviors, or macro prompt interactions.]]
>     - Log Sources
>       - m365:unified - SendOnBehalf, MessageSend, AttachmentPreviewed
>       - WinEventLog:Security - EventCode=4103, 4104, 4105, 4106
>     - Mutable Elements
>       - MacroExecutionWindow - Timing between mail open and macro invocation
>       - AttachmentNameHeuristics - Patterns of known internal spearphishing lures (e.g., invoice, HR_policy)
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0184-analytic-0184|AN0184 - Adversary installs or modifies IIS components (ISAPI filters, extensions, or modules) using DLL files registered via configuration changes or administrative tools like AppCmd.ex...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:System - Changes to applicationhost.config or DLLs loaded by w3wp.exe
>       - WinEventLog:Microsoft-IIS-Configuration - Module or ISAPI filter registration events
>     - Mutable Elements
>       - TimeWindow - Adjustable time frame for detecting chained events (e.g., config change + module load)
>       - UserContext - Scope detection to specific users or roles allowed to modify IIS components
>       - WatchedPaths - Specific directories such as %windir%\System32\inetsrv\ for DLL monitoring
>       - DLLNameEntropyThreshold - Entropy or name patterns to flag suspicious DLLs registered as components
>       - ParentProcessName - Restrict to DLLs loaded by w3wp.exe or invoked via AppCmd.exe
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0065-service-modification|Service Modification]]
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
>   - [[kb/mitre/analytics/AN0188-analytic-0188|AN0188 - Unusual inbound email activity where attachments or embedded URLs are delivered to users followed by execution of new processes or suspicious document behavior. Detection involv...]]
>     - Log Sources
>       - m365:unified - Send/Receive: Emails with suspicious sender domains, spoofed headers, or anomalous attachment types
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - SuspiciousFileTypes - Attachment types considered high risk (e.g., .exe, .js, .vbs, .scr, macro-enabled docs).
>       - AllowedSenders - Whitelist of known trusted senders to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0189-analytic-0189|AN0189 - Monitor for malicious payload delivery through phishing where attachments or URLs in email clients (e.g., Thunderbird, mutt) result in unusual file creation or outbound network...]]
>     - Log Sources
>       - Application:Mail - Inbound messages with anomalous headers, spoofed SPF/DKIM failures
>       - auditd:SYSCALL - execve: Execution of scripts or binaries sourced from mail directories (/var/mail, ~/Maildir)
>     - Mutable Elements
>       - MonitoredMailPaths - System or user directories where emails/attachments are stored.
>       - AttachmentHashBaseline - Known good hashes for common business document templates.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0190-analytic-0190|AN0190 - Detection of phishing through anomalous Mail app activity, such as attachments saved to disk and immediately executed, or Safari/Preview launching URLs and files linked from ema...]]
>     - Log Sources
>       - macos:unifiedlog - Inbound email activity with suspicious domains or mismatched sender information
>       - macos:unifiedlog - Preview.app, Safari.app, or Mail.app spawning new processes outside normal patterns
>     - Mutable Elements
>       - SuspiciousDomains - List of domains known for phishing activity or suspicious sender infrastructure.
>       - ExecutionDelayWindow - Time threshold between file save and execution considered suspicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0191-analytic-0191|AN0191 - Phishing via Office documents containing embedded macros or links that spawn processes. Detection relies on correlating Office application logs with suspicious child process exe...]]
>     - Log Sources
>       - m365:unified - FileAccessed: Access of email attachments by Office applications
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - ParentProcessList - Parent processes expected to execute child processes (e.g., Office apps).
>       - MacroExecutionThreshold - Threshold for number of macros executed before raising alerts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0193-analytic-0193|AN0193 - Phishing delivered via SaaS services (chat, collaboration platforms) where messages contain malicious URLs or attachments. Detect anomalous link clicks, suspicious file uploads,...]]
>     - Log Sources
>       - saas:collaboration - MessagePosted: Suspicious links or attachment delivery via collaboration tools (Slack, Teams, Zoom)
>     - Mutable Elements
>       - MonitoredSaaSApps - Scope of SaaS platforms under phishing monitoring.
>       - LinkInspectionPolicy - Threshold for auto-expansion and detonation of URLs sent in SaaS messages.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0263-analytic-0263|AN0263 - Adversary uses a tool like Ruler or MFCMapi to create a malicious Outlook rule that triggers execution upon receipt of a crafted email. On email delivery, Outlook executes the r...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Application - Outlook rule execution failure or abnormal rule execution context
>       - WinEventLog:PowerShell - PowerShell launched from outlook.exe or triggered without user invocation
>     - Mutable Elements
>       - ChildProcessName - Outlook may spawn mshta.exe, powershell.exe, or wscript.exe depending on attacker payload
>       - RuleTriggerCondition - Rule execution may depend on message subject, sender, or message header content
>       - ParentProcessName - Legitimate Outlook activity should not spawn scripting or interpreter processes
>       - TimeWindow - Execution may occur with delay after message receipt or folder interaction
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0264-analytic-0264|AN0264 - Adversary adds a new Outlook rule with modified or obfuscated PR_RULE_MSG_NAME and PR_RULE_MSG_PROVIDER attributes using MFCMapi or Ruler. Rule is triggered when email arrives,...]]
>     - Log Sources
>       - m365:unified - Creation or modification of inbox rule outside of normal user behavior
>       - m365:messagetrace - Inbound email matches crafted rule trigger pattern tied to persistence logic
>     - Mutable Elements
>       - AuditPolicyScope - Mailbox rule changes may not be captured unless advanced audit logging is enabled
>       - RuleProviderName - Malicious rules may use spoofed or non-standard PR_RULE_MSG_PROVIDER values
>       - TriggerSubjectKeywords - Triggering emails may contain uncommon but benign-looking subjects
>       - UserContext - Target user account may be inactive or high-value (e.g., VIP, service account)
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0301-analytic-0301|AN0301 - Detection of OAuth consent phishing or malicious login attempts initiated through spearphishing links. Behavior chain includes inbound email with OAuth URL → consent page visite...]]
>     - Log Sources
>       - azure:signinlogs - ConsentGrant: Suspicious consent grants to non-approved or unknown applications
>     - Mutable Elements
>       - AllowedApps - Whitelisted apps permitted for OAuth consent grants.
>       - AnomalousConsentPatterns - Patterns of consent from unusual geographies, devices, or unapproved applications.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0309-analytic-0309|AN0309 - Detection correlates message events in email and collaboration tools (e.g., Outlook, Teams) that contain regex-like patterns resembling credentials, API keys, or tokens. Anomalo...]]
>     - Log Sources
>       - m365:unified - MessageSend, MessageRead, or FileAttached events containing credential-like patterns
>     - Mutable Elements
>       - RegexPatterns - Customizable credential-detection regex (e.g., API_KEY=, bearer token formats) depending on enterprise apps in use
>       - AllowedDomains - Exclude known trusted domains or automated system-to-system messages
>       - TimeWindow - Adjust correlation period for bulk credential sharing events
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0401-analytic-0401|AN0401 - Unexpected processes (e.g., bash, python, custom binaries) dynamically loading libcrypto or performing AES/RC4 encryption operations, then initiating outbound sessions with abno...]]
>     - Log Sources
>       - auditd:SYSCALL - execve or socket/connect system calls from processes using crypto libraries
>       - linux:syslog - System daemons initiating encrypted sessions with unexpected destinations
>       - linux:osquery - Process linked with libcrypto.so making external connections
>     - Mutable Elements
>       - TrustedCryptoLibs - Baseline expected crypto libraries to suppress false positives.
>       - TrafficAsymmetryRatio - Ratio of sent/received bytes indicating possible hidden C2.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0403-analytic-0403|AN0403 - ESXi daemons (hostd, vpxa) unexpectedly using symmetric encryption routines for external connections. Defender identifies logs of service traffic with encrypted payloads inconsi...]]
>     - Log Sources
>       - esxi:vpxd - Symmetric crypto routines triggered for external session
>       - esxcli:network - Socket sessions with randomized payloads inconsistent with TLS
>     - Mutable Elements
>       - AllowedMgmtHosts - Baseline list of approved vCenter and update endpoints.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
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
>   - [[kb/mitre/analytics/AN0453-analytic-0453|AN0453 - Detect anomalous OAuth or SSO logins that repeatedly generate MFA challenges, particularly where MFA approvals are denied or timed out by the user.]]
>     - Log Sources
>       - saas:okta - MFAChallengeIssued
>     - Mutable Elements
>       - MFAProvider - Identify which MFA service provider logs are in use (Okta, Duo, Microsoft Authenticator)
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0472-analytic-0472|AN0472 - Adversary registers a malicious Microsoft Exchange transport agent DLL (.NET assembly), configures it via PowerShell or Exchange Management Shell, and persists code execution by...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Application - Exchange Transport Service loads unusual .NET assembly or errors upon transport agent execution
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - TimeWindow - May need tuning based on frequency of Exchange agent updates in environment.
>       - AssemblyPath - Specific DLL paths used by Exchange for registered agents may vary between deployments.
>       - CmdletInvocationThreshold - Tunable threshold for repeated use of transport agent management cmdlets.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0473-analytic-0473|AN0473 - Adversary installs or modifies email content filters or transport scripts (e.g., Postfix milter, Sendmail milter, Exim filters) using shell access or configuration manipulation.]]
>     - Log Sources
>       - auditd:SYSCALL - write
>       - linux:syslog - milter configuration updated, transport rule initialized, unexpected script execution
>       - auditd:EXECVE - /usr/sbin/postfix, /usr/sbin/exim, /usr/sbin/sendmail
>       - auditd:SYSCALL - write
>       - linux:Sysmon - EventCode=7
>     - Mutable Elements
>       - MailTransportScriptPath - Path to custom scripts or filters depends on mail daemon (e.g., /etc/postfix/milter/, /etc/exim4/).
>       - UserContext - Mail agents may run under different service users (postfix, exim, etc.), which should be scoped.
>       - ExecFrequencyThreshold - Frequency of filter script re-execution per daemon restart or reload may vary.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN0495-analytic-0495|AN0495 - Detects exploitation attempts against macOS authentication frameworks such as OpenDirectory or Keychain. Defender perspective includes abnormal crashes in opendirectoryd, unauth...]]
>     - Log Sources
>       - macos:unifiedlog - opendirectoryd crashes or abnormal authentication errors
>       - macos:osquery - execve: Processes unexpectedly invoking Keychain or authentication APIs
>     - Mutable Elements
>       - WatchedAPIs - List of authentication and Keychain-related APIs to monitor for unauthorized access.
>       - CrashCorrelationWindow - Time window for correlating authentication service crashes with subsequent suspicious access.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0502-analytic-0502|AN0502 - Adversary uses a tool like Ruler to configure a malicious Outlook folder Home Page that loads a remote or embedded HTML payload upon folder interaction. Execution chain begins w...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Application - Outlook logs indicating failure to load or render HTML page in Home Page view
>       - WinEventLog:PowerShell - Execution of PowerShell script to enumerate or remove malicious Home Page folder config
>     - Mutable Elements
>       - TargetFolder - Home Page can be configured on any folder like Calendar, Inbox, or custom folders
>       - HTMLPayloadLocation - The Home Page URL may point to internal or external content, hosted on trusted or unknown domains
>       - ChildProcessName - Execution may result in launch of scripting hosts (e.g., mshta.exe, wscript.exe) from outlook.exe
>       - TimeWindow - Execution may occur only when the specific folder is accessed after launch, not immediately at startup
>       - FormViewBehavior - Behavior may vary if the folder's form view is customized or suppressed via GPO
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0503-analytic-0503|AN0503 - Malicious HTML or script is rendered as a Home Page for a specific Outlook folder. Outlook accesses that folder, loads remote content, and executes embedded JavaScript or Active...]]
>     - Log Sources
>       - m365:unified - Folder configuration updated with external or HTML-formatted Home Page via Set-MailboxFolder
>       - m365:messagetrace - Inbound email triggering Outlook to auto-access folder tied to malicious Home Page
>     - Mutable Elements
>       - AuditPolicyScope - Home Page customization may not be audited unless detailed message or folder auditing is enabled
>       - FolderAccessRate - Anomalous access to folders not usually interacted with can signal triggering of malicious view
>       - ExternalURLAllowlist - Mail clients may restrict remote Home Page content unless domain is explicitly allowed
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0520-analytic-0520|AN0520 - Monitors sequences involving deletion/modification of logs, registry keys, scheduled tasks, or prefetch files following suspicious process activity or elevated access escalation.]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=23
>       - WinEventLog:Security - EventCode=1102
>       - WinEventLog:Sysmon - EventCode=13, 14
>     - Mutable Elements
>       - TimeWindow - Correlate indicator removal within X mins after persistence/setup activities
>       - TargetFilePathPattern - Customize detection to log file paths or common registry hives
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0521-analytic-0521|AN0521 - Detects deletion or overwriting of bash history, syslog, audit logs, and .ssh metadata following privilege elevation or suspicious process spawning.]]
>     - Log Sources
>       - auditd:SYSCALL - unlink, rename, open
>       - linux:cli - cleared or truncated .bash_history
>     - Mutable Elements
>       - MonitoredPaths - Adjust based on syslog/auditd file paths (/var/log/messages, /var/log/audit/audit.log)
>       - UserContext - Scope to root/sudo usage or anomalous user behavior
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>   - [[kb/mitre/analytics/AN0522-analytic-0522|AN0522 - Detects clearing of unified logs, deletion of plist files tied to persistence, and manipulation of Terminal history after initial execution.]]
>     - Log Sources
>       - macos:unifiedlog - log stream cleared or truncated
>       - fs:fsusage - unlink, fs_delete
>       - macos:osquery - File modifications in ~/Library/Preferences/
>     - Mutable Elements
>       - PlistTargetPaths - Define which plist paths relate to LaunchAgents or LaunchDaemons
>       - ExecutionChainDepth - Allow tuning for multi-process persistence chains
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0525-analytic-0525|AN0525 - Detects deletion or hiding of security-related mail rules, audit mailboxes, or calendar/log sync artifacts indicative of tampering post-intrusion.]]
>     - Log Sources
>       - m365:exchange - Remove-InboxRule, Clear-Mailbox
>       - m365:unified - PurgeAuditLogs, Remove-MailboxAuditLog
>     - Mutable Elements
>       - TargetMailboxScope - Limit by VIP mailboxes or external-facing users
>       - AuditLogDepth - Tune for log deletion following lateral movement
>     - Data Components
>       - [[kb/mitre/data-components/DC0012-scheduled-job-modification|Scheduled Job Modification]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0535-analytic-0535|AN0535 - Detection of attempts to disable or tamper with Windows Event Logging. This includes stopping or disabling the EventLog service, modifying registry keys related to EventLog and...]]
>     - Log Sources
>       - WinEventLog:System - EventCode=7035
>       - WinEventLog:Security - EventCode=1102
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - AuthorizedAdminAccounts - List of accounts authorized to legitimately modify audit policies or disable services.
>       - TimeWindow - Correlation window between registry modification, service stop, and audit policy commands.
>       - ServiceNames - Customizable set of monitored services such as EventLog, Sysmon, or custom loggers.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0041-service-metadata|Service Metadata]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0540-analytic-0540|AN0540 - Detection of known tools or malware flagged by antivirus, followed by a near-term drop of a similar binary with modified signature and resumed activity (execution, C2, or persis...]]
>     - Log Sources
>       - WinEventLog:Application - EventCode=1000
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - AVAlertMessage - Vendor-specific signature string or detection message that can be correlated to threat intel context.
>       - TimeWindow - The time between AV alert and similar file/process activity (e.g., 5–30 minutes)
>       - FilenameSimilarityThreshold - String or hash similarity thresholds between original and modified binary.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0541-analytic-0541|AN0541 - Detection of anti-malware quarantining or flagging a tool, followed by a new binary written to disk with a similar function or name and a resumed process chain.]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:SYSCALL - open, rename
>       - linux:osquery - file_events
>       - EDR:detection - ThreatDetected, QuarantineLog
>     - Mutable Elements
>       - PathWatchlist - Tunable list of directories often abused for dropped binaries (e.g., /tmp, ~/.cache, /opt/soft/).
>       - ProcessAncestryDepth - Limit how far up the tree to trace tool modification behavior for detection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0542-analytic-0542|AN0542 - Detection of XProtect or AV quarantining a known tool, followed by modification (file size, hash, string) and subsequent re-execution by the same or related user.]]
>     - Log Sources
>       - macos:unifiedlog - quarantine or AV-related subsystem
>       - macos:osquery - file_events
>     - Mutable Elements
>       - BinaryChangeThreshold - File hash delta or binary string diff score to tolerate renamed/mutated variants.
>       - UserContext - User or group expected to use dev tools; reduce false positives from legitimate repacking.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0544-analytic-0544|AN0544 - Detects conditional access policy changes, exclusion of accounts from MFA enforcement, or registration of new MFA factors by non-admin or anomalous users.]]
>     - Log Sources
>       - azure:signinlogs - Modify Conditional Access Policy
>       - m365:unified - User excluded from MFA or MFA method registered
>     - Mutable Elements
>       - PrivilegedRoles - Roles permitted to modify MFA settings in IdP; helps tune detection of unauthorized changes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0549-analytic-0549|AN0549 - Detects MFA bypass attempts by modifying tenant-wide authentication policies or excluding high-value accounts from MFA enforcement.]]
>     - Log Sources
>       - m365:unified - Set-CsOnlineUser or UpdateAuthPolicy
>     - Mutable Elements
>       - MonitoredPolicies - Specific tenant or suite policies tied to MFA enforcement.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0551-analytic-0551|AN0551 - Suspicious creation or modification of inbox rules through PowerShell (New-InboxRule, Set-InboxRule) to automatically delete, move, or hide emails. Defender perspective: unusual...]]
>     - Log Sources
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - m365:unified - New-InboxRule or Set-InboxRule events recorded in Exchange Online
>     - Mutable Elements
>       - SuspiciousKeywords - Keywords like 'phish', 'malware', 'suspicious' used in inbox rules to hide emails.
>       - UserContext - Scope mailbox monitoring to high-value users such as executives or admins.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0553-analytic-0553|AN0553 - Rule manipulation through local email clients (e.g., Evolution, Thunderbird) or server-side filtering scripts (e.g., sieve) creating conditions to move or discard emails with se...]]
>     - Log Sources
>       - auditd:SYSCALL - execve calls modifying local mail filter configuration files
>       - ApplicationLog:MailServer - Unexpected additions of sieve rules or filtering directives
>     - Mutable Elements
>       - MailServerLogs - Customize based on mail server software (Postfix, Dovecot, Exim).
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0554-analytic-0554|AN0554 - Suspicious rule creation within Outlook or Exchange clients, including auto-move or delete conditions tied to incident or security alert keywords. Defender perspective: correlat...]]
>     - Log Sources
>       - m365:unified - Transport rule or inbox rule creation events
>     - Mutable Elements
>       - RuleScope - Decide whether to monitor individual mailbox rules, org-wide transport rules, or both.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0623-analytic-0623|AN0623 - Detects SCCM, Intune, or remote push execution spawning scripts or binaries from SYSTEM context or unusual consoles (e.g., cmtrace.exe launching PowerShell or cmd.exe).]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Application - SCCM, Intune logs
>     - Mutable Elements
>       - ParentImageList - Allowlist of known SCCM-related binary spawners (e.g., 'CCMExec.exe')
>       - UserContext - Expected deployment activity from scheduled system accounts
>       - TimeWindow - Unusual deployment timing outside standard maintenance hours
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0625-analytic-0625|AN0625 - Detects script or binary execution initiated via JAMF, Munki, or custom MDM agents outside of baseline, or JAMF launching new Terminal or osascript processes from remote command...]]
>     - Log Sources
>       - macos:unifiedlog - process and signing chain events
>       - macos:jamf - RemoteCommandExecution
>     - Mutable Elements
>       - SigningAuthorityList - Expected signing authorities for JAMF and MDM scripts
>       - RemoteCommandInterval - Frequency of remote execution from MDM servers
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0646-analytic-0646|AN0646 - Detects anomalous usage of ESXi Guest Operations APIs such as StartProgramInGuest, ListProcessesInGuest, ListFileInGuest, or InitiateFileTransferFromGuest. Defender perspective...]]
>     - Log Sources
>       - esxi:hostd - Guest Operations API invocation: StartProgramInGuest, ListProcessesInGuest, ListFileInGuest, InitiateFileTransferFromGuest
>     - Mutable Elements
>       - ExpectedAdminUsers - Whitelist of management accounts authorized to use ESXi Guest Ops APIs.
>       - TimeWindow - Business hours during which Guest Ops API usage is expected; activity outside may be suspicious.
>       - OperationThreshold - Number of Guest Ops API calls considered anomalous if exceeded in a given timeframe.
>       - AuthorizedVMs - List of VMs where Guest Ops usage is permitted; usage on other VMs may indicate malicious activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0657-analytic-0657|AN0657 - Phishing attachment detection on macOS through correlation of Mail app logs, file creation in user directories, and abnormal process execution (e.g., Preview.app or Mail.app spa...]]
>     - Log Sources
>       - macos:unifiedlog - Inbound messages with attachments from suspicious domains
>       - macos:unifiedlog - Execution of Terminal, osascript, or other interpreters originating from Mail or Preview
>       - macos:unifiedlog - Attachment files written to ~/Downloads or temporary folders
>     - Mutable Elements
>       - ExecutionDelayThreshold - Time delay between attachment download and execution considered suspicious.
>       - SuspiciousParentApps - Parent processes expected to rarely spawn child processes (e.g., Mail.app, Preview.app).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN0662-analytic-0662|AN0662 - Adversary modifies website or application-hosted content via unauthorized file changes or script injections, often by exploiting web servers or CMS access.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Application - Unexpected web application errors or CMS logs showing modification to index.html, default.aspx, or other public-facing files
>     - Mutable Elements
>       - target_filenames - Environment-specific naming of defacement-prone files like 'index.html', 'main.css', 'app.js'.
>       - TimeWindow - Detection based on rapid sequence of file writes and script injections within short time intervals.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0674-analytic-0674|AN0674 - Monitor for abnormal certificate enrollment events in identity platforms, unexpected use of token-signing certificates, and unusual CA configuration modifications.]]
>     - Log Sources
>       - azure:signinlogs - Add certificate credential, Update certificate credential
>       - m365:unified - certificate added or modified in application credentials
>     - Mutable Elements
>       - GeoContext - Detect certificate-related changes occurring from unusual geographic locations.
>       - Thresholds - Adjust enrollment/issuance request volume thresholds per tenant size.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0066-active-directory-object-modification|Active Directory Object Modification]]
>   - [[kb/mitre/analytics/AN0680-analytic-0680|AN0680 - Unusual or excessive database/table exports from SaaS database platforms (e.g., Snowflake, Firebase, BigQuery, Airtable) by users or apps not in known analytics or dev groups. D...]]
>     - Log Sources
>       - saas:Snowflake - QUERY: Large or repeated SELECT * queries to sensitive tables
>       - m365:unified - Bulk downloads or API extractions from Microsoft-hosted data repositories (e.g., Dynamics 365)
>     - Mutable Elements
>       - BaselineQueryTemplates - Query hash or shape for common BI/ETL jobs to reduce false positives
>       - OffHoursAccessWindow - Window to define after-hours activity thresholds for DB access
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0683-analytic-0683|AN0683 - Monitor call log records from corporate devices for unusual or unauthorized numbers, especially repeated calls to/from known malicious phone numbers. Correlate with subsequent s...]]
>     - Log Sources
>       - ApplicationLog:CallRecords - Outbound or inbound calls to high-risk or blocklisted numbers
>     - Mutable Elements
>       - PhoneNumberBlocklist - List of known malicious or suspicious phone numbers; must be tuned per environment
>       - TimeWindow - Threshold for correlating call events with subsequent suspicious system activity
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0684-analytic-0684|AN0684 - Audit VoIP/SIP logs for suspicious outbound calls or call setup messages to unusual endpoints. Correlate with user activity such as browser execution or package installation fol...]]
>     - Log Sources
>       - networkdevice:syslog - SIP REGISTER, INVITE, or unusual call destination metadata
>     - Mutable Elements
>       - CallDestinationPatterns - Regular expressions or rules for spotting abnormal call destinations
>       - UserContext - Expected users who initiate VoIP traffic vs. anomalous accounts
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0685-analytic-0685|AN0685 - Monitor Facetime, iMessage, or SIP client logs for anomalous voice call attempts. Link to subsequent user execution events (downloads, RMM installs) triggered post-call.]]
>     - Log Sources
>       - macos:unifiedlog - Outgoing or incoming calls with non-standard caller IDs or unusual metadata
>     - Mutable Elements
>       - CallerIDPatterns - Patterns of spoofed caller IDs that must be tuned based on region and telecom provider
>       - PayloadCorrelation - Define what follow-on events (browser downloads, execution) to correlate with call logs
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0686-analytic-0686|AN0686 - Correlate MFA push fatigue or unusual consent grant attempts with call activity where adversaries may have socially engineered the user over voice.]]
>     - Log Sources
>       - m365:unified - Unusual MFA requests or OAuth consent events temporally aligned with user-reported vishing call
>     - Mutable Elements
>       - MFARequestThreshold - Number of MFA push requests within a timeframe aligned to a suspicious call
>       - ConsentGrantPatterns - Unusual OAuth consent URLs or delegated scopes
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0737-analytic-0737|AN0737 - Detects mailbox manipulation or deletion via PowerShell (e.g., Remove-MailboxExportRequest), file deletion from Outlook data stores (Unistore.db), or tampering with quarantined...]]
>     - Log Sources
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - WinEventLog:Sysmon - EventCode=23
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - m365:exchange - Transport Rule Modification
>     - Mutable Elements
>       - MailstorePath - Outlook files in AppData\Local\Comms\Unistore\data
>       - TransportRuleNames - Target suspicious rule changes (e.g., header removal)
>       - PowerShellCommandMatch - Regex match on `Remove-MailboxExportRequest` and similar Exchange cmdlets
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0740-analytic-0740|AN0740 - Detects Exchange Online or on-prem transport rule changes (e.g., header stripping) and mailbox export cleanup via `Remove-MailboxExportRequest`, as well as admin actions via Exc...]]
>     - Log Sources
>       - m365:exchange - Admin Audit Logs, Transport Rules
>       - WinEventLog:PowerShell - Exchange Cmdlets
>     - Mutable Elements
>       - CmdletFilter - Include `New-TransportRule`, `Set-TransportRule`, `Remove-*` actions
>       - UserRoleScope - Track role assignments for admins performing deletions
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0793-analytic-0793|AN0793 - Monitor mail server logs (Postfix, Sendmail, Exim) for anomalous From headers mismatching authenticated SMTP identities. Detect abnormal relay attempts, spoofed envelope-from va...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Processes executing sendmail/postfix with forged headers
>       - Application:Mail - Mismatch between authenticated username and From header in email
>     - Mutable Elements
>       - KnownRelayHosts - Filter trusted relays or automated notification systems from impersonation alerts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0794-analytic-0794|AN0794 - Monitor Mail.app activity or unified logs for anomalous SMTP usage, including mismatches between display name and authenticated AppleID or Exchange credentials. Detect use of th...]]
>     - Log Sources
>       - macos:unifiedlog - Mail.app or third-party clients sending messages with mismatched From headers
>     - Mutable Elements
>       - TrustedMailClients - Allowlist known third-party clients used for legitimate email activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0795-analytic-0795|AN0795 - Monitor SaaS mail platforms (Google Workspace, M365, Okta-integrated apps) for SendAs/SendOnBehalfOf operations where the delegated permissions are unusual or newly granted. Det...]]
>     - Log Sources
>       - gcp:workspaceaudit - SendAs: Outbound messages with alias identities that differ from primary account
>     - Mutable Elements
>       - DelegationBaseline - Maintain baseline of normal SendAs/SendOnBehalf relationships to reduce false positives.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0796-analytic-0796|AN0796 - Monitor Office Suite applications (Outlook, Word mail merge, Excel macros) for abnormal automated message sending, especially when macros or scripts trigger email delivery. Dete...]]
>     - Log Sources
>       - m365:unified - SendOnBehalf/SendAs: Office Suite initiated messages using impersonated identities
>     - Mutable Elements
>       - MacroExecutionThreshold - Threshold for correlating macro execution with email sending activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0815-analytic-0815|AN0815 - Detects registration of new PTA agents, conditional access changes disabling hybrid MFA enforcement, or suspicious updates to AD FS token-signing configurations.]]
>     - Log Sources
>       - azure:signinlogs - Register PTA Agent or Modify AD FS trust
>       - m365:unified - New agent registration by non-admin user
>     - Mutable Elements
>       - PrivilegedRoles - Roles authorized to configure PTA/AD FS integrations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0010-user-account-modification|User Account Modification]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0817-analytic-0817|AN0817 - Detects tenant-wide authentication or conditional access changes that weaken hybrid identity enforcement, including disabling AD FS or bypassing hybrid MFA policies.]]
>     - Log Sources
>       - m365:unified - Modify Federation Settings or Update Authentication Policy
>     - Mutable Elements
>       - PolicyScope - Scope of authentication and federation policies to be monitored.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN0818-analytic-0818|AN0818 - Detects suspicious changes to SAML/OAuth federation configurations, such as new signing certificates, altered endpoints, or claims issuance rules granting elevated privileges.]]
>     - Log Sources
>       - saas:okta - Federation configuration update or signing certificate change
>     - Mutable Elements
>       - FederationEndpoints - Federation/SAML endpoints monitored for modification.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN0850-analytic-0850|AN0850 - Exploitation of system or application vulnerability (e.g., CVE-based exploit) followed by service crash, restart, or repeated failure within a short time frame, impacting applic...]]
>     - Log Sources
>       - WinEventLog:Application - EventCode=1000
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:System - EventCode=7031, 7034
>     - Mutable Elements
>       - TimeWindow - Time window between repeated service crashes or restarts (e.g., 5 crashes within 1 hour)
>       - TargetApplication - Critical applications to monitor based on environment (e.g., web server, database, VPN)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0060-service-creation|Service Creation]]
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
>   - [[kb/mitre/analytics/AN0852-analytic-0852|AN0852 - Application crash or repeated restart cycle triggered by malformed input or exploit file, observed via unified logs and process crash monitoring.]]
>     - Log Sources
>       - macos:unifiedlog - Crash log entries for a process receiving malformed input or known exploit patterns
>       - macos:unifiedlog - Unusual child process tree indicating attempted recovery after crash
>     - Mutable Elements
>       - CrashSignature - Binary crash hash or affected dylib for distinguishing malicious faults from benign ones
>       - InputVector - File, IPC, or network-based input that may be triggering exploitation (e.g., PDF file, POST request)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN1008-analytic-1008|AN1008 - Detect abnormally high volume of inbound email messages or repetitive attachments being delivered to a single mailbox within a short time window. Defenders should look for anoma...]]
>     - Log Sources
>       - m365:unified - Send/Receive: Unusual spikes in inbound messages to a single recipient
>       - WinEventLog:Sysmon - EventCode=11
>     - Mutable Elements
>       - TimeWindow - Defines the aggregation interval (e.g., 5 minutes, 1 hour) for detecting spikes in inbound email traffic.
>       - RecipientThreshold - Defines maximum number of acceptable messages per user before triggering anomaly.
>       - AttachmentSizeThreshold - Defines the size threshold for repetitive attachments to be flagged.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1009-analytic-1009|AN1009 - Monitor mail server logs (e.g., Postfix, Sendmail) for excessive connections or inbound message counts targeting a single recipient. Correlate with repetitive attachment storage...]]
>     - Log Sources
>       - auditd:SYSCALL - File creation events in /var/mail or /var/spool/mail exceeding baseline thresholds
>       - Application:Mail - High-frequency inbound mail activity to a specific recipient address
>     - Mutable Elements
>       - MailVolumeThreshold - Tunable value for the maximum acceptable emails per minute per user.
>       - AttachmentPatternList - List of suspicious attachment extensions that may be abused for repetitive delivery.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1010-analytic-1010|AN1010 - Detect abnormal use of email clients (e.g., Outlook, Thunderbird) showing mass arrival of messages or repetitive attachments being locally stored. Correlate message volume with...]]
>     - Log Sources
>       - m365:exchange - MailDelivery: High-frequency delivery of messages or attachments to a single recipient
>     - Mutable Elements
>       - UserContext - Context for distinguishing between VIP or sensitive recipients and general users.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1011-analytic-1011|AN1011 - Monitor unified logs and Mail.app activity for repetitive incoming messages with attachments. Defenders should look for large volumes of incoming mail stored under ~/Library/Mai...]]
>     - Log Sources
>       - macos:unifiedlog - Repetitive inbound email delivery activity logged within a short time window
>       - fs:fsusage - create: Attachment file creation in ~/Library/Mail directories
>     - Mutable Elements
>       - FileCountThreshold - Threshold for repetitive attachment files created within a defined interval.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN1052-analytic-1052|AN1052 - Execution of PowerShell commands that modify mailbox permissions using Exchange cmdlets (e.g., Add-MailboxPermission), often tied to BEC or post-compromise persistence.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - m365:unified - PowerShell: Add-MailboxPermission
>     - Mutable Elements
>       - PowerShellCmdletFilter - Exchange cmdlets to include or exclude based on scope (e.g., Add-MailboxPermission, Set-MailboxFolderPermission).
>       - ExecutionParent - Flag suspicious script or interactive shell launch by non-admins.
>       - TimeWindow - Window in which Add-MailboxPermission is followed by anomalous usage (e.g., SendAs events).
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN1104-analytic-1104|AN1104 - Adversary uses 'esxcli software vib list' to enumerate installed VIBs, drivers, and modules.]]
>     - Log Sources
>       - esxi:shell - esxcli software vib list
>       - esxi:hostd - Host daemon command log entries related to vib enumeration
>     - Mutable Elements
>       - HostAccessMode - Detection may vary based on whether enumeration is local or remote.
>       - ScriptChain - Presence of enumeration in broader scripted sequence.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1116-analytic-1116|AN1116 - Office-based persistence via Office template macros, Outlook forms/rules/homepage, or registry-persistent scripts. Adversary modifies registry keys or Office application directo...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=13, 14
>       - WinEventLog:Application - Outlook rule creation, form load, or homepage redirection
>     - Mutable Elements
>       - ParentProcessName - Tune based on expected Office process tree (e.g., WINWORD.EXE spawning cmd.exe)
>       - RegistryPath - Specific keys related to Office startup such as Outlook Today, AddIns, or Template Macros
>       - TimeWindow - Window of process execution after user login or Outlook launch
>       - UserContext - Detect persistence within high-value user mailboxes (e.g., admin, finance, C-suite)
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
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
>   - [[kb/mitre/analytics/AN1167-analytic-1167|AN1167 - Repetitive triggering of GUI or backend application workflows that cause increased CPU/memory usage, logged in unified logs as spin reports or crash dumps.]]
>     - Log Sources
>       - macos:unifiedlog - Application errors or resource contention from excessive frontend or script invocation
>       - macos:osquery - Rapid spawning of resource-heavy applications (e.g., Preview, Safari, Office)
>     - Mutable Elements
>       - SpinReportCount - Threshold for number of system spin/crash reports in a defined window.
>       - HeavyAppReopenRate - Frequency of user or script reopening GUI-heavy apps.
>     - Data Components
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
>   - [[kb/mitre/analytics/AN1202-analytic-1202|AN1202 - Monitor email message traces and headers for failed SPF, DKIM, or DMARC checks indicating spoofed sender identities. Correlate abnormal sender domains or mismatched return-paths...]]
>     - Log Sources
>       - m365:messagetrace - AuthenticationDetails=fail OR SPF=fail OR DKIM=fail OR DMARC=fail
>     - Mutable Elements
>       - SpoofScoreThreshold - Defines sensitivity to SPF/DKIM/DMARC failures; higher thresholds reduce false positives but may miss stealthier spoofing.
>       - MonitoredDomains - Specifies which domains to enforce strict validation against; enterprise-specific tuning may be required.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1203-analytic-1203|AN1203 - Detects spoofed emails by analyzing mail server logs (e.g., Postfix, Sendmail) for mismatched header fields, failed SPF/DKIM checks, and anomalies in SMTP proxy logs. Defender o...]]
>     - Log Sources
>       - linux:syslog - SPF fail OR DKIM fail OR DMARC fail OR mismatched from_domain vs return_path_domain
>     - Mutable Elements
>       - SenderDomainWhitelist - Defines approved sender domains to suppress alerts for expected mismatches, reducing false positives.
>       - TimeWindow - Sets correlation period for repeated spoofing attempts to flag campaigns vs. isolated misconfigurations.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1204-analytic-1204|AN1204 - Detects suspicious inbound mail traffic where SPF/DKIM/DMARC authentication fails or where sender and return-path domains mismatch, observable in Apple Mail unified logs or MDM-...]]
>     - Log Sources
>       - macos:unifiedlog - SPF fail OR DKIM fail OR DMARC fail OR mismatched header vs envelope domains
>     - Mutable Elements
>       - RecipientSensitivity - Allows tuning based on which users (e.g., executives, finance staff) receive stricter spoofing detection policies.
>       - HeaderMismatchTolerance - Defines tolerance for minor discrepancies in domain alignment, balancing detection with usability.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1205-analytic-1205|AN1205 - Correlates Office 365 or Google Workspace audit logs for spoofed sender addresses, failed email authentication, and anomalies in message delivery metadata. Defender observes fai...]]
>     - Log Sources
>       - saas:email - AuthenticationFailures (SPF/DKIM/DMARC) OR Domain Mismatch
>     - Mutable Elements
>       - MessageVolumeThreshold - Defines thresholds for spoofed messages volume before alerts trigger, reducing noise for isolated misconfigs.
>       - TargetedUserGroups - Restricts higher-sensitivity detection to high-value groups (executives, admins, finance) for efficiency.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1260-analytic-1260|AN1260 - Adversary adds federated identity provider (IdP) or modifies tenant domain authentication from Managed to Federated. Detected via API, PowerShell, or Admin Portal through federa...]]
>     - Log Sources
>       - m365:unified - Set federation settings on domain|Set domain authentication|Add federated identity provider
>       - azure:signinlogs - OperationName=SetDomainAuthentication OR Update-MsolFederatedDomain
>     - Mutable Elements
>       - OperationName - Identify rare trust-modification operations (SetDomainAuthentication, Update-MsolFederatedDomain).
>       - InitiatedBy - Flag federated trust changes performed by unknown users, service principals, or tokens.
>       - UserAgent - Separate scripted/API interactions from GUI-based administrative changes.
>       - TimeWindow - Correlate trust change to federated login or SAML token injection within short window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1311-analytic-1311|AN1311 - Monitors Mail.app database or maildir file access, automation via AppleScript, and abnormal mail rule creation using scripting or UI automation frameworks.]]
>     - Log Sources
>       - macos:unifiedlog - Mail or AppleScript subsystem
>       - macos:endpointsecurity - es_event_open, es_event_exec
>     - Mutable Elements
>       - ScriptProcessNameList - Script interpreters or automation tools (osascript, Automator, etc.)
>       - WatchedMailFiles - Mail.app SQLite DB or .emlx directory
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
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
>   - [[kb/mitre/analytics/AN1350-analytic-1350|AN1350 - Behavioral chain: (1) delegated administration offers/relationships created or modified by partner tenants; (2) mailbox delegation/impersonation enabled; (3) follow-on access fr...]]
>     - Log Sources
>       - m365:unified - Add-DelegatedAdmin, Set-PartnerOfRecord, Add-MailboxPermission, Set-OrganizationRelationship
>       - azure:signinlogs - InteractiveUser, NonInteractiveUser
>     - Mutable Elements
>       - MailboxDelegateAllowList - Specific mailboxes third-parties may manage.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0067-logon-session-creation|Logon Session Creation]]
>   - [[kb/mitre/analytics/AN1362-analytic-1362|AN1362 - Monitor server and endpoint logs for unusual outbound network connections to cryptocurrency nodes, unauthorized scripts accessing financial systems, or automation targeting paym...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of curl, wget, or custom scripts accessing financial endpoints
>       - linux:syslog - Authentication attempts into finance-related servers from unusual IPs or times
>     - Mutable Elements
>       - KnownFinanceIPs - Whitelisted IPs for finance-related traffic to reduce noise.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN1363-analytic-1363|AN1363 - Monitor unified logs for access to payment applications, browser plug-ins, or Apple Pay services from non-standard processes. Detect anomalous use of Automator scripts or keycha...]]
>     - Log Sources
>       - macos:unifiedlog - Non-standard processes invoking financial applications or payment APIs
>       - macos:unifiedlog - Anomalous keychain access attempts targeting payment credentials
>     - Mutable Elements
>       - MonitoredApps - Financial or payment applications to explicitly monitor for unauthorized use.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1364-analytic-1364|AN1364 - Monitor SaaS financial systems (e.g., QuickBooks, Workday, SAP S/4HANA cloud) for unauthorized access, rule changes, or mass export of financial data. Detect anomalous transfers...]]
>     - Log Sources
>       - saas:finance - Transaction/Transfer: Unusual or large transactions initiated outside business hours or by unusual accounts
>     - Mutable Elements
>       - TransactionThreshold - Customizable monetary threshold above which financial transactions should be flagged.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1365-analytic-1365|AN1365 - Monitor email and document management systems for fraudulent invoices, impersonation of vendors, or BEC-style payment redirections. Detect abnormal editing of invoice templates,...]]
>     - Log Sources
>       - m365:unified - MailSend: Outlook messages with suspicious subject/body terms (e.g., urgent payment, wire transfer) targeting finance teams
>       - m365:office - Anomalous editing of invoice or payment document templates
>     - Mutable Elements
>       - FraudTerms - Adjustable keyword list for email and document fraud detection.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1388-analytic-1388|AN1388 - Malicious macros or embedded objects hidden within Office documents by renaming streams or using hidden OLE objects. Defender view: detection of hidden macro streams or objects...]]
>     - Log Sources
>       - m365:unified - Detection of hidden macro streams or SetHiddenAttribute actions
>     - Mutable Elements
>       - MacroScope - Tune detection to specific Office apps and document types where macros are disallowed.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1405-analytic-1405|AN1405 - Detects automation macros or VBA scripts in documents that access browser file paths, read cookie data, or attempt to exfiltrate browser session tokens over HTTP.]]
>     - Log Sources
>       - m365:unified - RunMacro
>       - WinEventLog:Sysmon - EventCode=2
>     - Mutable Elements
>       - MacroTargetPath - Files or directories macros are attempting to access
>       - HTTPDestinationIPList - List of IPs or domains that are uncommon for macro-based HTTP POSTs
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1425-analytic-1425|AN1425 - Unusual OAuth app registration followed by user-granted OAuth tokens and subsequent high-privilege resource access via those tokens.]]
>     - Log Sources
>       - azure:audit - App registrations or consent grants by abnormal users or at unusual times
>     - Mutable Elements
>       - ConsentScope - Tunable based on risky or privileged scopes in the environment
>       - AppUserRatio - Threshold of how many users have authorized a given app
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN1472-analytic-1472|AN1472 - Detects behavioral sequence where an adversary gains elevated privileges and clears event logs using native binaries (e.g., wevtutil), PowerShell, or direct file deletion of .ev...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=1102
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=23
>     - Mutable Elements
>       - TimeWindow - Time range between log-clearing command and 1102 event; tunable to reduce false positives
>       - UserContext - Filter by admin/elevated users; allow tuning to detect abuse of high-privilege accounts
>       - CommandLinePattern - Match common variations of log-clearing commands like `Remove-EventLog`, `wevtutil cl`
>       - TargetLogName - Scope detection to Security, System, Application, or custom logs based on environment
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0040-file-deletion|File Deletion]]
>   - [[kb/mitre/analytics/AN1475-analytic-1475|AN1475 - Malicious VIB installation for persistence via `esxcli software vib install` using `--force` or `--no-sig-check`, enabling custom startup scripts or firewall rules. Behavior cha...]]
>     - Log Sources
>       - esxi:esxupdate - /var/log/esxupdate.log contains VIB installed with `--force` or `--no-sig-check` and non-standard acceptance levels
>       - esxi:shell - `esxcli software vib install` with `--force` or `--no-sig-check` from shell history or `shell.log`
>       - linux:fim - Changes to /etc/rc.local.d/local.sh or creation of unexpected startup files in persistent partitions (/etc/init.d, /store, /locker)
>     - Mutable Elements
>       - AcceptanceLevel - Some environments may intentionally permit CommunitySupported or unsigned VIBs—filter by known allowed publishers.
>       - InstallCommandThreshold - Set alerting thresholds for frequency of VIB install attempts per host/user/time window.
>       - StartupPathRegex - Tune regex for monitoring startup file locations based on ESXi image customization.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1497-analytic-1497|AN1497 - Processes (e.g., bash, python, custom binaries) dynamically linking libcrypto/libssl for RSA key exchange, then creating external connections with abnormal certificate validatio...]]
>     - Log Sources
>       - auditd:SYSCALL - execve or socket/connect system calls for processes using RSA handshake
>       - linux:syslog - Non-standard processes negotiating SSL/TLS key exchanges
>       - linux:osquery - Processes linked with libssl/libcrypto performing network activity
>     - Mutable Elements
>       - ExpectedCryptoLibs - Baseline libraries that normally handle asymmetric crypto.
>       - TrafficAsymmetryRatio - Threshold for client-heavy data sending vs server.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1499-analytic-1499|AN1499 - VMware services (hostd, vpxa) unexpectedly negotiating asymmetric crypto sessions to external endpoints outside vCenter or update servers. Defender sees encrypted handshakes in...]]
>     - Log Sources
>       - esxi:vpxd - ESXi process initiating asymmetric handshake with external host
>       - esxcli:network - Socket inspection showing RSA key exchange outside baseline endpoints
>     - Mutable Elements
>       - BaselineMgmtHosts - Expected external endpoints (vCenter, update repos).
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN1507-analytic-1507|AN1507 - Installation of malicious IIS/Apache/SQL server modules that later execute command-line interpreters or establish outbound connections.]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4698
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Application - Unusual DLL/plugin registration for IIS/SQL/Apache or unexpected error logs
>     - Mutable Elements
>       - TimeWindow - Time delta between module install and process execution (e.g., persistence delay).
>       - ParentProcessName - Custom server wrapper processes or renamed webserver processes may require tuning.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN1510-analytic-1510|AN1510 - Use of ESXi web interface plugins or vSphere extensions to embed persistent malicious scripts or services.]]
>     - Log Sources
>       - esxi:hostd - New extension/module install with unknown vendor ID
>       - esxi:vmkernel - Unexpected restarts of management agents or shell access
>     - Mutable Elements
>       - PluginVendorName - Whitelist known vendor plug-in names for extension correlation
>       - AccessVector - Limit exposure of plugin installation via HTTPS or SSH
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN1581-analytic-1581|AN1581 - Detects user activity that shares or syncs files with external domains via link generation, OneDrive external sharing, or file transfer actions involving non-whitelisted partner...]]
>     - Log Sources
>       - m365:unified - SharingSet
>       - m365:unified - AnonymousLinkCreated
>       - m365:unified - FileAccessed
>     - Mutable Elements
>       - ExternalDomainList - Known partner or adversarial cloud identities/domains
>       - TimeWindow - Duration between file access and external sharing
>       - SharingMethod - Type of link (anonymous, internal, organization-wide) to alert on
>     - Data Components
>       - [[kb/mitre/data-components/DC0023-cloud-storage-modification|Cloud Storage Modification]]
>       - [[kb/mitre/data-components/DC0027-cloud-storage-metadata|Cloud Storage Metadata]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1591-analytic-1591|AN1591 - Creation of email forwarding/redirect rules in Exchange Online via New-InboxRule or transport rule cmdlets, including auto-forwarding address field usage.]]
>     - Log Sources
>       - m365:unified - New-InboxRule, Set-InboxRule
>       - m365:messagetrace - X-MS-Exchange-Organization-AutoForwarded
>     - Mutable Elements
>       - ForwardingSMTPAddress - Destination domain may vary; commonly tuned per org policies.
>       - ActorId - Differentiate service/admin users vs standard user population.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>       - [[kb/mitre/data-components/DC0070-cloud-service-metadata|Cloud Service Metadata]]
>   - [[kb/mitre/analytics/AN1634-analytic-1634|AN1634 - Detects kernel- or user-space exploitation attempts targeting auditd, AV daemons, or security monitoring agents. Defender observation includes unexpected segfaults, privilege es...]]
>     - Log Sources
>       - auditd:SYSCALL - execve: Execution of suspicious exploit binaries targeting security daemons
>       - linux:syslog - Segfaults, kernel oops, or crashes in security software processes
>     - Mutable Elements
>       - WatchedBinaries - List of critical security daemons (e.g., auditd, falco, AV agents) to monitor for exploitation.
>       - CrashPatterns - Regex or patterns for kernel/syslog errors correlated with exploitation attempts.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1635-analytic-1635|AN1635 - Detects exploitation of macOS security and integrity services, such as Gatekeeper, XProtect, or EDR agents. Defender observations include unsigned processes attempting privilege...]]
>     - Log Sources
>       - macos:unifiedlog - Abnormal terminations of com.apple.security.* or 3rd-party security daemons
>       - macos:osquery - execve: Unsigned or unnotarized processes launched with high privileges
>     - Mutable Elements
>       - SecurityDaemons - Monitored Apple and third-party EDR/AV daemon names.
>       - UnsignedProcessThreshold - Number of unsigned high-privilege executions before alerting.
>     - Data Components
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1636-analytic-1636|AN1636 - Detects exploitation of IaaS cloud security boundaries to evade defense controls. Defender perspective includes anomalous API calls that bypass audit logging, disable monitoring...]]
>     - Log Sources
>       - AWS:CloudTrail - StopLogging, DeleteTrail, UpdateTrail: API calls that disable or modify logging services
>     - Mutable Elements
>       - CriticalAPIs - List of sensitive cloud API operations that should be rare and tightly monitored.
>       - TimeWindow - Duration for correlation of API exploitation with sudden logging gaps.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1637-analytic-1637|AN1637 - Detects adversary abuse of SaaS platform vulnerabilities to bypass logging, monitoring, or consent boundaries. Defender perspective focuses on abnormal application integration e...]]
>     - Log Sources
>       - m365:unified - ApplicationModified, ConsentGranted: Unexpected app consent or modification events linked to security evasion
>     - Mutable Elements
>       - MonitoredApps - Applications and integrations expected in the environment; deviations may be suspect.
>       - ConsentAnomalyThreshold - Threshold for anomalous OAuth or app consent events before flagging exploitation.
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN1942-analytic-1942|AN1942 - Monitor for suspicious network traffic that could be indicative of adversary reconnaissance, such as rapid successions of requests indicative of web crawling and/or large quanti...]]
>     - Log Sources
>       - Application Log - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN1997-analytic-1997|AN1997 - Monitor network data for uncommon data flows. Processes utilizing the network that do not normally have network communication or have never been seen before are suspicious. Moni...]]
>     - Log Sources
>       - Network Traffic - None
>       - Application Log - None
>       - Network Traffic - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN2018-analytic-2018|AN2018 - Monitor call logs from corporate devices to identify patterns of potential voice phishing, such as calls to/from known malicious phone numbers.]]
>     - Log Sources
>       - Application Log - None
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
>   - [[kb/mitre/analytics/AN2033-analytic-2033|AN2033 - Detects suspicious inbound communications or collaboration requests followed by rapid sensitive user actions such as file sharing changes, macro enablement, OAuth consent, crede...]]
>     - Log Sources
>       - m365:unified - MailItemsAccessed; AddedInboxRule; ConsentToApplication; SharingSet
>       - m365:exchange - External sender message followed by user action involving links or attachments
>       - m365:teams - External chat request or new tenant communication preceding approval activity
>     - Mutable Elements
>       - ActionAfterMessageWindow - Time window between inbound communication and sensitive action
>       - TrustedDomainAllowlist - Known legitimate vendors or partner domains
>       - ApprovalAmountThreshold - Monetary threshold for finance workflows
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]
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
>   - [[kb/mitre/analytics/AN2042-analytic-2042|AN2042 - Detects exploitation or abuse of SaaS security workflows resulting in disabled alerts, reduced retention, bypassed enforcement, role escalation, or tokenized persistence that we...]]
>     - Log Sources
>       - saas:okta - policy.rule.update;system.log.disable;admin.role.assign
>       - m365:unified - Set-AdminAuditLogConfig;New-ApplicationAccessPolicy;ConsentToApplication
>     - Mutable Elements
>       - PrivilegedActorAllowlist - Approved admins allowed to change controls
>       - RetentionChangeThreshold - Minimum acceptable logging retention
>     - Data Components
>       - [[kb/mitre/data-components/DC0038-application-log-content|Application Log Content]]

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - android:logcat - Default IME active or bound to <pkg> (InputMethodManager reports imeId=<pkg>)
> - android:logcat - Default IME changed/active: imeId=<pkg>, onStartInput/onFinishInput high frequency. TYPE_APPLICATION_OVERLAY|addView .* showing on top of package <otherPkg>
> - android:logcat - Default IME active imeId=<pkg>; frequent onStartInput/commitText calls
> - android:logcat - addView TYPE_APPLICATION_OVERLAY|TYPE_APPLICATION_ATTACHED_DIALOG shown over <target_pkg>
> - android:logcat - Secure/Global reads of device_policy_manager, accessibility_enabled, default_vpn, always_on_vpn
> - android:logcat - Task switch from browser/custom tab to handler immediately after OAuth return
> - android:logcat - ACTION_OPEN_DOCUMENT_TREE / ACTION_OPEN_DOCUMENT invoked without user gesture or repeatedly in background
> - Application Log - None
> - Application:Mail - smtpd$.*$: .*from=[.*@internaldomain.com](mailto:.*@internaldomain.com) to=[.*@internaldomain.com](mailto:.*@internaldomain.com)
> - Application:Mail - Inbound messages with anomalous headers, spoofed SPF/DKIM failures
> - Application:Mail - Inbound emails containing hyperlinks from suspicious sources
> - Application:Mail - Inbound email attachments logged from MTAs with suspicious metadata
> - Application:Mail - Mismatch between authenticated username and From header in email
> - Application:Mail - High-frequency inbound mail activity to a specific recipient address
> - ApplicationLog:API - Docker/Kubernetes API access from external sources
> - ApplicationLog:CallRecords - Outbound or inbound calls to high-risk or blocklisted numbers
> - ApplicationLog:EntraIDPortal - DeviceRegistration events
> - ApplicationLog:IIS - IIS W3C logs in C:\inetpub\logs\LogFiles\W3SVC* (spikes in 5xx, RCE/SQLi/path traversal/JNDI patterns)
> - ApplicationLog:Ingress - Kubernetes NGINX/Envoy ingress controller logs with anomalous payloads and 5xx spikes
> - ApplicationLog:Intune/MDM Logs - Enrollment events (e.g., MDMDeviceRegistration)
> - ApplicationLog:MailServer - Unexpected additions of sieve rules or filtering directives
> - ApplicationLog:Outlook - Outlook client-level rule creation actions not consistent with normal user activity
> - ApplicationLog:WebServer - /var/log/httpd/access_log, /var/log/apache2/access.log, /var/log/nginx/access.log with exploit indicators and burst errors
> - AWS:CloudTrail - SendEmail
> - AWS:CloudTrail - InvokeModel
> - AWS:CloudTrail - InvokeFunction: Unexpected or repeated invocation of functions not tied to known workflows
> - AWS:CloudTrail - CreateUser|AttachRolePolicy|CreateAccessKey|UpdateAssumeRolePolicy|CreateLoginProfile
> - AWS:CloudTrail - StopLogging, DeleteTrail, UpdateTrail: API calls that disable or modify logging services
> - AWS:CloudWatch - Repeated crash pattern within container or instance logs
> - AWS:CloudWatch - Elevated 5xx response rates in application logs or gateway layer
> - azure:activity - Add role assignment / ElevateAccess / Create service principal
> - azure:audit - App registrations or consent grants by abnormal users or at unusual times
> - azure:signinlogs - ConsentGrant: Suspicious consent grants to non-approved or unknown applications
> - azure:signinlogs - Modify Conditional Access Policy
> - azure:signinlogs - Register PTA Agent or Modify AD FS trust
> - azure:signinlogs - Resource access initiated using application credentials, not user accounts
> - docker:daemon - container_create,container_start
> - docker:events - Container exited with non-zero code repeatedly in short period
> - docker:runtime - execution of cloud CLI tool (e.g., aws, az) inside container
> - EDR:detection - ThreatDetected, QuarantineLog
> - EDR:detection - ThreatLog
> - esxi:esxupdate - /var/log/esxupdate.log contains VIB installed with `--force` or `--no-sig-check` and non-standard acceptance levels
> - esxi:hostd - /var/log/hostd.log anomalies (faults, crashes, restarts) around inbound connections
> - esxi:hostd - Keywords: 'Backtrace','Signal 11','PANIC','hostd restarted','assert' or 'Service terminated unexpectedly' in /var/log/hostd.log, /var/log/vmkernel.log, /var/log/syslog.log.
> - esxi:hostd - unexpected script/command invocations via hostd
> - esxi:hostd - Guest Operations API invocation: StartProgramInGuest, ListProcessesInGuest, ListFileInGuest, InitiateFileTransferFromGuest
> - esxi:hostd - unexpected script invocations producing long encoded strings
> - esxi:hostd - Host daemon command log entries related to vib enumeration
> - esxi:hostd - New extension/module install with unknown vendor ID
> - esxi:vmkernel - vmkernel / OpenSLP logs for malformed requests
> - esxi:vpxd - Symmetric crypto routines triggered for external session
> - esxi:vpxd - ESXi process initiating asymmetric handshake with external host
> - gcp:workspaceaudit - SendAs: Outbound messages with alias identities that differ from primary account
> - iOS:unifiedlog - Repeated or large UIPasteboard reads; background pasteboard access shortly before packaging
> - iOS:unifiedlog - UIPasteboard read (general/string/data) by <bundle_id>; repeated reads or background access
> - iOS:unifiedlog - UIWindow/UIView events indicating secure text entry focus, editingChanged bursts, unexpected firstResponder cycling
> - iOS:unifiedlog - Secure text entry focus and editingChanged bursts not typical for the app
> - iOS:unifiedlog - Presentation of credential-like view (UIAlertController with text fields / custom modal) not backed by system auth controller; frequent editingChanged in secureTextEntry fields
> - iOS:unifiedlog - Repeated canOpenURL checks across diverse schemes (≥N within short window)
> - iOS:unifiedlog - UIDocumentPickerViewController presented repeatedly without foreground interaction or with short dwell time
> - iOS:unifiedlog - repeated sandbox denials related to restricted process/system interfaces consistent with process-table querying attempts
> - iOS:unifiedlog - security-relevant kernel log messages indicating restricted system interface access attempts by app process (device-dependent visibility)
> - journald:Application - Segfault or crash log entry associated with specific application binary
> - journald:systemd - Repeated service restart attempts or unit failures
> - kubernetes:orchestrator - Access to orchestrator logs containing credentials (Docker/Kubernetes logs)
> - linux:cli - cleared or truncated .bash_history
> - linux:syslog - usb * new|thunderbolt|pci .* added|block.*: new .* device
> - linux:syslog - Inbound messages from webmail services containing attachments or URLs
> - linux:syslog - kernel|systemd messages indicating 'segmentation fault'|'core dumped'|'service terminated unexpectedly' for sshd, smbd, vsftpd, mysqld, httpd, etc.
> - linux:syslog - System daemons initiating encrypted sessions with unexpected destinations
> - linux:syslog - milter configuration updated, transport rule initialized, unexpected script execution
> - linux:syslog - Repetitive HTTP 408, 500, or 503 errors logged within short timeframe
> - linux:syslog - Application or browser logs (webview errors, plugin enumerations) indicating suspicious script evaluation or plugin loads
> - linux:syslog - processes binding to non-standard ports or sshd configured on unexpected port
> - linux:syslog - system daemons initiating TLS sessions outside expected services
> - linux:syslog - browser/office crash, segfault, abnormal termination
> - linux:syslog - Error/warning logs from services indicating load spike or worker exhaustion
> - linux:syslog - SPF fail OR DKIM fail OR DMARC fail OR mismatched from_domain vs return_path_domain
> - linux:syslog - suspicious DHCP lease assignment with unexpected DNS or gateway
> - linux:syslog - opened document|clicked link|segfault|abnormal termination|sandbox
> - linux:syslog - Authentication attempts into finance-related servers from unusual IPs or times
> - linux:syslog - sshd sessions with unusual port forwarding parameters
> - linux:syslog - Non-standard processes negotiating SSL/TLS key exchanges
> - linux:syslog - Module registration or stacktrace logs indicating segmentation faults or unknown module errors
> - linux:syslog - Segfaults, kernel oops, or crashes in security software processes
> - m365:exchange - Emails containing cleartext secrets (password=, api_key=, token=) shared across internal/external domains
> - m365:exchange - Transport Rule Modification
> - m365:exchange - Admin Audit Logs, Transport Rules
> - m365:exchange - MailDelivery: High-frequency delivery of messages or attachments to a single recipient
> - m365:exchange - New-InboxRule: Automation that triggers abnormal forwarding or external link generation
> - m365:exchange - MessageTrace logs
> - m365:exchange - External sender message followed by user action involving links or attachments
> - m365:mailboxaudit - Outlook rule creation or custom form deployment
> - m365:messagetrace - AuthenticationDetails=fail OR SPF=fail OR DKIM=fail OR DMARC=fail
> - m365:messagetrace - X-MS-Exchange-Organization-AutoForwarded
> - m365:purview - MailItemsAccessed & Exchange Audit
> - m365:purview - MailItemsAccessed, Search-Mailbox events
> - m365:teams - External chat request or new tenant communication preceding approval activity
> - m365:unified - Unusual form activity within Outlook client, including load of non-default forms
> - m365:unified - SendOnBehalf, MessageSend, ClickThrough, MailItemsAccessed
> - m365:unified - SendOnBehalf, MessageSend, AttachmentPreviewed
> - m365:unified - Send/Receive: Emails with suspicious sender domains, spoofed headers, or anomalous attachment types
> - m365:unified - FileAccessed: Access of email attachments by Office applications
> - m365:unified - Creation or modification of inbox rule outside of normal user behavior
> - m365:unified - Send/Receive: Inbound emails containing embedded or shortened URLs
> - m365:unified - AppRegistration: Unexpected application registration or OAuth authorization
> - m365:unified - MessageSend, MessageRead, or FileAttached events containing credential-like patterns
> - m365:unified - Set-Mailbox, Add-InboxRule, RegisterWebhook
> - m365:unified - ConsentGranted: Abuse of application integrations to mint tokens bypassing MFA
> - m365:unified - Application Consent grants, new OAuth client registrations, or unusual admin-level activities executed by a user account shortly after suspected drive-by compromise
> - m365:unified - Folder configuration updated with external or HTML-formatted Home Page via Set-MailboxFolder
> - m365:unified - PurgeAuditLogs, Remove-MailboxAuditLog
> - m365:unified - Set-CsOnlineUser or UpdateAuthPolicy
> - m365:unified - New-InboxRule or Set-InboxRule events recorded in Exchange Online
> - m365:unified - Transport rule or inbox rule creation events
> - m365:unified - GAL Lookup or Address Book download
> - m365:unified - Send/Receive: Inbound emails with attachments from suspicious or spoofed senders
> - m365:unified - certificate added or modified in application credentials
> - m365:unified - Unusual MFA requests or OAuth consent events temporally aligned with user-reported vishing call
> - m365:unified - Set federation settings on domain|Set domain authentication|Add federated identity provider
> - m365:unified - SendOnBehalf/SendAs: Emails sent where the sending identity mismatches account ownership
> - m365:unified - Set-MailboxAutoReplyConfiguration: Unexpected rule changes creating impersonated replies
> - m365:unified - SendOnBehalf/SendAs: Office Suite initiated messages using impersonated identities
> - m365:unified - Read-only configuration review from GUI
> - m365:unified - Modify Federation Settings or Update Authentication Policy
> - m365:unified - Send/Receive: Unusual spikes in inbound messages to a single recipient
> - m365:unified - PowerShell: Add-MailboxPermission
> - m365:unified - Add-MailboxPermission or Set-ManagementRoleAssignment
> - m365:unified - Set-PartnerOfRecord / CompanyAdministrator role assignments / New-DelegatedAdminRelationship
> - m365:unified - Add-DelegatedAdmin, Set-PartnerOfRecord, Add-MailboxPermission, Set-OrganizationRelationship
> - m365:unified - MailSend: Outlook messages with suspicious subject/body terms (e.g., urgent payment, wire transfer) targeting finance teams
> - m365:unified - FileAccessed, FileDownloaded, SearchQueried
> - m365:unified - Detection of hidden macro streams or SetHiddenAttribute actions
> - m365:unified - RunMacro
> - m365:unified - FileUploaded or FileCopied events
> - m365:unified - TeamsMessageAccess, TeamsExport, ExternalAppAccess
> - m365:unified - TeamsMessagesAccessedViaEDiscovery, TeamsGraphMessageExport
> - m365:unified - FileAccessed
> - m365:unified - ApplicationModified, ConsentGranted: Unexpected app consent or modification events linked to security evasion
> - m365:unified - MailItemsAccessed; AddedInboxRule; ConsentToApplication; SharingSet
> - m365:unified - Set-AdminAuditLogConfig;New-ApplicationAccessPolicy;ConsentToApplication
> - macos:jamf - RemoteCommandExecution
> - macos:unifiedlog - Device attached|enumerated VID/PID
> - macos:unifiedlog - Inbound email activity with suspicious domains or mismatched sender information
> - macos:unifiedlog - App/web server logs ingested via unified logging or filebeat (nginx/apache/node).
> - macos:unifiedlog - Received messages with embedded or shortened URLs
> - macos:unifiedlog - Received messages containing embedded links or attachments from non-enterprise services
> - macos:unifiedlog - process 'crashed'|'EXC_BAD_ACCESS' for sshd, screensharingd, httpd; launchd restarts of these daemons.
> - macos:unifiedlog - opendirectoryd crashes or abnormal authentication errors
> - macos:unifiedlog - Logs from unifiedlogging that show browser crashes, plugin enumerations, extension installs or errors around the same time as suspicious network fetches
> - macos:unifiedlog - log stream cleared or truncated
> - macos:unifiedlog - quarantine or AV-related subsystem
> - macos:unifiedlog - Repeated process crashes logged by CrashReporter or system instability logs in com.apple.console
> - macos:unifiedlog - Inbound messages with attachments from suspicious domains
> - macos:unifiedlog - Outgoing or incoming calls with non-standard caller IDs or unusual metadata
> - macos:unifiedlog - Mail.app or third-party clients sending messages with mismatched From headers
> - macos:unifiedlog - process crash, abort, code signing violations
> - macos:unifiedlog - Configuration profile modified or new profile installed
> - macos:unifiedlog - Crash log entries for a process receiving malformed input or known exploit patterns
> - macos:unifiedlog - Repetitive inbound email delivery activity logged within a short time window
> - macos:unifiedlog - Application errors or resource contention from excessive frontend or script invocation
> - macos:unifiedlog - SPF fail OR DKIM fail OR DMARC fail OR mismatched header vs envelope domains
> - macos:unifiedlog - new DHCP configuration with anomalous DNS or router values
> - macos:unifiedlog - Mail or AppleScript subsystem
> - macos:unifiedlog - opened document|clicked link|EXC_BAD_ACCESS|abort|LSQuarantine
> - macos:unifiedlog - Anomalous keychain access attempts targeting payment credentials
> - macos:unifiedlog - Abnormal terminations of com.apple.security.* or 3rd-party security daemons
> - networkdevice:controlplane - Syslog from edge devices with HTTP 500s on mgmt portal, SmartInstall events, unexpected CLI commands
> - networkdevice:syslog - config push events
> - networkdevice:syslog - SIP REGISTER, INVITE, or unusual call destination metadata
> - networkdevice:syslog - Failed authentication requests redirected to non-standard portals
> - NSM:Connections - PushNotificationSent
> - NSM:Connections - Failed password or accepted password for SSH users
> - saas:Airtable - EXPORT: User-triggered data export via GUI or API
> - saas:application - High-frequency invocation of SMS-related API endpoints from publicly accessible OTP or verification forms (e.g., Twilio: SendMessage, Cognito: AdminCreateUser) with irregular destination patterns.
> - saas:application - High-volume API calls or traffic via messaging or webhook service
> - saas:audit - Rule/ConfigChange: Auto-forward rules, delegate assignments, or changes to financial approval workflows
> - saas:audit - Application added or consent granted: Integration persisting after original user disabled
> - saas:box - User navigated to admin interface
> - saas:collaboration - MessagePosted: Suspicious links or attachment delivery via collaboration tools (Slack, Teams, Zoom)
> - saas:confluence - access.content
> - saas:email - AuthenticationFailures (SPF/DKIM/DMARC) OR Domain Mismatch
> - saas:finance - Transaction/Transfer: Unusual or large transactions initiated outside business hours or by unusual accounts
> - saas:github - Bulk access to multiple files or large volume of repo requests within short time window
> - saas:gmail - SendEmail, OpenAttachment, ClickLink
> - saas:googledrive - FileOpen / FileAccess: Event-driven script triggering on user file actions
> - saas:googleworkspace - OAuth2 authorization grants / Admin role assignments
> - saas:hubspot - contact_viewed, contact_exported, login
> - saas:okta - Conditional Access policy rule modified or MFA requirement disabled
> - saas:okta - MFAChallengeIssued
> - saas:okta - WebUI access to administrator dashboard
> - saas:okta - Federation configuration update or signing certificate change
> - saas:okta - System API Call: user.read, group.read
> - saas:okta - policy.rule.update;system.log.disable;admin.role.assign
> - saas:openai - High volume of requests to /v1/chat/completions or /v1/images/generations
> - saas:salesforce - DataExport, RestAPI, Login, ReportExport
> - saas:slack - file_upload, message_send, message_click
> - saas:slack - chat.postMessage, files.upload, or discovery API calls involving token/credential regex
> - saas:slack - OAuth token use by unknown app client_id accessing private channels or files
> - saas:slack - conversations.history, files.list, users.info, audit_logs
> - saas:slack - xternal DM or workspace invite preceding credential or approval actions
> - saas:Snowflake - QUERY: Large or repeated SELECT * queries to sensitive tables
> - saas:teams - ChatMessageSent, ChatMessageEdited, LinkClick
> - saas:zoom - unusual web session tokens and automation patterns during login
> - saas:zoom - Unexpected contact interaction preceding follow-on admin requests
> - WinEventLog:Application - Outlook errors loading or processing custom form templates
> - WinEventLog:Application - Office Add-in load errors, abnormal loading context, or unsigned add-in warnings
> - WinEventLog:Application - Outlook rule execution failure or abnormal rule execution context
> - WinEventLog:Application - Exchange Transport Service loads unusual .NET assembly or errors upon transport agent execution
> - WinEventLog:Application - Unexpected spikes in request volume, application-level errors, or thread pool exhaustion in web or API logs
> - WinEventLog:Application - Browser or plugin/application logs showing script errors, plugin enumerations, or unusual extension load events
> - WinEventLog:Application - Outlook logs indicating failure to load or render HTML page in Home Page view
> - WinEventLog:Application - EventCode=1000
> - WinEventLog:Application - Service crash, unhandled exception, or application hang warnings for critical services (e.g., IIS, DNS, SQL Server)
> - WinEventLog:Application - SCCM, Intune logs
> - WinEventLog:Application - Unexpected web application errors or CMS logs showing modification to index.html, default.aspx, or other public-facing files
> - WinEventLog:Application - VPN, Citrix, or remote access gateway logs showing external IP addresses
> - WinEventLog:Application - Outlook rule creation, form load, or homepage redirection
> - WinEventLog:Application - High-frequency errors or hangs from resource-intensive application components (e.g., .NET, IIS, Office Suite)
> - WinEventLog:Application - Exchange logs or header artifacts
> - WinEventLog:Application - Unusual DLL/plugin registration for IIS/SQL/Apache or unexpected error logs
> - WinEventLog:Security - EventCode=6416
> - WinEventLog:Security - EventCode=1102
> - WinEventLog:Security - EventCode=4663, 4670, 4656
> - WinEventLog:System - Changes to applicationhost.config or DLLs loaded by w3wp.exe
> - WinEventLog:System - Device started/installed (UMDF) GUIDs
> - WinEventLog:System - EventCode=1000
> - WinEventLog:System - EventCode=104
> - WinEventLog:System - EventCode=1341, 1342, 1020, 1063
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0038
