---
title: "Credential Access"
mitre_id: "TA0006"
type: "tactic"
stix_id: "x-mitre-tactic--2558fd61-8c75-4730-94c4-11926db2a263"
created: "2018-10-17T00:14:20.652Z"
modified: "2025-04-25T14:45:32.408Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/tactics/TA0006"
external_references:
  - source_name: "mitre-attack"
    external_id: "TA0006"
    url: "https://attack.mitre.org/tactics/TA0006"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tactic"
  - "tactic/credential-access"
shortname: "credential-access"
technique_count: 67
techniques:
  - "T1003"
  - "T1003.001"
  - "T1003.002"
  - "T1003.003"
  - "T1003.004"
  - "T1003.005"
  - "T1003.006"
  - "T1003.007"
  - "T1003.008"
  - "T1040"
  - "T1056"
  - "T1056.001"
  - "T1056.002"
  - "T1056.003"
  - "T1056.004"
  - "T1110"
  - "T1110.001"
  - "T1110.002"
  - "T1110.003"
  - "T1110.004"
  - "T1111"
  - "T1187"
  - "T1212"
  - "T1528"
  - "T1539"
  - "T1552"
  - "T1552.001"
  - "T1552.002"
  - "T1552.003"
  - "T1552.004"
  - "T1552.005"
  - "T1552.006"
  - "T1552.007"
  - "T1552.008"
  - "T1555"
  - "T1555.001"
  - "T1555.002"
  - "T1555.003"
  - "T1555.004"
  - "T1555.005"
  - "T1555.006"
  - "T1556"
  - "T1556.001"
  - "T1556.002"
  - "T1556.003"
  - "T1556.004"
  - "T1556.005"
  - "T1556.006"
  - "T1556.007"
  - "T1556.008"
  - "T1556.009"
  - "T1557"
  - "T1557.001"
  - "T1557.002"
  - "T1557.003"
  - "T1557.004"
  - "T1558"
  - "T1558.001"
  - "T1558.002"
  - "T1558.003"
  - "T1558.004"
  - "T1558.005"
  - "T1606"
  - "T1606.001"
  - "T1606.002"
  - "T1621"
  - "T1649"
---

The adversary is trying to steal account names and passwords.

Credential Access consists of techniques for stealing credentials like account names and passwords. Techniques used to get credentials include keylogging or credential dumping. Using legitimate credentials can give adversaries access to systems, make them harder to detect, and provide the opportunity to create more accounts to help achieve their goals.

- [[ws/mitre/tactics/TA0006-credential-access-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003-os-credential-dumping|T1003 OS Credential Dumping]]
  - [[kb/mitre/techniques/T1003.001-lsass-memory|T1003.001 LSASS Memory]]
  - [[kb/mitre/techniques/T1003.002-security-account-manager|T1003.002 Security Account Manager]]
  - [[kb/mitre/techniques/T1003.003-ntds|T1003.003 NTDS]]
  - [[kb/mitre/techniques/T1003.004-lsa-secrets|T1003.004 LSA Secrets]]
  - [[kb/mitre/techniques/T1003.005-cached-domain-credentials|T1003.005 Cached Domain Credentials]]
  - [[kb/mitre/techniques/T1003.006-dcsync|T1003.006 DCSync]]
  - [[kb/mitre/techniques/T1003.007-proc-filesystem|T1003.007 Proc Filesystem]]
  - [[kb/mitre/techniques/T1003.008-etc-passwd-and-etc-shadow|T1003.008 /etc/passwd and /etc/shadow]]
- [[kb/mitre/techniques/T1040-network-sniffing|T1040 Network Sniffing]]
- [[kb/mitre/techniques/T1056-input-capture|T1056 Input Capture]]
  - [[kb/mitre/techniques/T1056.001-keylogging|T1056.001 Keylogging]]
  - [[kb/mitre/techniques/T1056.002-gui-input-capture|T1056.002 GUI Input Capture]]
  - [[kb/mitre/techniques/T1056.003-web-portal-capture|T1056.003 Web Portal Capture]]
  - [[kb/mitre/techniques/T1056.004-credential-api-hooking|T1056.004 Credential API Hooking]]
- [[kb/mitre/techniques/T1110-brute-force|T1110 Brute Force]]
  - [[kb/mitre/techniques/T1110.001-password-guessing|T1110.001 Password Guessing]]
  - [[kb/mitre/techniques/T1110.002-password-cracking|T1110.002 Password Cracking]]
  - [[kb/mitre/techniques/T1110.003-password-spraying|T1110.003 Password Spraying]]
  - [[kb/mitre/techniques/T1110.004-credential-stuffing|T1110.004 Credential Stuffing]]
- [[kb/mitre/techniques/T1111-multi-factor-authentication-interception|T1111 Multi-Factor Authentication Interception]]
- [[kb/mitre/techniques/T1187-forced-authentication|T1187 Forced Authentication]]
- [[kb/mitre/techniques/T1212-exploitation-for-credential-access|T1212 Exploitation for Credential Access]]
- [[kb/mitre/techniques/T1528-steal-application-access-token|T1528 Steal Application Access Token]]
- [[kb/mitre/techniques/T1539-steal-web-session-cookie|T1539 Steal Web Session Cookie]]
- [[kb/mitre/techniques/T1552-unsecured-credentials|T1552 Unsecured Credentials]]
  - [[kb/mitre/techniques/T1552.001-credentials-in-files|T1552.001 Credentials In Files]]
  - [[kb/mitre/techniques/T1552.002-credentials-in-registry|T1552.002 Credentials in Registry]]
  - [[kb/mitre/techniques/T1552.003-shell-history|T1552.003 Shell History]]
  - [[kb/mitre/techniques/T1552.004-private-keys|T1552.004 Private Keys]]
  - [[kb/mitre/techniques/T1552.005-cloud-instance-metadata-api|T1552.005 Cloud Instance Metadata API]]
  - [[kb/mitre/techniques/T1552.006-group-policy-preferences|T1552.006 Group Policy Preferences]]
  - [[kb/mitre/techniques/T1552.007-container-api|T1552.007 Container API]]
  - [[kb/mitre/techniques/T1552.008-chat-messages|T1552.008 Chat Messages]]
- [[kb/mitre/techniques/T1555-credentials-from-password-stores|T1555 Credentials from Password Stores]]
  - [[kb/mitre/techniques/T1555.001-keychain|T1555.001 Keychain]]
  - [[kb/mitre/techniques/T1555.002-securityd-memory|T1555.002 Securityd Memory]]
  - [[kb/mitre/techniques/T1555.003-credentials-from-web-browsers|T1555.003 Credentials from Web Browsers]]
  - [[kb/mitre/techniques/T1555.004-windows-credential-manager|T1555.004 Windows Credential Manager]]
  - [[kb/mitre/techniques/T1555.005-password-managers|T1555.005 Password Managers]]
  - [[kb/mitre/techniques/T1555.006-cloud-secrets-management-stores|T1555.006 Cloud Secrets Management Stores]]
- [[kb/mitre/techniques/T1556-modify-authentication-process|T1556 Modify Authentication Process]]
  - [[kb/mitre/techniques/T1556.001-domain-controller-authentication|T1556.001 Domain Controller Authentication]]
  - [[kb/mitre/techniques/T1556.002-password-filter-dll|T1556.002 Password Filter DLL]]
  - [[kb/mitre/techniques/T1556.003-pluggable-authentication-modules|T1556.003 Pluggable Authentication Modules]]
  - [[kb/mitre/techniques/T1556.004-network-device-authentication|T1556.004 Network Device Authentication]]
  - [[kb/mitre/techniques/T1556.005-reversible-encryption|T1556.005 Reversible Encryption]]
  - [[kb/mitre/techniques/T1556.006-multi-factor-authentication|T1556.006 Multi-Factor Authentication]]
  - [[kb/mitre/techniques/T1556.007-hybrid-identity|T1556.007 Hybrid Identity]]
  - [[kb/mitre/techniques/T1556.008-network-provider-dll|T1556.008 Network Provider DLL]]
  - [[kb/mitre/techniques/T1556.009-conditional-access-policies|T1556.009 Conditional Access Policies]]
- [[kb/mitre/techniques/T1557-adversary-in-the-middle|T1557 Adversary-in-the-Middle]]
  - [[kb/mitre/techniques/T1557.001-name-resolution-poisoning-and-smb-relay|T1557.001 Name Resolution Poisoning and SMB Relay]]
  - [[kb/mitre/techniques/T1557.002-arp-cache-poisoning|T1557.002 ARP Cache Poisoning]]
  - [[kb/mitre/techniques/T1557.003-dhcp-spoofing|T1557.003 DHCP Spoofing]]
  - [[kb/mitre/techniques/T1557.004-evil-twin|T1557.004 Evil Twin]]
- [[kb/mitre/techniques/T1558-steal-or-forge-kerberos-tickets|T1558 Steal or Forge Kerberos Tickets]]
  - [[kb/mitre/techniques/T1558.001-golden-ticket|T1558.001 Golden Ticket]]
  - [[kb/mitre/techniques/T1558.002-silver-ticket|T1558.002 Silver Ticket]]
  - [[kb/mitre/techniques/T1558.003-kerberoasting|T1558.003 Kerberoasting]]
  - [[kb/mitre/techniques/T1558.004-as-rep-roasting|T1558.004 AS-REP Roasting]]
  - [[kb/mitre/techniques/T1558.005-ccache-files|T1558.005 Ccache Files]]
- [[kb/mitre/techniques/T1606-forge-web-credentials|T1606 Forge Web Credentials]]
  - [[kb/mitre/techniques/T1606.001-web-cookies|T1606.001 Web Cookies]]
  - [[kb/mitre/techniques/T1606.002-saml-tokens|T1606.002 SAML Tokens]]
- [[kb/mitre/techniques/T1621-multi-factor-authentication-request-generation|T1621 Multi-Factor Authentication Request Generation]]
- [[kb/mitre/techniques/T1649-steal-or-forge-authentication-certificates|T1649 Steal or Forge Authentication Certificates]]

## References

None.
