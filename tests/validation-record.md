# Gateway validation record

28 December 2026 · gateway v0.1.0

- Source repository public: verified via GitHub connector.
- Pinned source commit: `86145ddc0d9259204e2aa85de4de32db5f9a975c`.
- Six pinned source files fetched successfully; each returned blob SHA is recorded in `index.json`.
- Canonical register source parsed as JSON: version 0.1, snapshot 2026-12-20, 21 entries.
- JSON schema validation (Draft 2020-12; format checker): PASS.
- Offline `python3 tests/validate_index.py`: PASS (6 unique pinned public source routes; 9 local entrypoints).
- Five temporary negative controls rejected: authority changed to true, duplicated source ID, unpinned link, missing local entrypoint, non-public scope. The controls were not committed.
- Independent, unauthenticated retrieval: NOT TESTED.
- Comparative navigation with external participants: NOT EXECUTED.
- No private data, private source links, new mandate, participant work assignment or scheduled process included in the gateway.

No research result was reproduced by this setup. A gateway check is not external validity.
