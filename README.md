<div align="center">

# Yousef Salem's Journey

### A Living DevOps Learning Archive

![Status](https://img.shields.io/badge/status-actively%20growing-FF8C28?style=flat-square)
![Focus](https://img.shields.io/badge/focus-DevOps%20%7C%20Linux%20%7C%20Cloud-F5CD49?style=flat-square)
![Type](https://img.shields.io/badge/type-learning%20archive-2B2D31?style=flat-square)

[![YouTube](https://img.shields.io/badge/YouTube-@yousef--salem-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/@yousef-salem)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Yousef%20Salem-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/yousef-salem-1a5757401)
[![GitHub](https://img.shields.io/badge/GitHub-yousefsalemW-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/yousefsalemW)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-FF8C28?style=for-the-badge&logo=vercel&logoColor=white)](https://portfolio-phi-beige-14.vercel.app/)

</div>

---

## Now

- **DevOps Engineer**, Cairo, Egypt.
- Completed the **Senior Academy DevOps Engineer Program** (Jun – Aug 2026, 360 hours): DevOps Engineer, OpenShift Platform Engineer (DO180, DO280) and AWS Cloud Solution Architect Associate tracks, plus a DevOps workshop. Five of the projects below were built in this program.
- Running a **YouTube channel** that explains DevOps in Arabic with English subtitles: [Mindset](https://youtu.be/gh6DgBEe7V0) and [Why DevOps](https://youtu.be/YvC4GUExgY8) are out, more on the way.
- Still adding notes to this archive as I go deeper into each topic.

---

## Introduction

This repository is my learning archive. Not a course, not a portfolio, and not a folder of leftover notes — it is the written record of how I am learning DevOps, one topic at a time, and what I actually understood along the way.

I created it because reading is not the same as knowing, and knowing is not the same as being able to explain. Every time I study a subject, break something in a lab, hit an error I did not expect, or finally understand why a tool behaves the way it does, I write it down here. The act of documenting is what turns scattered reading into knowledge I can come back to six months later and still trust.

Inside, you will find structured study material and notes across DevOps fundamentals, Linux administration, NGINX, Docker, Kubernetes, Helm, Ansible, AWS, OpenShift, plus the tools and concepts I met through real project work — Vault, Velero, HAProxy, SonarQube, Trivy, observability, Kubernetes networking, and AWS services. Alongside the study material, the archive points to the six projects where that material was actually applied.

The journey is still in progress, and it is meant to stay that way. New technologies, new concepts, new mistakes, and deeper passes over topics I have already touched will keep being added. This archive is intentionally never finished.

---

## Learning Philosophy

```text
Learn  →  Understand  →  Practice  →  Build  →  Document  →  Share  →  Keep Learning
```

| Stage | What it means here |
| :-- | :-- |
| **Learn** | Read the book, the docs, the course material. Cover the topic properly, not partially. |
| **Understand** | Rebuild the idea in my own words. If I cannot explain it simply, I have not understood it. |
| **Practice** | Run it. Break it. Read the error. Fix it. Labs and clusters over screenshots. |
| **Build** | Use the tool inside something real, where the trade-offs actually show up. |
| **Document** | Write it into this repository, in a form my future self can reuse. |
| **Share** | Keep it public, so the notes are useful to someone other than me. |
| **Keep Learning** | Return to the topic later, deeper, and correct what I got wrong. |

This repository is the **Document** and **Share** part of that cycle — which is why it grows every time the earlier stages happen. `Projects/` is where the **Build** stage becomes visible.

---

## The Journey at a Glance

Three study folders, and one folder where that study turns into real projects. Click a project name under the picture to open its repository.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/journey-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/journey-light.png">
  <img src="docs/journey-light.png" alt="The four folders of this repository (DevOps-Learning, Linux, OpenShift, Projects) and the six projects under Projects" width="100%">
</picture>

<p align="center">
  <a href="https://github.com/yousefsalemW/DEVSECOPS-PLATFORM-EKS"><b>DevSecOps on EKS</b></a> ·
  <a href="https://github.com/yousefsalemW/Vprofile-Secured-Orchestrator"><b>HA Kubernetes</b></a> ·
  <a href="https://github.com/yousefsalemW/Vprofile-terraform-on-aws-"><b>AWS · Terraform</b></a> ·
  <a href="https://github.com/yousefsalemW/containerization-with-Ansible"><b>Ansible</b></a> ·
  <a href="https://github.com/yousefsalemW/vprofile-Dockerised"><b>Hardened Image</b></a> ·
  <a href="#6-magistrala-iot-platform-volunteer"><b>Magistrala</b></a>
</p>

---

## Repository Map

The repository has four top-level areas: `DevOps-Learning/`, `Linux/`, `OpenShift/`, and `Projects/`.

### `DevOps-Learning/1-DevOps/` — The main learning path

The primary, ordered progression I am working through. It starts with what DevOps actually is, then moves into Linux administration as the foundation, then upward through the stack: NGINX as the web and proxy layer, Docker for containers, Kubernetes for orchestration, Helm for packaging Kubernetes workloads, Ansible for configuration management and automation, and AWS for cloud infrastructure.

The numbering is deliberate. Each folder assumes the ones before it, and the Linux section is subdivided the way the material is actually taught — files and directories, users and groups, privileges and permissions, process and software management, networking, SSH, and shell scripting.

### `DevOps-Learning/2-DevOps-Tools-and-Concepts/` — Tools and concepts from practice

This is a deliberate second track, not an overflow folder. Real work does not follow a syllabus: a project needs secret management, a cluster needs backups, a pipeline needs a quality gate and an image scan, a load balancer misbehaves, or a concept turns out to be deeper than the course covered.

Everything here came from that direction — encountered in practice, then studied properly and written up:

- **Vault** — secret management
- **Velero** — cluster backup and restore
- **HAProxy** — load balancing and high availability
- **SonarQube & Trivy** — code quality and vulnerability scanning
- **Observability** — monitoring and visibility into running systems
- **Kubernetes Concepts** — container types, pod types, Ingress, network policies, and Kubeadm compared to EKS
- **AWS Concepts** — DynamoDB state locking, RDS and EBS

The split between this section and `1-DevOps/` is intentional and worth preserving: one is the curriculum, the other is the field notes.

### `Linux/` — Dedicated Linux administration path

A separate, deeper Linux track following two administration books end to end. Linux appears in the main DevOps path as a foundation; here it is the subject itself, studied in its own right, because most DevOps problems turn out to be Linux problems.

### `OpenShift/` — Dedicated OpenShift path

A self-contained platform track covering OpenShift from introduction and installation through authentication and authorization, user creation, permissions and roles, CLI and web console usage, routes, limit ranges, and project templates.

### `Projects/` — Where the learning gets applied

The study folders answer "what does this tool do." This one answers "what happens when you actually use it." Each folder points to the project's own repository, where the code, the infrastructure, and the write-ups live. See [Projects](#projects) below for all six.

---

## Projects

Five of these were built in the **Senior Academy DevOps Engineer Program** (Jun – Aug 2026). The sixth, Magistrala, was volunteer work. Each one links to its own repository with the full code and write-ups.

| # | Project | When | Stack |
| :-- | :-- | :-- | :-- |
| 1 | [DevSecOps Platform on Amazon EKS](https://github.com/yousefsalemW/DEVSECOPS-PLATFORM-EKS) | Jul – Aug 2026 | Terraform · EKS · Helm · Jenkins · SonarQube · Trivy · Vault · Velero |
| 2 | [Self-Managed HA Kubernetes Cluster](https://github.com/yousefsalemW/Vprofile-Secured-Orchestrator) | Jul 2026 | kubeadm · CRI-O · Calico · HAProxy · RHEL 9 |
| 3 | [AWS Infrastructure with Terraform](https://github.com/yousefsalemW/Vprofile-terraform-on-aws-) | Jun 2026 | Terraform · VPC · EC2 · ALB · RDS · ElastiCache · Amazon MQ · Route 53 |
| 4 | [Configuration Management with Ansible](https://github.com/yousefsalemW/containerization-with-Ansible) | Jul – Aug 2026 | Ansible · Jenkins · Docker · Rocky Linux · Ubuntu |
| 5 | [Hardened Container Image](https://github.com/yousefsalemW/vprofile-Dockerised) | Jul – Aug 2026 | Docker · multi-stage builds · Docker Compose |
| 6 | Magistrala IoT Platform (volunteer) | Jan – Mar 2026 | Docker · Nginx · FastAPI · OpenAI Whisper |

### 1. DevSecOps Platform on Amazon EKS

**Repository:** [yousefsalemW/DEVSECOPS-PLATFORM-EKS](https://github.com/yousefsalemW/DEVSECOPS-PLATFORM-EKS) · *Senior Academy DevOps Engineer Program, Jul – Aug 2026*

The VProfile multi-tier Java application (Tomcat, MySQL, Memcached, RabbitMQ, NGINX) taken from source to a running deployment on Amazon EKS, with the infrastructure, the pipeline, and the platform layer all treated as part of the work rather than afterthoughts.

What the project covers:

| Layer | What was built |
| :-- | :-- |
| **Infrastructure** | Terraform-provisioned VPC and EKS cluster, private API endpoint, KMS-encrypted secrets, IRSA instead of static credentials, remote state in versioned S3 |
| **CI** | Jenkins pipeline — Maven build, SonarQube quality gate polled through the API, Trivy image scanning, immutable ECR repositories tagged `<git-sha>-<build-number>` |
| **CD** | Helm-based deploy stage with rendered-manifest archiving, rollout verification, and a smoke test against the load balancer |
| **Application platform** | Helm chart for all five services, AWS Load Balancer Controller, pod security contexts, PodDisruptionBudgets, NetworkPolicies with default-deny in both directions |
| **Platform add-ons** | kube-prometheus-stack for monitoring, Velero for backup and restore, Vault with KMS auto-unseal, each installed into its own namespace |

Most of what sits in `2-DevOps-Tools-and-Concepts/` traces directly back to this project — Vault, Velero, SonarQube, Trivy, observability, network policies, and the Kubeadm-versus-EKS comparison were all studied because the project needed them.

The environment is currently torn down to stop cloud spend. Everything is reproducible from the Terraform and the bootstrap scripts in the project repository, and the write-ups there record the problems hit along the way, including the ones that took the longest to understand.

### 2. Self-Managed High-Availability Kubernetes Cluster

**Repository:** [yousefsalemW/Vprofile-Secured-Orchestrator](https://github.com/yousefsalemW/Vprofile-Secured-Orchestrator) · *Senior Academy DevOps Engineer Program, Jul 2026*

- Bootstrapped a six-node cluster (three control-plane, three workers) on RHEL 9 with kubeadm, CRI-O and Calico from a single role-branching Bash script, with no managed control plane.
- The control plane survives a node loss because it is initialised against an HAProxy TCP endpoint on port 6443 in mTLS pass-through mode, not a single node address.
- The same load balancer serves application traffic against a health-checked NodePort.

### 3. AWS Infrastructure with Terraform

**Repository:** [yousefsalemW/Vprofile-terraform-on-aws-](https://github.com/yousefsalemW/Vprofile-terraform-on-aws-) · *Senior Academy DevOps Engineer Program, Jun 2026*

- A two-availability-zone AWS environment built from first principles: 31 resource declarations across 21 single-concern Terraform files.
- RDS MySQL Multi-AZ with encrypted storage, ElastiCache and Amazon MQ in private subnets behind an Application Load Balancer, a Route 53 private hosted zone, and a bastion as the single administrative entry point.
- Six security groups chained by group reference rather than CIDR, so access stays correct when addresses change.

### 4. Configuration Management with Ansible

**Repository:** [yousefsalemW/containerization-with-Ansible](https://github.com/yousefsalemW/containerization-with-Ansible) · *Senior Academy DevOps Engineer Program, Jul – Aug 2026*

- Ansible roles that dispatch on operating-system family to install Docker CE across a mixed Rocky Linux and Ubuntu fleet.
- Driven from a Jenkins pipeline with an explicit post-deployment verification stage.

### 5. Hardened Container Image

**Repository:** [yousefsalemW/vprofile-Dockerised](https://github.com/yousefsalemW/vprofile-Dockerised) · *Senior Academy DevOps Engineer Program, Jul – Aug 2026*

- A multi-stage build with a JRE rather than JDK runtime, to shrink the attack surface.
- A dedicated non-login system user and removal of default servlets.
- Write permissions scoped only to the directories the runtime needs.

### 6. Magistrala IoT Platform (volunteer)

*Volunteer technical contribution, Jan – Mar 2026, alongside Dr. Mohamed Abdelkarim, Embedded Systems Engineer, Cairo University. No public repository.*

- Diagnosed and resolved a platform outage by tracing it through Docker networking, Nginx routing and database configuration, restoring availability without rebuilding the infrastructure.
- Designed and deployed a containerised speech-to-text microservice on OpenAI Whisper and FastAPI for IoT device integration.

---

## Repository Structure

```text
Yousef-Salem-Journey/
├── DevOps-Learning/
│   ├── 1-DevOps/
│   │   ├── 1-Intro-DevOps/
│   │   │   └── DevOps_Intro.pdf
│   │   ├── 2-Book-Linux-Admi-1/
│   │   │   ├── 1-Basics&Managing-Files&Directory&Users&Groups&User&Help/
│   │   │   ├── 2-Privilege&Permission&Management-Process-S.W/
│   │   │   ├── 3-Network/
│   │   │   ├── 4-ssh/
│   │   │   └── 5-Scripts/
│   │   ├── 3-NGINX/
│   │   ├── 4-Book-Docker/
│   │   ├── 5-k8s/
│   │   ├── 6-Helm/
│   │   ├── 7-Ansible/
│   │   └── 8-cloud_AWS/
│   │
│   └── 2-DevOps-Tools-and-Concepts/
│       ├── AWS-Concepts/
│       │   ├── DynamoDB-Locking/
│       │   └── RDS+EBS/
│       ├── HAProxy/
│       ├── Kubernetes-Concepts/
│       │   ├── Container-Types/
│       │   ├── Ingress/
│       │   ├── Kubeadm-vs-EKS/
│       │   ├── Network-Policy/
│       │   └── Pod-Types/
│       ├── Observability/
│       ├── SonarQube&Trivy/
│       ├── Vault/
│       └── Velero/
│
├── Linux/
│   ├── 1-Book-Linux-Admi-1/
│   └── 2-Book-Linux-Admin-2/
│
├── OpenShift/
│   ├── 1-Intro-OpenShift.pdf
│   ├── 2-OpenShift-authentication&authorization.pdf
│   ├── 3-OpenShift-Install.pdf
│   ├── 4-OpenShift-Permission&Role.pdf
│   ├── 5-OpenShift-Create-Users.pdf
│   ├── 6-OpenShift-CLI-&-GUI.pdf
│   ├── 7-OpneShift-Rout.pdf
│   ├── 8-OpenShift-Limit_Range.pdf
│   └── 9-OpenShift-Project_Template.pdf
│
├── Projects/
│   ├── Vprofile-DEVSECOPS-PLATFORM-EKS/
│   ├── HA-Kubernetes-kubeadm/
│   ├── AWS-Infrastructure-Terraform/
│   ├── Ansible-Configuration-Management/
│   ├── Hardened-Container-Image/
│   └── Magistrala-IoT-Volunteer/
│
└── docs/
    ├── journey-dark.png
    ├── journey-light.png
    └── gen_journey.py
```

New folders and files are added as the journey continues, so this tree is a snapshot rather than a final layout.

---

## Topics & Technologies

Listed with an honest description of how far each one has been taken. Nothing here is a claim of mastery. All paths are relative to the repository root.

### Operating Systems & Web Layer

| Technology | Where | Level of engagement |
| :-- | :-- | :-- |
| **Linux** | `Linux/` · `DevOps-Learning/1-DevOps/2-Book-Linux-Admi-1/` | Studied across two administration books and documented: files and directories, users and groups, permissions and privileges, process and software management, networking, SSH, shell scripting |
| **NGINX** | `DevOps-Learning/1-DevOps/3-NGINX/` | Studied and documented as web server and reverse proxy |
| **HAProxy** | `DevOps-Learning/2-DevOps-Tools-and-Concepts/HAProxy/` | Worked with for load balancing and high availability, then documented |

### Containers & Orchestration

| Technology | Where | Level of engagement |
| :-- | :-- | :-- |
| **Docker** | `DevOps-Learning/1-DevOps/4-Book-Docker/` | Studied and practiced through a full book |
| **Kubernetes** | `DevOps-Learning/1-DevOps/5-k8s/` | Studied and practiced as the core orchestration platform |
| **Helm** | `DevOps-Learning/1-DevOps/6-Helm/` | Practiced for packaging and deploying Kubernetes workloads |
| **Container types** | `DevOps-Learning/2-DevOps-Tools-and-Concepts/Kubernetes-Concepts/Container-Types/` | Explored and documented |
| **Pod types** | `DevOps-Learning/2-DevOps-Tools-and-Concepts/Kubernetes-Concepts/Pod-Types/` | Explored and documented |
| **Ingress** | `DevOps-Learning/2-DevOps-Tools-and-Concepts/Kubernetes-Concepts/Ingress/` | Studied and documented |
| **Network Policies** | `DevOps-Learning/2-DevOps-Tools-and-Concepts/Kubernetes-Concepts/Network-Policy/` | Studied and documented |
| **Kubeadm vs EKS** | `DevOps-Learning/2-DevOps-Tools-and-Concepts/Kubernetes-Concepts/Kubeadm-vs-EKS/` | Compared self-managed and managed clusters, documented |
| **OpenShift** | `OpenShift/` | Studied as a dedicated path: install, authentication and authorization, users, roles and permissions, CLI and GUI, routes, limit ranges, project templates |

### Cloud & Infrastructure

| Technology | Where | Level of engagement |
| :-- | :-- | :-- |
| **AWS** | `DevOps-Learning/1-DevOps/8-cloud_AWS/` · `DevOps-Learning/2-DevOps-Tools-and-Concepts/AWS-Concepts/` | Studied and practiced across the cloud path and concept-level notes |
| **RDS** | `DevOps-Learning/2-DevOps-Tools-and-Concepts/AWS-Concepts/RDS+EBS/` | Explored and documented |
| **EBS** | `DevOps-Learning/2-DevOps-Tools-and-Concepts/AWS-Concepts/RDS+EBS/` | Explored and documented |
| **DynamoDB (state locking)** | `DevOps-Learning/2-DevOps-Tools-and-Concepts/AWS-Concepts/DynamoDB-Locking/` | Studied in the context of infrastructure state locking |

### Automation, Security, Quality & Operations

| Technology | Where | Level of engagement |
| :-- | :-- | :-- |
| **Ansible** | `DevOps-Learning/1-DevOps/7-Ansible/` | Studied and practiced for configuration management and automation |
| **Vault** | `DevOps-Learning/2-DevOps-Tools-and-Concepts/Vault/` | Worked with for secret management, then documented |
| **SonarQube** | `DevOps-Learning/2-DevOps-Tools-and-Concepts/SonarQube&Trivy/` | Worked with for code quality analysis |
| **Trivy** | `DevOps-Learning/2-DevOps-Tools-and-Concepts/SonarQube&Trivy/` | Worked with for vulnerability and image scanning |
| **Velero** | `DevOps-Learning/2-DevOps-Tools-and-Concepts/Velero/` | Explored for cluster backup and restore |
| **Observability** | `DevOps-Learning/2-DevOps-Tools-and-Concepts/Observability/` | Studied and documented: monitoring and system visibility |
| **DevOps fundamentals** | `DevOps-Learning/1-DevOps/1-Intro-DevOps/` | Studied as the entry point to everything above |

### Applied in Projects

| Technology | Where | Level of engagement |
| :-- | :-- | :-- |
| **Terraform** | Projects 1 and 3 | Provisioned a VPC, a private EKS cluster, IAM/IRSA roles, and a two-AZ AWS environment with RDS, ElastiCache, Amazon MQ and Route 53 |
| **Amazon EKS** | Project 1 | Built and operated a private-endpoint cluster with IRSA and KMS-encrypted secrets |
| **kubeadm, CRI-O, Calico** | Project 2 | Bootstrapped a six-node self-managed HA cluster on RHEL 9 |
| **HAProxy** | Project 2 | TCP load balancer in front of the API servers (mTLS pass-through) and the application NodePort |
| **Jenkins** | Projects 1 and 4 | Multi-stage CI/CD: build, quality gate, scan, push, deploy, verify; and an Ansible-driven deployment pipeline |
| **Ansible** | Project 4 | Roles that dispatch on OS family across Rocky Linux and Ubuntu |
| **Docker** | Projects 1, 4, 5 and 6 | Multi-stage, hardened images; containerised services |
| **Amazon ECR** | Project 1 | Immutable private registry with git-SHA based tagging |
| **Vault, Velero, Prometheus, Grafana** | Project 1 | Installed and run as platform add-ons on EKS |

---

## Why This Repository Exists

- **Personal knowledge archive** — one place where everything I have learned actually lives, instead of being spread across local folders and closed browser tabs.
- **Learning documentation** — writing a topic down is the step that proves whether I understood it.
- **Revision and reference** — material I can return to quickly when a topic comes back months later, in an interview or on a real system.
- **A practical learning record** — notes shaped by labs, errors, and project work, not only by reading.
- **A link between study and practice** — `Projects/` shows where the notes stopped being theory.
- **Knowledge sharing** — public on purpose. If a note saves someone else an hour of confusion, it has done more work than it did for me.
- **Long-term progress tracking** — the commit history is an honest timeline of what I studied and when.

---

## Continuous Growth

This archive has no finish line, and that is the design.

Every new technology I pick up, every project that pushes me into unfamiliar territory, every problem I have to debug properly, and every second pass over a topic I only half understood the first time will be added here. Existing notes get corrected when I learn I was wrong. Sections get deeper rather than being declared done, and `Projects/` grows as the study folders turn into things that actually run.

Which is exactly why it is called **Yousef Salem's Journey** and not "Yousef Salem's DevOps Course." A course ends. A journey has a next step, and the next step is always being worked on.

---

## Connect

**Yousef Salem** — *DevOps Engineer*

Building hands-on DevOps experience through real projects, real clusters, and real failures, documenting all of it here, and explaining it on YouTube.

**Work**

[![YouTube](https://img.shields.io/badge/YouTube-@yousef--salem-FF0000?style=flat-square&logo=youtube&logoColor=white)](https://www.youtube.com/@yousef-salem)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Yousef%20Salem-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/yousef-salem-1a5757401)
[![GitHub](https://img.shields.io/badge/GitHub-yousefsalemW-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/yousefsalemW)
[![Portfolio](https://img.shields.io/badge/Portfolio-portfolio--phi--beige--14.vercel.app-FF8C28?style=flat-square&logo=vercel&logoColor=white)](https://portfolio-phi-beige-14.vercel.app/)
[![Docker Hub](https://img.shields.io/badge/Docker%20Hub-alnaqib-2496ED?style=flat-square&logo=docker&logoColor=white)](https://hub.docker.com/u/alnaqib)

**Social**

[![Instagram](https://img.shields.io/badge/Instagram-@yousef__salem777-E4405F?style=flat-square&logo=instagram&logoColor=white)](https://www.instagram.com/yousef_salem777)
[![TikTok](https://img.shields.io/badge/TikTok-@yousef__salem777-000000?style=flat-square&logo=tiktok&logoColor=white)](https://www.tiktok.com/@yousef_salem777)
[![X](https://img.shields.io/badge/X-@Yousef__Salem777-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/Yousef_Salem777)
[![Facebook](https://img.shields.io/badge/Facebook-Yousef%20Salem-1877F2?style=flat-square&logo=facebook&logoColor=white)](https://www.facebook.com/profile.php?id=61596587133583)

---

<div align="center">

> **The point was never to reach the end of the journey.**
> **It is to keep learning, building, documenting, and moving forward.**

</div>
