---
title: "Template Injection"
mitre_id: "T1221"
type: "technique"
stix_id: "attack-pattern--dc31fe1e-d722-49da-8f5f-92c7b5aff534"
created: "2018-10-17T00:14:20.652Z"
modified: "2026-04-15T22:44:24.229Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Brian Wiltse @evalstrings"
  - "Michael Raggi @aRtAGGI"
  - "Patrick Campbell, @pjcampbe11"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1221"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1221"
    url: "https://attack.mitre.org/techniques/T1221"
  - source_name: "Talos Template Injection July 2017"
    url: "https://blog.talosintelligence.com/2017/07/template-injection.html"
  - source_name: "ryhanson phishery SEPT 2016"
    url: "https://github.com/ryhanson/phishery"
  - source_name: "Redxorblue Remote Template Injection"
    url: "http://blog.redxorblue.com/2018/07/executing-macros-from-docx-with-remote.html"
  - source_name: "Anomali Template Injection MAR 2018"
    url: "https://forum.anomali.com/t/credential-harvesting-and-malicious-file-delivery-using-microsoft-office-template-injection/2104"
  - source_name: "Microsoft Open XML July 2017"
    url: "https://docs.microsoft.com/previous-versions/office/developer/office-2007/aa338205(v=office.12)"
  - source_name: "Ciberseguridad Decoding malicious RTF files"
    url: "https://ciberseguridad.blog/decodificando-ficheros-rtf-maliciosos/"
  - source_name: "Proofpoint RTF Injection"
    url: "https://www.proofpoint.com/us/blog/threat-insight/injection-new-black-novel-rtf-template-inject-technique-poised-widespread"
  - source_name: "MalwareBytes Template Injection OCT 2017"
    url: "https://blog.malwarebytes.com/threat-analysis/2017/10/decoy-microsoft-word-document-delivers-malware-through-rat/"
  - source_name: "SANS Brian Wiltse Template Injection"
    url: "https://www.sans.org/reading-room/whitepapers/testing/template-injection-attacks-bypassing-security-controls-living-land-38780"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0082"
tools: []
---

Adversaries may create or modify references in user document templates to conceal malicious code or force authentication attempts. For example, Microsoft’s Office Open XML (OOXML) specification defines an XML-based format for Office documents (.docx, xlsx, .pptx) to replace older binary formats (.doc, .xls, .ppt). OOXML files are packed together ZIP archives compromised of various XML files, referred to as parts, containing properties that collectively define how a document is rendered.([Microsoft Open XML July 2017](https://docs.microsoft.com/previous-versions/office/developer/office-2007/aa338205(v=office.12)))

Properties within parts may reference shared public resources accessed via online URLs. For example, template properties may reference a file, serving as a pre-formatted document blueprint, that is fetched when the document is loaded.

Adversaries may abuse these templates to initially conceal malicious code to be executed via user documents. Template references injected into a document may enable malicious payloads to be fetched and executed when the document is loaded.([SANS Brian Wiltse Template Injection](https://www.sans.org/reading-room/whitepapers/testing/template-injection-attacks-bypassing-security-controls-living-land-38780)) These documents can be delivered via other techniques such as [[kb/mitre/techniques/T1566-phishing|Phishing]] and/or [[kb/mitre/techniques/T1080-taint-shared-content|Taint Shared Content]] and may evade static detections since no typical indicators (VBA macro, script, etc.) are present until after the malicious payload is fetched.([Redxorblue Remote Template Injection](http://blog.redxorblue.com/2018/07/executing-macros-from-docx-with-remote.html)) Examples have been seen in the wild where template injection was used to load malicious code containing an exploit.([MalwareBytes Template Injection OCT 2017](https://blog.malwarebytes.com/threat-analysis/2017/10/decoy-microsoft-word-document-delivers-malware-through-rat/))

Adversaries may also modify the `*\template` control word within an .rtf file to similarly conceal then download malicious code. This legitimate control word value is intended to be a file destination of a template file resource that is retrieved and loaded when an .rtf file is opened. However, adversaries may alter the bytes of an existing .rtf file to insert a template control word field to include a URL resource of a malicious payload.([Proofpoint RTF Injection](https://www.proofpoint.com/us/blog/threat-insight/injection-new-black-novel-rtf-template-inject-technique-poised-widespread))([Ciberseguridad Decoding malicious RTF files](https://ciberseguridad.blog/decodificando-ficheros-rtf-maliciosos/))

This technique may also enable [[kb/mitre/techniques/T1187-forced-authentication|Forced Authentication]] by injecting a SMB/HTTPS (or other credential prompting) URL and triggering an authentication attempt.([Anomali Template Injection MAR 2018](https://forum.anomali.com/t/credential-harvesting-and-malicious-file-delivery-using-microsoft-office-template-injection/2104))([Talos Template Injection July 2017](https://blog.talosintelligence.com/2017/07/template-injection.html))([ryhanson phishery SEPT 2016](https://github.com/ryhanson/phishery))

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1221-template-injection|T1221 Template Injection]]

- [[ws/mitre/techniques/T1221-template-injection-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0566 Template Injection Detection - Windows](https://attack.mitre.org/detectionstrategies/DET0566)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [Talos Template Injection July 2017](https://blog.talosintelligence.com/2017/07/template-injection.html)
- [ryhanson phishery SEPT 2016](https://github.com/ryhanson/phishery)
- [Redxorblue Remote Template Injection](http://blog.redxorblue.com/2018/07/executing-macros-from-docx-with-remote.html)
- [Anomali Template Injection MAR 2018](https://forum.anomali.com/t/credential-harvesting-and-malicious-file-delivery-using-microsoft-office-template-injection/2104)
- [Microsoft Open XML July 2017](https://docs.microsoft.com/previous-versions/office/developer/office-2007/aa338205(v=office.12))
- [Ciberseguridad Decoding malicious RTF files](https://ciberseguridad.blog/decodificando-ficheros-rtf-maliciosos/)
- [Proofpoint RTF Injection](https://www.proofpoint.com/us/blog/threat-insight/injection-new-black-novel-rtf-template-inject-technique-poised-widespread)
- [MalwareBytes Template Injection OCT 2017](https://blog.malwarebytes.com/threat-analysis/2017/10/decoy-microsoft-word-document-delivers-malware-through-rat/)
- [SANS Brian Wiltse Template Injection](https://www.sans.org/reading-room/whitepapers/testing/template-injection-attacks-bypassing-security-controls-living-land-38780)
