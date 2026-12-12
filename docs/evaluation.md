# Independent evaluation

## Initial technical evaluation

The first question is whether an outside researcher can reproduce inference from the frozen model under complete and degraded input conditions. A 4.06 MB compressed offline candidate containing the model assets, reference data, code and dependency lockfile has been prepared privately.

Both fictional scenarios reproduced exactly in a fresh Python 3.12.13 environment on macOS arm64. The archive's 524 members were verified. No network or developer-repository access was available during those replays. A different physical machine has not yet been tested. The dependency environment itself is not included, and platform compatibility beyond that tested host is unverified.

Before sharing the candidate, the exact model and reference assets require a redistribution and scope review. A researcher interested in evaluating the system can contact the investigator through the repository. No agency credentials or protected outcomes are needed for the fictional inference exercise.

An approved independent operator should:

1. Obtain the archive and its two expected hashes through a trusted channel.
2. Verify the archive before extraction using [verify_candidate.py](../scripts/verify_candidate.py). Review the code and use an isolated environment without unrelated credentials or data.
3. Install the locked dependencies from approved sources and run both fixture scenarios separately.
4. Preserve the actual outputs, environment, runtime, memory use and failures before comparing expected inference commitments.
5. Return findings, including discrepancies or unresolved questions. Exact reproduction alone does not establish accuracy or institutional approval.

The complete candidate comes with separate instructions and a structured reviewer return format. The public verifier can be inspected and used with an authorized copy of the archive; it cannot retrieve the candidate or grant permission.

## Possible research pilot

If independent technical evaluation is successful, a separate, limited shadow pilot could archive weekly predictions alongside existing monitoring. The forecasts would not influence advisories or management decisions. The proposed agency operating scope is 35 weeks, distinct from the full 52-week scientific evaluation.

A pilot requires explicit institutional approval, an independently qualified source-processing adapter, pre-origin source witnesses, independent archive and outcome custody, and a frozen evaluation protocol. No pilot has been approved or activated. A full scientific study beginning April 4, 2027 would reach its final outcome lock on May 2, 2028.

## Contact

For technical questions or evaluation interest, open an issue. Please do not include private data, credentials, protected outcomes or confidential correspondence in a public issue.
