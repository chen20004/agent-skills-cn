"""Offline BM25F index. The HTML reader consumes the same raw field counts."""
from collections import Counter, defaultdict
import math
import re
import unicodedata

if __package__:
    from .skill_data import HAN
else:
    from skill_data import HAN

WEIGHTS = {"name": 12, "title": 10, "title_zh": 9, "keywords_zh": 7,
           "tags": 5, "description": 3, "description_zh": 2, "body": 1}
WORDS = re.compile(HAN + r"+|[a-z0-9]+")


def stem(word):
    if len(word) <= 3:
        return word
    if word.endswith("ies") and len(word) > 4:
        return word[:-3] + "y"
    if word.endswith(("sses", "ches", "shes", "xes", "zes")):
        return word[:-2]
    if word.endswith("s") and not word.endswith(("ss", "us", "is", "news")):
        word = word[:-1]
    for suffix in ("ing", "ed"):
        if word.endswith(suffix) and len(word) >= len(suffix) + 3:
            word = word[:-len(suffix)]
            if word[-1] == word[-2] and word[-1] in "bdgmnprt":
                word = word[:-1]
            elif word.endswith(("at", "iz", "ur", "us", "ak", "ov", "rit", "duc", "crib")):
                word += "e"
            break
    return word


def tokenize(text):
    for word in WORDS.findall(unicodedata.normalize("NFKC", text).lower()):
        if re.match(HAN, word):
            if len(word) == 1:
                yield word
            for i in range(len(word) - 1):
                yield word[i:i + 2]
        else:
            yield stem(word)


def build_index(skills, root):
    postings = defaultdict(list)
    lengths = []
    for doc, card in enumerate(skills):
        values = dict(card, body=(root / card["path"] / "SKILL.md").read_text(encoding="utf-8"))
        counts = defaultdict(list)
        sizes = []
        for field, key in enumerate(WEIGHTS):
            value = values[key]
            terms = Counter(tokenize(" ".join(value) if isinstance(value, list) else value))
            sizes.append(sum(terms.values()))
            for term, count in terms.items():
                counts[term].extend((field, count))
        lengths.append(sizes)
        for term, fields in counts.items():
            postings[term].append([doc, *fields])
    return {
        "algorithm": "BM25F", "k1": 1.5, "b": 0.75, "weights": WEIGHTS,
        "names": [s["name"] for s in skills], "lengths": lengths,
        "averages": [sum(col) / len(skills) or 1 for col in zip(*lengths)],
        "postings": dict(sorted(postings.items())),
    }


def rank(index, skills, query, *, category=None, tag=None, aliases=None, require_all=False):
    """Return matches in descending BM25F score, then ascending ASCII name.

    With require_all, every whitespace-separated query group must match at
    least one token in a document (keyword search); without it, any term may
    match (natural-language recommendation).
    """
    aliases = aliases or {}
    lookup = {key.lower(): key for key in aliases}
    text = query.strip()
    if not category and text.lower() in lookup:
        category, text = lookup[text.lower()], ""
    category = (category or "").strip().lower()
    tag = (tag or "").strip().lower()
    members = set(aliases.get(lookup.get(category), ()))
    terms = dict.fromkeys(tokenize(text))
    groups = [set(tokenize(part)) for part in text.split()]
    groups = [group for group in groups if group]
    if text and not terms:
        return []
    if index["names"] != [s["name"] for s in skills]:
        raise ValueError("stale search index, run tools/build_catalog.py")
    scores = defaultdict(float)
    matches = defaultdict(list)
    weights = list(index["weights"].values())
    b, k = index["b"], index["k1"]
    for term in terms:
        rows = index["postings"].get(term, ())
        idf = math.log1p((len(skills) - len(rows) + 0.5) / (len(rows) + 0.5))
        for row in rows:
            doc = row[0]
            tf = 0.0
            for i in range(1, len(row), 2):
                field, count = row[i:i + 2]
                norm = 1 - b + b * index["lengths"][doc][field] / index["averages"][field]
                tf += weights[field] * count / norm
            scores[doc] += idf * tf * (k + 1) / (tf + k)
            matches[doc].append(term)
    result = []
    for doc, skill in enumerate(skills):
        if terms and doc not in scores:
            continue
        if require_all and groups and not all(
                group.intersection(matches[doc]) for group in groups):
            continue
        if category and category != skill["category"].lower() and skill["name"] not in members:
            continue
        if tag and all(t.lower() != tag for t in skill["tags"]):
            continue
        score = math.floor(scores[doc] * 1_000_000 + 0.5) / 1_000_000
        result.append(dict(skill, score=score, matched=matches[doc]))
    return sorted(result, key=lambda row: (-row["score"], row["name"]))


def plan(skills, hits):
    """Depth-first postorder of the selected skills and their prerequisite closure."""
    by_name = {s["name"]: s for s in skills}
    chosen = {s["name"]: s for s in hits}
    parents = defaultdict(list)
    visiting, done, order = set(), set(), []

    def visit(name):
        if name in visiting:
            raise ValueError(f"{name}: requires cycle")
        if name in done:
            return
        if name not in by_name:
            raise ValueError(f"{name}: unknown prerequisite")
        visiting.add(name)
        for dependency in by_name[name]["requires"]:
            parents[dependency].append(name)
            visit(dependency)
        visiting.remove(name)
        done.add(name)
        order.append(name)

    for name in chosen:
        visit(name)
    steps = []
    for name in order:
        hit = chosen.get(name, {})
        matched = hit.get("matched", [])
        reasons = []
        if matched:
            reasons.append("命中 " + "、".join(matched))
        if parents[name]:
            reasons.append("前置于 " + "、".join(by_name[p]["title_zh"] for p in parents[name]))
        steps.append(dict(by_name[name], matched=matched, score=hit.get("score", 0),
                          required_by=parents[name], reason="，".join(reasons)))
    return {"steps": steps, "total_minutes": sum(s["minutes"] for s in steps)}
