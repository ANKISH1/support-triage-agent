# 🧠 Support Triage Agent

A terminal-based AI agent that processes and responds to support tickets across multiple domains — HackerRank, Claude, and Visa.

This project was built as part of the HackerRank Orchestrate Hackathon.

---

## 🚀 Problem Statement

Support tickets often vary in complexity — from simple FAQs to sensitive issues like payments, account access, or fraud.

The goal of this project is to:
- classify incoming support tickets
- determine whether to reply or escalate
- retrieve relevant documentation
- generate grounded, safe responses

---

## 🏗️ Architecture

The system follows a modular pipeline:

1. **Preprocessing**
   - Cleans and normalizes input text

2. **Classification**
   - `request_type`: bug / product_issue / feature_request / invalid
   - `product_area`: domain-specific categorization

3. **Decision Engine**
   - Determines whether the issue should be:
     - `replied`
     - `escalated`

4. **Retrieval System**
   - Searches support corpus using:
     - keyword matching
     - phrase matching
     - topic alignment

5. **Response Generation**
   - Returns a concise, grounded response from documentation

---

## 🔍 Retrieval Strategy

Instead of using embeddings or vector databases, this project uses a **deterministic retrieval approach**:

- stopword removal
- keyword overlap scoring
- phrase-based matching
- topic-based filtering

### Why?

- avoids hallucination
- ensures reproducibility
- keeps system explainable

---

## ⚠️ Escalation Logic

The system escalates tickets when:

- human intervention is required
- sensitive actions are requested (refunds, permissions, access control)
- system-wide failures are detected
- no reliable documentation is found

---

## 🛠️ Tech Stack

- Python
- File-based corpus (no external APIs)
- Regex + rule-based NLP

---

## ▶️ How to Run

```bash
cd code
python main.py