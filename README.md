# LocalGraph Core

Persistent agent memory as a knowledge graph — powered by Relate by Neo4j.

## Use case

AI agents forget everything between sessions. LocalGraph Core gives an agent a persistent, queryable memory store: who it knows, what tools it uses, what projects it's building, and how those things connect. Relationships are first-class — not a flat list of facts, but a graph of entities and edges an agent can traverse.

## How it uses Relate

- **Mode:** Single file (directory store — `agent_memory.db/`)
- **Why this mode:** No server to spin up. The agent runs `relate.exe` as a subprocess, queries the graph, and exits. The store persists on disk between runs.
- **What the graph models:** People, Technologies, Projects, and Concepts — connected by relationships like `USES`, `BUILDING`, `POWERED_BY`, `DEMONSTRATES`, and `IMPLEMENTED_WITH`.

## Setup and run

**Prerequisites**
- Python 3.8+
- Windows x64 (relate.exe is the Relate by Neo4j v1.4.0 Windows AMD64 binary — included in this repo)

**Run**
```bash
git clone https://github.com/rcortez056-spec/localgraph-core
cd localgraph-core
python agent_memory.py
```

No pip installs needed. No server. Relate runs embedded via the included binary.

## Where the data lives

`agent_memory.db/` — committed to this repo. Judges can inspect the parquet files directly or rerun the script to rebuild the graph from scratch.

