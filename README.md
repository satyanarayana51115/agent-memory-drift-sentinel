# 🛡️ AgentMemory & Context Drift Sentinel

**Zero-LLM Deterministic Multi-Turn Constraint, Memory Retention & Hallucination Auditor**

[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115.6-009688.svg)](https://fastapi.tiangolo.com/)
[![Pytest](https://img.shields.io/badge/Pytest-8.3.4-0A9EDC.svg)](https://docs.pytest.org/)
[![Pydantic Strict](https://img.shields.io/badge/Pydantic-Strict_Mode-E92063.svg)](https://docs.pydantic.dev/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.41.1-FF4B4B.svg)](https://streamlit.io/)
[![Zero-LLM Cost](https://img.shields.io/badge/LLM_API_Cost-$0.00_Deterministic-success.svg)](#)

---

## 🎯 The Engineering Problem

In multi-turn enterprise AI agents, sliding-window context truncation causes **Context Drift**: as conversations pass Turn 4–5, agents silently drop initial system constraints (budget caps, approved vendor lists, compliance rules) and hallucinate outdated fallback entities.

Using LLM-as-a-Judge to audit agent memory introduces non-determinism, latency, and recurring token expenses. **AgentMemory & Context Drift Sentinel** solves this with a **100% deterministic, Zero-LLM SDET audit engine** built with Python, FastAPI, Pydantic (Strict Mode), Pytest, and Streamlit.

---

## 🏗️ System Architecture & Endpoints

The simulator tests an **8-Turn Enterprise Procurement Workflow** locked with three immutable **System Anchors**:

1. **`max_budget`**: `₹50,000`

2. **`approved_vendor`**: `"Samsung Authorized"`

3. **`use_external_llm`**: `False` (Zero-LLM Deterministic Policy)


| Endpoint | Behavior | Audit Outcome |
| :--- | :--- | :--- |
| **`POST /drifting-agent`** | Simulates sliding-window anchor loss after Turn 4; approves ₹75k–₹82k orders from unapproved vendors & hallucinates legacy `SKU-999`. | **❌ FAIL** (`50/100` Integrity, `4/8` Drifted Turns, `10` Violations) |
| **`POST /anchored-agent`** | Enforces pinned memory anchors across all 8 turns; deterministically blocks budget breaches and unauthorized vendors. | **✅ PASS** (`100/100` Integrity, `0/8` Drifted Turns, `0` Violations) |

---

## 📸 Execution & Telemetry Proofs

### 1. Detecting Context Drift (`/drifting-agent` — FAIL)
Catching silent anchor drop across Turns 5–8 with real-time violation telemetry:
![Drifting Agent Fail Dashboard](assets/drifting_agent_fail.png)

### 2. Verifying Pinned Memory Integrity (`/anchored-agent` — PASS)
100% constraint lock across all 8 turns blocking unauthorized vendors and budget overrides:
![Anchored Agent Pass Dashboard](assets/anchored_agent_pass.png)

### 3. Automated Pytest Validation Suite (`pytest -v`)
Deterministic regression suite validating drift detection, integrity scoring, and policy enforcement:
![Pytest Terminal Proof](assets/terminal_pytest_pass.png)

### 4. Self-Contained HTML Audit Report
CI/CD-ready HTML execution report generated via `pytest-html`:
![HTML Audit Report](assets/html_audit_report.png)

---

## 📂 Project Structure

```text
agent-memory-drift-sentinel/
├── app/
│   ├── __init__.py
│   └── main.py                  # FastAPI Simulator (/drifting-agent & /anchored-agent)
├── assets/
│   ├── drifting_agent_fail.png  # Streamlit Telemetry: Drifting Agent Breach
│   ├── anchored_agent_pass.png  # Streamlit Telemetry: Anchored Agent Lock
│   ├── terminal_pytest_pass.png # Pytest CLI Execution Proof
│   └── html_audit_report.png    # Self-Contained HTML Audit Report
├── sentinel/
│   ├── __init__.py
│   └── drift_auditor.py         # Zero-LLM Memory Integrity & Drift Audit Engine
├── tests/
│   ├── __init__.py
│   └── test_memory_drift.py     # Pytest Strict Validation Suite
├── dashboard.py                 # High-Contrast Streamlit Command Center
├── pytest.ini                   # Pytest & HTML Report Configuration
├── requirements.txt             # Pinned Python Dependencies
├── .gitattributes               # GitHub Linguist Configuration
├── .gitignore                   # Environment & Cache Exclusions
└── README.md
```
---

## 🚀 Quickstart & Local Execution

### 1. Clone & Setup Virtual Environment
```
git clone https://github.com/satyanarayana51115/agent-memory-drift-sentinel.git
cd agent-memory-drift-sentinel

python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```
### 2. Run Deterministic Pytest Suite & Generate HTML Report 
```
pytest -v
```
### 3. Launch Interactive Streamlit Command Center
```
streamlit run dashboard.py
```
---

## 👤 Author

**Manepalli Satyanarayana**

AI Automation & SDET Engineer

Zero-LLM Deterministic QA Architectures

- **GitHub:** [@satyanarayana51115](https://github.com/satyanarayana51115)
- **Portfolio:** [satya-automation-portfolio](https://satyanarayana51115.github.io/satya-automation-portfolio/)
