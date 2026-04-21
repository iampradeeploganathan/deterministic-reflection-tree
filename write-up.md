# DT Fellowship Assignment — Reflection Tree Write-up

## 1. Overview

This project implements a **deterministic reflection agent** that guides an employee through an end-of-day self-reflection using a structured decision tree.

The core design principle is:

> Convert abstract psychological concepts into a **navigable, deterministic structure** that produces consistent and interpretable reflection.

The system does not rely on any LLM at runtime. All intelligence is encoded in the **tree design, branching logic, and reflection phrasing**.

---

## 2. Design Approach

### 2.1 Starting Point

I began by treating the assignment not as a coding problem, but as a **knowledge structuring problem**.

The key challenge was:

* Turning **continuous psychological spectrums** into
* **discrete, selectable options** without oversimplifying reality.

---

### 2.2 Core Design Principles

#### 1. Moment-based questioning

Instead of abstract questions (“Did you take responsibility?”), I anchored questions to:

* **specific moments**
* **internal reactions**

Example:

> “In that moment, what happened first inside your head?”

This improves:

* recall accuracy
* honesty of answers

---

#### 2. Behavioral options (not opinions)

Each option represents a **distinct behavior**, not a vague feeling.

Bad:

* “I was responsible”

Good:

* “I switched to what I could do next”
* “I replayed why this happened”

This ensures:

* clear branching
* meaningful interpretation

---

#### 3. Non-moralizing tone

The tree avoids:

* judgment
* “correct” answers
* performance evaluation

Instead, reflections:

* **reframe attention**
* highlight patterns
* preserve psychological safety

---

#### 4. Invisible logic (decision nodes)

Decision nodes are:

* internal
* auto-skipped in the UI

This keeps the experience:

* conversational
* not mechanical

---

## 3. Axis Design

---

### 3.1 Axis 1 — Locus (Agency vs Externalization)

**Goal:**
Help the user recognize whether they:

* stayed close to action
* or got absorbed by circumstances

**Design choice:**

* First question captures **immediate reaction**
* Follow-up questions explore **why that reaction occurred**

**Branching logic:**

* Internal-oriented responses → “action proximity”
* External-oriented responses → “situational pull”

**Reflection strategy:**

* Internal: reinforce subtle agency
* External: introduce the idea of a “point of choice”

---

### 3.2 Axis 2 — Orientation (Contribution vs Entitlement)

**Goal:**
Surface whether attention was on:

* what was given
* or what was received

**Design challenge:**
Entitlement is rarely consciously acknowledged.

**Solution:**
Use indirect framing:

* “What stood out most honestly?”
* “What mattered underneath?”

This allows users to:

* recognize patterns without defensiveness

**Reflection strategy:**

* Contribution: reinforce long-term impact
* Entitlement: shift perspective from transaction → contribution

---

### 3.3 Axis 3 — Radius (Self vs Others)

**Goal:**
Measure the **scope of concern**

**Design approach:**
Two-step narrowing:

1. Who was in the frame?
2. Where did attention stay?

This avoids:

* abstract moral framing
* forced empathy signaling

**Reflection strategy:**

* Wide radius → acknowledge outward awareness
* Narrow radius → normalize but contextualize

---

## 4. Tree Structure & Determinism

### 4.1 Deterministic Design

The system guarantees:

* Same inputs → same outputs
* No randomness
* No interpretation layer

This is achieved through:

* fixed options
* explicit mappings
* rule-based decision nodes

---

### 4.2 Data Structure

The tree is stored as structured JSON:

Each node contains:

* `type` (question, decision, reflection, summary)
* `text`
* `options` (if applicable)
* `next` (deterministic transitions)
* `signal` (state tracking)

This allows:

* traceability
* portability
* independent agent implementation

---

### 4.3 Signals and State

Each reflection node emits a signal:

Example:

* `axis1:internal`
* `axis2:entitlement`

These are accumulated to determine:

* dominant orientation per axis

---

## 5. Summary Design

The summary is **computed deterministically** from signals.

Instead of generating text dynamically via AI, it:

* selects phrasing based on dominant axis states
* combines them into a structured reflection

This ensures:

* consistency
* auditability
* interpretability

---

## 6. Trade-offs

### Trade-off 1: Depth vs Simplicity

* More branches → more nuance
* But also → higher cognitive load

Decision:

* Keep 2-level depth per axis
* Add reflection layers instead of branching explosion

---

### Trade-off 2: Realism vs Clarity

* Real behavior is messy
* Tree requires clean categorization

Decision:

* Use **best-fit behavioral buckets**
* Accept minor loss of fidelity for usability

---

### Trade-off 3: Neutrality vs Guidance

* Too neutral → no insight
* Too strong → feels preachy

Decision:

* reflections suggest patterns
* avoid prescribing actions

---

## 7. What I Would Improve

If given more time:

1. **Richer summary synthesis**

   * Combine cross-axis interactions
   * e.g., high agency + low contribution patterns

2. **Adaptive depth**

   * Allow deeper branching for repeated users

3. **Session comparison**

   * Track change over time (trend of signals)

4. **Option refinement**

   * Further sharpen distinction between similar options

---

## 8. Conclusion

This project demonstrates:

* Translating psychological theory into structured systems
* Designing deterministic decision flows
* Creating reflective experiences without AI dependency

The key learning was:

> The value is not in generating answers, but in designing the **right questions and paths** that lead users to their own insights.

---
