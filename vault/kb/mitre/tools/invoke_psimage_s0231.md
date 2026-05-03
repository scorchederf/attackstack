---
title: "Invoke-PSImage"
mitre_id: "S0231"
type: "tool"
stix_id: "tool--b52d6583-14a2-4ddc-8527-87fd2142558f"
created: "2018-04-18T17:59:24.739Z"
modified: "2025-04-16T20:38:55.222Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0231"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0231"
    url: "https://attack.mitre.org/software/S0231"
  - source_name: "GitHub Invoke-PSImage"
    url: "https://github.com/peewpw/Invoke-PSImage"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
aliases:
  - "Invoke-PSImage"
platforms: []
techniques:
  - "T1027.003"
  - "T1027.009"
---

[[kb/mitre/tools/invoke_psimage_s0231|Invoke-PSImage]] takes a PowerShell script and embeds the bytes of the script into the pixels of a PNG image. It generates a one liner for executing either from a file of from the web. Example of usage is embedding the PowerShell code from the Invoke-Mimikatz module and embed it into an image file. By calling the image file from a macro for example, the macro will download the picture and execute the PowerShell code, which in this case will dump the passwords. ([GitHub Invoke-PSImage](https://github.com/peewpw/Invoke-PSImage))

- [[ws/mitre/tools/invoke_psimage_s0231-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1027.003-steganography|T1027.003 Steganography]]
- [[kb/mitre/techniques/T1027.009-embedded-payloads|T1027.009 Embedded Payloads]]

## References

- [GitHub Invoke-PSImage](https://github.com/peewpw/Invoke-PSImage)
