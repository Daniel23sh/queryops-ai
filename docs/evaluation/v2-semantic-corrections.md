# Evaluation V2 semantic correctness correction

Based on audited revision `75568dc5f6cef5f541eac1b357e8809828133547`.
The checkout matched exactly before editing. Only evaluator behavior and V2 data
change; no provider outputs or existing evaluation runs informed the correction.

## Semantic changes

- Grouping equivalence uses non-null, single-column primary/unique constraints
  from authoritative ORM metadata and selected catalog FK equalities. Only
  selected INNER joins provide equal-value evidence. Outer, disjunctive,
  unselected, and unproved relationships provide no such evidence.
- A unique key determines other columns of the same table row, so adding such a
  column cannot split a group. This does not infer arbitrary dependencies across
  tables, accept extra population dimensions, or infer single-column uniqueness
  from composite constraints.
- Required output values remain binding. Distinct unique keys can identify the
  same grain without having equal values. Semantic scoring requires a projected
  group identity; result comparison requires a shared, validated identity column
  and checks its values plus every required measure.
- `itops-medium-006` no longer requires department-name presentation. Its baseline
  supplies ID and name as alternative shared identity evidence. ID-only,
  name-only, and ID-plus-name representations are accepted. Extra user-status
  grouping, missing identities, wrong IDs, and missing explicitly required
  outputs remain failures.
- `itops-hard-004` baseline and expected resource metadata use the existing
  `login_event_user` / `user_group_membership_user` bridge through directory users.
  Both equivalent user keys are accepted. Privileged membership, failed events
  within 30 days, distinct event count and HAVING count greater than five remain
  binding. No relationship or plan capability was added.
- `itops-hard-006` removes reclaim count from both contract and baseline. Population,
  product-name grain, non-distinct cost SUM and descending savings order remain.
  Result comparison checks actual lexicographic ranking and compares rows within
  exact baseline ties without imposing unrequested tie-breaks. Numeric value
  tolerance remains intact; nearby unequal values are not treated as ranking ties.

All normalization lives under `app/evaluation`; production query-engine validation,
SQL safety, authorization, RLS, rendering and conformance are unchanged. Historical
V1 has no semantic contract and retains its existing result comparison behavior.
The structural intent comparator remains a literal, opt-in structural diagnostic;
it is not the authority for evaluator relational equivalence.

## Identity transition

Dataset ID/version remains `it_operations_v2` / `2`; the fixed canary ID/version
and its ten members remain unchanged. Existing invariants require no version bump.

| Identity | Before | After |
| --- | --- | --- |
| V2 dataset | `a2ce20e766ee816a5fef357d8a46ef987ed3ba614f3b273f593bc63ed317e6b0` | `372a5c203fb86e176f207656846884b8d5df5a1e939501e5ec9a35f65da2fe5e` |
| Canary | `d07a3a67542d68af1828933d4519e1f9e2ece51b38571831b35883a1ff742e32` | `c4fac0491cbd576d47d38722d7c45b3be6562a187c0324758ea98ce19a74a389` |

Prior source/dataset evidence cannot qualify the corrected candidate. The operator's
formal provider run remains diagnostic only; it was not inspected. No readiness
claim or live canary is part of this correction. Historical documents retain their
original identities explicitly as historical evidence, not current freeze values.

## Verification

Focused synthetic regressions cover equivalent and different grains, required
outputs, selected-inner-join proof boundaries, SUM/count/HAVING, exact ties,
incorrect ranking, numeric tolerance, and deterministic dataset/canary digests.
PostgreSQL regressions execute all three corrected baselines and alternative
representations under the existing governed runtime and RLS. A synthetic fixture
checks six versus five failed logins with two privileged memberships per user,
plus excluded old events and successful logins. All DB work uses a newly created,
isolated disposable PostgreSQL 16 instance, never an existing database.

Final full-suite and independent-review results are recorded in
[development history](../history/development-history.md).

## Separate concerns

The medium-009 distinctness-enforcement gap remains unchanged. Product-name grain
in hard-006 remains as instructed; vendor/product identity disambiguation requires
separate dataset review. Neither concern is silently expanded into this fix.

## Bounded-result evidence transition

The later bounded-result correction was implemented from audited main
`a64d1fa9ebae3abf2a9cd87d27fa0f47e29b1c94`. It adds an explicit structural
answer bound to every V2 semantic contract and therefore changes the current
dataset and canary digests without changing their IDs, versions, membership,
questions or baseline answer semantics.

| Identity | Semantic-correction value | Bounded-evidence value |
| --- | --- | --- |
| V2 dataset | `372a5c203fb86e176f207656846884b8d5df5a1e939501e5ec9a35f65da2fe5e` | `6ac164ab6c58c0b008a65afc01cd26aa434fecd3eaa402b5bdad9c89e6f6540f` |
| Canary | `c4fac0491cbd576d47d38722d7c45b3be6562a187c0324758ea98ce19a74a389` | `83dadd97b819003e9e6aa20b4487affc8a3c926cd7ca3d2672c85225b4ae3fc2` |

The full execution, evidence, delivery and qualification rules are defined in
[Bounded-result evaluation evidence](bounded-result-evidence.md). Earlier values
in this document remain historical identities and cannot qualify the new policy.

## Files changed

- Dataset: `backend/app/domains/it_operations/domain_pack/evaluation_questions_v2.yaml`.
- Evaluator: `backend/app/evaluation/identity.py`, `contracts.py`, `provenance.py`,
  `scoring.py`, and `selection.py`.
- Tests: `backend/tests/test_evaluation_semantic_corrections.py`,
  `test_evaluation_runner_postgres.py`, and `test_evaluation_dataset.py`.
- State/evidence: `PROJECT_PLAN.md`, this report, `v1-quality-gates.md`,
  `m9-pr11-implementation-report.md`, `v1-readiness-report.md`,
  `docs/development/semantic-ownership-migration.md`, and
  `docs/history/development-history.md`.

## DISTINCT detail output policy

The version 1
[output policy](../../backend/app/domains/it_operations/domain_pack/evaluation_output_policy_v1.json)
is checked against the frozen V2 dataset digest before use. It declares
`dependent_extras` for medium-009, hard-001 and hard-002. Their reference
outputs and required identities remain binding. The evaluator can compare extra
authorized direct columns for unordered, population-wide DISTINCT detail when
validated SQL provenance and a non-null unique key prove the same row grain.
The actual result must still match the expected membership and multiplicity
under the existing semantic and bounded-result checks. Explicit `exact` policies
require the reference outputs without extras. Omitted policies keep the existing
comparison behavior.

| Identity | Frozen historical revision | Current revision |
| --- | --- | --- |
| V2 dataset | `6ac164ab6c58c0b008a65afc01cd26aa434fecd3eaa402b5bdad9c89e6f6540f` | `2291bd049f5709fbf6ab8336000457d12d706f2cf72469b95fac452bbdf2708c` |
| Canary | `83dadd97b819003e9e6aa20b4487affc8a3c926cd7ca3d2672c85225b4ae3fc2` | `6e75cc94675b0f8bc67e558e3177f9fba4bc8e4655953af144642ecbc12f612a` |
| Full suite | `3e0557fa12cd224ba181cfaad062d63fb04646b9b999c7697d19e706af3c4fd5` | `30ebddc60f1620c7c7953b22cdb245a36900eec10bcef1545f5b2b54206230a0` |

Dataset and suite versions and memberships stay fixed. Historical loads and
stored evidence retain the original identities. The updated source and dataset
digest require fresh qualification evidence under the existing release policy.
