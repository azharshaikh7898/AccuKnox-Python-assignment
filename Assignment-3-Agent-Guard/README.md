# Assignment 3 – Agent-Guard

**Candidate:** Mohd Azhar Shaikh  
**Role:** AI Security Engineer

## Project Overview

**Agent-Guard** is a security-focused project designed to demonstrate
security controls for AI agent workflows.

The project explores multiple security layers, including agent execution,
policy enforcement, data loss prevention (DLP), prompt injection detection,
and security evaluation.

**GitHub Repository:** [[PASTE AGENT-GUARD REPOSITORY LINK HERE](https://github.com/azharshaikh7898/Agent-Guard)]

## 1. Breadth Over Depth

The project contains approximately 400 lines of Python across several
components, along with Kubernetes and KubeArmor configuration.

The main components include:

- Agent implementation.
- Policy engine.
- Data Loss Prevention (DLP).
- Prompt injection detection.
- Evaluation harness.
- Kubernetes deployment configuration.
- KubeArmor security integration.

The primary challenge is integrating these components into a coordinated
security workflow rather than implementing isolated functions.

## 2. Hardest Implementation Areas

### Path Normalization and Directory Traversal Prevention

Implemented path normalization to identify potentially unsafe file paths
and prevent directory traversal attempts such as `../`.

### Secret Detection

Implemented regex-based and entropy-based detection techniques to identify
potentially sensitive information and exposed secrets.

### Kernel-Level Security Enforcement

Integrated KubeArmor with BPF-LSM-based enforcement to apply security
restrictions at the kernel level.

The KubeArmor enforcement primarily involved configuration and integration
rather than custom kernel or eBPF development.

## 3. What Is Not Complex

The project has some limitations:

- No database integration.
- No real LLM API integration.
- No embedding generation or vector database.
- No custom eBPF development.
- No large-scale distributed processing.
- No advanced concurrency implementation.

These limitations are acknowledged as areas for future improvement.

## 4. Technologies and Tools

- Python
- Kubernetes
- KubeArmor
- BPF-LSM
- Regular Expressions
- Entropy-based detection
- Security policy enforcement

## 5. Complexity Assessment

I consider Agent-Guard a solid new-graduate-level security engineering
project.

Its main value is the integration of multiple security concepts into
one workflow. The project demonstrates practical exposure to AI security,
data protection, policy enforcement, and container security.

It is not intended to be presented as an advanced production-grade
security platform.

## Conclusion

Agent-Guard demonstrates my understanding of security controls for
AI-related workflows, including path validation, secret detection,
policy enforcement, and container security integration.

