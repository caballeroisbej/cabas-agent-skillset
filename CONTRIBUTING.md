# Contributing

Edit the Codex entries in `skills/`. The Claude mirrors use a client-specific front matter flag and link to the same references. Keep each guide within two decision paragraphs. Describe what could go wrong and a check that would distinguish a good outcome.

```sh
python3 -m lab.build
python3 -m lab.build --check
python3 -m unittest discover -s tests -v
python3 -m lab.demo
```

## Review a weekly comparison

Trigger **Actions → source radar → Run workflow** on main, or run `python3 -m lab.radar --out out/review-01` with a fresh output directory. Local runs use GitHub's public API anonymously unless a GitHub token is already available via GITHUB_TOKEN. [Public rate limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) can interrupt repeated runs. Use the hosted job for regular reviews.

1. Check the run commit, read `review.md`, then verify the downloaded artifact with `shasum -a 256 -c SHA256SUMS` in its directory. This detects corruption, not authenticity.
2. For each [tracked source](lab/sources.json), compare its current document and license with the locked SHA-256 digests. An unrelated commit leaves the pin alone. Changed licenses, missing anchors, inactive repositories, unavailable files and large size shifts trigger review alerts. An eligible text change produces a metadata-only `sources.patch`. Inspect the new revision independently before accepting it.
3. Seven searches take up to eight recent results each, omitting forks, archived projects and repositories below ten stars. The star threshold bounds noise, not quality. Sample at most two further repositories per query with a supported root license and one small SKILL.md per tree. Candidates are ranked by corroborated signals, then by distinct cue pairs. See [queries and limits](lab/github.py).
4. [Local templates](lab/synthesis.py) pair cues within 150 characters, ignore front matter, collapse duplicate documents and matching passages and require two distinct owners. The job assembles a proposed sentence, a test and links to the matching passages. It can repeat the same lead next week. This bounded approach cannot invent a new rule outside its vocabulary. Review for negation, shared lineage, license scope and fit. Compare overlapping proposals separately.
5. Start from the run commit. Check a single patch with `git apply --check path/to/proposal.patch`. Test the proposed change in isolation. Keep the frozen inputs under `evals/pilot/`, `evals/v1/` and `evals/field-v11/`. Run the [design decisions study](docs/exploracion.md) when the design instructions change. The entry under `evals/revision/` preserves the matched study. Keep that snapshot for comparison. Re-run the [matched study](docs/ensayos.md) or the [task-level test](docs/direccion.md) as appropriate. Check guide and case digests along with actual judgments. Rerun matched cases and archive new results with the input hash from `lab.build.material()`. If the entry itself changes, version the pilot entry too. Update the evidence checks for the actual observations and regenerate docs. Never refresh the hash alone to silence a failed check.

For design refinements, keep the [1.2 snapshot](evals/design-v12/) and repeat the [paired review](docs/criterio.md) with the tasks and rubric under `evals/refinement-*.json`. Keep profiles out of both arms. Archive the answers, shuffled positions and votes for both reviewers.

Watch-only entries are excluded from synthesis. Review changes to those entries manually. Keep user preferences out of fixtures and source manifests.

Add sources with a stable file path, exact version, document and license hashes, a distinguishing anchor, contribution and exclusion. Retain third-party attribution. Do not redistribute third-party content without checking its terms. See [research](docs/research.md), [evaluation](docs/evaluation.md) and [security](SECURITY.md).
