---
aliases:
  - "DC0021"
  - "OS API Execution"
canonical_id: "mitre:data_component:DC0021"
contains_code: false
contains_offensive_content: false
content_safety: "documentation_only"
contributors: []
execution_allowed: false
external_images_cached: false
external_references:
  -
    external_id: "DC0021"
    source_name: "mitre-attack"
    url: "https://attack.mitre.org/datacomponents/DC0021"
generated: true
generated_at: "2026-05-04T11:23:39.013318+00:00"
generated_by: "attackstack"
generator_version: "0.1.0"
html_sanitized: true
kb_path: "kb/mitre/data-components/DC0021-os-api-execution.md"
mitre_analytic_refs: []
mitre_created: "2021-10-20T15:05:19.272Z"
mitre_data_components: []
mitre_deprecated: false
mitre_domain: "enterprise-attack"
mitre_id: "DC0021"
mitre_log_source_references: []
mitre_log_sources:
  -
    channel: "None"
    name: "Process"
  -
    channel: "GetLocaleInfoW, GetTimeZoneInformation API calls"
    name: "etw:Microsoft-Windows-Kernel-Base"
  -
    channel: "GetMetadata, DescribeInstanceIdentity"
    name: "AWS:CloudTrail"
  -
    channel: "open, execve: Unexpected processes accessing or modifying critical files"
    name: "macos:osquery"
  -
    channel: "ptrace, ioctl"
    name: "auditd:SYSCALL"
  -
    channel: "API tracing / stack tracing via ETW or telemetry-based EDR"
    name: "etw:Microsoft-Windows-Kernel-Process"
  -
    channel: "Behavioral API telemetry (GetProcAddress, LoadLibrary, VirtualAlloc)"
    name: "EDR:memory"
  -
    channel: "aaa privilege_exec"
    name: "networkdevice:syslog"
  -
    channel: "None"
    name: "macos:unifiedlog"
  -
    channel: "APCQueueOperations"
    name: "etw:Microsoft-Windows-Kernel-Process"
  -
    channel: "Invocation of SMLoginItemSetEnabled by non-system or recently installed application"
    name: "macos:unifiedlog"
  -
    channel: "flock|NSDistributedLock|FileHandle.*lockForWriting"
    name: "macos:unifiedlog"
  -
    channel: "api_call: Calls to DsAddSidHistory or related RPC operations"
    name: "etw:Microsoft-Windows-Directory-Services-SAM"
  -
    channel: "application logs referencing NSTimer, sleep, or launchd delays"
    name: "macos:unifiedlog"
  -
    channel: "High-frequency or suspicious sequence of QueryPerformanceCounter/GetTickCount API calls from a non-standard process lineage"
    name: "etw:Microsoft-Windows-Kernel-Process"
  -
    channel: "Rules capturing clock_gettime, time, gettimeofday syscalls when enabled"
    name: "auditd:SYSCALL"
  -
    channel: "Unexpected reload, crashinfo, or boot message not tied to scheduled maintenance"
    name: "networkdevice:syslog"
  -
    channel: "rpc_call: srvsvc.NetShareEnum / NetShareEnumAll from non-admin or unusual processes"
    name: "etw:Microsoft-Windows-RPC"
  -
    channel: "smb_command: TreeConnectAndX to \\\\*\\IPC$ / srvsvc or Trans2/NT_CREATE for listing shares"
    name: "NSM:Flow"
  -
    channel: "EventCode=4663, 4670, 4656"
    name: "WinEventLog:Security"
  -
    channel: "API usage MFCreateDeviceSource, IAMStreamConfig, ICaptureGraphBuilder2, DirectShow filter graph creation from uncommon callers"
    name: "EDR:memory"
  -
    channel: "openat/read/ioctl: openat/read/ioctl on /dev/video* by uncommon user/process"
    name: "auditd:SYSCALL"
  -
    channel: "Access decisions to kTCCServiceCamera for unexpected binaries"
    name: "macos:unifiedlog"
  -
    channel: "Objective‑C/Swift calls to AVCaptureDevice/AVCaptureSession by non-whitelisted processes"
    name: "EDR:memory"
  -
    channel: "mmap, ptrace, process_vm_writev or direct memory ops"
    name: "auditd:SYSCALL"
  -
    channel: "API call to AddMonitor invoked by non-installer process"
    name: "WinEventLog:Application"
  -
    channel: "SetWindowLong, SetClassLong, NtUserMessageCall, SendNotifyMessage, PostMessage"
    name: "etw:Microsoft-Windows-Win32k"
  -
    channel: "unshare, mount, keyctl, setns syscalls executed by containerized processes"
    name: "auditd:SYSCALL"
  -
    channel: "audio APIs"
    name: "macos:unifiedlog"
  -
    channel: "CLSID activation events where ProcessName=mmc.exe and CLSID not in allowed baseline"
    name: "WinEventLog:Microsoft-Windows-COM/Operational"
  -
    channel: "com.apple.securityd, com.apple.tccd"
    name: "macos:unifiedlog"
  -
    channel: "send, recv, write: Abnormal interception or alteration of transmitted data"
    name: "auditd:SYSCALL"
  -
    channel: "CALCULATE: Integrity validation of transmitted data via hash checks"
    name: "macos:osquery"
  -
    channel: "token_analysis: API calls such as DuplicateTokenEx or ImpersonateLoggedOnUser"
    name: "ETW:Token"
  -
    channel: "API Calls"
    name: "etw:Microsoft-Windows-Kernel-Process"
  -
    channel: "AssemblyLoad/ModuleLoad (Loader keyword) from Microsoft-Windows-DotNETRuntime"
    name: "etw:Microsoft-Windows-DotNETRuntime"
  -
    channel: "VirtualAlloc/VirtualProtect/MapViewOfFile indicators via stack/heap activity and ImageLoad"
    name: "EDR:memory"
  -
    channel: "memory region with RWX permissions allocated"
    name: "auditd:MMAP"
  -
    channel: "management queries"
    name: "snmp:trap"
  -
    channel: "Describe* or List* API calls"
    name: "AWS:CloudTrail"
  -
    channel: "SendMessage, PostMessage, LVM_*"
    name: "etw:Microsoft-Windows-Win32k"
  -
    channel: "sudo or pkexec invocation"
    name: "auditd:SYSCALL"
  -
    channel: "authorization execute privilege requests"
    name: "macos:unifiedlog"
  -
    channel: "NtQueryInformationProcess"
    name: "etw:Microsoft-Windows-Kernel-Process"
  -
    channel: "ptrace: Processes invoking ptrace with PTRACE_TRACEME flag"
    name: "macos:unifiedlog"
  -
    channel: "Remote access API calls and file uploads"
    name: "esxi:hostd"
  -
    channel: "NtUnmapViewOfSection, VirtualAllocEx, WriteProcessMemory, SetThreadContext, ResumeThread"
    name: "etw:Microsoft-Windows-Kernel-Process"
  -
    channel: "Execution of modified binaries or abnormal library load sequences"
    name: "linux:syslog"
  -
    channel: "Calls to AuthorizationExecuteWithPrivileges() observed via Apple System Logger or security_auditing tools"
    name: "macos:unifiedlog"
  -
    channel: "access or unlock attempt to keychain database"
    name: "macos:unifiedlog"
  -
    channel: "Execution of input detection APIs (e.g., CGEventSourceKeyState)"
    name: "macos:unifiedlog"
  -
    channel: "mount system call with bind or remap flags"
    name: "auditd:SYSCALL"
  -
    channel: "Decrypt"
    name: "AWS:CloudTrail"
  -
    channel: "ZwSetEaFile or ZwQueryEaFile function calls"
    name: "etw:Microsoft-Windows-Kernel-File"
  -
    channel: "fork/clone/daemon syscall tracing"
    name: "auditd:SYSCALL"
  -
    channel: "Detached process execution with no associated parent"
    name: "fs:fsusage"
  -
    channel: "ptrace, mmap, mprotect, open, dlopen"
    name: "auditd:SYSCALL"
  -
    channel: "api_call: CreateProcessWithTokenW, CreateProcessAsUserW"
    name: "ETW:ProcThread"
  -
    channel: "MemoryWriteToExecutable"
    name: "EDR:memory"
  -
    channel: "api_call: DuplicateTokenEx, ImpersonateLoggedOnUser, SetThreadToken"
    name: "ETW:Token"
  -
    channel: "api_call: UpdateProcThreadAttribute (PROC_THREAD_ATTRIBUTE_PARENT_PROCESS) and CreateProcess* with EXTENDED_STARTUPINFO_PRESENT / StartupInfoEx"
    name: "etw:Microsoft-Windows-Kernel-Process"
  -
    channel: "api_call: LogonUser(A|W), LsaLogonUser, SetThreadToken, ImpersonateLoggedOnUser"
    name: "etw:Microsoft-Windows-Security-Auditing"
  -
    channel: "API calls"
    name: "etw:Microsoft-Windows-Kernel-Process"
  -
    channel: "ptrace, mmap, process_vm_writev"
    name: "auditd:SYSCALL"
  -
    channel: "execve of dd or sed targeting /proc/*/mem"
    name: "auditd:SYSCALL"
  -
    channel: "CreateTransaction, CreateFileTransacted, RollbackTransaction, NtCreateProcessEx, NtCreateThreadEx"
    name: "etw:Microsoft-Windows-Kernel-Process"
  -
    channel: "Calls to GetUserDefaultUILanguage, GetSystemDefaultUILanguage, GetKeyboardLayoutList"
    name: "ETW"
  -
    channel: "WriteProcessMemory: WriteProcessMemory targeting regions containing KernelCallbackTable addresses"
    name: "etw:Microsoft-Windows-Kernel-Process"
  -
    channel: "SetFileTime"
    name: "EDR:file"
  -
    channel: "Unprivileged app process (app UID, non-system) invoking sensitive syscalls or device interfaces associated with privilege escalation (setuid, ptrace, perf_event_open, vulnerable drivers)"
    name: "AndroidLogs:Kernel"
  -
    channel: "SELinux AVC for execmem/execute_no_trans/mprotect following recent writes by same UID"
    name: "android:logcat"
  -
    channel: "mmap/mprotect transitions to PROT_EXEC for pages associated with recently written files"
    name: "iOS:unifiedlog"
  -
    channel: "QUERY on exported ContentProviders of other packages (content://<other.pkg>/*) or MediaStore scoped queries immediately preceding file reads"
    name: "android:logcat"
  -
    channel: "ClipboardManager (addOnPrimaryClipChangedListener|getPrimaryClip|getPrimaryClipDescription) invoked by <pkg>"
    name: "android:logcat"
  -
    channel: "AccessibilityService connected|TYPE_VIEW_TEXT_CHANGED|TYPE_VIEW_FOCUSED events for other packages"
    name: "android:logcat"
  -
    channel: "TYPE_WINDOW_STATE_CHANGED / TYPE_VIEW_FOCUSED shows foreign target package in foreground"
    name: "android:logcat"
  -
    channel: "PackageManager getInstalledApplications|getInstalledPackages|getPackagesHoldingPermissions burst for <pkg>. TYPE_WINDOW_STATE_CHANGED shows foreground app then immediate package queries by <pkg>"
    name: "android:logcat"
  -
    channel: "LSApplicationWorkspace or canOpenURL probe bursts for many URL schemes"
    name: "iOS:unifiedlog"
  -
    channel: "getInstalledPackages/getPackagesHoldingPermissions with filters for known security/MDM/VPN package names. Queries to isDeviceOwnerApp/isProfileOwnerApp/getActiveAdmins/getPermissionGrantState. Requests list of enabled services or monitors TYPE_WINDOW_STATE_CHANGED to time checks"
    name: "android:logcat"
  -
    channel: "Queries indicating MDM profile presence, supervised state, restrictions read. LSApplicationWorkspace enumeration or app proxy queries referencing security vendors"
    name: "iOS:unifiedlog"
  -
    channel: "ACTION_VIEW redirect_uri handled by unexpected package"
    name: "android:logcat"
  -
    channel: "canOpenURL/LSApplicationWorkspace resolved to unexpected bundle for redirect_uri"
    name: "android:logcat"
  -
    channel: "query() against MediaStore/DocumentsContract URIs (Images/Video/Audio/Downloads/DocumentTree)"
    name: "android:logcat"
  -
    channel: "enumeratorForContainerItemIdentifier / itemForIdentifier across multiple containers/providers"
    name: "iOS:unifiedlog"
  -
    channel: "wifiservice startScan / scanResults retrieved repeatedly or by unexpected package"
    name: "android:logcat"
  -
    channel: "bluetoothmanager startDiscovery / getBondedDevices / scan callback bursts by package"
    name: "android:logcat"
  -
    channel: "telephony cell info enumeration bursts (neighboring/all cell info) by package"
    name: "android:logcat"
  -
    channel: "repeated queries or dumps related to running tasks/services/process state by same package/UID (e.g., getRunningAppProcesses, running services/task inspection)"
    name: "android:logcat"
  -
    channel: "Application accesses android.os.Build fields or device configuration APIs (MODEL, MANUFACTURER, VERSION.SDK_INT, HARDWARE)"
    name: "android:logcat"
  -
    channel: "Application invokes UIDevice queries (model, systemVersion, name)"
    name: "iOS:unifiedlog"
  -
    channel: "Invocation of MediaRecorder.start(), AudioRecord.startRecording(), or VOICE_CALL audio source"
    name: "android:logcat"
  -
    channel: "Invocation of AVAudioRecorder, AVCaptureSession, or related audio capture framework calls"
    name: "iOS:unifiedlog"
  -
    channel: "Application invokes LocationManager, FusedLocationProviderClient, or GPS/location sensor APIs"
    name: "android:logcat"
  -
    channel: "Application activates CoreLocation services or CLLocationManager APIs"
    name: "iOS:unifiedlog"
  -
    channel: "Framework-based networking usage spikes or uncommon networking stacks observed by agent telemetry (e.g., repeated URLSession/OkHttp-like patterns) without corresponding foreground/user interaction"
    name: "MobileEDR:telemetry"
  -
    channel: "Agent-observable telephony subscription/state API signals indicating SIM/eSIM subscription change (vendor-agnostic: 'telephony subscription changed')"
    name: "MobileEDR:telemetry"
  -
    channel: "Accessibility framework usage patterns such as event subscription, performAction invocation, node traversal, text change observation, or overlay/window presentation correlated to app identity"
    name: "MobileEDR:telemetry"
  -
    channel: "Browser/WebView framework usage indicating external URL load, script execution enablement, file download initiation, intent handoff, or package install prompt sequence"
    name: "MobileEDR:telemetry"
  -
    channel: "Observed device-service, trust-service, backup/service interaction, or other privileged framework activity associated with physical host access"
    name: "MobileEDR:telemetry"
  -
    channel: "Connectivity manager, telephony, Wi-Fi, network callback, or location-provider framework reports repeated unavailable, disconnected, suspended, or degraded state transitions"
    name: "MobileEDR:telemetry"
  -
    channel: "Observed network-path, reachability, DNS, transport, or location-provider framework reports repeated unavailable or failed state near active device use"
    name: "MobileEDR:telemetry"
  -
    channel: "Content resolver, document provider, media store, storage access framework, bulk stream processing, or repeated crypto-adjacent framework use observed during multi-file transformation"
    name: "MobileEDR:telemetry"
  -
    channel: "Known application begins first-seen or expanded use of content providers, account services, accessibility, package services, cryptographic routines, dynamic loading, or other framework interactions after update/install"
    name: "MobileEDR:telemetry"
  -
    channel: "Known application begins first-seen or expanded use of protected frameworks, account services, background task APIs, crypto/network service APIs, or other runtime behaviors after update/install"
    name: "MobileEDR:telemetry"
  -
    channel: "Known application begins first-seen or expanded use of account services, accessibility, content providers, dynamic loading, package services, WebView bridges, crypto/network APIs, or advertising/telemetry-adjacent framework behavior after install or update"
    name: "MobileEDR:telemetry"
  -
    channel: "Privileged or OEM-context framework/API use tied to telephony, device policy, accessibility, overlay, input injection, package visibility, or protected settings modification from an identity not expected for the device model or approved image"
    name: "MobileEDR:telemetry"
  -
    channel: "Invocation of Calendar.set() and Calendar.add()"
    name: "android:logcat"
  -
    channel: "Supplemental anomaly in baseband, IOKit, accessory, security, or activation-related subsystem logging temporally adjacent to suspicious posture or network behavior"
    name: "iOS:unifiedlog"
  -
    channel: "Recently installed or updated trusted app invokes Android framework paths or special access patterns inconsistent with its role, including accessibility-like behavior, overlay behavior, package visibility expansion, protected settings access, device policy interaction, or unusual IPC/provider access"
    name: "MobileEDR:telemetry"
  -
    channel: "Supplemental managed app or system subsystem anomalies near install/update, launch services, extension handling, app activation, or background execution temporally adjacent to suspicious network or lifecycle behavior"
    name: "iOS:unifiedlog"
  -
    channel: "App uses Android framework behaviors associated with background work scheduling, network job execution, IPC/provider access, overlay or accessibility-like interaction, or unusual package visibility immediately adjacent to web-service communication"
    name: "MobileEDR:telemetry"
  -
    channel: "Supplemental launch, background task, networking, or extension-handling anomalies occur temporally adjacent to suspicious web-service communication from a managed app or supervised device"
    name: "iOS:unifiedlog"
  -
    channel: "Background work scheduler, job execution, or persistent service triggered network request to public web-service followed by second outbound connection within TimeWindow"
    name: "MobileEDR:telemetry"
  -
    channel: "Background task or networking subsystem event occurred immediately before resolver retrieval and pivot connection sequence"
    name: "iOS:unifiedlog"
  -
    channel: "Background work scheduler, job execution, foreground-service start, or persistent service activation immediately preceded retrieve-then-write exchange with public web-service platform"
    name: "MobileEDR:telemetry"
  -
    channel: "Background task, networking, or app-activation subsystem event occurred immediately before or during retrieve-then-write exchange with public web-service platform"
    name: "iOS:unifiedlog"
  -
    channel: "Background work scheduler, job execution, foreground-service start, or persistent service activation immediately preceded outbound session using non-standard protocol-to-port pairing"
    name: "MobileEDR:telemetry"
  -
    channel: "Invocation of CallLogs.getLastOutgoingCall()"
    name: "android:logcat"
  -
    channel: "Invocation of ContactsContract.Contacts.getLookupUri() and/or ContactsContract.Contacts.lookupContact()"
    name: "android:logcat"
  -
    channel: "Camera, media capture, app-activation, or background-task subsystem event occurred immediately before or during sustained camera session from same managed-app or device context"
    name: "iOS:unifiedlog"
  -
    channel: "Invocation of AccountManager.getAccounts()"
    name: "android:logcat"
  -
    channel: "MediaProjection-style screen capture session began from app identity while a different app was foregrounded and capture path was not mapped to approved recording workflow"
    name: "MobileEDR:telemetry"
  -
    channel: "Accessibility-service activity from app identity coincided with foreground content observation and subsequent screenshot, frame buffer, or screenrecord artifact behavior within TimeWindow"
    name: "MobileEDR:telemetry"
  -
    channel: "Privileged screencap, screenrecord, adb-driven capture, or root-context screen acquisition behavior occurred from app, shell, or elevated identity while foreground app context changed or sensitive app remained active"
    name: "MobileEDR:telemetry"
  -
    channel: "Accessibility-enabled app invoked programmatic click or action on behalf of user while a different app was foregrounded and injected action was not mapped to approved accessibility or autofill workflow"
    name: "MobileEDR:telemetry"
  -
    channel: "Accessibility-enabled app invoked global action such as back, home, recents, or navigation control while target foreground app context changed within TimeWindow"
    name: "MobileEDR:telemetry"
  -
    channel: "Accessibility-enabled app inserted text into active field of different foreground app without user keyboard activity or approved autofill relationship"
    name: "MobileEDR:telemetry"
  -
    channel: "App intercepts notification content from external package (e.g., messaging/auth apps) while in background OR without recent user interaction"
    name: "MobileEDR:telemetry"
  -
    channel: "App invokes cryptographic functions (e.g., AES/RSA/KeyStore usage) on buffer data followed by encode/transform operations not tied to normal app workflows"
    name: "MobileEDR:telemetry"
  -
    channel: "App invokes symmetric encryption routines (e.g., AES/RC4 cipher initialization + encrypt operations) with repeated key usage across multiple data buffers"
    name: "MobileEDR:telemetry"
  -
    channel: "Symmetric key material reused across multiple encryption operations within short interval OR derived locally without secure hardware-backed storage"
    name: "MobileEDR:telemetry"
  -
    channel: "App invokes asymmetric cryptographic operations (e.g., RSA/ECC keypair generation OR public key encryption OR signature operations) on outbound data buffers"
    name: "MobileEDR:telemetry"
  -
    channel: "Keypair generation, import, or access events (public/private key usage) occurring prior to network communication"
    name: "MobileEDR:telemetry"
  -
    channel: "Application invokes custom TLS trust evaluation logic or pin validation routines (e.g., custom TrustManager, HostnameVerifier override, certificate/public key comparison) immediately before outbound TLS session establishment"
    name: "MobileEDR:telemetry"
  -
    channel: "Application invokes archive, compression, or bulk-buffer packaging routines on previously accessed local data within the same execution chain"
    name: "MobileEDR:telemetry"
  -
    channel: "Application encrypts newly created archive or staged data blob after collection and before storage or outbound transfer"
    name: "MobileEDR:telemetry"
  -
    channel: "Application performs bulk data transformation or packaging-like processing on collected records prior to file creation or upload"
    name: "MobileEDR:telemetry"
  -
    channel: "Application queries or opens multiple local SQLite or app-associated database stores containing records unrelated to the app's declared function during the collection phase"
    name: "MobileEDR:telemetry"
  -
    channel: "Application performs repeated record access, container traversal, or local data extraction processing against local stores before staging or transmission"
    name: "MobileEDR:telemetry"
  -
    channel: "Application calls startForegroundService() or startForeground() / ServiceCompat.startForeground() and transitions to persistent foreground-service execution at the start of the chain"
    name: "MobileEDR:telemetry"
  -
    channel: "Application invokes direct file retrieval, DownloadManager usage, or streaming write from network response to local storage immediately after remote session establishment"
    name: "MobileEDR:telemetry"
  -
    channel: "Managed app performs post-download unpacking, dynamic resource handling, or module preparation immediately after local payload creation"
    name: "MobileEDR:telemetry"
  -
    channel: "Application loads or resolves native shared library (.so) or JNI bridge immediately before suspicious native execution phase"
    name: "MobileEDR:telemetry"
  -
    channel: "Application transitions from managed code into JNI/native function execution or attaches native thread to runtime during the execution phase"
    name: "MobileEDR:telemetry"
  -
    channel: "Existing application is replaced, updated, or reinstalled and the resulting package metadata, code sections, or executable-supporting artifacts diverge from known-good baseline during the persistence-establishment phase"
    name: "MobileEDR:telemetry"
  -
    channel: "Application invokes SMS send, intercept, delete, or provider-write behavior, including handling SMS_DELIVER or interacting with SMS content provider during unauthorized message-control phase"
    name: "MobileEDR:telemetry"
  -
    channel: "Application enqueues WorkManager work request or schedules JobScheduler or AlarmManager task with delay, periodic interval, or execution constraints during the persistence/execution setup phase"
    name: "MobileEDR:telemetry"
  -
    channel: "Application creates or executes NSBackgroundActivityScheduler activity with repeating or deferred invocation semantics during the scheduling and trigger phases"
    name: "MobileEDR:telemetry"
  -
    channel: "Application initializes proxy-capable or raw-socket networking constructs, including SOCKS-capable Proxy API usage or direct socket listener/setup immediately before traffic relay phase"
    name: "MobileEDR:telemetry"
  -
    channel: "Application invokes call placement, answer, redirect, block, screening, or ConnectionService call-handling APIs during unauthorized call-control phase"
    name: "MobileEDR:telemetry"
  -
    channel: "application process loads external code modules or injects into runtime (zygote/app_process) + abnormal library loading or method interception behavior"
    name: "MobileEDR:telemetry"
  -
    channel: "Application registers broadcast receiver, WorkManager job, JobScheduler task, or intent filter tied to system event such as BOOT_COMPLETED, SMS_RECEIVED, CONNECTIVITY_CHANGE during persistence setup phase"
    name: "MobileEDR:telemetry"
  -
    channel: "application registers or invokes broadcast receiver via registerReceiver() or manifest-declared receiver + intent filter tied to system or app events"
    name: "MobileEDR:telemetry"
  -
    channel: "application launches or executes code where loaded library or component path does not match application package path or expected signing context"
    name: "MobileEDR:telemetry"
  -
    channel: "multiple applications invoking core system APIs (e.g., sensor, permission, telephony) with abnormal or inconsistent return values across apps within short interval"
    name: "MobileEDR:telemetry"
  -
    channel: "device integrity degradation + root detected or system partition modification affecting runtime libraries (e.g., /system/lib*, /vendor/lib*)"
    name: "MobileEDR:telemetry"
  -
    channel: "application invokes privileged framework APIs (Accessibility events, UI automation, package install flows) immediately following permission grant"
    name: "MobileEDR:telemetry"
  -
    channel: "application invokes DevicePolicyManager APIs (e.g., resetPassword, lockNow, setCameraDisabled) immediately following admin activation"
    name: "MobileEDR:telemetry"
  -
    channel: "application queries target-selection attributes (e.g., location, SIM/operator, locale, device state, network identity) and then conditionally invokes sensitive framework APIs only after expected value is observed"
    name: "MobileEDR:telemetry"
  -
    channel: "application exhibits repeated environment-context evaluation followed by delayed privileged framework use only after target-specific match"
    name: "MobileEDR:telemetry"
  -
    channel: "application invokes geolocation or geofencing framework operations (e.g., location polling or geofence registration/evaluation) and sensitive framework activity begins only after region match or location threshold condition"
    name: "MobileEDR:telemetry"
  -
    channel: "application exhibits repeated location-context evaluation followed by delayed privileged framework use or feature activation only after target region match"
    name: "MobileEDR:telemetry"
  -
    channel: "application invokes package or component state changes affecting launcher-facing activity availability and subsequently continues operational framework activity after icon suppression"
    name: "MobileEDR:telemetry"
  -
    channel: "application invokes motion-sensor or device-activity framework operations followed by conditional execution of sensitive framework activity only after inferred user absence"
    name: "MobileEDR:telemetry"
  -
    channel: "application invokes system framework operations that alter monitoring, accessibility, or execution visibility followed by reduction in expected telemetry generation"
    name: "MobileEDR:telemetry"
  -
    channel: "application invokes accessibility global actions (back/home/recents) or observes package-management UI immediately after uninstall/settings screen becomes foreground"
    name: "MobileEDR:telemetry"
  -
    channel: "application invokes lock-related or UI-denial framework operations, including DevicePolicyManager lock actions, persistent overlay behavior, or accessibility-driven navigation interference immediately before device enters locked or unusable state"
    name: "MobileEDR:telemetry"
  -
    channel: "application invokes package, settings, or privileged framework operations capable of disabling security software, altering security enforcement, or interfering with reporting before telemetry loss"
    name: "MobileEDR:telemetry"
  -
    channel: "application invokes uninstall-related package-management operations, accessibility-driven uninstall confirmation actions, or privileged file-removal operations immediately before installed-state loss"
    name: "MobileEDR:telemetry"
  -
    channel: "application invokes file-management, package, storage, or administrative wipe operations immediately before loss of expected local files or file collections"
    name: "MobileEDR:telemetry"
mitre_mitigations: []
mitre_modified: "2026-04-23T18:22:40.476Z"
mitre_mutable_elements: []
mitre_platforms: []
mitre_revoked: false
mitre_stix_id: "x-mitre-data-component--9bde2f9d-a695-4344-bfac-f2dce13d121e"
mitre_tactic_ids: []
mitre_tactics: []
mitre_type: "x-mitre-data-component"
mitre_url: "https://attack.mitre.org/datacomponents/DC0021"
mitre_version: ""
module: "mitre"
object_type: "data_component"
related_canonical_ids:
  - "mitre:analytic:AN0119"
  - "mitre:analytic:AN0122"
  - "mitre:analytic:AN0164"
  - "mitre:analytic:AN0244"
  - "mitre:analytic:AN0250"
  - "mitre:analytic:AN0257"
  - "mitre:analytic:AN0273"
  - "mitre:analytic:AN0277"
  - "mitre:analytic:AN0283"
  - "mitre:analytic:AN0340"
  - "mitre:analytic:AN0374"
  - "mitre:analytic:AN0383"
  - "mitre:analytic:AN0398"
  - "mitre:analytic:AN0430"
  - "mitre:analytic:AN0431"
  - "mitre:analytic:AN0497"
  - "mitre:analytic:AN0513"
  - "mitre:analytic:AN0514"
  - "mitre:analytic:AN0568"
  - "mitre:analytic:AN0569"
  - "mitre:analytic:AN0570"
  - "mitre:analytic:AN0579"
  - "mitre:analytic:AN0580"
  - "mitre:analytic:AN0608"
  - "mitre:analytic:AN0613"
  - "mitre:analytic:AN0621"
  - "mitre:analytic:AN0622"
  - "mitre:analytic:AN0689"
  - "mitre:analytic:AN0703"
  - "mitre:analytic:AN0704"
  - "mitre:analytic:AN0786"
  - "mitre:analytic:AN0822"
  - "mitre:analytic:AN0838"
  - "mitre:analytic:AN0839"
  - "mitre:analytic:AN0907"
  - "mitre:analytic:AN0908"
  - "mitre:analytic:AN0941"
  - "mitre:analytic:AN0976"
  - "mitre:analytic:AN0977"
  - "mitre:analytic:AN1045"
  - "mitre:analytic:AN1047"
  - "mitre:analytic:AN1068"
  - "mitre:analytic:AN1076"
  - "mitre:analytic:AN1098"
  - "mitre:analytic:AN1111"
  - "mitre:analytic:AN1112"
  - "mitre:analytic:AN1184"
  - "mitre:analytic:AN1196"
  - "mitre:analytic:AN1201"
  - "mitre:analytic:AN1206"
  - "mitre:analytic:AN1223"
  - "mitre:analytic:AN1224"
  - "mitre:analytic:AN1241"
  - "mitre:analytic:AN1253"
  - "mitre:analytic:AN1289"
  - "mitre:analytic:AN1324"
  - "mitre:analytic:AN1351"
  - "mitre:analytic:AN1375"
  - "mitre:analytic:AN1399"
  - "mitre:analytic:AN1400"
  - "mitre:analytic:AN1494"
  - "mitre:analytic:AN1501"
  - "mitre:analytic:AN1561"
  - "mitre:analytic:AN1593"
  - "mitre:analytic:AN1626"
  - "mitre:analytic:AN2029"
  - "mitre:data_component:DC0021"
related_mitre_ids:
  - "DC0021"
related_pages: []
relationships: []
source_name: "MITRE ATT&CK Enterprise"
source_retrieved_at: "2026-05-04T11:23:30.103481+00:00"
source_sha256: "df520ea0775a57db7bff760145b02fed89290802913e056b7ed5970b02f3626a"
source_url: "https://attack.mitre.org/datacomponents/DC0021"
source_version: ""
tags:
  - "attackstack"
  - "kb"
  - "mitre"
  - "data_component"
title: "OS API Execution"
unsafe_content_notes: []
unsafe_content_removed: false
version: "2.1"
ws_path: "ws/mitre/data-components/DC0021-os-api-execution.md"
---

<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->

> [!info]+ Description
> Calls made by a process to operating system-provided Application Programming Interfaces (APIs). These calls are essential for interacting with system resources such as memory, files, and hardware, or for performing system-level tasks. Monitoring these calls can provide insight into a process's intent, especially if the process is malicious.

![[ws/mitre/data-components/DC0021-os-api-execution]]

> [!example]- analytics
> - MITRE ATT&CK Analytics
>   - [[kb/mitre/analytics/AN0119-analytic-0119|AN0119 - Unusual process or API usage attempting to query system locale, timezone, or keyboard layout (e.g., calls to GetLocaleInfoW, GetTimeZoneInformation). Detection can be enhanced b...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - etw:Microsoft-Windows-Kernel-Base - GetLocaleInfoW, GetTimeZoneInformation API calls
>     - Mutable Elements
>       - ParentProcessAllowList - Defines trusted processes expected to call locale APIs. Deviations may indicate adversarial activity.
>       - TimeWindow - Specifies correlation window for API calls and suspicious process execution (e.g., 2m).
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0122-analytic-0122|AN0122 - Detection of queries to instance metadata services (e.g., AWS IMDS, Azure Metadata Service) for availability zone, region, or network geolocation details. Correlation with non-m...]]
>     - Log Sources
>       - AWS:CloudTrail - GetMetadata, DescribeInstanceIdentity
>       - azure:vpcflow - HTTP requests to 169.254.169.254 or Azure Metadata endpoints
>     - Mutable Elements
>       - MetadataQueryAllowList - Expected services that query cloud metadata APIs. Any additional sources may be malicious.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0085-network-traffic-content|Network Traffic Content]]
>   - [[kb/mitre/analytics/AN0164-analytic-0164|AN0164 - Detect manipulation of system or application files in `/Library`, `/System`, or user data directories using FSEvents and Unified Logs. Identify anomalous process execution modif...]]
>     - Log Sources
>       - macos:unifiedlog - Anomalous plist modifications or sensitive file overwrites by non-standard processes
>       - macos:osquery - open, execve: Unexpected processes accessing or modifying critical files
>     - Mutable Elements
>       - AllowedPlistEditors - Whitelisted processes authorized to modify plist or configuration files.
>       - FileIntegrityBaseline - Baseline hash values for key files to support integrity validation.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0244-analytic-0244|AN0244 - Detects non-system processes accessing /dev/input/* or issuing ptrace/evdev syscalls used for reading keystroke buffers directly.]]
>     - Log Sources
>       - auditd:SYSCALL - open, read
>       - auditd:SYSCALL - ptrace, ioctl
>     - Mutable Elements
>       - ProcessName - Exclude known good applications (e.g. Xorg, GNOME Shell)
>       - DevicePath - Typically /dev/input/event*, but tunable to match custom input buses
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0250-analytic-0250|AN0250 - Behavioral chain involving suspicious use of GetProcAddress and LoadLibrary following memory allocation and manual mapping, often paired with low entropy strings, abnormal API u...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - etw:Microsoft-Windows-Kernel-Process - API tracing / stack tracing via ETW or telemetry-based EDR
>     - Mutable Elements
>       - APILoadWithoutImport - Tunable logic to flag suspicious modules used without static IAT entries
>       - TimeWindow - Correlates module load to suspicious memory allocation or API lookup within timeframe
>       - EntropyThreshold - Used to detect obfuscated strings or hashed function names
>       - StackTraceFilter - Optional filtering of known safe modules or patterns from telemetry
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0257-analytic-0257|AN0257 - Adversary executes CLI commands like `show users`, `show ssh`, or attempts to dump AAA user lists from routers or switches.]]
>     - Log Sources
>       - networkdevice:syslog - aaa privilege_exec
>       - networkdevice:syslog - eventlog
>     - Mutable Elements
>       - CLICommandBaseline - Expected command set per device role/user role combination
>       - DeviceRoleSensitivity - Correlate access with core vs. edge vs. management plane sensitivity
>       - CommandFrequencyThreshold - Detect burst usage of `show` or `debug` commands by non-admin users
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
>   - [[kb/mitre/analytics/AN0273-analytic-0273|AN0273 - Processes that utilize AppleScript, `CGWindowListCopyWindowInfo`, or `NSRunningApplication` APIs to list active application windows and foreground processes.]]
>     - Log Sources
>       - macos:unifiedlog - None
>       - macos:osquery - process_events
>     - Mutable Elements
>       - AppleScriptTarget - Tunable to ignore benign scripting like automation by known apps.
>       - ParentProcess - Useful to suppress expected automation processes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0277-analytic-0277|AN0277 - Detects malicious injection behavior involving memory allocation, remote thread queuing via APC (e.g., QueueUserAPC), and altered thread context within another live process to e...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=8
>       - etw:Microsoft-Windows-Kernel-Process - APCQueueOperations
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - APCTargetProcessList - Processes that are rarely or never valid targets for legitimate APC queuing (e.g., lsass.exe, winlogon.exe)
>       - ThreadQueueDepthThreshold - The number of APCs queued within a short time window that could signal abuse
>       - TimeWindow - Expected latency between memory allocation and thread execution through APC
>       - UserContextSensitivity - Used to filter based on expected vs unexpected user to target process pairings
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0283-analytic-0283|AN0283 - Detects use of tools/scripts accessing input devices like /dev/input/* or evdev via suspicious processes lacking GUI context.]]
>     - Log Sources
>       - auditd:SYSCALL - open, read
>       - auditd:SYSCALL - write
>       - auditd:SYSCALL - ptrace, ioctl
>     - Mutable Elements
>       - ProcessName - Unusual process accessing device files
>       - DevicePath - Typically /dev/input/*, but tunable to exact endpoint config
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0340-analytic-0340|AN0340 - Creation or modification of Login Items using AppleScript or Service Management Framework. Detection focuses on file creation/modification of `backgrounditems.btm`, new executab...]]
>     - Log Sources
>       - macos:unifiedlog - Post-login execution of unrecognized child process from launchd or loginwindow
>       - macos:unifiedlog - Modification of backgrounditems.btm or creation of LoginItems subdirectory in .app bundle
>       - macos:unifiedlog - Invocation of SMLoginItemSetEnabled by non-system or recently installed application
>       - macos:unifiedlog - AppleScript creating login item via 'System Events' dictionary
>     - Mutable Elements
>       - TimeWindow - Correlate file and process activity within a defined interval post-login (e.g., 0–5 minutes)
>       - UserContext - Distinguish between system users, interactive users, and daemon contexts
>       - ExecutableAllowlist - Define known-good login items to suppress false positives
>       - PathRegexExclusion - Exclude common enterprise paths (e.g., Jamf, MDM-managed apps)
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN0374-analytic-0374|AN0374 - User-mode application uses flock() or NSDistributedLock to gain exclusive access to a resource file (e.g., /tmp/guard.lock), conditional logic alters execution if already locked.]]
>     - Log Sources
>       - macos:unifiedlog - flock|NSDistributedLock|FileHandle.*lockForWriting
>       - macos:unifiedlog - process.*exit.*code
>     - Mutable Elements
>       - lockfile_path - Path to mutex file (e.g., /tmp/*, /private/tmp/*), tune per environment.
>       - user_context - Flag non-user processes using these APIs.
>       - TimeWindow - Detection correlation across short time intervals between lock attempt and process exit.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0033-process-termination|Process Termination]]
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
>   - [[kb/mitre/analytics/AN0398-analytic-0398|AN0398 - Use of `usleep`, `nanosleep`, or `NSTimer` calls in executables or binaries with no GUI interaction, especially followed by disk/network activity.]]
>     - Log Sources
>       - macos:unifiedlog - application logs referencing NSTimer, sleep, or launchd delays
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - AppBundleIdentifier - Correlate with known/expected signed apps vs. unsigned binaries to reduce noise.
>       - TimeToNextEvent - Minimum time expected between process start and observable I/O for normal apps.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0430-analytic-0430|AN0430 - Untrusted or unusual process/script (cmd.exe, powershell.exe, w32tm.exe, net.exe, custom binaries) queries system time/timezone (e.g., w32tm /tz, net time \\host, Get-TimeZone,...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:PowerShell - EventCode=4103, 4104, 4105, 4106
>       - etw:Microsoft-Windows-Kernel-Process - High-frequency or suspicious sequence of QueryPerformanceCounter/GetTickCount API calls from a non-standard process lineage
>       - WinEventLog:TaskScheduler - EventCode=106
>       - WinEventLog:TaskScheduler - Task registration/execution shortly after a time discovery event
>       - EDR:Telemetry - Process lineage and API usage enrichment (GetSystemTime, GetTimeZoneInformation, NtQuerySystemTime)
>     - Mutable Elements
>       - TimeWindow - Correlation window (e.g., 5–15 minutes) between time discovery and follow-on scheduling/conditional actions.
>       - AllowedParents - Legitimate parent processes (e.g., corporate scripts, management agents) that frequently call time APIs.
>       - CommandlineKeywordList - Extend/restrict keyword list for time queries (e.g., custom PS functions, .NET calls).
>       - UserContextScope - Restrict to non-service, non-administrative, or newly created/rare users.
>       - ProcessPrevalenceThreshold - Frequency threshold to exclude common estate-wide benign usage.
>     - Data Components
>       - [[kb/mitre/data-components/DC0001-scheduled-job-creation|Scheduled Job Creation]]
>       - [[kb/mitre/data-components/DC0005-scheduled-job-metadata|Scheduled Job Metadata]]
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0570-analytic-0570|AN0570 - A non-whitelisted process receives TCC camera entitlement (kTCCServiceCamera), opens AppleCamera/AVFoundation device handles, writes .mov/.mp4 artifacts to unusual locations, an...]]
>     - Log Sources
>       - macos:unifiedlog - Access decisions to kTCCServiceCamera for unexpected binaries
>       - macos:endpointsecurity - open: Process opens AppleCamera/IOUSB device nodes or AVFoundation frameworks
>       - macos:endpointsecurity - exec: Exec of ffmpeg, avfoundation-based binaries, or custom signed apps accessing camera
>       - macos:unifiedlog - Process wrote large .mov/.mp4 in user temp/hidden dirs
>     - Mutable Elements
>       - TCCAllowList - Legitimate apps (Zoom, Teams, FaceTime) that are permitted to camera.
>       - VideoExtensions - Mov/mp4/mkv/yuv etc., tuned to environment workloads.
>       - TimeWindow - Correlation between TCC grant → file write → network egress.
>       - MinFileSizeMB - Reduce FP from thumbnails/snapshots.
>       - LaunchAgentPaths - Allowed persistence paths to reduce false positives when correlating with persistence.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN0579-analytic-0579|AN0579 - Detects ptrace-based process injection by correlating audit logs of ptrace syscalls, memory modifications (e.g., poketext, pokedata), and suspicious register manipulation on a t...]]
>     - Log Sources
>       - auditd:SYSCALL - mmap, ptrace, process_vm_writev or direct memory ops
>       - auditd:SYSCALL - execve
>       - linux:osquery - state=attached/debugged
>     - Mutable Elements
>       - TargetProcessNameFilter - List of sensitive or rarely-debugged processes (e.g., sshd, systemd, container daemons) to alert on if ptraced
>       - TimeWindowBetweenPtraceAndMemoryWrite - Threshold time (e.g., <10 seconds) between ptrace attach and pokedata syscall
>       - UserContextMismatch - Flag when UID of tracer differs from UID of target process (e.g., privilege escalation or container breakout)
>       - ProcessRelationshipConstraint - Allowlist relationships (e.g., parent-child) under which ptrace is considered benign
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>   - [[kb/mitre/analytics/AN0580-analytic-0580|AN0580 - Detects suspicious registry modifications under `HKLM\SYSTEM\CurrentControlSet\Control\Print\Monitors\*\Driver`, DLL loads by `spoolsv.exe` of non-standard or unsigned modules,...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=13
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Application - API call to AddMonitor invoked by non-installer process
>     - Mutable Elements
>       - TargetDLLDirectory - Expected directory path for legitimate monitor DLLs (e.g., C:\Windows\System32)
>       - SignedImageValidation - Enable/disable signature validation on DLLs loaded by spoolsv.exe
>       - UserContextScope - Define whether only SYSTEM/user installs are expected to make changes to the port monitor registry keys
>       - TimeWindow - Timeframe between registry modification and subsequent spoolsv.exe DLL load
>       - AddMonitorCallContext - Filter on calling process of AddMonitor API to detect anomalies outside installer/updater
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0063-windows-registry-key-modification|Windows Registry Key Modification]]
>   - [[kb/mitre/analytics/AN0608-analytic-0608|AN0608 - Detects adversary manipulation of Extra Window Memory (EWM) in a GUI process, where the attacker uses SetWindowLong or SetClassLong to redirect function pointers to injected she...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - etw:Microsoft-Windows-Win32k - SetWindowLong, SetClassLong, NtUserMessageCall, SendNotifyMessage, PostMessage
>       - WinEventLog:Security - EventCode=4688
>     - Mutable Elements
>       - TargetWindowClassRegex - Regex to scope suspicious or uncommon GUI class names registered by user-created processes
>       - ExecutionTriggerWindowMessage - API calls like SendNotifyMessage or PostMessage that deliver execution to the shellcode location
>       - SharedSectionWriteThreshold - Set byte count thresholds on suspicious memory writes to known shared sections
>       - TimeWindowSetWindowLongToMessageTrigger - Define max time (e.g., <10s) between API call to set window memory and the message call to trigger it
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0613-analytic-0613|AN0613 - Detection of Linux container escape attempts via syscalls (`unshare`, `keyctl`, `mount`) or process execution outside container namespaces. Defenders may correlate unusual syste...]]
>     - Log Sources
>       - auditd:SYSCALL - unshare, mount, keyctl, setns syscalls executed by containerized processes
>       - linux:Sysmon - process creation events linked to container namespaces executing host-level binaries
>     - Mutable Elements
>       - SyscallWhitelist - Expected syscalls by containerized workloads. Deviations may signal an escape attempt.
>       - TimeWindow - Defines correlation window (e.g., 60s) between suspicious syscalls and follow-on host process activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0621-analytic-0621|AN0621 - Processes invoking AVFoundation or CoreAudio frameworks, accessing input devices via TCC logs or Unified Logs, followed by writing AIFF/WAV/MP3 files to disk.]]
>     - Log Sources
>       - macos:unifiedlog - audio APIs
>       - Apple TCC Logs - Microphone Access Events
>       - fs:fsusage - File IO
>     - Mutable Elements
>       - FrameworkCall - CoreAudio vs. AVFoundation vs. lower-level device access APIs.
>       - TargetDirectory - Suspicious file drops (e.g., ~/Library/Caches/, /tmp/, nonstandard user folders).
>       - AnomalousParent - Unexpected parent-child relationship between non-media apps and AV capture.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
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
>   - [[kb/mitre/analytics/AN0689-analytic-0689|AN0689 - Processes accessing TCC-protected input APIs or polling HID services without user interaction, or dynamically loaded keylogging frameworks using accessibility privileges]]
>     - Log Sources
>       - macos:unifiedlog - com.apple.securityd, com.apple.tccd
>       - macos:osquery - query: process_events, launchd, and tcc.db access
>     - Mutable Elements
>       - AccessibilityAPIUsage - Detection of programs requesting access to input monitoring (e.g., CGEventTap)
>       - TCCBypassAttempt - Alert if TCC settings are altered or bypassed
>       - SignedBinaryCheck - Tunable based on developer signing status (legitimate software vs unsigned)
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN0822-analytic-0822|AN0822 - Detects hijacking of an existing thread (OpenThread) through a behavioral chain involving thread suspension (SuspendThread), memory modification (VirtualAllocEx + WriteProcessMe...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=8
>       - etw:Microsoft-Windows-Kernel-Process - API Calls
>       - WinEventLog:Sysmon - EventCode=1
>     - Mutable Elements
>       - TargetProcessList - Sensitive processes that should never be targeted for thread hijack attempts
>       - TimeWindow - Expected delay between SuspendThread and ResumeThread events; tight thresholds reduce evasion
>       - SuspiciousThreadContextRegions - Memory regions or offsets that should not be targeted for SetThreadContext
>       - ParentProcessAnomalyThreshold - Score deviation of the parent/child relationship in a thread injection chain
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0838-analytic-0838|AN0838 - Detect anomalous chains of memory allocation and execution inside the same process (e.g., VirtualAlloc → memcpy → VirtualProtect → CreateThread). Unlike process injection, refle...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - etw:Microsoft-Windows-DotNETRuntime - AssemblyLoad/ModuleLoad (Loader keyword) from Microsoft-Windows-DotNETRuntime
>       - etw:Microsoft-Antimalware-Scan-Interface - Amsi/Script content + API verdicts during in-memory staging
>       - WinEventLog:Sysmon - EventCode=10
>     - Mutable Elements
>       - ParentProcessWhitelist - Certain processes may legitimately use Assembly.Load(); defenders may whitelist known developer/admin tools.
>       - MemoryRegionPermissions - Detection logic can tune for RWX memory allocations; some legitimate tools may allocate with RW permissions only.
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0029-script-execution|Script Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0839-analytic-0839|AN0839 - Monitor for in-process mmap + mprotect + execve/execveat activity where memory permissions are changed from writable to executable inside the same process without a correspondin...]]
>     - Log Sources
>       - auditd:SYSCALL - execve
>       - auditd:MMAP - memory region with RWX permissions allocated
>     - Mutable Elements
>       - ProcessNameScope - Uncommon for service binaries to call memfd_create; detection tuned for high-risk processes.
>       - RWXMemoryThreshold - Adjust threshold for allowed RWX allocations to reduce false positives in JIT runtimes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN0907-analytic-0907|AN0907 - Detects interactive or automated use of CLI commands like `show ip sockets`, `show tcp brief`, or SNMP queries for active sessions on routers/switches.]]
>     - Log Sources
>       - networkdevice:cli - command logs
>       - snmp:trap - management queries
>     - Mutable Elements
>       - CommandPatternList - Monitors for known socket/session query strings.
>       - PrivilegedUserCheck - Restrict detections to non-admin roles executing advanced queries.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0064-command-execution|Command Execution]]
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
>   - [[kb/mitre/analytics/AN0941-analytic-0941|AN0941 - Detects the use of message-based injection by monitoring for sequences involving FindWindow (EnumWindows or EnumChildWindows), VirtualAllocEx or related API calls, combined with...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=8
>       - WinEventLog:Sysmon - EventCode=1
>       - etw:Microsoft-Windows-Win32k - SendMessage, PostMessage, LVM_*
>     - Mutable Elements
>       - TimeWindow_PostMessage_to_LVM_SORTITEMS - Defines temporal distance between payload copy and execution trigger
>       - TargetWindowClassName - Restrict detection to SysListView32 or similar GUI elements
>       - UserContextAnomalyThreshold - Adjusts detection sensitivity to users sending window messages across session boundaries
>       - InterprocessWindowMessagingFrequency - Raise alert when rate of message-passing to foreign GUI processes exceeds baseline
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN0976-analytic-0976|AN0976 - Monitor audit logs for setuid/setgid bit changes, executions where UID ≠ EUID (indicative of sudo or privilege escalation), and high-integrity binaries launched by unprivileged...]]
>     - Log Sources
>       - auditd:SYSCALL - setuid or setgid bit changes
>       - auditd:SYSCALL - execve with UID ≠ EUID
>       - auditd:SYSCALL - sudo or pkexec invocation
>     - Mutable Elements
>       - WatchedDirectories - Paths where unauthorized setuid binaries may be dropped
>       - UserContext - Which users are allowed to run sudo/pkexec or modify binaries
>       - TimeWindow - Duration between file permission change and elevated command execution
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN0977-analytic-0977|AN0977 - Detect execution of `/usr/libexec/security_authtrampoline` or use of AuthorizationExecuteWithPrivileges API, and monitor process lineage for unusual launches of GUI apps with es...]]
>     - Log Sources
>       - macos:unifiedlog - authorization execute privilege requests
>       - auditd:SYSCALL - execve with escalated privileges
>       - fs:fsusage - binary execution of security_authtrampoline
>     - Mutable Elements
>       - WatchedBinaries - Specify binaries frequently targeted for privilege escalation
>       - ExecutionParent - Which applications should never be allowed to spawn elevated processes
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>   - [[kb/mitre/analytics/AN1045-analytic-1045|AN1045 - Monitor for suspicious use of Windows API calls such as IsDebuggerPresent() and NtQueryInformationProcess(), or processes manually checking the BeingDebugged flag in the Process...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - etw:Microsoft-Windows-Kernel-Process - NtQueryInformationProcess
>     - Mutable Elements
>       - ApiCallFrequencyThreshold - Number of repeated debug-related API calls allowed before raising an alert
>       - ProcessAllowList - Legitimate debuggers or developer tools that may trigger similar behaviors
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1047-analytic-1047|AN1047 - Detect suspicious calls to sysctl or ptrace API used to determine if a process is being debugged. Monitor for processes that flood OutputDebugString equivalents or generate abno...]]
>     - Log Sources
>       - macos:unifiedlog - ptrace: Processes invoking ptrace with PTRACE_TRACEME flag
>     - Mutable Elements
>       - PtraceInvocationThreshold - Number of ptrace calls in a time window that should raise suspicion
>       - DevToolExclusionList - Exclude known developer tools and monitoring agents
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>   - [[kb/mitre/analytics/AN1068-analytic-1068|AN1068 - Detects encoded PowerCLI or Base64-encoded payloads staged via datastore uploads or shell access (e.g., ESXi Shell or backdoored VIBs).]]
>     - Log Sources
>       - esxi:vmkernel - Datastore modification events
>       - esxi:hostd - Remote access API calls and file uploads
>     - Mutable Elements
>       - StagingLocation - Tune based on observed adversary paths (e.g., /vmfs/volumes/...)
>       - EncodedLengthThreshold - Tune length of encoded payloads before triggering detection
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN1076-analytic-1076|AN1076 - Detects adversary use of suspended process creation, using the CREATE_SUSPENDED flag via CreateProcess, followed by unmapping the memory of the child process (NtUnmapViewOfSecti...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=8
>       - etw:Microsoft-Windows-Kernel-Process - NtUnmapViewOfSection, VirtualAllocEx, WriteProcessMemory, SetThreadContext, ResumeThread
>     - Mutable Elements
>       - HollowedImageNamePattern - Regex to match common decoy executables used for hollowing (e.g., 'svchost.exe', 'notepad.exe')
>       - TimeWindow_ProcessCreateToResume - Temporal threshold for unmap/write/execute sequence (e.g., within 5–10 seconds)
>       - SuspendedProcessStartFlag - CreateProcess flag used to identify suspended thread creation
>       - MemoryWriteSizeThreshold - Minimum byte size to flag suspicious memory overwrite in hollowed process
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1098-analytic-1098|AN1098 - Detect runtime manipulation by monitoring system calls for modifications to shared libraries, ELF binaries, or environment variables that affect how data is displayed. Look for...]]
>     - Log Sources
>       - auditd:SYSCALL - open, write: File writes to application binaries or libraries at runtime
>       - linux:syslog - Execution of modified binaries or abnormal library load sequences
>     - Mutable Elements
>       - WatchedBinaries - Specific critical application binaries or libraries to monitor for unauthorized changes.
>       - IntegrityCheckFrequency - Interval for verifying hashes of executables and libraries.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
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
>   - [[kb/mitre/analytics/AN1112-analytic-1112|AN1112 - Detects suspicious access to macOS Keychain files and APIs. Observes processes invoking the 'security' utility or accessing Keychain databases directly, correlates these with ab...]]
>     - Log Sources
>       - macos:unifiedlog - execution of security or osascript
>       - macos:unifiedlog - access or unlock attempt to keychain database
>       - macos:unifiedlog - read access to ~/Library/Keychains/login.keychain-db
>     - Mutable Elements
>       - AllowedApplications - Whitelist of applications (e.g., Safari, Mail) normally permitted to access Keychain
>       - AlertThreshold - Number of failed keychain unlock attempts before raising an alert
>       - ParentProcessContext - Legitimate parent-child process relationships for security tool invocations
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1184-analytic-1184|AN1184 - API usage or filesystem access revealing user state or browser artifacts (e.g., Safari bookmarks, CGEventState).]]
>     - Log Sources
>       - macos:unifiedlog - Execution of input detection APIs (e.g., CGEventSourceKeyState)
>       - macos:unifiedlog - Access to ~/Library/Safari/Bookmarks.plist or recent files
>     - Mutable Elements
>       - TimeWindow - Temporal correlation between login and file access
>       - UserContext - Exclude expected UI activity from login agents
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1196-analytic-1196|AN1196 - Abuse of bind mounts to obscure process directories. Defender perspective: detecting anomalous mount operations where a process’s /proc entry is remapped to another directory, o...]]
>     - Log Sources
>       - auditd:SYSCALL - mount system call with bind or remap flags
>       - auditd:PATH - mount target path within /proc/*
>       - linux:osquery - process metadata mismatch between /proc and runtime attributes
>     - Mutable Elements
>       - BindMountFlags - Flags or options used in mount commands (e.g., -o bind, -B). Can vary across distributions and kernels.
>       - WatchedProcPaths - List of /proc paths to monitor. Tunable to reduce noise from benign bind mounts used in containers or chroot environments.
>       - CorrelationWindow - Timeframe to correlate bind mount creation with anomalous process or file activity.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1201-analytic-1201|AN1201 - Detects attempts to access or enumerate cloud password/secrets storage services such as AWS Secrets Manager, Azure Key Vault, or GCP Secret Manager. Monitors API calls for abnor...]]
>     - Log Sources
>       - AWS:CloudTrail - GetSecretValue
>       - AWS:CloudTrail - Decrypt
>     - Mutable Elements
>       - UserContext - Correlate cloud API calls with IAM role, user, or service account context
>       - AccessThreshold - Number of secret retrievals within a time window before flagging
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0083-cloud-service-enumeration|Cloud Service Enumeration]]
>   - [[kb/mitre/analytics/AN1206-analytic-1206|AN1206 - Suspicious use of NTFS file attributes such as Alternate Data Streams (ADS) or Extended Attributes (EA) to hide data. Defender perspective: anomalous file creations or modificat...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=11
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=15
>       - etw:Microsoft-Windows-Kernel-File - ZwSetEaFile or ZwQueryEaFile function calls
>     - Mutable Elements
>       - ADSPathWhitelist - Exclude legitimate ADS usage by system or AV tools.
>       - ProcessScope - Restrict monitoring to suspicious parent processes (e.g., powershell.exe, cmd.exe, wscript.exe).
>       - TimeWindow - Correlate ADS creation with subsequent process execution to strengthen malicious context.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
>   - [[kb/mitre/analytics/AN1223-analytic-1223|AN1223 - Detects anomalous process execution patterns where a process's parent terminates quickly after process creation or is re-parented to 'init' (PID 1), often indicating double-fork...]]
>     - Log Sources
>       - auditd:SYSCALL - fork/clone/daemon syscall tracing
>       - auditd:SYSCALL - execve of re-parented process
>     - Mutable Elements
>       - TimeWindow - Maximum time between parent and child process creation and parent process termination
>       - ReparentingDetectionScope - Scope for detecting unexpected re-parenting to init/systemd
>       - ExecutableScope - Subset of monitored executables or services likely to abuse double-fork
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1224-analytic-1224|AN1224 - Detects execution patterns where a child process is detached from its original parent, often showing up under 'launchd' (PID 1) with no parent lineage. These breakages in the pr...]]
>     - Log Sources
>       - macos:unifiedlog - Process creation with parent PID of 1 (launchd)
>       - fs:fsusage - Detached process execution with no associated parent
>     - Mutable Elements
>       - AnomalyParentPID - Triggering PID used to flag abnormal child adoption (commonly PID 1)
>       - AllowedServices - Allowlist of background daemons legitimately using launchd as parent
>       - ProcessNameEntropy - Entropy score threshold for abnormal process names in detached state
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>   - [[kb/mitre/analytics/AN1241-analytic-1241|AN1241 - Detects the redirection of syscall execution flow via modification of VDSO code stubs or GOT entries to load and execute a malicious shared object through mmap and ptrace.]]
>     - Log Sources
>       - auditd:SYSCALL - ptrace, mmap, mprotect, open, dlopen
>       - auditd:memprotect - change from PROT_READ|PROT_WRITE to PROT_EXEC
>       - auditd:file-events - open of suspicious .so from non-standard paths
>       - linux:osquery - child process invoking dynamic linker post-ptrace
>     - Mutable Elements
>       - SuspiciousSharedObjectPathRegex - Regex to filter dynamic library paths outside of `/lib`, `/usr/lib`, etc. (e.g., `/tmp`, `/dev/shm`)
>       - TimeWindow_PtraceToMmap - Max delay allowed between ptrace attach and mmap/mprotect execution in target process
>       - ExecMemoryProtectionThreshold - Flag when executable memory mappings deviate from normal runtime behavior
>       - AnomalousParentProcessList - Parent processes unlikely to legitimately call ptrace (e.g., nginx, apache2, sshd)
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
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
>   - [[kb/mitre/analytics/AN1289-analytic-1289|AN1289 - Detects thread local storage (TLS) callback injection by monitoring memory modifications to PE headers and TLS directory structures during or after process hollowing events, fol...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=7
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=8
>       - EDR:memory - MemoryWriteToExecutable
>     - Mutable Elements
>       - TargetProcessFilter - Subset of processes whose TLS callbacks should not change post-load (e.g., explorer.exe, lsass.exe)
>       - TimeWindowBetweenLoadAndTLSModification - Acceptable delay between image load and memory tampering in .tls or .data sections
>       - AnomalousThreadStartThreshold - Number of threads executing prior to main entry point that is considered suspicious
>       - PayloadEntropyThreshold - Optional threshold to distinguish injected shellcode from benign memory writes
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1324-analytic-1324|AN1324 - Detection of token duplication and impersonation attempts by correlating suspicious command-line executions (e.g., runas) with API calls to DuplicateToken, DuplicateTokenEx, Imp...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - WinEventLog:Sysmon - EventCode=10
>       - ETW:Token - api_call: DuplicateTokenEx, ImpersonateLoggedOnUser, SetThreadToken
>     - Mutable Elements
>       - AllowedSystemProcesses - Whitelist of known processes that legitimately duplicate tokens (e.g., services.exe).
>       - TimeWindow - Time interval between API call and subsequent impersonated process (e.g., 5m).
>       - UserContextFilter - Filter for service accounts or known administrative accounts that perform legitimate impersonation.
>       - ParentProcessAnomalyThreshold - Threshold for parent-child process lineage anomalies indicating token theft.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1351-analytic-1351|AN1351 - A process explicitly forges its parent using EXTENDED_STARTUPINFO + PROC_THREAD_ATTRIBUTE_PARENT_PROCESS (UpdateProcThreadAttribute → CreateProcess[A/W]/CreateProcessAsUserW) or...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4688
>       - etw:Microsoft-Windows-Kernel-Process - api_call: UpdateProcThreadAttribute (PROC_THREAD_ATTRIBUTE_PARENT_PROCESS) and CreateProcess* with EXTENDED_STARTUPINFO_PRESENT / StartupInfoEx
>       - etw:Microsoft-Windows-Kernel-Process - process_start: EventHeader.ProcessId true parent vs reported PPID mismatch
>     - Mutable Elements
>       - TimeWindow - Correlation window between UpdateProcThreadAttribute/CreateProcess* and the resulting process (default 5–10 minutes).
>       - AllowedSpoofers - Legitimate binaries that commonly use StartupInfoEx/PPID assignment (e.g., consent.exe, svchost.exe during UAC).
>       - ParentPrivilegeDeltaThreshold - Minimum privilege/integrity gap between chosen parent and real caller to raise severity.
>       - LineageMismatchTolerance - Number of mismatched sources (0–3) before alerting to reduce noise.
>       - SensitiveParents - List of SYSTEM parents that, if spoofed, auto‑escalate severity (e.g., lsass.exe, services.exe, wininit.exe).
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0034-process-metadata|Process Metadata]]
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
>   - [[kb/mitre/analytics/AN1399-analytic-1399|AN1399 - Detects process injection by correlating memory manipulation API calls (e.g., VirtualAllocEx, WriteProcessMemory), suspicious thread creation (e.g., CreateRemoteThread), and unu...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=7
>       - etw:Microsoft-Windows-Kernel-Process - API calls
>     - Mutable Elements
>       - AccessMask - Specific access rights used during process handle acquisition, e.g., PROCESS_VM_WRITE
>       - TimeWindow - Time correlation window between API calls and thread creation events
>       - InjectedProcessList - Known high-value targets often abused for injection (e.g., lsass.exe, explorer.exe)
>     - Data Components
>       - [[kb/mitre/data-components/DC0016-module-load|Module Load]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1400-analytic-1400|AN1400 - Detects ptrace- or memfd-based process injection through audit logs capturing system calls (e.g., ptrace, mmap) targeting running processes along with suspicious file descriptor...]]
>     - Log Sources
>       - auditd:SYSCALL - ptrace, mmap, process_vm_writev
>       - auditd:SYSCALL - open
>       - linux:procfs - /proc/[pid]/maps, /proc/[pid]/mem
>     - Mutable Elements
>       - TargetPIDThreshold - Limit to sensitive or unexpected processes being targeted (e.g., sshd, init)
>       - TimeWindow - Correlate mmap or writev usage to process access within a short timeframe
>     - Data Components
>       - [[kb/mitre/data-components/DC0020-process-modification|Process Modification]]
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>   - [[kb/mitre/analytics/AN1494-analytic-1494|AN1494 - Detects adversary behavior where a process enumerates and modifies another process's memory using /proc/[pid]/maps and /proc/[pid]/mem files. This includes identifying gadgets v...]]
>     - Log Sources
>       - auditd:SYSCALL - open/write to /proc/*/mem or /proc/*/maps
>       - auditd:SYSCALL - execve of dd or sed targeting /proc/*/mem
>       - linux:osquery - /proc/*/maps access
>     - Mutable Elements
>       - TargetProcNameRegex - Regex list of high-value processes attackers may inject into, such as `sshd`, `nginx`, or `sleep`
>       - TimeWindowBetweenMapAccessAndMemWrite - Time span (e.g., <15s) between map read and memory write that may indicate enumeration-to-injection
>       - InvokerBinaryAllowlist - Allowlist of processes allowed to access /proc/[pid]/mem (e.g., gdb, strace)
>       - FileWriteThreshold - Alert if written bytes to /proc/[pid]/mem exceed a suspicious threshold (e.g., >4096 bytes)
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0061-file-modification|File Modification]]
>   - [[kb/mitre/analytics/AN1501-analytic-1501|AN1501 - Detects adversary abuse of Transactional NTFS (TxF) and undocumented process loading mechanisms (e.g., NtCreateProcessEx) to create a hollowed process from an uncommitted, malic...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=1
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=11
>       - etw:Microsoft-Windows-Kernel-Process - CreateTransaction, CreateFileTransacted, RollbackTransaction, NtCreateProcessEx, NtCreateThreadEx
>     - Mutable Elements
>       - TransactionExecutableNamePattern - Pattern of legitimate executables often used as doppelgänging targets (e.g., svchost.exe, calc.exe)
>       - TimeWindow_TransactionToExecution - Time delta between TxF rollback and thread creation in hollowed process
>       - ThreadStartEntropyThreshold - Entropy level of thread start address in memory used to detect obfuscated shellcode
>       - TxF API Call Frequency Threshold - Limit on CreateTransaction + RollbackTransaction sequences per process
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>       - [[kb/mitre/data-components/DC0039-file-creation|File Creation]]
>   - [[kb/mitre/analytics/AN1561-analytic-1561|AN1561 - Registry access to system language keys (e.g., HKLM\SYSTEM\CurrentControlSet\Control\Nls\Language) or suspicious processes invoking locale-related APIs (e.g., GetUserDefaultUILa...]]
>     - Log Sources
>       - WinEventLog:Security - EventCode=4657
>       - WinEventLog:Sysmon - EventCode=1
>       - ETW - Calls to GetUserDefaultUILanguage, GetSystemDefaultUILanguage, GetKeyboardLayoutList
>     - Mutable Elements
>       - ParentProcessAllowList - Defines trusted processes allowed to query registry language keys or APIs. Unexpected parent-child process chains may indicate adversary use.
>       - QueryThreshold - Frequency threshold for language registry or API calls within a set time window.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0050-windows-registry-key-access|Windows Registry Key Access]]
>   - [[kb/mitre/analytics/AN1593-analytic-1593|AN1593 - Unexpected modification of the KernelCallbackTable in a process’s PEB followed by invocation of modified callback functions (e.g., fnCOPYDATA) through Windows messages. Defender...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=10
>       - WinEventLog:Sysmon - EventCode=1
>       - etw:Microsoft-Windows-Kernel-Process - WriteProcessMemory: WriteProcessMemory targeting regions containing KernelCallbackTable addresses
>     - Mutable Elements
>       - MonitoredProcesses - GUI applications (e.g., explorer.exe, notepad.exe) where KernelCallbackTable abuse is more likely.
>       - CallbackFunctions - Specific callback functions (e.g., fnCOPYDATA, fnDWORD) expected to remain stable.
>       - TimeWindow - Correlation interval between WriteProcessMemory calls and execution of modified callback functions.
>       - AccessMaskThresholds - Access rights values that should be flagged when targeting GUI processes.
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0032-process-creation|Process Creation]]
>       - [[kb/mitre/data-components/DC0035-process-access|Process Access]]
>   - [[kb/mitre/analytics/AN1626-analytic-1626|AN1626 - Detects attempts to modify file timestamps via API usage (e.g., `SetFileTime`), CLI tools (e.g., `w32tm`, PowerShell), or double-timestomp behavior where $SI and $FN timestamps...]]
>     - Log Sources
>       - WinEventLog:Sysmon - EventCode=15
>       - WinEventLog:Security - EventCode=4663, 4670, 4656
>       - EDR:file - SetFileTime
>     - Mutable Elements
>       - TimeWindow - Correlate timestamp change with preceding file creation or suspicious access
>       - APINamePattern - Include SetFileTime, NtSetInformationFile, or other timestamp APIs
>       - TimestampDeltaThreshold - Trigger on excessive backdating (e.g., >90 days)
>     - Data Components
>       - [[kb/mitre/data-components/DC0021-os-api-execution|OS API Execution]]
>       - [[kb/mitre/data-components/DC0055-file-access|File Access]]
>       - [[kb/mitre/data-components/DC0059-file-metadata|File Metadata]]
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

> [!cite]- metadata
> **Source:** MITRE ATT&CK Enterprise
> **Log Sources:**
> - Process - None
> - etw:Microsoft-Windows-Kernel-Base - GetLocaleInfoW, GetTimeZoneInformation API calls
> - AWS:CloudTrail - GetMetadata, DescribeInstanceIdentity
> - macos:osquery - open, execve: Unexpected processes accessing or modifying critical files
> - auditd:SYSCALL - ptrace, ioctl
> - etw:Microsoft-Windows-Kernel-Process - API tracing / stack tracing via ETW or telemetry-based EDR
> - EDR:memory - Behavioral API telemetry (GetProcAddress, LoadLibrary, VirtualAlloc)
> - networkdevice:syslog - aaa privilege_exec
> - macos:unifiedlog - None
> - etw:Microsoft-Windows-Kernel-Process - APCQueueOperations
> - macos:unifiedlog - Invocation of SMLoginItemSetEnabled by non-system or recently installed application
> - macos:unifiedlog - flock|NSDistributedLock|FileHandle.*lockForWriting
> - etw:Microsoft-Windows-Directory-Services-SAM - api_call: Calls to DsAddSidHistory or related RPC operations
> - macos:unifiedlog - application logs referencing NSTimer, sleep, or launchd delays
> - etw:Microsoft-Windows-Kernel-Process - High-frequency or suspicious sequence of QueryPerformanceCounter/GetTickCount API calls from a non-standard process lineage
> - auditd:SYSCALL - Rules capturing clock_gettime, time, gettimeofday syscalls when enabled
> - networkdevice:syslog - Unexpected reload, crashinfo, or boot message not tied to scheduled maintenance
> - etw:Microsoft-Windows-RPC - rpc_call: srvsvc.NetShareEnum / NetShareEnumAll from non-admin or unusual processes
> - NSM:Flow - smb_command: TreeConnectAndX to \\*\IPC$ / srvsvc or Trans2/NT_CREATE for listing shares
> - WinEventLog:Security - EventCode=4663, 4670, 4656
> - EDR:memory - API usage MFCreateDeviceSource, IAMStreamConfig, ICaptureGraphBuilder2, DirectShow filter graph creation from uncommon callers
> - auditd:SYSCALL - openat/read/ioctl: openat/read/ioctl on /dev/video* by uncommon user/process
> - macos:unifiedlog - Access decisions to kTCCServiceCamera for unexpected binaries
> - EDR:memory - Objective‑C/Swift calls to AVCaptureDevice/AVCaptureSession by non-whitelisted processes
> - auditd:SYSCALL - mmap, ptrace, process_vm_writev or direct memory ops
> - WinEventLog:Application - API call to AddMonitor invoked by non-installer process
> - etw:Microsoft-Windows-Win32k - SetWindowLong, SetClassLong, NtUserMessageCall, SendNotifyMessage, PostMessage
> - auditd:SYSCALL - unshare, mount, keyctl, setns syscalls executed by containerized processes
> - macos:unifiedlog - audio APIs
> - WinEventLog:Microsoft-Windows-COM/Operational - CLSID activation events where ProcessName=mmc.exe and CLSID not in allowed baseline
> - macos:unifiedlog - com.apple.securityd, com.apple.tccd
> - auditd:SYSCALL - send, recv, write: Abnormal interception or alteration of transmitted data
> - macos:osquery - CALCULATE: Integrity validation of transmitted data via hash checks
> - ETW:Token - token_analysis: API calls such as DuplicateTokenEx or ImpersonateLoggedOnUser
> - etw:Microsoft-Windows-Kernel-Process - API Calls
> - etw:Microsoft-Windows-DotNETRuntime - AssemblyLoad/ModuleLoad (Loader keyword) from Microsoft-Windows-DotNETRuntime
> - EDR:memory - VirtualAlloc/VirtualProtect/MapViewOfFile indicators via stack/heap activity and ImageLoad
> - auditd:MMAP - memory region with RWX permissions allocated
> - snmp:trap - management queries
> - AWS:CloudTrail - Describe* or List* API calls
> - etw:Microsoft-Windows-Win32k - SendMessage, PostMessage, LVM_*
> - auditd:SYSCALL - sudo or pkexec invocation
> - macos:unifiedlog - authorization execute privilege requests
> - etw:Microsoft-Windows-Kernel-Process - NtQueryInformationProcess
> - macos:unifiedlog - ptrace: Processes invoking ptrace with PTRACE_TRACEME flag
> - esxi:hostd - Remote access API calls and file uploads
> - etw:Microsoft-Windows-Kernel-Process - NtUnmapViewOfSection, VirtualAllocEx, WriteProcessMemory, SetThreadContext, ResumeThread
> - linux:syslog - Execution of modified binaries or abnormal library load sequences
> - macos:unifiedlog - Calls to AuthorizationExecuteWithPrivileges() observed via Apple System Logger or security_auditing tools
> - macos:unifiedlog - access or unlock attempt to keychain database
> - macos:unifiedlog - Execution of input detection APIs (e.g., CGEventSourceKeyState)
> - auditd:SYSCALL - mount system call with bind or remap flags
> - AWS:CloudTrail - Decrypt
> - etw:Microsoft-Windows-Kernel-File - ZwSetEaFile or ZwQueryEaFile function calls
> - auditd:SYSCALL - fork/clone/daemon syscall tracing
> - fs:fsusage - Detached process execution with no associated parent
> - auditd:SYSCALL - ptrace, mmap, mprotect, open, dlopen
> - ETW:ProcThread - api_call: CreateProcessWithTokenW, CreateProcessAsUserW
> - EDR:memory - MemoryWriteToExecutable
> - ETW:Token - api_call: DuplicateTokenEx, ImpersonateLoggedOnUser, SetThreadToken
> - etw:Microsoft-Windows-Kernel-Process - api_call: UpdateProcThreadAttribute (PROC_THREAD_ATTRIBUTE_PARENT_PROCESS) and CreateProcess* with EXTENDED_STARTUPINFO_PRESENT / StartupInfoEx
> - etw:Microsoft-Windows-Security-Auditing - api_call: LogonUser(A|W), LsaLogonUser, SetThreadToken, ImpersonateLoggedOnUser
> - etw:Microsoft-Windows-Kernel-Process - API calls
> - auditd:SYSCALL - ptrace, mmap, process_vm_writev
> - auditd:SYSCALL - execve of dd or sed targeting /proc/*/mem
> - etw:Microsoft-Windows-Kernel-Process - CreateTransaction, CreateFileTransacted, RollbackTransaction, NtCreateProcessEx, NtCreateThreadEx
> - ETW - Calls to GetUserDefaultUILanguage, GetSystemDefaultUILanguage, GetKeyboardLayoutList
> - etw:Microsoft-Windows-Kernel-Process - WriteProcessMemory: WriteProcessMemory targeting regions containing KernelCallbackTable addresses
> - EDR:file - SetFileTime
> - AndroidLogs:Kernel - Unprivileged app process (app UID, non-system) invoking sensitive syscalls or device interfaces associated with privilege escalation (setuid, ptrace, perf_event_open, vulnerable drivers)
> - android:logcat - SELinux AVC for execmem/execute_no_trans/mprotect following recent writes by same UID
> - iOS:unifiedlog - mmap/mprotect transitions to PROT_EXEC for pages associated with recently written files
> - android:logcat - QUERY on exported ContentProviders of other packages (content://<other.pkg>/*) or MediaStore scoped queries immediately preceding file reads
> - android:logcat - ClipboardManager (addOnPrimaryClipChangedListener|getPrimaryClip|getPrimaryClipDescription) invoked by <pkg>
> - android:logcat - AccessibilityService connected|TYPE_VIEW_TEXT_CHANGED|TYPE_VIEW_FOCUSED events for other packages
> - android:logcat - TYPE_WINDOW_STATE_CHANGED / TYPE_VIEW_FOCUSED shows foreign target package in foreground
> - android:logcat - PackageManager getInstalledApplications|getInstalledPackages|getPackagesHoldingPermissions burst for <pkg>. TYPE_WINDOW_STATE_CHANGED shows foreground app then immediate package queries by <pkg>
> - iOS:unifiedlog - LSApplicationWorkspace or canOpenURL probe bursts for many URL schemes
> - android:logcat - getInstalledPackages/getPackagesHoldingPermissions with filters for known security/MDM/VPN package names. Queries to isDeviceOwnerApp/isProfileOwnerApp/getActiveAdmins/getPermissionGrantState. Requests list of enabled services or monitors TYPE_WINDOW_STATE_CHANGED to time checks
> - iOS:unifiedlog - Queries indicating MDM profile presence, supervised state, restrictions read. LSApplicationWorkspace enumeration or app proxy queries referencing security vendors
> - android:logcat - ACTION_VIEW redirect_uri handled by unexpected package
> - android:logcat - canOpenURL/LSApplicationWorkspace resolved to unexpected bundle for redirect_uri
> - android:logcat - query() against MediaStore/DocumentsContract URIs (Images/Video/Audio/Downloads/DocumentTree)
> - iOS:unifiedlog - enumeratorForContainerItemIdentifier / itemForIdentifier across multiple containers/providers
> - android:logcat - wifiservice startScan / scanResults retrieved repeatedly or by unexpected package
> - android:logcat - bluetoothmanager startDiscovery / getBondedDevices / scan callback bursts by package
> - android:logcat - telephony cell info enumeration bursts (neighboring/all cell info) by package
> - android:logcat - repeated queries or dumps related to running tasks/services/process state by same package/UID (e.g., getRunningAppProcesses, running services/task inspection)
> - android:logcat - Application accesses android.os.Build fields or device configuration APIs (MODEL, MANUFACTURER, VERSION.SDK_INT, HARDWARE)
> - iOS:unifiedlog - Application invokes UIDevice queries (model, systemVersion, name)
> - android:logcat - Invocation of MediaRecorder.start(), AudioRecord.startRecording(), or VOICE_CALL audio source
> - iOS:unifiedlog - Invocation of AVAudioRecorder, AVCaptureSession, or related audio capture framework calls
> - android:logcat - Application invokes LocationManager, FusedLocationProviderClient, or GPS/location sensor APIs
> - iOS:unifiedlog - Application activates CoreLocation services or CLLocationManager APIs
> - MobileEDR:telemetry - Framework-based networking usage spikes or uncommon networking stacks observed by agent telemetry (e.g., repeated URLSession/OkHttp-like patterns) without corresponding foreground/user interaction
> - MobileEDR:telemetry - Agent-observable telephony subscription/state API signals indicating SIM/eSIM subscription change (vendor-agnostic: 'telephony subscription changed')
> - MobileEDR:telemetry - Accessibility framework usage patterns such as event subscription, performAction invocation, node traversal, text change observation, or overlay/window presentation correlated to app identity
> - MobileEDR:telemetry - Browser/WebView framework usage indicating external URL load, script execution enablement, file download initiation, intent handoff, or package install prompt sequence
> - MobileEDR:telemetry - Observed device-service, trust-service, backup/service interaction, or other privileged framework activity associated with physical host access
> - MobileEDR:telemetry - Connectivity manager, telephony, Wi-Fi, network callback, or location-provider framework reports repeated unavailable, disconnected, suspended, or degraded state transitions
> - MobileEDR:telemetry - Observed network-path, reachability, DNS, transport, or location-provider framework reports repeated unavailable or failed state near active device use
> - MobileEDR:telemetry - Content resolver, document provider, media store, storage access framework, bulk stream processing, or repeated crypto-adjacent framework use observed during multi-file transformation
> - MobileEDR:telemetry - Known application begins first-seen or expanded use of content providers, account services, accessibility, package services, cryptographic routines, dynamic loading, or other framework interactions after update/install
> - MobileEDR:telemetry - Known application begins first-seen or expanded use of protected frameworks, account services, background task APIs, crypto/network service APIs, or other runtime behaviors after update/install
> - MobileEDR:telemetry - Known application begins first-seen or expanded use of account services, accessibility, content providers, dynamic loading, package services, WebView bridges, crypto/network APIs, or advertising/telemetry-adjacent framework behavior after install or update
> - MobileEDR:telemetry - Privileged or OEM-context framework/API use tied to telephony, device policy, accessibility, overlay, input injection, package visibility, or protected settings modification from an identity not expected for the device model or approved image
> - android:logcat - Invocation of Calendar.set() and Calendar.add()
> - iOS:unifiedlog - Supplemental anomaly in baseband, IOKit, accessory, security, or activation-related subsystem logging temporally adjacent to suspicious posture or network behavior
> - MobileEDR:telemetry - Recently installed or updated trusted app invokes Android framework paths or special access patterns inconsistent with its role, including accessibility-like behavior, overlay behavior, package visibility expansion, protected settings access, device policy interaction, or unusual IPC/provider access
> - iOS:unifiedlog - Supplemental managed app or system subsystem anomalies near install/update, launch services, extension handling, app activation, or background execution temporally adjacent to suspicious network or lifecycle behavior
> - MobileEDR:telemetry - App uses Android framework behaviors associated with background work scheduling, network job execution, IPC/provider access, overlay or accessibility-like interaction, or unusual package visibility immediately adjacent to web-service communication
> - iOS:unifiedlog - Supplemental launch, background task, networking, or extension-handling anomalies occur temporally adjacent to suspicious web-service communication from a managed app or supervised device
> - MobileEDR:telemetry - Background work scheduler, job execution, or persistent service triggered network request to public web-service followed by second outbound connection within TimeWindow
> - iOS:unifiedlog - Background task or networking subsystem event occurred immediately before resolver retrieval and pivot connection sequence
> - MobileEDR:telemetry - Background work scheduler, job execution, foreground-service start, or persistent service activation immediately preceded retrieve-then-write exchange with public web-service platform
> - iOS:unifiedlog - Background task, networking, or app-activation subsystem event occurred immediately before or during retrieve-then-write exchange with public web-service platform
> - MobileEDR:telemetry - Background work scheduler, job execution, foreground-service start, or persistent service activation immediately preceded outbound session using non-standard protocol-to-port pairing
> - android:logcat - Invocation of CallLogs.getLastOutgoingCall()
> - android:logcat - Invocation of ContactsContract.Contacts.getLookupUri() and/or ContactsContract.Contacts.lookupContact()
> - iOS:unifiedlog - Camera, media capture, app-activation, or background-task subsystem event occurred immediately before or during sustained camera session from same managed-app or device context
> - android:logcat - Invocation of AccountManager.getAccounts()
> - MobileEDR:telemetry - MediaProjection-style screen capture session began from app identity while a different app was foregrounded and capture path was not mapped to approved recording workflow
> - MobileEDR:telemetry - Accessibility-service activity from app identity coincided with foreground content observation and subsequent screenshot, frame buffer, or screenrecord artifact behavior within TimeWindow
> - MobileEDR:telemetry - Privileged screencap, screenrecord, adb-driven capture, or root-context screen acquisition behavior occurred from app, shell, or elevated identity while foreground app context changed or sensitive app remained active
> - MobileEDR:telemetry - Accessibility-enabled app invoked programmatic click or action on behalf of user while a different app was foregrounded and injected action was not mapped to approved accessibility or autofill workflow
> - MobileEDR:telemetry - Accessibility-enabled app invoked global action such as back, home, recents, or navigation control while target foreground app context changed within TimeWindow
> - MobileEDR:telemetry - Accessibility-enabled app inserted text into active field of different foreground app without user keyboard activity or approved autofill relationship
> - MobileEDR:telemetry - App intercepts notification content from external package (e.g., messaging/auth apps) while in background OR without recent user interaction
> - MobileEDR:telemetry - App invokes cryptographic functions (e.g., AES/RSA/KeyStore usage) on buffer data followed by encode/transform operations not tied to normal app workflows
> - MobileEDR:telemetry - App invokes symmetric encryption routines (e.g., AES/RC4 cipher initialization + encrypt operations) with repeated key usage across multiple data buffers
> - MobileEDR:telemetry - Symmetric key material reused across multiple encryption operations within short interval OR derived locally without secure hardware-backed storage
> - MobileEDR:telemetry - App invokes asymmetric cryptographic operations (e.g., RSA/ECC keypair generation OR public key encryption OR signature operations) on outbound data buffers
> - MobileEDR:telemetry - Keypair generation, import, or access events (public/private key usage) occurring prior to network communication
> - MobileEDR:telemetry - Application invokes custom TLS trust evaluation logic or pin validation routines (e.g., custom TrustManager, HostnameVerifier override, certificate/public key comparison) immediately before outbound TLS session establishment
> - MobileEDR:telemetry - Application invokes archive, compression, or bulk-buffer packaging routines on previously accessed local data within the same execution chain
> - MobileEDR:telemetry - Application encrypts newly created archive or staged data blob after collection and before storage or outbound transfer
> - MobileEDR:telemetry - Application performs bulk data transformation or packaging-like processing on collected records prior to file creation or upload
> - MobileEDR:telemetry - Application queries or opens multiple local SQLite or app-associated database stores containing records unrelated to the app's declared function during the collection phase
> - MobileEDR:telemetry - Application performs repeated record access, container traversal, or local data extraction processing against local stores before staging or transmission
> - MobileEDR:telemetry - Application calls startForegroundService() or startForeground() / ServiceCompat.startForeground() and transitions to persistent foreground-service execution at the start of the chain
> - MobileEDR:telemetry - Application invokes direct file retrieval, DownloadManager usage, or streaming write from network response to local storage immediately after remote session establishment
> - MobileEDR:telemetry - Managed app performs post-download unpacking, dynamic resource handling, or module preparation immediately after local payload creation
> - MobileEDR:telemetry - Application loads or resolves native shared library (.so) or JNI bridge immediately before suspicious native execution phase
> - MobileEDR:telemetry - Application transitions from managed code into JNI/native function execution or attaches native thread to runtime during the execution phase
> - MobileEDR:telemetry - Existing application is replaced, updated, or reinstalled and the resulting package metadata, code sections, or executable-supporting artifacts diverge from known-good baseline during the persistence-establishment phase
> - MobileEDR:telemetry - Application invokes SMS send, intercept, delete, or provider-write behavior, including handling SMS_DELIVER or interacting with SMS content provider during unauthorized message-control phase
> - MobileEDR:telemetry - Application enqueues WorkManager work request or schedules JobScheduler or AlarmManager task with delay, periodic interval, or execution constraints during the persistence/execution setup phase
> - MobileEDR:telemetry - Application creates or executes NSBackgroundActivityScheduler activity with repeating or deferred invocation semantics during the scheduling and trigger phases
> - MobileEDR:telemetry - Application initializes proxy-capable or raw-socket networking constructs, including SOCKS-capable Proxy API usage or direct socket listener/setup immediately before traffic relay phase
> - MobileEDR:telemetry - Application invokes call placement, answer, redirect, block, screening, or ConnectionService call-handling APIs during unauthorized call-control phase
> - MobileEDR:telemetry - application process loads external code modules or injects into runtime (zygote/app_process) + abnormal library loading or method interception behavior
> - MobileEDR:telemetry - Application registers broadcast receiver, WorkManager job, JobScheduler task, or intent filter tied to system event such as BOOT_COMPLETED, SMS_RECEIVED, CONNECTIVITY_CHANGE during persistence setup phase
> - MobileEDR:telemetry - application registers or invokes broadcast receiver via registerReceiver() or manifest-declared receiver + intent filter tied to system or app events
> - MobileEDR:telemetry - application launches or executes code where loaded library or component path does not match application package path or expected signing context
> - MobileEDR:telemetry - multiple applications invoking core system APIs (e.g., sensor, permission, telephony) with abnormal or inconsistent return values across apps within short interval
> - MobileEDR:telemetry - device integrity degradation + root detected or system partition modification affecting runtime libraries (e.g., /system/lib*, /vendor/lib*)
> - MobileEDR:telemetry - application invokes privileged framework APIs (Accessibility events, UI automation, package install flows) immediately following permission grant
> - MobileEDR:telemetry - application invokes DevicePolicyManager APIs (e.g., resetPassword, lockNow, setCameraDisabled) immediately following admin activation
> - MobileEDR:telemetry - application queries target-selection attributes (e.g., location, SIM/operator, locale, device state, network identity) and then conditionally invokes sensitive framework APIs only after expected value is observed
> - MobileEDR:telemetry - application exhibits repeated environment-context evaluation followed by delayed privileged framework use only after target-specific match
> - MobileEDR:telemetry - application invokes geolocation or geofencing framework operations (e.g., location polling or geofence registration/evaluation) and sensitive framework activity begins only after region match or location threshold condition
> - MobileEDR:telemetry - application exhibits repeated location-context evaluation followed by delayed privileged framework use or feature activation only after target region match
> - MobileEDR:telemetry - application invokes package or component state changes affecting launcher-facing activity availability and subsequently continues operational framework activity after icon suppression
> - MobileEDR:telemetry - application invokes motion-sensor or device-activity framework operations followed by conditional execution of sensitive framework activity only after inferred user absence
> - MobileEDR:telemetry - application invokes system framework operations that alter monitoring, accessibility, or execution visibility followed by reduction in expected telemetry generation
> - MobileEDR:telemetry - application invokes accessibility global actions (back/home/recents) or observes package-management UI immediately after uninstall/settings screen becomes foreground
> - MobileEDR:telemetry - application invokes lock-related or UI-denial framework operations, including DevicePolicyManager lock actions, persistent overlay behavior, or accessibility-driven navigation interference immediately before device enters locked or unusable state
> - MobileEDR:telemetry - application invokes package, settings, or privileged framework operations capable of disabling security software, altering security enforcement, or interfering with reporting before telemetry loss
> - MobileEDR:telemetry - application invokes uninstall-related package-management operations, accessibility-driven uninstall confirmation actions, or privileged file-removal operations immediately before installed-state loss
> - MobileEDR:telemetry - application invokes file-management, package, storage, or administrative wipe operations immediately before loss of expected local files or file collections
>
> **References:**
> - https://attack.mitre.org/datacomponents/DC0021
