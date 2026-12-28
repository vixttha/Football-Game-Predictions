# Foundational audit — planning only
Baseline main: 47fa025438c22499b4dcac245b4e8813efb35a40 (README only).
Installed package: 4a4cba37da342204f6a094f49fe529e3dd95d7a5; 35 Git blobs matched pinned upstream 9e0308b01b1276869eeb3021b748da3677ff4ce5. Release ZIP SHA256 not independently checked.
## Findings
- High: prototype source, raw play feed, ingestion receipts and million-game outputs absent from repository. Prior reported outcomes are not certified. Manual transcription risks and scoring bias require independent source reconciliation.
- High: no chronological backtest, calibration, baseline comparison or uncertainty decomposition. Million trials reduce sampling error, not model bias.
- High: data licensing, coverage, injury calibration and player-level defense evidence unresolved.
- High: 24 architecture specifications remain proposals; 32-system inventory is an assistant-proposed decomposition, not frozen. No implementation authorization.
- Medium: no Rust workspace or football CI; expected during planning. Provenistem CI is separate.
- Medium: requirement-to-contract and test traceability incomplete; 100 approved decisions and 12 laws captured as paraphrases in baseline.json.
- Medium: derived catalog indexes and links require validation; no implementation or testing claims in records.
## Reconciliation
ARCH-001–005: evidence, provider eligibility, time snapshots and identity must precede statistical profiles.
ARCH-006–009: shrinkage, roster eligibility, injury conditional scenarios; never infer medical risk without validation.
ARCH-010–018: versioned rules and shared event ledger; enforce clock, scoring, personnel and accounting.
ARCH-019–021: deterministic per-game streams, checkpoint uniqueness, chronological evaluation, model rejection thresholds.
ARCH-022–024: SQLite/Parquet, local interfaces, licensing, privacy and free runners.
Open gates G-01–G-15 remain uncertified. No merge or football implementation authorized.
## Verification limitations
Runtime CI pending at audit preparation. Package byte identity checked via Git blob IDs, not published ZIP checksum. No independent prototype execution or data audit possible without source artifacts.
