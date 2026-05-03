---
title: "Browser Session Hijacking"
mitre_id: "T1185"
type: "technique"
stix_id: "attack-pattern--544b0346-29ad-41e1-a808-501bb4193f47"
created: "2018-01-16T16:13:52.465Z"
modified: "2025-10-24T17:48:48.383Z"
version: "2.1"
domains:
  - "enterprise-attack"
contributors:
  - "Justin Warner, ICEBRG"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1185"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1185"
    url: "https://attack.mitre.org/techniques/T1185"
  - source_name: "ICEBRG Chrome Extensions"
    url: "https://www.icebrg.io/blog/malicious-chrome-extensions-enable-criminals-to-impact-over-half-a-million-users-and-global-businesses"
  - source_name: "Cobalt Strike Browser Pivot"
    url: "https://www.cobaltstrike.com/help-browser-pivoting"
  - source_name: "cobaltstrike manual"
    url: "https://web.archive.org/web/20210825130434/https://cobaltstrike.com/downloads/csmanual38.pdf"
  - source_name: "Wikipedia Man in the Browser"
    url: "https://en.wikipedia.org/wiki/Man-in-the-browser"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/collection"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0009"
platforms:
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0013"
  - "DC0016"
  - "DC0020"
  - "DC0035"
  - "DC0067"
  - "DC0082"
  - "DC0088"
tools:
  - "S9003"
---

Adversaries may take advantage of security vulnerabilities and inherent functionality in browser software to change content, modify user-behaviors, and intercept information as part of various browser session hijacking techniques.([Wikipedia Man in the Browser](https://en.wikipedia.org/wiki/Man-in-the-browser))

A specific example is when an adversary injects software into a browser that allows them to inherit cookies, HTTP sessions, and SSL client certificates of a user then use the browser as a way to pivot into an authenticated intranet.([Cobalt Strike Browser Pivot](https://www.cobaltstrike.com/help-browser-pivoting))([ICEBRG Chrome Extensions](https://www.icebrg.io/blog/malicious-chrome-extensions-enable-criminals-to-impact-over-half-a-million-users-and-global-businesses)) Executing browser-based behaviors such as pivoting may require specific process permissions, such as `SeDebugPrivilege` and/or high-integrity/administrator rights.

Another example involves pivoting browser traffic from the adversary's browser through the user's browser by setting up a proxy which will redirect web traffic. This does not alter the user's traffic in any way, and the proxy connection can be severed as soon as the browser is closed. The adversary assumes the security context of whichever browser process the proxy is injected into. Browsers typically create a new process for each tab that is opened and permissions and certificates are separated accordingly. With these permissions, an adversary could potentially browse to any resource on an intranet, such as [[kb/mitre/techniques/T1213.002-sharepoint|Sharepoint]] or webmail, that is accessible through the browser and which the browser has sufficient permissions. Browser pivoting may also bypass security provided by 2-factor authentication.([cobaltstrike manual](https://web.archive.org/web/20210825130434/https://cobaltstrike.com/downloads/csmanual38.pdf))

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1185-browser-session-hijacking|T1185 Browser Session Hijacking]]

- [[ws/mitre/techniques/T1185-browser-session-hijacking-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/evilginx2_s9003|evilginx2 (S9003)]]

## Detection

- [DET0507 Detect browser session hijacking via privilege, handle access, and remote thread into browsers](https://attack.mitre.org/detectionstrategies/DET0507)

## Data Components

- [[kb/mitre/data-components/DC0013-user-account-metadata|DC0013 User Account Metadata]]
- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0020-process-modification|DC0020 Process Modification]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0088-logon-session-metadata|DC0088 Logon Session Metadata]]

## References

- [ICEBRG Chrome Extensions](https://www.icebrg.io/blog/malicious-chrome-extensions-enable-criminals-to-impact-over-half-a-million-users-and-global-businesses)
- [Cobalt Strike Browser Pivot](https://www.cobaltstrike.com/help-browser-pivoting)
- [cobaltstrike manual](https://web.archive.org/web/20210825130434/https://cobaltstrike.com/downloads/csmanual38.pdf)
- [Wikipedia Man in the Browser](https://en.wikipedia.org/wiki/Man-in-the-browser)
