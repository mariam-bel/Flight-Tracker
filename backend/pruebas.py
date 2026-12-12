"""d = {"states": None}

print(d.get("states", []))
print(d["states"] or [])
"""

d = {}

print(d.get("states") or [])
print(d["states"] or [])