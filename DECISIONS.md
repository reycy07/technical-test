# Technical Decisions

This document records the most relevant implementation decisions, why they were made, and what purpose they serve in the final solution.

## Decision summary

| Topic | Decision |
|-------|----------|
| Database engine | MySQL |
| ETL approach | Python + pandas |
| ETL load strategy | Full refresh |
| API framework | FastAPI |
| API data source | ETL target database |
| Execution model | Docker Compose orchestration |
| Documentation language | English |

## 1. MySQL as the database engine

**Why**
- simple setup for a technical test
- strong compatibility with Python tooling
- easy Docker integration

**Purpose**
- keep the relational layer easy to run, explain, and validate

## 2. Product model includes `nombre`

**Why**
- the original challenge repeats categories with different prices
- using only `categoria` makes sales mapping ambiguous

**Purpose**
- identify each product clearly
- preserve referential consistency in `ventas`

## 3. Sales are stored with foreign keys

**Why**
- avoids duplicating client and product text values in every transaction
- keeps the model normalized enough for the challenge scope

**Purpose**
- improve integrity
- support joins for SQL reporting, ETL, and API queries

## 4. Monetary values use `DECIMAL(10,2)`

**Why**
- floating point types are not appropriate for money because of precision issues

**Purpose**
- keep financial calculations predictable and defendable

## 5. SQL totals are calculated as amount, not only units

**Why**
- the challenge asks for total sales and top buyers
- business interpretation is stronger when based on `cantidad * precio`

**Purpose**
- provide meaningful analytical outputs for reports, API, and dashboarding

## 6. ETL copies the same three tables to a new database

**Why**
- this is the most direct interpretation of the requirement
- avoids adding analytical structures that were not explicitly requested

**Purpose**
- satisfy the ETL requirement with a simple and clear data flow

## 7. ETL uses full refresh

**Why**
- the dataset is small and controlled
- incremental logic would add unnecessary complexity for this scope

**Purpose**
- make each run deterministic and easy to explain

## 8. Target schema is created by the ETL flow

**Why**
- the ETL should not depend on pre-created tables
- a self-preparing pipeline is easier for evaluators to execute

**Purpose**
- reduce setup friction
- improve reproducibility

## 9. API reads from the ETL target database

**Why**
- separates data movement concerns from data consumption concerns
- keeps the API decoupled from the original source database

**Purpose**
- align the architecture with the ETL requirement
- create a cleaner reporting boundary

## 10. FastAPI with automatic OpenAPI documentation

**Why**
- it is lightweight, fast to implement, and naturally REST-friendly
- Swagger UI comes with minimal extra work

**Purpose**
- expose the endpoint clearly
- help evaluators test the API without extra tooling

## 11. Docker Compose orchestrates the full solution

**Why**
- the challenge should run consistently on another machine
- manual environment setup increases evaluation friction

**Purpose**
- standardize execution
- reduce environment-related errors

## 12. Intermediate Git commits are part of the deliverable quality

**Why**
- the history should show natural progress instead of a single final dump

**Purpose**
- make the evolution of the solution easier to review and defend
