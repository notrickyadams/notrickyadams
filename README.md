# `lojan` — build #2028 ▶ running
 
```text
▶ Pipeline: build-lojan                                   Branch: main
 
  ✔ checkout    Computer Engineering @ AASTMT
  ✔ build       Python · TypeScript · C++ · Bash
  ✔ test        🥇 Replit Hackathon 2026 (PharmaMRP)
  ✔ scan        secrets in vault, never in git
  ✔ package     docker build -t lojan:latest .
  ⏳ deploy      production ETA: Jun 2028
```
 
---
 
### `$ kubectl get pods -n lojan`
 
```text
NAME                        READY   STATUS      NOTES
driverless-localization     1/1     Running     Formula Student: where is the car?
ai-research                 1/1     Running     Intelligent Systems Labs
devops-mentorship           1/1     Running     Deloitte NextStep, 1:1 with the pros
aks-cluster-ibm             0/1     Completed   shipped, handed over, still proud
easmun                      0/1     Completed   150+ attendees, zero rollbacks
```
 
---
 
### `Dockerfile`
 
```dockerfile
FROM curiosity:latest
 
LABEL maintainer="lojanessamfarouk@gmail.com"
LABEL certified="Microsoft Azure Fundamentals (AZ-900)"
 
ENV CLOUD=azure \
    ORCHESTRATOR=kubernetes \
    CI_CD=azure-devops \
    MOOD=automate-everything
 
RUN learn --by=breaking-things --where=staging --never=prod
RUN automate --if="I did it twice"
 
COPY ./hackathon-trophy /home/lojan/shelf/
 
EXPOSE 443
HEALTHCHECK CMD coffee --level=sufficient || brew --more
 
CMD ["ship", "--secure", "--automated", "--with-docs"]
```
 
---
 
### 🔁 how I like to ship
 
```mermaid
flowchart LR
    A[💡 idea] --> B[🌱 git push]
    B --> C[🔧 CI build + tests]
    C --> D[🔐 secrets + security checks]
    D --> E[☸️ deploy to AKS]
    E --> F[👀 monitor]
    F -.->|learn| A
```
 
---
 
### 📜 SLOs I hold myself to
 
| Objective | Target |
|---|---|
| Secrets committed to git | **0** |
| Manual steps I'll tolerate twice | **1** |
| Things deployed on Friday | **0** (usually) |
| Curiosity uptime | **99.99%** |
 
---
 
### 🧰 toolbox
 
![Azure](https://img.shields.io/badge/-Azure-black?style=flat-square&logo=microsoftazure&logoColor=white)
![Azure DevOps](https://img.shields.io/badge/-Azure_DevOps-black?style=flat-square&logo=azuredevops&logoColor=white)
![Kubernetes](https://img.shields.io/badge/-Kubernetes-black?style=flat-square&logo=kubernetes&logoColor=white)
![Docker](https://img.shields.io/badge/-Docker-black?style=flat-square&logo=docker&logoColor=white)
![Git](https://img.shields.io/badge/-Git-black?style=flat-square&logo=git&logoColor=white)
![Linux](https://img.shields.io/badge/-Linux-black?style=flat-square&logo=linux&logoColor=white)
![Bash](https://img.shields.io/badge/-Bash-black?style=flat-square&logo=gnubash&logoColor=white)
![PowerShell](https://img.shields.io/badge/-PowerShell-black?style=flat-square&logo=powershell&logoColor=white)
![Python](https://img.shields.io/badge/-Python-black?style=flat-square&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/-TypeScript-black?style=flat-square&logo=typescript&logoColor=white)
![Next.js](https://img.shields.io/badge/-Next.js-black?style=flat-square&logo=nextdotjs&logoColor=white)
 
---
 
### 📡 endpoints
 
```text
GET  /linkedin   → 200 OK
GET  /blog       → 200 OK
POST /email      → 202 Accepted (I reply fast)
```
 
[LinkedIn](https://www.linkedin.com/in/lojan-essam-farouk-8a244b207) · [Blog](https://medium.com/@lojanefarouk) · [Email](mailto:lojanessamfarouk@gmail.com)
 
