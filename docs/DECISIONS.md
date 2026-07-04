# Architectural Decisions

---

# Decision 1

## Why FastAPI?

Reason

• High performance
• Automatic Swagger API
• Async support
• Easy integration with AI services

Alternative

Flask

Reason Rejected

Less suitable for modern asynchronous APIs.

---

# Decision 2

## Why PostgreSQL?

Reason

Enterprise-grade relational database.

Supports

• UUID
• Foreign Keys
• Transactions
• ACID Compliance

Alternative

MongoDB

Reason Rejected

Contract relationships are highly relational.

---

# Decision 3

## Why Streamlit?

Reason

Rapid dashboard development.

Advantages

• Fast prototyping
• Interactive UI
• Easy deployment

Alternative

React

Reason Rejected

Streamlit allowed faster delivery for the assignment.

---

# Decision 4

## Why Multi-Agent Architecture?

Instead of

One Large AI

↓

Everything

We designed

Upload Agent

↓

Worker Agent

↓

Verifier Agent

↓

Approval Agent

↓

Replay Agent

Reason

Single AI systems

• Hallucinate
• Are difficult to debug
• Cannot verify themselves

Multi-Agent systems

• Reliable
• Modular
• Easier to extend

---

# Decision 5

## Why Worker + Verifier?

Worker

Creates output.

Verifier

Checks output.

Reason

Improves AI reliability.

---

# Decision 6

## Why Approval Agent?

Enterprise contracts require approval before completion.

The Approval Agent

• Creates approval records

• Updates contract status

• Maintains workflow

---

# Decision 7

## Why Replay Agent?

Enterprises require

• Explainability

• Compliance

• Root Cause Analysis

Replay reconstructs every execution.

---

# Decision 8

## Why Audit Logs?

Every action is recorded.

Benefits

• Compliance

• Governance

• Security

---

# Decision 9

## Why Agent Traces?

Tracks

• Tokens

• Cost

• Latency

• Retry Count

• Prompt Version

Used for AI observability.

---

# Decision 10

## Why Exception Queue?

Production systems should never lose failures.

Instead of crashing,

exceptions are stored.

Benefits

• Debugging

• Monitoring

• Recovery

---

# Decision 11

## Why Llama 3.1 via Groq?

Reasons

• Fast inference

• Low latency

• Strong reasoning

• Free development tier

Future models

• GPT-4

• Claude

• Gemini

can replace it without changing architecture.

---

# Decision 12

## Why UUID Primary Keys?

Reasons

• Globally unique

• Better for distributed systems

• Harder to guess than sequential IDs

---

# Decision 13

## Why SQLAlchemy?

Reasons

• ORM support

• Database abstraction

• Easy migrations

• Secure queries

---

# Decision 14

## Why Pydantic?

Reasons

• Input validation

• Response serialization

• Automatic API documentation

---

# Final Architecture Goal

This project was designed to demonstrate how a production-ready enterprise AI system should be built.

The focus is not only on AI-generated responses but also on:

• Reliability

• Verification

• Approval workflows

• Observability

• Auditability

• Exception handling

• Scalability

These principles make the platform suitable for enterprise environments.