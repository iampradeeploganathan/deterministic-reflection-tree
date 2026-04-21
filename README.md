# Daily Reflection Tree — Deterministic Reflection Agent

## Overview

This project implements a **deterministic end-of-day reflection agent**.
It guides an employee through a structured conversation using a **decision tree**—no LLM at runtime.

The system encodes psychological frameworks into a **navigable, auditable tree** that produces consistent insights from fixed user choices.

---

## Core Idea

> Turn abstract human behavior into a **structured, deterministic decision system**.

* No free text input
* No probabilistic outputs
* Same answers → same path → same reflection

All intelligence lives in the **tree design**.

---

## What It Covers

The reflection flow moves through three axes:

1. **Axis 1 — Locus (Agency vs Externalization)**
   How the user responds to situations

2. **Axis 2 — Orientation (Contribution vs Entitlement)**
   What the user focuses on giving vs receiving

3. **Axis 3 — Radius (Self vs Others)**
   How wide the user’s attention extends

Each axis:

* uses moment-based questions
* branches deterministically
* ends with non-judgmental reflections

---

## Project Structure

```
Reflection_agent/
│
├── app.py
├── data.json
│
├── tree/
│   └── reflection-tree.json
│
├── templates/
│   ├── index.html
│   └── dashboard.html
│
├── transcripts/
│   ├── persona-1-transcript.md
│   └── persona-2-transcript.md
│
├── write-up.md
└── README.md
```

---

## How It Works

### 1. Tree Execution

* The app loads `reflection-tree.json`
* Each node has:

  * `type` (question, decision, reflection, bridge, summary)
  * `options`
  * `next` mapping
  * optional `signal`

### 2. Deterministic Flow

* User selects an option
* System looks up next node
* Decision nodes route automatically (no user input)

### 3. State Tracking

* Signals (e.g., `axis1:internal`) are accumulated
* Used to compute final summary

### 4. Summary

* Generated using **rule-based logic**
* Combines signals across axes
* No AI involved

---

## Running the App

### 1. Install requirements

```bash
pip install flask
```

### 2. Run

```bash
python app.py
```

### 3. Open

```
http://127.0.0.1:5000
```

### Dashboard

```
http://127.0.0.1:5000/dashboard
```

---

## Example Flow

* User selects responses across 3 axes
* System records path:

```
A1_Q1:I moved to what I could do next ||
A2_Q1:Moving things forward ||
A3_Q1:My team
```

* Final output:

> You stayed close to action and focused on what you could add.
> Your attention included others and the broader outcome.

---

## Design Choices

### Why fixed options?

Forces clarity in:

* behavior classification
* deterministic routing

---

### Why no LLM?

Ensures:

* consistency
* auditability
* trust

---

### Why trees?

Trees allow:

* structured exploration of behavior
* explicit modeling of decision paths
* reusable knowledge representation

---

## Limitations

* Behavioral categories are simplified approximations
* No adaptive depth across repeated sessions
* Limited cross-axis interaction in questioning (handled mostly in summary)

---

## Future Improvements

* Deeper branching per axis
* Cross-axis adaptive questioning
* Longitudinal tracking across sessions
* More nuanced signal weighting

---

## What This Demonstrates

* Translating psychology into structured systems
* Designing deterministic interaction flows
* Building explainable, non-AI decision tools

---

## Author

Pradeep

---
