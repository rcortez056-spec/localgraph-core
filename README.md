# LocalGraph Core

A demonstration of agent memory as a knowledge graph, built on Relate by Neo4j for the Relate by Neo4j Hackathon.

## Use case

AI agents forget everything between sessions. LocalGraph Core demonstrates a queryable memory store for an agent: who it knows, what tools it uses, what projects it's building, and how those things connect. Relationships are first-class — not a flat list of facts, but a graph of entities and edges an agent can traverse.

## How it uses Relate

- **Mode:** Directory (`agent_memory.db/`)
- **Why this mode:** No server to spin up. The script runs `relate.exe` as a subprocess, queries the graph, and exits. The graph is kept on disk as a directory of parquet files, so it stays after the script exits and judges can inspect it directly.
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

**What the demo does:** each run clears the graph, reseeds it with the sample data below, and then runs four Cypher queries (node counts, what Ramon uses, what the project demonstrates, and a multi-hop path from person to project to concept to technology). It is a small demonstration of modeling connected context, not a full agent loop.

## Where the data lives

`agent_memory.db/` - committed to this repo. Judges can inspect the parquet files directly or rerun the script, which rebuilds the graph from scratch each time.

**Sample data:** the graph is illustrative. "Acme Startup" is a made-up example client, not a real company.

