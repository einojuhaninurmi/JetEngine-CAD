"""Compare the two assembly trees exported for this model. Python 3.9+."""
import csv
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
ROOT = ("Assembly", "Jet_engine")


def rows(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream)


def native_key(filename, config="Default"):
    """Match the naming convention observed in this STEP export."""
    stem, suffix = filename.rsplit(".", 1)
    kind = {"sldprt": "Part", "sldasm": "Assembly"}[suffix.lower()]
    return kind, stem if config == "Default" else f"{stem}_{config}"


def add(tree, parent, child, count):
    if child in tree[parent] or int(count) <= 0:
        raise ValueError(f"Duplicate row or invalid quantity: {parent} -> {child}")
    tree[parent][child] = int(count)


def read_native():
    source = list(rows("solidworks.csv"))
    # Each subassembly in this snapshot uses a single configuration.
    parents = {"Jet_engine.SLDASM": ROOT}
    for r in source:
        child = native_key(r["component"], r["configuration"])
        if child[0] == "Assembly" and parents.setdefault(r["component"], child) != child:
            raise ValueError(f"Multiple configurations for {child}")
    tree = defaultdict(dict)
    for r in source:
        child = native_key(r["component"], r["configuration"])
        add(tree, parents[r["parent"]], child, r["quantity_per_parent"])
    return dict(tree)


def read_step():
    tree = defaultdict(dict)
    by_id, by_key = {}, {}
    for r in rows("step.csv"):
        parent = ("Assembly", r["parent"])
        child = (r["kind"], r["child"])
        for key, uid in [(parent, r["parent_id"]), (child, r["child_id"])]:
            if by_id.setdefault(uid, key) != key or by_key.setdefault(key, uid) != uid:
                raise ValueError(f"Ambiguous STEP definition: {uid}, {key}")
        add(tree, parent, child, r["quantity_per_parent"])
    return dict(tree)


def expand(tree):
    parts, subassemblies = Counter(), Counter()

    def visit(parent, copies, path):
        if parent in path:
            raise ValueError(f"Cycle at {parent}")
        for child, qty in tree[parent].items():
            total = copies * qty
            if child[0] == "Assembly":
                subassemblies[child] += total
                visit(child, total, path | {parent})
            else:
                parts[child] += total

    visit(ROOT, 1, set())
    if set(tree) != set(subassemblies) | {ROOT}:
        raise ValueError("Unreachable assembly")
    return parts, subassemblies


def main():
    native, step = read_native(), read_step()
    for parent in sorted(native.keys() | step.keys()):
        if native.get(parent) != step.get(parent):
            raise ValueError(f"STEP children or quantities differ for {parent}")
    parts, subs = expand(step)
    inventory = {}
    for row in rows("parts.csv"):
        key = native_key(row["file"], row["configuration"])
        if key in inventory:
            raise ValueError(f"Duplicate parts list row: {key}")
        inventory[key] = int(row["quantity"])
    if parts != inventory:
        raise ValueError("Expanded quantities differ from the flat parts list")
    print(f"Matched {sum(map(len, step.values()))} parent/child rows across {len(step)} assemblies.")
    print(f"{sum(parts.values())} part occurrences, {len(parts)} part/configuration combinations.")
    print(f"{sum(subs.values())} subassembly occurrences excluding the root.")


if __name__ == "__main__":
    main()
