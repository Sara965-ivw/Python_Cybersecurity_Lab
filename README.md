# Python-Based Cybersecurity Lab

**Offensive security concepts · Active defense · Network intelligence**

An educational portfolio project inspired by an IoT security laboratory assignment. This public edition translates selected lab concepts into reproducible, offline Python demonstrations using synthetic data. It focuses on understanding how security telemetry can support threat detection, rather than executing attacks against real systems.

## Architecture

```mermaid
flowchart LR
    A[Synthetic process, network and log events] --> B[Security analytics]
    B --> C[Behavior anomalies]
    B --> D[Bidirectional traffic summaries]
    B --> E[Failed authentication counts]
    F[Temporary synthetic decoy] --> G[Integrity check]
    C --> H[JSON report]
    D --> H
    E --> H
    G --> H
```

## Implemented demonstrations

| Module | Security concept | Output |
| --- | --- | --- |
| Behavioral analytics | Baseline-based detection | Low-probability behavior and new connected processes |
| Network monitoring | IP-pair traffic accounting | Directional byte totals |
| System activity monitoring | Authentication telemetry | Counts of simulated Windows event 4625 |
| Decoy integrity | Deception and tamper detection | SHA-256 content-change indicator |

## Quick start

Python 3.10+; standard library only. From the repository root:

```bash
python3 src/lab.py
python3 -m unittest discover -s tests -v
```

The program makes no network connections and uses no real credentials, packet captures or host logs. The decoy demonstration modifies only a temporary synthetic file that is automatically removed.

## Reproducibility and limitations

The included dataset is synthetic, not evidence of a real deployment. The tests check expected outputs on small fixtures; they do not establish detection accuracy, real-world generalization, or suitability for production. IP-pair aggregation is not five-tuple flow tracking. The behavioral baseline is illustrative, and a hash check detects content changes but not read-only access.

See [lab concept mapping](docs/lab-concepts.md) for the scope of the original assignment and the distinction between implemented and documented concepts. See [example output](docs/example-output.json) for the result of the included fixture.

## Related research

[IoT-IDS — Beyond Benchmark Accuracy](https://github.com/Sara965-ivw/IoT-IDS): a separate research project examining evaluation of intrusion detection in IoT networks. No experimental integration between the repositories is claimed.

## Responsible use

See [SECURITY.md](SECURITY.md). This public edition does not redistribute course handouts, original lab scripts, screenshots, personal documents or original network captures. Review authorship and course policies before publishing or licensing additional materials.
