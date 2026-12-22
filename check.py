"""Check every set in sets.json against the published line tables (standard library only).

python check.py [DIR]     DIR holds NAME.pl files; missing ones are downloaded from
https://ericmoorhouse.org/pub/planes16/planes/NAME

A table has 273 lines of 17 points, 0-based. A name with an extra leading d is the dual
plane: its points are the row numbers of the original table, its lines the original points.
"""
import collections, hashlib, itertools, json, os, sys, urllib.request

BASE = "https://ericmoorhouse.org/pub/planes16/planes/"
SELF = {"desarg", "demp", "dsfp"}          # names that start with d but are not duals
data = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sets.json")))
folder = sys.argv[1] if len(sys.argv) > 1 else "planes"
os.makedirs(folder, exist_ok=True)
cache = {}

def plane(name):
    if name not in cache:
        path = os.path.join(folder, name + ".pl")
        if not os.path.exists(path):
            with urllib.request.urlopen(BASE + name) as r, open(path, "wb") as f:
                f.write(r.read())
        rows = [list(map(int, l.split())) for l in open(path) if l.strip()]
        digest = hashlib.sha256(json.dumps(rows).encode()).hexdigest()
        assert digest == data["sha256_of_line_table"][name], "table changed: " + name
        # projective plane of order 16: 273 blocks of 17 points, every pair exactly once
        assert len(rows) == 273 and all(len(set(l)) == 17 for l in rows)
        pairs = {(min(p), max(p)) for l in rows for p in itertools.combinations(l, 2)}
        assert len(pairs) == 273 * 272 // 2 == 273 * 136 and {x for l in rows for x in l} == set(range(273))
        cache[name] = rows
    return cache[name]

def blocks(name):
    if name in SELF or not name.startswith("d"):
        return plane(name)
    rows = plane(name[1:])
    dual = [[] for _ in range(273)]
    for i, l in enumerate(rows):
        for p in l:
            dual[p].append(i)
    return dual

for key, cap in (("cap5", 5), ("cap4", 4)):
    for name, s in data[key].items():
        S = set(s)
        assert len(S) == len(s) and S <= set(range(273))
        c = collections.Counter(len(S.intersection(b)) for b in blocks(name))
        assert min(c) >= 1 and max(c) <= cap, (name, c)
        print(key, name, "size", len(S), "line intersections", dict(sorted(c.items())))
print("ok:", len(data["cap5"]), "sets with at most 5 per line,", len(data["cap4"]), "with at most 4")
