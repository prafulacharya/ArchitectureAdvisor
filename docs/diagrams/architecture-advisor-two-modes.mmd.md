# Architecture Advisor Agent: diagram sources (Mermaid)

Paste the block into any Mermaid renderer (Confluence, GitLab, GitHub, mermaid.live) to edit.

## 1. Two modes

```mermaid
flowchart LR
    U["Engineer<br/>(Teams bot or web chat)"]

    subgraph M1["Mode 1: Design (new projects)"]
        direction LR
        A1["1. Interview<br/>requirements, load, data volume,<br/>latency, budget, cloud, skills, compliance"]
        A2["2. Recommend<br/>2–3 options compared on cost,<br/>complexity, scalability, time to build"]
        A3["3. Deliver<br/>ADR · architecture diagram ·<br/>starter repo from Embitel templates ·<br/>risks and open questions"]
        A1 --> A2 --> A3
    end

    subgraph M2["Mode 2: Review & Scale (existing projects)"]
        direction LR
        B1["1. Describe<br/>general description via template:<br/>components, traffic, pain points"]
        B2["2. Assess<br/>review checklist: scalability, reliability,<br/>cost, security, observability, maintainability"]
        B3["3. Deliver<br/>prioritized fixes (quick wins first) ·<br/>target architecture · migration plan ·<br/>effort and impact per change"]
        B1 --> B2 --> B3
    end

    KB[("Embitel knowledge base<br/>reference architectures · decision guides ·<br/>templates & Terraform · review checklist ·<br/>anonymized lessons")]

    U --> A1
    U --> B1
    KB -.-> A2
    KB -.-> B2

    G["Boundary: Embitel-owned knowledge only.<br/>No client code, configs, diagrams or data."]

    classDef m1 fill:#EFF6FF,stroke:#1D4ED8,color:#1F2937
    classDef m2 fill:#F0FDFA,stroke:#0F766E,color:#1F2937
    classDef kb fill:#F3F4F6,stroke:#9CA3AF,color:#1F2937
    classDef guard fill:#FFFBEB,stroke:#B45309,color:#1F2937
    class A1,A2,A3 m1
    class B1,B2,B3 m2
    class KB kb
    class G guard
```
