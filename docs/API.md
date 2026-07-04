# AI Enterprise Contract Intelligence Platform

# API Documentation

---

# Base URL

http://localhost:8000

---

# Authentication

Current Version

No Authentication

Future

JWT Authentication

OAuth2

Role Based Access

---

# Upload APIs

## Upload Contract

POST

/api/upload

Purpose

Uploads a contract into the platform.

Response

{
    "success": true,
    "contract_id": "...",
    "message": "File uploaded successfully."
}

---

# Contract APIs

## Get All Contracts

GET

/api/contracts

Returns

All contracts.

---

## Get Contract

GET

/ api/contracts/{contract_id}

Returns

Single contract details.

---

## Update Contract

PUT

/api/contracts/{contract_id}

Updates contract information.

---

## Delete Contract

DELETE

/api/contracts/{contract_id}

Deletes a contract.

---

# Agent APIs

## Run Complete Pipeline

POST

/api/agent/run/{contract_id}

Runs

Upload

↓

Worker

↓

Verifier

↓

Approval

↓

Replay

---

## Worker Agent

POST

/api/agent/worker/{contract_id}

Runs only Worker Agent.

---

## Verifier Agent

POST

/api/agent/verifier/{contract_id}

Runs only Verifier Agent.

---

## Approval Agent

POST

/api/agent/approval/{contract_id}

Runs only Approval Agent.

---

## Replay Agent

GET

/api/agent/replay/{contract_id}

Returns execution history.

---

## Agent Health

GET

/api/agent/health

Returns

Agent status.

---

# Approval APIs

GET

/api/approvals

Returns all approvals.

GET

/api/approvals/{id}

Returns approval details.

POST

/api/approvals

Creates approval.

PUT

/api/approvals/{id}

Updates approval.

DELETE

/api/approvals/{id}

Deletes approval.

---

# Audit APIs

GET

/api/audit

Returns audit logs.

GET

/api/audit/{id}

Returns single audit.

---

# Analytics APIs

GET

/api/analytics

Dashboard Summary

Returns

• Total Contracts

• Approvals

• Exceptions

• AI Cost

• Tokens

• Confidence

---

GET

/api/analytics/contracts

Contract statistics.

---

GET

/api/analytics/cost

AI cost statistics.

---

# Trace APIs

GET

/api/traces

Returns

Agent execution traces.

Includes

• Tokens

• Cost

• Latency

• Model

• Retry Count

---

# Exception APIs

GET

/api/exceptions

Returns

All Exception Records.

GET

/api/exceptions/{id}

Returns single Exception.

---

# Health APIs

GET

/health

Returns

{
    "status":"Healthy"
}

---

GET

/info

Returns

Application information.

---

# Swagger Documentation

Available at

http://localhost:8000/docs

---

# API Design Principles

RESTful APIs

JSON Responses

UUID Primary Keys

Stateless Requests

HTTP Status Codes

Pydantic Validation