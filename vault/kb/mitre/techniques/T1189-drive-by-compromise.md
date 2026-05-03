---
title: "Drive-by Compromise"
mitre_id: "T1189"
type: "technique"
stix_id: "attack-pattern--d742a578-d70e-4d0e-96a6-02a9c30204e6"
created: "2018-04-18T17:59:24.739Z"
modified: "2025-10-24T17:49:28.067Z"
version: "1.7"
domains:
  - "enterprise-attack"
contributors:
  - "Jeff Sakowicz, Microsoft Identity Developer Platform Services (IDPM Services)"
  - "Saisha Agrawal, Microsoft Threat Intelligent Center (MSTIC)"
  - "Frank Angiolelli"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1189"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1189"
    url: "https://attack.mitre.org/techniques/T1189"
  - source_name: "Shadowserver Strategic Web Compromise"
    url: "http://blog.shadowserver.org/2012/05/15/cyber-espionage-strategic-web-compromises-trusted-websites-serving-dangerous-results/"
  - source_name: "push notification -mcafee"
    url: "https://www.mcafee.com/blogs/other-blogs/mcafee-labs/scammers-impersonating-windows-defender-to-push-malicious-windows-apps/"
  - source_name: "Push notifications - viruspositive"
    url: "https://viruspositive.com/resources/blogs/the-dark-side-of-web-push-notifications"
  - source_name: "push notifications - malwarebytes"
    url: "https://www.malwarebytes.com/blog/news/2019/01/browser-push-notifications-feature-asking-abused"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/identity-provider"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/initial-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0001"
platforms:
  - "Identity Provider"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0013"
  - "DC0020"
  - "DC0032"
  - "DC0038"
  - "DC0039"
  - "DC0067"
  - "DC0082"
  - "DC0085"
tools: []
---

Adversaries may gain access to a system through a user visiting a website over the normal course of browsing. Multiple ways of delivering exploit code to a browser exist (i.e., [[kb/mitre/techniques/T1608.004-drive-by-target|Drive-by Target]]), including:

* A legitimate website is compromised, allowing adversaries to inject malicious code
* Script files served to a legitimate website from a publicly writeable cloud storage bucket are modified by an adversary
* Malicious ads are paid for and served through legitimate ad providers (i.e., [[kb/mitre/techniques/T1583.008-malvertising|Malvertising]])
* Built-in web application interfaces that allow user-controllable content are leveraged for the insertion of malicious scripts or iFrames (e.g., cross-site scripting)

Browser push notifications may also be abused by adversaries and leveraged for malicious code injection via [[kb/mitre/techniques/T1204-user-execution|User Execution]]. By clicking "allow" on browser push notifications, users may be granting a website permission to run JavaScript code on their browser.([Push notifications - viruspositive](https://viruspositive.com/resources/blogs/the-dark-side-of-web-push-notifications))([push notification -mcafee](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/scammers-impersonating-windows-defender-to-push-malicious-windows-apps/))([push notifications - malwarebytes](https://www.malwarebytes.com/blog/news/2019/01/browser-push-notifications-feature-asking-abused))

Often the website used by an adversary is one visited by a specific community, such as government, a particular industry, or a particular region, where the goal is to compromise a specific user or set of users based on a shared interest. This kind of targeted campaign is often referred to a strategic web compromise or watering hole attack. There are several known examples of this occurring.([Shadowserver Strategic Web Compromise](http://blog.shadowserver.org/2012/05/15/cyber-espionage-strategic-web-compromises-trusted-websites-serving-dangerous-results/))

Typical drive-by compromise process:

1. A user visits a website that is used to host the adversary controlled content.
2. Scripts automatically execute, typically searching versions of the browser and plugins for a potentially vulnerable version. The user may be required to assist in this process by enabling scripting, notifications, or active website components and ignoring warning dialog boxes.
3. Upon finding a vulnerable version, exploit code is delivered to the browser.
4. If exploitation is successful, the adversary will gain code execution on the user's system unless other protections are in place. In some cases, a second visit to the website after the initial scan is required before exploit code is delivered.

Unlike [[kb/mitre/techniques/T1190-exploit-public-facing-application|Exploit Public-Facing Application]], the focus of this technique is to exploit software on a client endpoint upon visiting a website. This will commonly give an adversary access to systems on the internal network instead of external systems that may be in a DMZ.

**Tactics:** [[kb/mitre/tactics/TA0001-initial-access|TA0001 Initial Access]]  
**Technique:** [[kb/mitre/techniques/T1189-drive-by-compromise|T1189 Drive-by Compromise]]

- [[ws/mitre/techniques/T1189-drive-by-compromise-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0176 Drive-by Compromise — Behavior-based, Multi-platform Detection Strategy (T1189)](https://attack.mitre.org/detectionstrategies/DET0176)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0013-user-account-metadata|DC0013 User Account Metadata]]
- [[kb/mitre/data-components/DC0020-process-modification|DC0020 Process Modification]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Shadowserver Strategic Web Compromise](http://blog.shadowserver.org/2012/05/15/cyber-espionage-strategic-web-compromises-trusted-websites-serving-dangerous-results/)
- [push notification -mcafee](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/scammers-impersonating-windows-defender-to-push-malicious-windows-apps/)
- [Push notifications - viruspositive](https://viruspositive.com/resources/blogs/the-dark-side-of-web-push-notifications)
- [push notifications - malwarebytes](https://www.malwarebytes.com/blog/news/2019/01/browser-push-notifications-feature-asking-abused)
