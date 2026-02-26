# Orchestration Router — Example Matrix

Realistic, diverse query examples for each complexity bucket. Use these as
calibration anchors when classifying new requests.

Each example includes the raw query, a GTM-sanitized description, and a brief
rationale for the classification.

---

## Low / Trivial (Routine Execution)

These are single-focus, minimal-risk tasks. No architecture, no cross-layer
coordination. A junior developer could do them confidently in one sitting.

### 1
- **Query**: "Run lint on this package, fix the errors, then commit and push to my branch."
- **GTM**: Routine code hygiene and delivery workflow.
- **Rationale**: Single tool invocation + mechanical fixes + git operations. No design.

### 2
- **Query**: "Rename this variable across this file and remove unused imports."
- **GTM**: Small refactor for code clarity with no architectural impact.
- **Rationale**: Scoped to one file, no behavioral change, no new logic.

### 3
- **Query**: "Add a null check here, update the unit test, and rerun tests."
- **GTM**: Targeted reliability fix in an existing code path.
- **Rationale**: 1-2 files, single defensive addition, test update is mechanical.

### 4
- **Query**: "Fix the typo in this README paragraph."
- **GTM**: Documentation correction.
- **Rationale**: Single character/word change in one file.

### 5
- **Query**: "Update this constant from 30 to 60."
- **GTM**: Configuration value adjustment.
- **Rationale**: One-line change, no ripple effects.

### 6
- **Query**: "Sort imports in this file and keep behavior identical."
- **GTM**: Code formatting cleanup.
- **Rationale**: Cosmetic only, no logic changes.

### 7
- **Query**: "Change the button label from 'Save' to 'Save changes'."
- **GTM**: Minor UI text update.
- **Rationale**: Single string literal in one component.

### 8
- **Query**: "Add a quick console.log here so I can debug this value."
- **GTM**: Temporary debugging instrumentation.
- **Rationale**: One line addition, no permanent impact.

### Clue Rush-specific low examples
- "Update the round timer constant in gameService.ts from 30 to 45 seconds."
- "Fix the typo in the HomeScreen welcome message."
- "Remove the unused import of `PowerupType` in socket.ts."

---

## Medium (Multi-Step Implementation)

These span multiple files or layers, require a brief plan, but don't involve
fundamental architectural changes. A mid-level developer would handle them
with some coordination.

### 1
- **Query**: "Add pagination to the users API and wire it into the table UI, including tests."
- **GTM**: Moderate-complexity feature work spanning backend and frontend.
- **Rationale**: New API parameter + UI state + tests = 4-6 files across 2 layers.

### 2
- **Query**: "Add a feature flag for this workflow with fallback behavior and rollout guardrails."
- **GTM**: Controlled feature rollout with risk mitigation.
- **Rationale**: Config + conditional logic + fallback paths across several files.

### 3
- **Query**: "Implement CSV export end-to-end — backend endpoint, frontend download flow, and validation."
- **GTM**: Cross-functional workflow enhancement delivered across product layers.
- **Rationale**: New endpoint + serialization + UI trigger + validation = multi-layer.

### 4
- **Query**: "Refactor auth middleware and update all affected routes and tests."
- **GTM**: Internal middleware modernization with test coverage.
- **Rationale**: Middleware change ripples to all route handlers and their tests.

### 5
- **Query**: "Add retry/backoff for this third-party API integration."
- **GTM**: Reliability improvement for external service dependency.
- **Rationale**: New retry logic + config + error handling + tests across service layer.

### 6
- **Query**: "Split this large module into service + repository layers and update imports."
- **GTM**: Codebase modularization for maintainability.
- **Rationale**: File restructuring + import updates across multiple consumers.

### 7
- **Query**: "Create a settings page with validation and persistence."
- **GTM**: New user-facing feature with data persistence.
- **Rationale**: New screen + form validation + API/storage integration.

### 8
- **Query**: "Set up CI to run targeted tests for changed packages."
- **GTM**: Development workflow automation.
- **Rationale**: CI config + test matrix + package detection logic.

### Clue Rush-specific medium examples
- "Add a new power-up type with backend logic, socket events, and mobile UI."
- "Implement a lobby chat feature with Socket.IO events and a chat UI component."
- "Add a game history API endpoint and wire it into a new History screen."

---

## High (Architecture-Level / Strategic)

These are system-wide initiatives requiring design phases, phased rollouts,
and careful risk management. A senior/staff engineer would own these.

### 1
- **Query**: "Design and implement multi-tenant RBAC across backend and frontend with a staged rollout plan."
- **GTM**: Strategic access-control architecture initiative with broad system impact.
- **Rationale**: Permissions model + enforcement across all routes + UI gating + migration + rollout.

### 2
- **Query**: "Re-architect model routing with policy controls, telemetry, and safe fallback paths."
- **GTM**: Core platform optimization initiative to improve performance and cost governance.
- **Rationale**: New routing engine + policy layer + telemetry integration + fallback logic = system redesign.

### 3
- **Query**: "Migrate authentication to SSO + SCIM with role mapping, backfill, and production rollout safeguards."
- **GTM**: Enterprise identity modernization program requiring coordinated platform change.
- **Rationale**: Auth provider swap + user migration + role mapping + backfill + phased rollout.

### 4
- **Query**: "Implement real-time collaboration with presence and conflict resolution."
- **GTM**: Collaborative platform capability requiring new infrastructure.
- **Rationale**: CRDT/OT layer + presence system + conflict resolution + new socket protocol.

### 5
- **Query**: "Replace the legacy job system with a new workflow engine safely."
- **GTM**: Core infrastructure modernization with zero-downtime migration.
- **Rationale**: New job framework + migration of all existing jobs + dual-run period + cutover.

### 6
- **Query**: "Plan and execute a framework upgrade with breaking API changes."
- **GTM**: Platform framework migration with cross-cutting dependency updates.
- **Rationale**: Framework version bump + breaking change resolution across entire codebase.

### 7
- **Query**: "Design active-active multi-region failover for critical services."
- **GTM**: Infrastructure resilience initiative for high availability.
- **Rationale**: Replication strategy + routing + consistency model + failover testing.

### 8
- **Query**: "Redesign background processing for idempotency, retries, and observability."
- **GTM**: Background job architecture overhaul for reliability and visibility.
- **Rationale**: New job abstraction + idempotency keys + retry policies + metrics/tracing.

### Clue Rush-specific high examples
- "Redesign the game state machine to support tournament mode with brackets, seeding, and spectator view."
- "Architect a plugin system for custom question types with sandboxed execution and a creator UI."
- "Migrate from SQLite to PostgreSQL with zero-downtime data migration and connection pooling."
