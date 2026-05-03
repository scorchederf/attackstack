---
title: "Forced Authentication"
mitre_id: "T1187"
type: "technique"
stix_id: "attack-pattern--b77cf5f3-6060-475d-bd60-40ccbf28fdc2"
created: "2018-01-16T16:13:52.465Z"
modified: "2025-10-24T17:49:16.134Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors:
  - "Teodor Cimpoesu"
  - "Sudhanshu Chauhan, @Sudhanshu_C"
  - "Jiraput Thamsongkrah"
  - "Purinut Wongwaiwuttiguldej"
  - "Natthawut Saexu"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1187"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1187"
    url: "https://attack.mitre.org/techniques/T1187"
  - source_name: "Rapid7"
    url: "https://www.rapid7.com/blog/post/2021/08/03/petitpotam-novel-attack-chain-can-fully-compromise-windows-domains-running-ad-cs/"
  - source_name: "Cylance Redirect to SMB"
    url: "https://www.cylance.com/content/dam/cylance/pdfs/white_papers/RedirectToSMB.pdf"
  - source_name: "GitHub Hashjacking"
    url: "https://github.com/hob0/hashjacking"
  - source_name: "Microsoft Managing WebDAV Security"
    url: "https://web.archive.org/web/20100210125749/https://www.microsoft.com/technet/prodtechnol/WindowsServer2003/Library/IIS/4beddb35-0cba-424c-8b9b-a5832ad8e208.mspx"
  - source_name: "Osanda Stealing NetNTLM Hashes"
    url: "https://osandamalith.com/2017/03/24/places-of-interest-in-stealing-netntlm-hashes/"
  - source_name: "Didier Stevens WebDAV Traffic"
    url: "https://blog.didierstevens.com/2017/11/13/webdav-traffic-to-malicious-sites/"
  - source_name: "GitHub"
    url: "https://github.com/topotam/PetitPotam"
  - source_name: "US-CERT APT Energy Oct 2017"
    url: "https://www.us-cert.gov/ncas/alerts/TA17-293A"
  - source_name: "Wikipedia Server Message Block"
    url: "https://en.wikipedia.org/wiki/Server_Message_Block"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/credential-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0006"
platforms:
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0039"
  - "DC0061"
  - "DC0078"
  - "DC0085"
tools: []
---

Adversaries may gather credential material by invoking or forcing a user to automatically provide authentication information through a mechanism in which they can intercept.

The Server Message Block (SMB) protocol is commonly used in Windows networks for authentication and communication between systems for access to resources and file sharing. When a Windows system attempts to connect to an SMB resource it will automatically attempt to authenticate and send credential information for the current user to the remote system.([Wikipedia Server Message Block](https://en.wikipedia.org/wiki/Server_Message_Block)) This behavior is typical in enterprise environments so that users do not need to enter credentials to access network resources.

Web Distributed Authoring and Versioning (WebDAV) is also typically used by Windows systems as a backup protocol when SMB is blocked or fails. WebDAV is an extension of HTTP and will typically operate over TCP ports 80 and 443.([Didier Stevens WebDAV Traffic](https://blog.didierstevens.com/2017/11/13/webdav-traffic-to-malicious-sites/))([Microsoft Managing WebDAV Security](https://web.archive.org/web/20100210125749/https://www.microsoft.com/technet/prodtechnol/WindowsServer2003/Library/IIS/4beddb35-0cba-424c-8b9b-a5832ad8e208.mspx))

Adversaries may take advantage of this behavior to gain access to user account hashes through forced SMB/WebDAV authentication. An adversary can send an attachment to a user through spearphishing that contains a resource link to an external server controlled by the adversary  (i.e. [[kb/mitre/techniques/T1221-template-injection|Template Injection]]), or place a specially crafted file on navigation path for privileged accounts (e.g. .SCF file placed on desktop) or on a publicly accessible share to be accessed by victim(s). When the user's system accesses the untrusted resource, it will attempt authentication and send information, including the user's hashed credentials, over SMB to the adversary-controlled server.([GitHub Hashjacking](https://github.com/hob0/hashjacking)) With access to the credential hash, an adversary can perform off-line [[kb/mitre/techniques/T1110-brute-force|Brute Force]] cracking to gain access to plaintext credentials.([Cylance Redirect to SMB](https://www.cylance.com/content/dam/cylance/pdfs/white_papers/RedirectToSMB.pdf))

There are several different ways this can occur.([Osanda Stealing NetNTLM Hashes](https://osandamalith.com/2017/03/24/places-of-interest-in-stealing-netntlm-hashes/)) Some specifics from in-the-wild use include:

* A spearphishing attachment containing a document with a resource that is automatically loaded when the document is opened (i.e. [[kb/mitre/techniques/T1221-template-injection|Template Injection]]). The document can include, for example, a request similar to `file[:]//[remote address]/Normal.dotm` to trigger the SMB request.([US-CERT APT Energy Oct 2017](https://www.us-cert.gov/ncas/alerts/TA17-293A))
* A modified .LNK or .SCF file with the icon filename pointing to an external reference such as `\\[remote address]\pic.png` that will force the system to load the resource when the icon is rendered to repeatedly gather credentials.([US-CERT APT Energy Oct 2017](https://www.us-cert.gov/ncas/alerts/TA17-293A))

Alternatively, by leveraging the `EfsRpcOpenFileRaw` function, an adversary can send SMB requests to a remote system's MS-EFSRPC interface and force the victim computer to initiate an authentication procedure and share its authentication details. The Encrypting File System Remote Protocol (EFSRPC) is a protocol used in Windows networks for maintenance and management operations on encrypted data that is stored remotely to be accessed over a network. Utilization of `EfsRpcOpenFileRaw` function in EFSRPC is used to open an encrypted object on the server for backup or restore. Adversaries can collect this data and abuse it as part of a NTLM relay attack to gain access to remote systems on the same internal network.([Rapid7](https://www.rapid7.com/blog/post/2021/08/03/petitpotam-novel-attack-chain-can-fully-compromise-windows-domains-running-ad-cs/))([GitHub](https://github.com/topotam/PetitPotam))



**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]]  
**Technique:** [[kb/mitre/techniques/T1187-forced-authentication|T1187 Forced Authentication]]

- [[ws/mitre/techniques/T1187-forced-authentication-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0022 Detect Forced SMB/WebDAV Authentication via lure files and outbound NTLM](https://attack.mitre.org/detectionstrategies/DET0022)

## Data Components

- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Rapid7](https://www.rapid7.com/blog/post/2021/08/03/petitpotam-novel-attack-chain-can-fully-compromise-windows-domains-running-ad-cs/)
- [Cylance Redirect to SMB](https://www.cylance.com/content/dam/cylance/pdfs/white_papers/RedirectToSMB.pdf)
- [GitHub Hashjacking](https://github.com/hob0/hashjacking)
- [Microsoft Managing WebDAV Security](https://web.archive.org/web/20100210125749/https://www.microsoft.com/technet/prodtechnol/WindowsServer2003/Library/IIS/4beddb35-0cba-424c-8b9b-a5832ad8e208.mspx)
- [Osanda Stealing NetNTLM Hashes](https://osandamalith.com/2017/03/24/places-of-interest-in-stealing-netntlm-hashes/)
- [Didier Stevens WebDAV Traffic](https://blog.didierstevens.com/2017/11/13/webdav-traffic-to-malicious-sites/)
- [GitHub](https://github.com/topotam/PetitPotam)
- [US-CERT APT Energy Oct 2017](https://www.us-cert.gov/ncas/alerts/TA17-293A)
- [Wikipedia Server Message Block](https://en.wikipedia.org/wiki/Server_Message_Block)
