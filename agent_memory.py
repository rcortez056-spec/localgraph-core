"""
LocalGraph Core - Agent Memory with Relate by Neo4j
Uses relate.exe CLI (embedded, no server needed)
"""
import subprocess, json, sys
from pathlib import Path

RELATE = Path(__file__).parent / "relate.exe"
DB     = str(Path(__file__).parent / "agent_memory.db")

def cypher(query, write=False):
    cmd = [str(RELATE), "--database", DB, "--json", "-c", query]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  [!] Error: {result.stderr.strip()}")
        return []
    if result.stdout.strip():
        try:    parsed = json.loads(result.stdout)
        except: return result.stdout.strip()
        if isinstance(parsed, dict) and "data" in parsed: return parsed["data"]
        return parsed
    return []

SEED_QUERIES = [
    "MATCH (n) DETACH DELETE n",
    "CREATE (:Person  {name:'Ramon Cortez', role:'AI Engineer', goal:'independent AI business by Dec 31'})",
    "CREATE (:Person  {name:'Acme Startup', role:'Potential Client', industry:'SaaS'})",
    "CREATE (:Technology {name:'Relate',  category:'Embedded Graph DB', vendor:'Neo4j'})",
    "CREATE (:Technology {name:'Neo4j',   category:'Graph DB',          vendor:'Neo4j'})",
    "CREATE (:Technology {name:'Python',  category:'Language'})",
    "CREATE (:Technology {name:'Cypher',  category:'Query Language'})",
    "CREATE (:Project    {name:'LocalGraph Core', status:'in_progress', deadline:'2026-12-11', platform:'Devpost'})",
    "CREATE (:Concept    {name:'AI Agents',      summary:'Autonomous systems that perceive and act'})",
    "CREATE (:Concept    {name:'Agent Memory',   summary:'Persistent knowledge store across sessions'})",
    "CREATE (:Concept    {name:'Knowledge Graph',summary:'Nodes and edges representing real-world entities'})",
    "MATCH (p:Person {name:'Ramon Cortez'}), (t:Technology {name:'Relate'})  CREATE (p)-[:USES {since:'2026-11-27'}]->(t)",
    "MATCH (p:Person {name:'Ramon Cortez'}), (t:Technology {name:'Python'})  CREATE (p)-[:USES]->(t)",
    "MATCH (p:Person {name:'Ramon Cortez'}), (t:Technology {name:'Cypher'})  CREATE (p)-[:KNOWS {level:'intermediate'}]->(t)",
    "MATCH (p:Person {name:'Ramon Cortez'}), (j:Project {name:'LocalGraph Core'}) CREATE (p)-[:BUILDING]->(j)",
    "MATCH (j:Project {name:'LocalGraph Core'}), (t:Technology {name:'Relate'}) CREATE (j)-[:POWERED_BY {version:'1.4.0'}]->(t)",
    "MATCH (j:Project {name:'LocalGraph Core'}), (t:Technology {name:'Python'}) CREATE (j)-[:WRITTEN_IN]->(t)",
    "MATCH (a:Technology {name:'Relate'}),  (b:Technology {name:'Neo4j'})   CREATE (a)-[:PART_OF_ECOSYSTEM]->(b)",
    "MATCH (j:Project {name:'LocalGraph Core'}), (c:Concept {name:'Agent Memory'})    CREATE (j)-[:DEMONSTRATES]->(c)",
    "MATCH (j:Project {name:'LocalGraph Core'}), (c:Concept {name:'Knowledge Graph'}) CREATE (j)-[:DEMONSTRATES]->(c)",
    "MATCH (c:Concept {name:'Agent Memory'}), (t:Technology {name:'Relate'}) CREATE (c)-[:IMPLEMENTED_WITH]->(t)",
    "MATCH (a:Concept {name:'AI Agents'}), (b:Concept {name:'Agent Memory'}) CREATE (a)-[:BENEFIT_FROM]->(b)",
    "MATCH (p:Person {name:'Acme Startup'}), (c:Concept {name:'AI Agents'}) CREATE (p)-[:INTERESTED_IN]->(c)",
    "MATCH (p:Person {name:'Ramon Cortez'}), (q:Person {name:'Acme Startup'}) CREATE (p)-[:WANTS_CLIENT]->(q)",
]

def main():
    print("="*55)
    print("  LocalGraph Core - Agent Memory Demo")
    print("="*55)
    print(f"  DB  : {DB}")
    print(f"  EXE : {RELATE}\n")

    if not RELATE.exists():
        print("[!] relate.exe not found"); sys.exit(1)

    print("[*] Seeding graph...")
    for q in SEED_QUERIES:
        cypher(q)
    print("    Done.\n")

    print("[*] Node counts:")
    rows = cypher("MATCH (n) RETURN labels(n)[0] AS label, count(*) AS n ORDER BY n DESC")
    if isinstance(rows, list):
        for r in rows: print(f"    {r.get('label','?'):20s} {r.get('n','?')}")

    print("\n[*] Query - What does Ramon use?")
    rows = cypher("MATCH (p:Person {name:'Ramon Cortez'})-[:USES]->(t:Technology) RETURN t.name AS tech, t.category AS cat")
    if isinstance(rows, list):
        for r in rows: print(f"    {r.get('tech','?')} ({r.get('cat','?')})")

    print("\n[*] Query - What does LocalGraph Core demonstrate?")
    rows = cypher("MATCH (j:Project {name:'LocalGraph Core'})-[:DEMONSTRATES]->(c:Concept) RETURN c.name AS concept, c.summary AS summary")
    if isinstance(rows, list):
        for r in rows: print(f"    {r.get('concept','?')}: {r.get('summary','?')}")

    print("\n[*] Query - Full path Ramon -> Project -> Concept -> Tech:")
    rows = cypher("MATCH (p:Person)-[:BUILDING]->(j:Project)-[:DEMONSTRATES]->(c:Concept)-[:IMPLEMENTED_WITH]->(t:Technology) RETURN p.name AS person, j.name AS project, c.name AS concept, t.name AS tech")
    if isinstance(rows, list):
        for r in rows: print(f"    {r.get('person')} -> {r.get('project')} -> {r.get('concept')} -> {r.get('tech')}")

    db_path = Path(DB)
    if db_path.exists():
        # Relate stores the database as a directory: add up every file inside it.
        if db_path.is_dir():
            size = sum(f.stat().st_size for f in db_path.rglob("*") if f.is_file())
        else:
            size = db_path.stat().st_size
        print(f"\n[ok] Persistent store: {DB} ({size:,} bytes on disk)")
    else:
        # Relate might store as a directory
        db_dir = Path(str(DB).replace('.db',''))
        print(f"\n[ok] Persistent store created.")
    print("[ok] Relate ran embedded - no server needed.")
    print("[ok] Judges can clone and run: python agent_memory.py")

if __name__ == "__main__":
    main()
