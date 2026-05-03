---
title: "Gather Victim Identity Information"
mitre_id: "T1589"
type: "technique"
stix_id: "attack-pattern--5282dd9a-d26d-4e16-88b7-7c0f4553daf4"
created: "2020-10-02T14:54:59.263Z"
modified: "2025-10-24T17:48:47.303Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors:
  - "Jannie Li, Microsoft Threat Intelligence\u202fCenter\u202f(MSTIC)"
  - "Obsidian Security"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1589"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1589"
    url: "https://attack.mitre.org/techniques/T1589"
  - source_name: "OPM Leak"
    url: "https://web.archive.org/web/20230602111604/https://www.opm.gov/cybersecurity/cybersecurity-incidents/"
  - source_name: "Detectify Slack Tokens"
    url: "https://labs.detectify.com/writeups/slack-bot-token-leakage-exposing-business-critical-information/"
  - source_name: "GitHub truffleHog"
    url: "https://github.com/dxa4481/truffleHog"
  - source_name: "GrimBlog UsernameEnum"
    url: "https://grimhacker.com/2017/07/24/office365-activesync-username-enumeration/"
  - source_name: "Register Uber"
    url: "https://www.theregister.com/2015/02/28/uber_subpoenas_github_for_hacker_details/"
  - source_name: "GitHub Gitrob"
    url: "https://github.com/michenriksen/gitrob"
  - source_name: "CNET Leaks"
    url: "https://www.cnet.com/news/massive-breach-leaks-773-million-emails-21-million-passwords/"
  - source_name: "Obsidian SSPR Abuse 2023"
    url: "https://www.obsidiansecurity.com/blog/behind-the-breach-self-service-password-reset-azure-ad/"
  - source_name: "Forbes GitHub Creds"
    url: "https://www.forbes.com/sites/runasandvik/2014/01/14/attackers-scrape-github-for-cloud-service-credentials-hijack-account-to-mine-virtual-currency/#242c479d3196"
  - source_name: "Register Deloitte"
    url: "https://www.theregister.com/2017/09/26/deloitte_leak_github_and_google/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/pre"
  - "tactic/reconnaissance"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0043"
platforms:
  - "PRE"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0085"
tools:
  - "S0677"
---

Adversaries may gather information about the victim's identity that can be used during targeting. Information about identities may include a variety of details, including personal data (ex: employee names, email addresses, security question responses, etc.) as well as sensitive details such as credentials or multi-factor authentication (MFA) configurations.

Adversaries may gather this information in various ways, such as direct elicitation via [[kb/mitre/techniques/T1598-phishing-for-information|Phishing for Information]]. Information about users could also be enumerated via other active means (i.e. [[kb/mitre/techniques/T1595-active-scanning|Active Scanning]]) such as probing and analyzing responses from authentication services that may reveal valid usernames in a system or permitted MFA /methods associated with those usernames.([GrimBlog UsernameEnum](https://grimhacker.com/2017/07/24/office365-activesync-username-enumeration/))([Obsidian SSPR Abuse 2023](https://www.obsidiansecurity.com/blog/behind-the-breach-self-service-password-reset-azure-ad/)) Information about victims may also be exposed to adversaries via online or other accessible data sets (ex: [[kb/mitre/techniques/T1593.001-social-media|Social Media]] or [[kb/mitre/techniques/T1594-search-victim-owned-websites|Search Victim-Owned Websites]]).([OPM Leak](https://web.archive.org/web/20230602111604/https://www.opm.gov/cybersecurity/cybersecurity-incidents/))([Register Deloitte](https://www.theregister.com/2017/09/26/deloitte_leak_github_and_google/))([Register Uber](https://www.theregister.com/2015/02/28/uber_subpoenas_github_for_hacker_details/))([Detectify Slack Tokens](https://labs.detectify.com/writeups/slack-bot-token-leakage-exposing-business-critical-information/))([Forbes GitHub Creds](https://www.forbes.com/sites/runasandvik/2014/01/14/attackers-scrape-github-for-cloud-service-credentials-hijack-account-to-mine-virtual-currency/#242c479d3196))([GitHub truffleHog](https://github.com/dxa4481/truffleHog))([GitHub Gitrob](https://github.com/michenriksen/gitrob))([CNET Leaks](https://www.cnet.com/news/massive-breach-leaks-773-million-emails-21-million-passwords/))

Gathering this information may reveal opportunities for other forms of reconnaissance (ex: [[kb/mitre/techniques/T1593-search-open-websites-domains|Search Open Websites/Domains]] or [[kb/mitre/techniques/T1598-phishing-for-information|Phishing for Information]]), establishing operational resources (ex: [[kb/mitre/techniques/T1586-compromise-accounts|Compromise Accounts]]), and/or initial access (ex: [[kb/mitre/techniques/T1566-phishing|Phishing]] or [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]]).

**Tactics:** [[kb/mitre/tactics/TA0043-reconnaissance|TA0043 Reconnaissance]]  
**Technique:** [[kb/mitre/techniques/T1589-gather-victim-identity-information|T1589 Gather Victim Identity Information]]

- [[ws/mitre/techniques/T1589-gather-victim-identity-information-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]

## Detection

- [DET0841 Detection of Gather Victim Identity Information](https://attack.mitre.org/detectionstrategies/DET0841)

## Data Components

- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [OPM Leak](https://web.archive.org/web/20230602111604/https://www.opm.gov/cybersecurity/cybersecurity-incidents/)
- [Detectify Slack Tokens](https://labs.detectify.com/writeups/slack-bot-token-leakage-exposing-business-critical-information/)
- [GitHub truffleHog](https://github.com/dxa4481/truffleHog)
- [GrimBlog UsernameEnum](https://grimhacker.com/2017/07/24/office365-activesync-username-enumeration/)
- [Register Uber](https://www.theregister.com/2015/02/28/uber_subpoenas_github_for_hacker_details/)
- [GitHub Gitrob](https://github.com/michenriksen/gitrob)
- [CNET Leaks](https://www.cnet.com/news/massive-breach-leaks-773-million-emails-21-million-passwords/)
- [Obsidian SSPR Abuse 2023](https://www.obsidiansecurity.com/blog/behind-the-breach-self-service-password-reset-azure-ad/)
- [Forbes GitHub Creds](https://www.forbes.com/sites/runasandvik/2014/01/14/attackers-scrape-github-for-cloud-service-credentials-hijack-account-to-mine-virtual-currency/#242c479d3196)
- [Register Deloitte](https://www.theregister.com/2017/09/26/deloitte_leak_github_and_google/)
