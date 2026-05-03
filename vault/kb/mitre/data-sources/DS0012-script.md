---
title: "Script"
mitre_id: "DS0012"
type: "data-source"
stix_id: "x-mitre-data-source--12c1e727-7fa4-49b6-af81-366ed2ce231e"
created: "2021-10-20T15:05:19.272Z"
modified: "2025-10-21T15:10:28.402Z"
version: "1.2"
domains:
  - "ics-attack"
  - "enterprise-attack"
contributors:
  - "Center for Threat-Informed Defense (CTID)"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datasources/DS0012"
external_references:
  - source_name: "mitre-attack"
    external_id: "DS0012"
    url: "https://attack.mitre.org/datasources/DS0012"
  - source_name: "FireEye PowerShell Logging"
    url: "https://www.fireeye.com/blog/threat-research/2016/02/greater_visibilityt.html"
  - source_name: "Microsoft AMSI"
    url: "https://docs.microsoft.com/en-us/windows/win32/amsi/antimalware-scan-interface-portal"
  - source_name: "Microsoft PowerShell Logging"
    url: "https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_logging_windows?view=powershell-7"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-source"
  - "status/deprecated"
data_components: []
---

A file or stream containing a list of commands, allowing them to be launched in sequence([Microsoft PowerShell Logging](https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_logging_windows?view=powershell-7))([FireEye PowerShell Logging](https://www.fireeye.com/blog/threat-research/2016/02/greater_visibilityt.html))([Microsoft AMSI](https://docs.microsoft.com/en-us/windows/win32/amsi/antimalware-scan-interface-portal))

- [[ws/mitre/data-sources/DS0012-script-note|Note does not exist, click to create]]

## Data Components

- DS0012 Script

## References

- [FireEye PowerShell Logging](https://www.fireeye.com/blog/threat-research/2016/02/greater_visibilityt.html)
- [Microsoft AMSI](https://docs.microsoft.com/en-us/windows/win32/amsi/antimalware-scan-interface-portal)
- [Microsoft PowerShell Logging](https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_logging_windows?view=powershell-7)
