---
title: "Command Execution"
mitre_id: "DC0064"
type: "data-component"
stix_id: "x-mitre-data-component--685f917a-e95e-4ba0-ade1-c7d354dae6e0"
created: "2021-10-20T15:05:19.273Z"
modified: "2026-04-24T19:47:16.123Z"
version: "2.1"
domains:
  - "ics-attack"
  - "mobile-attack"
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0064"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0064"
    url: "https://attack.mitre.org/datacomponents/DC0064"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Command Execution involves monitoring and capturing the execution of textual commands (including shell commands, cmdlets, and scripts) within an operating system or application. These commands may include arguments or parameters and are typically executed through interpreters such as `cmd.exe`, `bash`, `zsh`, `PowerShell`, or programmatic execution. Examples: 

- Windows Command Prompt
    - dir – Lists directory contents.
    - net user – Queries or manipulates user accounts.
    - tasklist – Lists running processes.
- PowerShell
    - Get-Process – Retrieves processes running on a system.
    - Set-ExecutionPolicy – Changes PowerShell script execution policies.
    - Invoke-WebRequest – Downloads remote resources.
- Linux Shell
    - ls – Lists files in a directory.
    - cat /etc/passwd – Reads the user accounts file.
    - curl http://malicious-site.com – Retrieves content from a malicious URL.
- Container Environments
    - docker exec – Executes a command inside a running container.
    - kubectl exec – Runs commands in Kubernetes pods.
- macOS Terminal
    - open – Opens files or URLs.
    - dscl . -list /Users – Lists all users on the system.
    - osascript -e – Executes AppleScript commands.

- [[ws/mitre/data-components/DC0064-command-execution-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
