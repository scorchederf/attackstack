---
title: "Logon Session Creation"
mitre_id: "DC0067"
type: "data-component"
stix_id: "x-mitre-data-component--9ce98c86-8d30-4043-ba54-0784d478d0b5"
created: "2021-10-20T15:05:19.274Z"
modified: "2025-11-12T22:03:39.105Z"
version: "2.0"
domains:
  - "ics-attack"
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0067"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0067"
    url: "https://attack.mitre.org/datacomponents/DC0067"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

The successful establishment of a new user session following a successful authentication attempt. This typically signifies that a user has provided valid credentials or authentication tokens, and the system has initiated a session associated with that user account. This data is crucial for tracking authentication events and identifying potential unauthorized access. Examples: 

- Windows Systems
    - Event ID: 4624
        - Logon Type: 2 (Interactive) or 10 (Remote Interactive via RDP).
        - Account Name: JohnDoe
        - Source Network Address: 192.168.1.100
        - Authentication Package: NTLM
- Linux Systems
    - /var/log/utmp or /var/log/wtmp:
        - Log format: login user [tty] from [source_ip]
        - User: jane
        - IP: 10.0.0.5
        - Timestamp: 2024-12-28 08:30:00
- macOS Systems
    - /var/log/asl.log or unified logging framework:
        - Log: com.apple.securityd: Authentication succeeded for user 'admin'
- Cloud Environments
    - Azure Sign-In Logs:
        - Activity: Sign-in successful
        - Client App: Browser
        - Location: Unknown (Country: X)
- Google Workspace
    - Activity: Login
        - Event Type: successful_login
        - Source IP: 203.0.113.55

- [[ws/mitre/data-components/DC0067-logon-session-creation-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
