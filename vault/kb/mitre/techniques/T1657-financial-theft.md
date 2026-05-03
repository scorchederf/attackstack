---
title: "Financial Theft"
mitre_id: "T1657"
type: "technique"
stix_id: "attack-pattern--851e071f-208d-4c79-adc6-5974c85c78f3"
created: "2023-08-18T20:50:04.222Z"
modified: "2026-04-17T16:12:12.496Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors:
  - "Blake Strom, Microsoft Threat Intelligence"
  - "Pawel Partyka, Microsoft Threat Intelligence"
  - "Menachem Goldstein"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1657"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1657"
    url: "https://attack.mitre.org/techniques/T1657"
  - source_name: "VEC"
    url: "https://www.cloudflare.com/learning/email-security/what-is-vendor-email-compromise/#:~:text=Vendor%20email%20compromise%2C%20also%20referred,steal%20from%20that%20vendor%27s%20customers."
  - source_name: "Crowdstrike-leaks"
    url: "https://www.crowdstrike.com/blog/double-trouble-ransomware-data-leak-extortion-part-1/"
  - source_name: "Mandiant-leaks"
    url: "https://www.mandiant.com/resources/blog/ransomware-extortion-ot-docs"
  - source_name: "DOJ-DPRK Heist"
    url: "https://www.justice.gov/usao-cdca/pr/3-north-korean-military-hackers-indicted-wide-ranging-scheme-commit-cyber-attacks-and"
  - source_name: "FBI-BEC"
    url: "https://www.fbi.gov/file-repository/fy-2022-fbi-congressional-report-business-email-compromise-and-real-estate-wire-fraud-111422.pdf/view"
  - source_name: "FBI-ransomware"
    url: "https://www.cisa.gov/sites/default/files/Ransomware_Trifold_e-version.pdf"
  - source_name: "AP-NotPetya"
    url: "https://apnews.com/article/russia-ukraine-technology-business-europe-hacking-ce7a8aca506742ab8e8873e7f9f229c2"
  - source_name: "Internet crime report 2022"
    url: "https://www.ic3.gov/Media/PDF/AnnualReport/2022_IC3Report.pdf"
  - source_name: "BBC-Ronin"
    url: "https://www.bbc.com/news/technology-60933174"
  - source_name: "wired-pig butchering"
    url: "https://www.wired.com/story/pig-butchering-fbi-ic3-2022-report/"
  - source_name: "NYT-Colonial"
    url: "https://www.nytimes.com/2021/05/13/technology/colonial-pipeline-ransom.html"
generated_by: "attackstack build.py"
tags:
  - "cia/availablity"
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/impact"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0040"
platforms:
  - "Linux"
  - "macOS"
  - "Office Suite"
  - "SaaS"
  - "Windows"
x_mitre_impact_type:
  - "Availability"
data_sources: []
data_components:
  - "DC0032"
  - "DC0038"
  - "DC0061"
  - "DC0064"
  - "DC0067"
tools: []
---

Adversaries may steal monetary resources from targets through extortion, social engineering, technical theft, or other methods aimed at their own financial gain at the expense of the availability of these resources for victims. Financial theft is the ultimate objective of several popular campaign types including extortion by ransomware,([FBI-ransomware](https://www.cisa.gov/sites/default/files/Ransomware_Trifold_e-version.pdf)) business email compromise (BEC) and fraud,([FBI-BEC](https://www.fbi.gov/file-repository/fy-2022-fbi-congressional-report-business-email-compromise-and-real-estate-wire-fraud-111422.pdf/view)) "pig butchering,"([wired-pig butchering](https://www.wired.com/story/pig-butchering-fbi-ic3-2022-report/)) bank hacking,([DOJ-DPRK Heist](https://www.justice.gov/usao-cdca/pr/3-north-korean-military-hackers-indicted-wide-ranging-scheme-commit-cyber-attacks-and)) and exploiting cryptocurrency networks.([BBC-Ronin](https://www.bbc.com/news/technology-60933174)) 

Adversaries may [[kb/mitre/techniques/T1586-compromise-accounts|Compromise Accounts]] to conduct unauthorized transfers of funds.([Internet crime report 2022](https://www.ic3.gov/Media/PDF/AnnualReport/2022_IC3Report.pdf)) In the case of business email compromise or email fraud, an adversary may utilize [[kb/mitre/techniques/T1684.001-impersonation|Impersonation]] of a trusted entity. Once the social engineering is successful, victims can be deceived into sending money to financial accounts controlled by an adversary.([FBI-BEC](https://www.fbi.gov/file-repository/fy-2022-fbi-congressional-report-business-email-compromise-and-real-estate-wire-fraud-111422.pdf/view)) This creates the potential for multiple victims (i.e., compromised accounts as well as the ultimate monetary loss) in incidents involving financial theft.([VEC](https://www.cloudflare.com/learning/email-security/what-is-vendor-email-compromise/#:~:text=Vendor%20email%20compromise%2C%20also%20referred,steal%20from%20that%20vendor%27s%20customers.))

Extortion by ransomware may occur, for example, when an adversary demands payment from a victim after [[kb/mitre/techniques/T1486-data-encrypted-for-impact|Data Encrypted for Impact]] ([NYT-Colonial](https://www.nytimes.com/2021/05/13/technology/colonial-pipeline-ransom.html)) and [[kb/mitre/tactics/TA0010-exfiltration|Exfiltration]] of data, followed by threatening to leak sensitive data to the public unless payment is made to the adversary.([Mandiant-leaks](https://www.mandiant.com/resources/blog/ransomware-extortion-ot-docs)) Adversaries may use dedicated leak sites to distribute victim data.([Crowdstrike-leaks](https://www.crowdstrike.com/blog/double-trouble-ransomware-data-leak-extortion-part-1/))

Due to the potentially immense business impact of financial theft, an adversary may abuse the possibility of financial theft and seeking monetary gain to divert attention from their true goals such as [[kb/mitre/techniques/T1485-data-destruction|Data Destruction]] and business disruption.([AP-NotPetya](https://apnews.com/article/russia-ukraine-technology-business-europe-hacking-ce7a8aca506742ab8e8873e7f9f229c2))

**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1657-financial-theft|T1657 Financial Theft]]

- [[ws/mitre/techniques/T1657-financial-theft-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0495 Detection Strategy for Financial Theft](https://attack.mitre.org/detectionstrategies/DET0495)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]

## References

- [VEC](https://www.cloudflare.com/learning/email-security/what-is-vendor-email-compromise/#:~:text=Vendor%20email%20compromise%2C%20also%20referred,steal%20from%20that%20vendor%27s%20customers.)
- [Crowdstrike-leaks](https://www.crowdstrike.com/blog/double-trouble-ransomware-data-leak-extortion-part-1/)
- [Mandiant-leaks](https://www.mandiant.com/resources/blog/ransomware-extortion-ot-docs)
- [DOJ-DPRK Heist](https://www.justice.gov/usao-cdca/pr/3-north-korean-military-hackers-indicted-wide-ranging-scheme-commit-cyber-attacks-and)
- [FBI-BEC](https://www.fbi.gov/file-repository/fy-2022-fbi-congressional-report-business-email-compromise-and-real-estate-wire-fraud-111422.pdf/view)
- [FBI-ransomware](https://www.cisa.gov/sites/default/files/Ransomware_Trifold_e-version.pdf)
- [AP-NotPetya](https://apnews.com/article/russia-ukraine-technology-business-europe-hacking-ce7a8aca506742ab8e8873e7f9f229c2)
- [Internet crime report 2022](https://www.ic3.gov/Media/PDF/AnnualReport/2022_IC3Report.pdf)
- [BBC-Ronin](https://www.bbc.com/news/technology-60933174)
- [wired-pig butchering](https://www.wired.com/story/pig-butchering-fbi-ic3-2022-report/)
- [NYT-Colonial](https://www.nytimes.com/2021/05/13/technology/colonial-pipeline-ransom.html)
