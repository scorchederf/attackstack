---
title: "Brute Ratel C4"
mitre_id: "S1063"
type: "tool"
stix_id: "tool--75d8b521-6b6a-42ff-8af3-d97e20ce12a5"
created: "2023-02-07T20:26:58.792Z"
modified: "2024-09-19T15:46:58.008Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors:
  - "Sittikorn Sangrattanapitak"
  - "Daniel Acevedo, @darmad0, ARMADO"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S1063"
external_references:
  - source_name: "mitre-attack"
    external_id: "S1063"
    url: "https://attack.mitre.org/software/S1063"
  - source_name: "BRc4"
  - source_name: "MDSec Brute Ratel August 2022"
    url: "https://www.mdsec.co.uk/2022/08/part-3-how-i-met-your-beacon-brute-ratel/"
  - source_name: "Dark Vortex Brute Ratel C4"
    url: "https://bruteratel.com/"
  - source_name: "Palo Alto Brute Ratel July 2022"
    url: "https://unit42.paloaltonetworks.com/brute-ratel-c4-tool/"
  - source_name: "Trend Micro Black Basta October 2022"
    url: "https://www.trendmicro.com/en_us/research/22/j/black-basta-infiltrates-networks-via-qakbot-brute-ratel-and-coba.html"
  - source_name: "SANS Brute Ratel October 2022"
    url: "https://www.sans.org/blog/cracked-brute-ratel-c4-framework-proliferates-across-the-cybercriminal-underground/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "Brute Ratel C4"
  - "BRc4"
platforms:
  - "Windows"
techniques:
  - "T1005"
  - "T1021"
  - "T1021.002"
  - "T1021.006"
  - "T1027"
  - "T1027.007"
  - "T1036.005"
  - "T1036.008"
  - "T1046"
  - "T1047"
  - "T1055.002"
  - "T1057"
  - "T1059.003"
  - "T1069.002"
  - "T1071.001"
  - "T1071.004"
  - "T1087.002"
  - "T1095"
  - "T1102"
  - "T1105"
  - "T1106"
  - "T1113"
  - "T1140"
  - "T1204.002"
  - "T1482"
  - "T1497.003"
  - "T1518.001"
  - "T1558.003"
  - "T1569.002"
  - "T1572"
  - "T1574.001"
  - "T1620"
  - "T1685"
---

[[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4]] is a commercial red-teaming and adversarial attack simulation tool that first appeared in December 2020. [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4]] was specifically designed to avoid detection by endpoint detection and response (EDR) and antivirus (AV) capabilities, and deploys agents called badgers to enable arbitrary command execution for lateral movement, privilege escalation, and persistence. In September 2022, a cracked version of [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4]] was leaked in the cybercriminal underground, leading to its use by threat actors.([Dark Vortex Brute Ratel C4](https://bruteratel.com/))([Palo Alto Brute Ratel July 2022](https://unit42.paloaltonetworks.com/brute-ratel-c4-tool/))([MDSec Brute Ratel August 2022](https://www.mdsec.co.uk/2022/08/part-3-how-i-met-your-beacon-brute-ratel/))([SANS Brute Ratel October 2022](https://www.sans.org/blog/cracked-brute-ratel-c4-framework-proliferates-across-the-cybercriminal-underground/))([Trend Micro Black Basta October 2022](https://www.trendmicro.com/en_us/research/22/j/black-basta-infiltrates-networks-via-qakbot-brute-ratel-and-coba.html))

- [[ws/mitre/tools/brute_ratel_c4_s1063-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1005-data-from-local-system|T1005 Data from Local System]]
- [[kb/mitre/techniques/T1021-remote-services|T1021 Remote Services]]
  - [[kb/mitre/techniques/T1021.002-smb-windows-admin-shares|T1021.002 SMB/Windows Admin Shares]]
  - [[kb/mitre/techniques/T1021.006-windows-remote-management|T1021.006 Windows Remote Management]]
- [[kb/mitre/techniques/T1027-obfuscated-files-or-information|T1027 Obfuscated Files or Information]]
  - [[kb/mitre/techniques/T1027.007-dynamic-api-resolution|T1027.007 Dynamic API Resolution]]
- [[kb/mitre/techniques/T1036.005-match-legitimate-resource-name-or-location|T1036.005 Match Legitimate Resource Name or Location]]
- [[kb/mitre/techniques/T1036.008-masquerade-file-type|T1036.008 Masquerade File Type]]
- [[kb/mitre/techniques/T1046-network-service-discovery|T1046 Network Service Discovery]]
- [[kb/mitre/techniques/T1047-windows-management-instrumentation|T1047 Windows Management Instrumentation]]
- [[kb/mitre/techniques/T1055.002-portable-executable-injection|T1055.002 Portable Executable Injection]]
- [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]
- [[kb/mitre/techniques/T1059.003-windows-command-shell|T1059.003 Windows Command Shell]]
- [[kb/mitre/techniques/T1069.002-domain-groups|T1069.002 Domain Groups]]
- [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
- [[kb/mitre/techniques/T1071.004-dns|T1071.004 DNS]]
- [[kb/mitre/techniques/T1087.002-domain-account|T1087.002 Domain Account]]
- [[kb/mitre/techniques/T1095-non-application-layer-protocol|T1095 Non-Application Layer Protocol]]
- [[kb/mitre/techniques/T1102-web-service|T1102 Web Service]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1106-native-api|T1106 Native API]]
- [[kb/mitre/techniques/T1113-screen-capture|T1113 Screen Capture]]
- [[kb/mitre/techniques/T1140-deobfuscate-decode-files-or-information|T1140 Deobfuscate/Decode Files or Information]]
- [[kb/mitre/techniques/T1204.002-malicious-file|T1204.002 Malicious File]]
- [[kb/mitre/techniques/T1482-domain-trust-discovery|T1482 Domain Trust Discovery]]
- [[kb/mitre/techniques/T1497.003-time-based-checks|T1497.003 Time Based Checks]]
- [[kb/mitre/techniques/T1518.001-security-software-discovery|T1518.001 Security Software Discovery]]
- [[kb/mitre/techniques/T1558.003-kerberoasting|T1558.003 Kerberoasting]]
- [[kb/mitre/techniques/T1569.002-service-execution|T1569.002 Service Execution]]
- [[kb/mitre/techniques/T1572-protocol-tunneling|T1572 Protocol Tunneling]]
- [[kb/mitre/techniques/T1574.001-dll|T1574.001 DLL]]
- [[kb/mitre/techniques/T1620-reflective-code-loading|T1620 Reflective Code Loading]]
- [[kb/mitre/techniques/T1685-disable-or-modify-tools|T1685 Disable or Modify Tools]]

## References

- [MDSec Brute Ratel August 2022](https://www.mdsec.co.uk/2022/08/part-3-how-i-met-your-beacon-brute-ratel/)
- [Dark Vortex Brute Ratel C4](https://bruteratel.com/)
- [Palo Alto Brute Ratel July 2022](https://unit42.paloaltonetworks.com/brute-ratel-c4-tool/)
- [Trend Micro Black Basta October 2022](https://www.trendmicro.com/en_us/research/22/j/black-basta-infiltrates-networks-via-qakbot-brute-ratel-and-coba.html)
- [SANS Brute Ratel October 2022](https://www.sans.org/blog/cracked-brute-ratel-c4-framework-proliferates-across-the-cybercriminal-underground/)
