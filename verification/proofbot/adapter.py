"""Extract the reachable dependency slice of a ProofBot 1.0 ledger. Never upgrades evidence."""
import json
from graphlib import TopologicalSorter

def certificate(ledger, roots):
    if ledger["schema_version"] != "1.0" or not roots:
        raise ValueError("expected a 1.0 ledger and at least one root")
    table = {}
    for row in ledger["claims"]:
        key = row["id"]
        if not isinstance(key, str) or not key or key in table:
            raise ValueError("missing or ambiguous claim id")
        table[key] = row
    graph, todo = {}, list(roots)
    while todo:
        key = todo.pop()
        if key in graph:
            continue
        row = table[key]
        deps = row.get("depends_on", [])
        if not isinstance(deps, list) or any(not isinstance(d, str) for d in deps):
            raise ValueError("invalid prerequisites")
        graph[key] = deps
        todo.extend(deps)
    rows = [dict(key=k, rank=i, deps=graph[k], status=table[k]["status"],
                 tags=table[k].get("tags", []))
            for i,k in enumerate(TopologicalSorter(graph).static_order())]
    return dict(roots=list(roots), rows=rows)

if __name__ == "__main__":
    import sys
    print(json.dumps(certificate(json.load(sys.stdin), sys.argv[1:])))


def incremental(ledger, roots, edits):
    """Propagate edited IDs through the new live DAG in topological order."""
    result = certificate(ledger,roots)
    if isinstance(edits, str):
        raise ValueError("expected a collection of IDs")
    edits = set(edits)
    if any(type(k) is not str or not k for k in edits):
        raise ValueError("invalid edited ID")
    dirty = {}
    for r in result["rows"]:
        if r["key"] in edits or any(k in dirty for k in r["deps"]):
            dirty[r["key"]] = None
    return dict(result, edits=sorted(edits), dirty=list(dirty))


def optimize(roots, rules):
    """Exact small-instance planner. IDs identify derivations, keys identify claims."""
    import subprocess
    from pathlib import Path
    result = subprocess.run(['lean','--run','Main.lean','optimize'],
        cwd=Path(__file__).parent, input=json.dumps(dict(roots=roots,rules=rules))+'\n',
        text=True,capture_output=True)
    if result.returncode==1 and result.stdout.strip()=='UNSAT':
        return None
    result.check_returncode()
    return json.loads(result.stdout)


def branch_bound(roots,rules,history=None):
    """Find a candidate by depth first search, then check it with Main.lean bound."""
    import subprocess
    from pathlib import Path
    roots,rules = list(roots),list(rules)
    if len({r['id'] for r in rules})!=len(rules):
        raise ValueError("ambiguous rule")
    if any(type(r['cost']) is not int or r['cost']<0 for r in rules):
        raise ValueError("nonnegative integer costs required")
    original = dict(roots=roots,rules=rules,history=history)
    if history is not None:
        cache = {r['key'] for r in history['rows']} - set(history['dirty'])
        roots = [k for k in roots if k not in cache]
        rules = [dict(r,deps=[k for k in r['deps'] if k not in cache]) for r in rules]
    best = None
    cap = sum(r['cost'] for r in rules)+1

    def visit(i,chosen,cost):
        nonlocal best,cap
        if cost>=cap:
            return
        todo = [(k,None) for k in roots]
        todo.extend((k,r['rank']) for r in chosen for k in r['deps'])
        def covers(r,k,t):
            return r['key']==k and (t is None or r['rank']<t)
        missing = [(k,t) for k,t in todo if not any(covers(r,k,t) for r in chosen)]
        if not missing:
            cap,best = cost,[r['id'] for r in chosen]
            return
        if any(not any(covers(r,k,t) and cost+r['cost']<cap for r in rules[i:])
               for k,t in missing):
            return
        visit(i+1,chosen,cost)
        visit(i+1,chosen+[rules[i]],cost+rules[i]['cost'])

    visit(0,[],0)
    data = dict(original,selected=best or [])
    p = subprocess.run(['lean','--run','Main.lean','bound'],cwd=Path(__file__).parent,
        text=True,capture_output=True,input=json.dumps(data)+'\n',check=True)
    if p.stdout.strip()=="UNSAT":
        return None
    return [int(p.stdout),best]
