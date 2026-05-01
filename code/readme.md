# Support Triage Agent

## Overview

This project implements a terminal-based support triage agent that processes support tickets across HackerRank, Claude, and Visa ecosystems.

## Pipeline

1. Preprocess input text
2. Classify request type
3. Identify product area
4. Decide whether to reply or escalate
5. Retrieve relevant documentation
6. Generate grounded response

## Retrieval Strategy

A lightweight keyword-based retrieval system is used with:
- stopword removal
- phrase matching
- topic alignment

This ensures deterministic and explainable responses without hallucination.

## Escalation Logic

Tickets are escalated only in cases of system-wide failures or when no reliable response can be generated.

## How to Run

```bash
python main.py