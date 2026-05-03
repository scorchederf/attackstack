---
title: "Cloud Infrastructure Discovery"
mitre_id: "T1580"
type: "technique"
stix_id: "attack-pattern--57a3d31a-d04f-4663-b2da-7df8ec3f8c9d"
created: "2020-08-20T17:51:25.671Z"
modified: "2025-10-24T17:48:49.479Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors:
  - "Regina Elwell"
  - "Praetorian"
  - "Isif Ibrahima, Mandiant"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1580"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1580"
    url: "https://attack.mitre.org/techniques/T1580"
  - source_name: "Expel IO Evil in AWS"
    url: "https://expel.io/blog/finding-evil-in-aws/"
  - source_name: "AWS Head Bucket"
    url: "https://docs.aws.amazon.com/AmazonS3/latest/API/API_HeadBucket.html"
  - source_name: "AWS Get Public Access Block"
    url: "https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetPublicAccessBlock.html"
  - source_name: "AWS Describe DB Instances"
    url: "https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DescribeDBInstances.html"
  - source_name: "Amazon Describe Instance"
    url: "https://docs.aws.amazon.com/cli/latest/reference/ssm/describe-instance-information.html"
  - source_name: "Amazon Describe Instances API"
    url: "https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeInstances.html"
  - source_name: "Google Compute Instances"
    url: "https://cloud.google.com/sdk/gcloud/reference/compute/instances/list"
  - source_name: "Mandiant M-Trends 2020"
    url: "https://www.mandiant.com/sites/default/files/2021-09/mtrends-2020.pdf"
  - source_name: "Microsoft AZ CLI"
    url: "https://docs.microsoft.com/en-us/cli/azure/ad/user?view=azure-cli-latest"
  - source_name: "Malwarebytes OSINT Leaky Buckets - Hioureas"
    url: "https://blog.malwarebytes.com/researchers-corner/2019/09/hacking-with-aws-incorporating-leaky-buckets-osint-workflow/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "IaaS"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0017"
  - "DC0075"
  - "DC0086"
tools:
  - "S1091"
  - "S9009"
---

An adversary may attempt to discover infrastructure and resources that are available within an infrastructure-as-a-service (IaaS) environment. This includes compute service resources such as instances, virtual machines, and snapshots as well as resources of other services including the storage and database services.

Cloud providers offer methods such as APIs and commands issued through CLIs to serve information about infrastructure. For example, AWS provides a `DescribeInstances` API within the Amazon EC2 API that can return information about one or more instances within an account, the `ListBuckets` API that returns a list of all buckets owned by the authenticated sender of the request, the `HeadBucket` API to determine a bucket’s existence along with access permissions of the request sender, or the `GetPublicAccessBlock` API to retrieve access block configuration for a bucket.([Amazon Describe Instance](https://docs.aws.amazon.com/cli/latest/reference/ssm/describe-instance-information.html))([Amazon Describe Instances API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeInstances.html))([AWS Get Public Access Block](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetPublicAccessBlock.html))([AWS Head Bucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_HeadBucket.html)) Similarly, GCP's Cloud SDK CLI provides the `gcloud compute instances list` command to list all Google Compute Engine instances in a project ([Google Compute Instances](https://cloud.google.com/sdk/gcloud/reference/compute/instances/list)), and Azure's CLI command `az vm list` lists details of virtual machines.([Microsoft AZ CLI](https://docs.microsoft.com/en-us/cli/azure/ad/user?view=azure-cli-latest)) In addition to API commands, adversaries can utilize open source tools to discover cloud storage infrastructure through [[kb/mitre/techniques/T1595.003-wordlist-scanning|Wordlist Scanning]].([Malwarebytes OSINT Leaky Buckets - Hioureas](https://blog.malwarebytes.com/researchers-corner/2019/09/hacking-with-aws-incorporating-leaky-buckets-osint-workflow/))

An adversary may enumerate resources using a compromised user's access keys to determine which are available to that user.([Expel IO Evil in AWS](https://expel.io/blog/finding-evil-in-aws/)) The discovery of these available resources may help adversaries determine their next steps in the Cloud environment, such as establishing Persistence.([Mandiant M-Trends 2020](https://www.mandiant.com/sites/default/files/2021-09/mtrends-2020.pdf))An adversary may also use this information to change the configuration to make the bucket publicly accessible, allowing data to be accessed without authentication. Adversaries have also may use infrastructure discovery APIs such as `DescribeDBInstances` to determine size, owner, permissions, and network ACLs of database resources. ([AWS Describe DB Instances](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DescribeDBInstances.html)) Adversaries can use this information to determine the potential value of databases and discover the requirements to access them. Unlike in [[kb/mitre/techniques/T1526-cloud-service-discovery|Cloud Service Discovery]], this technique focuses on the discovery of components of the provided services rather than the services themselves.

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1580-cloud-infrastructure-discovery|T1580 Cloud Infrastructure Discovery]]

- [[ws/mitre/techniques/T1580-cloud-infrastructure-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/trufflehog_s9009|TruffleHog (S9009)]]

## Detection

- [DET0169 Detection Strategy for Cloud Infrastructure Discovery](https://attack.mitre.org/detectionstrategies/DET0169)

## Data Components

- [[kb/mitre/data-components/DC0017-cloud-storage-enumeration|DC0017 Cloud Storage Enumeration]]
- [[kb/mitre/data-components/DC0075-instance-enumeration|DC0075 Instance Enumeration]]
- [[kb/mitre/data-components/DC0086-instance-metadata|DC0086 Instance Metadata]]

## References

- [Expel IO Evil in AWS](https://expel.io/blog/finding-evil-in-aws/)
- [AWS Head Bucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_HeadBucket.html)
- [AWS Get Public Access Block](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetPublicAccessBlock.html)
- [AWS Describe DB Instances](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_DescribeDBInstances.html)
- [Amazon Describe Instance](https://docs.aws.amazon.com/cli/latest/reference/ssm/describe-instance-information.html)
- [Amazon Describe Instances API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeInstances.html)
- [Google Compute Instances](https://cloud.google.com/sdk/gcloud/reference/compute/instances/list)
- [Mandiant M-Trends 2020](https://www.mandiant.com/sites/default/files/2021-09/mtrends-2020.pdf)
- [Microsoft AZ CLI](https://docs.microsoft.com/en-us/cli/azure/ad/user?view=azure-cli-latest)
- [Malwarebytes OSINT Leaky Buckets - Hioureas](https://blog.malwarebytes.com/researchers-corner/2019/09/hacking-with-aws-incorporating-leaky-buckets-osint-workflow/)
