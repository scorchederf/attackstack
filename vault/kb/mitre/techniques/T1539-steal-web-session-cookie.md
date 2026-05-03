---
title: "Steal Web Session Cookie"
mitre_id: "T1539"
type: "technique"
stix_id: "attack-pattern--10ffac09-e42d-4f56-ab20-db94c67d76ff"
created: "2019-10-08T20:04:35.508Z"
modified: "2025-10-24T17:48:25.272Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "Microsoft Threat Intelligence Center (MSTIC)"
  - "Johann Rehberger"
  - "Menachem Goldstein"
  - "Don Le, Stifel Financial"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1539"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1539"
    url: "https://attack.mitre.org/techniques/T1539"
  - source_name: "Krebs Discord Bookmarks 2023"
    url: "https://krebsonsecurity.com/2023/05/discord-admins-hacked-by-malicious-bookmarks/"
  - source_name: "Unit 42 Mac Crypto Cookies January 2019"
    url: "https://unit42.paloaltonetworks.com/mac-malware-steals-cryptocurrency-exchanges-cookies/"
  - source_name: "Kaspersky TajMahal April 2019"
    url: "https://securelist.com/project-tajmahal/90240/"
  - source_name: "Github evilginx2"
    url: "https://github.com/kgretzky/evilginx2"
  - source_name: "GitHub Mauraena"
    url: "https://github.com/muraenateam/muraena"
  - source_name: "Pass The Cookie"
    url: "https://wunderwuzzi23.github.io/blog/passthecookie.html"
  - source_name: "Talos Roblox Scam 2023"
    url: "https://blog.talosintelligence.com/roblox-scam-overview/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/credential-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0006"
platforms:
  - "Linux"
  - "macOS"
  - "Office Suite"
  - "SaaS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0032"
  - "DC0035"
  - "DC0038"
  - "DC0055"
  - "DC0061"
  - "DC0067"
tools:
  - "S9003"
---

An adversary may steal web application or service session cookies and use them to gain access to web applications or Internet services as an authenticated user without needing credentials. Web applications and services often use session cookies as an authentication token after a user has authenticated to a website.

Cookies are often valid for an extended period of time, even if the web application is not actively used. Cookies can be found on disk, in the process memory of the browser, and in network traffic to remote systems. Additionally, other applications on the targets machine might store sensitive authentication cookies in memory (e.g. apps which authenticate to cloud services). Session cookies can be used to bypasses some multi-factor authentication protocols.([Pass The Cookie](https://wunderwuzzi23.github.io/blog/passthecookie.html))

There are several examples of malware targeting cookies from web browsers on the local system.([Kaspersky TajMahal April 2019](https://securelist.com/project-tajmahal/90240/))([Unit 42 Mac Crypto Cookies January 2019](https://unit42.paloaltonetworks.com/mac-malware-steals-cryptocurrency-exchanges-cookies/)) Adversaries may also steal cookies by injecting malicious JavaScript content into websites or relying on [[kb/mitre/techniques/T1204-user-execution|User Execution]] by tricking victims into running malicious JavaScript in their browser.([Talos Roblox Scam 2023](https://blog.talosintelligence.com/roblox-scam-overview/))([Krebs Discord Bookmarks 2023](https://krebsonsecurity.com/2023/05/discord-admins-hacked-by-malicious-bookmarks/))

There are also open source frameworks such as `Evilginx2` and `Muraena` that can gather session cookies through a malicious proxy (e.g., [[kb/mitre/techniques/T1557-adversary-in-the-middle|Adversary-in-the-Middle]]) that can be set up by an adversary and used in phishing campaigns.([Github evilginx2](https://github.com/kgretzky/evilginx2))([GitHub Mauraena](https://github.com/muraenateam/muraena))

After an adversary acquires a valid cookie, they can then perform a [[kb/mitre/techniques/T1550.004-web-session-cookie|Web Session Cookie]] technique to login to the corresponding web application.

**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]]  
**Technique:** [[kb/mitre/techniques/T1539-steal-web-session-cookie|T1539 Steal Web Session Cookie]]

- [[ws/mitre/techniques/T1539-steal-web-session-cookie-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/evilginx2_s9003|evilginx2 (S9003)]]

## Detection

- [DET0509 Detection of Web Session Cookie Theft via File, Memory, and Network Artifacts](https://attack.mitre.org/detectionstrategies/DET0509)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]

## References

- [Krebs Discord Bookmarks 2023](https://krebsonsecurity.com/2023/05/discord-admins-hacked-by-malicious-bookmarks/)
- [Unit 42 Mac Crypto Cookies January 2019](https://unit42.paloaltonetworks.com/mac-malware-steals-cryptocurrency-exchanges-cookies/)
- [Kaspersky TajMahal April 2019](https://securelist.com/project-tajmahal/90240/)
- [Github evilginx2](https://github.com/kgretzky/evilginx2)
- [GitHub Mauraena](https://github.com/muraenateam/muraena)
- [Pass The Cookie](https://wunderwuzzi23.github.io/blog/passthecookie.html)
- [Talos Roblox Scam 2023](https://blog.talosintelligence.com/roblox-scam-overview/)
