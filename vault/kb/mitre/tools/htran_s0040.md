---
title: "HTRAN"
mitre_id: "S0040"
type: "tool"
stix_id: "tool--d5e96a35-7b0b-4c6a-9533-d63ecbda563e"
created: "2017-05-31T21:32:32.011Z"
modified: "2024-11-17T16:27:34.671Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0040"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0040"
    url: "https://attack.mitre.org/software/S0040"
  - source_name: "HUC Packet Transmit Tool"
  - source_name: "Operation Quantum Entanglement"
    url: "https://web.archive.org/web/20210920193513/https://www.fireeye.com/content/dam/fireeye-www/global/en/current-threats/pdfs/wp-operation-quantum-entanglement.pdf"
  - source_name: "NCSC Joint Report Public Tools"
    url: "https://www.ncsc.gov.uk/report/joint-report-on-publicly-available-hacking-tools"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/linux"
  - "os/windows"
aliases:
  - "HTRAN"
  - "HUC Packet Transmit Tool"
platforms:
  - "Linux"
  - "Windows"
techniques:
  - "T1014"
  - "T1055"
  - "T1090"
---

[[kb/mitre/tools/htran_s0040|HTRAN]] is a tool that proxies connections through intermediate hops and aids users in disguising their true geographical location. It can be used by adversaries to hide their location when interacting with the victim networks. ([Operation Quantum Entanglement](https://web.archive.org/web/20210920193513/https://www.fireeye.com/content/dam/fireeye-www/global/en/current-threats/pdfs/wp-operation-quantum-entanglement.pdf))([NCSC Joint Report Public Tools](https://www.ncsc.gov.uk/report/joint-report-on-publicly-available-hacking-tools))

- [[ws/mitre/tools/htran_s0040-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1014-rootkit|T1014 Rootkit]]
- [[kb/mitre/techniques/T1055-process-injection|T1055 Process Injection]]
- [[kb/mitre/techniques/T1090-proxy|T1090 Proxy]]

## References

- [Operation Quantum Entanglement](https://web.archive.org/web/20210920193513/https://www.fireeye.com/content/dam/fireeye-www/global/en/current-threats/pdfs/wp-operation-quantum-entanglement.pdf)
- [NCSC Joint Report Public Tools](https://www.ncsc.gov.uk/report/joint-report-on-publicly-available-hacking-tools)
