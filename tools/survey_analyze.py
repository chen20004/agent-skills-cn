#!/usr/bin/env python3
"""Questionnaire data analysis engine (Python standard library only).

Reads a survey export CSV (UTF-8 or GB18030, e.g. from Wenjuanxing or
Excel) plus a JSON codebook config, then writes a cleaned dataset, a
cleaning log, result tables as CSV, and a single-file Chinese HTML
report with three-line tables.

    python tools/survey_analyze.py data.csv --config config.json --out report/

Red lines are behaviour, not advice: missing-option labels such as
"无法判断" are missing, never a middle score; exclusion rules come from
the config written before results are seen and every removed response
carries its reason; nothing is deleted to chase significance; simulated
data must be flagged in the config and is labelled in the report; when
the sample is too small for a method the engine degrades and says why
instead of printing a number anyway.
"""

from __future__ import annotations

import argparse
import csv
import html
import json
import math
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Special functions (from scratch, standard library only)
# ---------------------------------------------------------------------------


def gammaincc(a: float, x: float) -> float:
    """Regularized upper incomplete gamma Q(a, x) = Gamma(a, x)/Gamma(a)."""
    if x < 0 or a <= 0:
        raise ValueError("gammaincc requires a > 0 and x >= 0")
    if x == 0:
        return 1.0
    log_prefactor = -x + a * math.log(x) - math.lgamma(a)
    if x < a + 1.0:
        # Series for P(a, x); Q = 1 - P.
        term = 1.0 / a
        total = term
        n = 1
        while n < 10000:
            term *= x / (a + n)
            total += term
            if abs(term) < abs(total) * 1e-15:
                break
            n += 1
        return max(0.0, min(1.0, 1.0 - total * math.exp(log_prefactor)))
    # Continued fraction for Q(a, x) directly.
    tiny = 1e-300
    b = x + 1.0 - a
    c = 1.0 / tiny
    d = 1.0 / b if b != 0 else 1.0 / tiny
    h = d
    for i in range(1, 10000):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < tiny:
            d = tiny
        c = b + an / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-15:
            break
    return max(0.0, min(1.0, math.exp(log_prefactor) * h))


def _betacf(a: float, b: float, x: float) -> float:
    tiny = 1e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < tiny:
        d = tiny
    d = 1.0 / d
    h = d
    for m in range(1, 10000):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < tiny:
            d = tiny
        c = 1.0 + aa / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < tiny:
            d = tiny
        c = 1.0 + aa / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-15:
            break
    return h


def betainc(a: float, b: float, x: float) -> float:
    """Regularized incomplete beta I_x(a, b)."""
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    log_bt = (
        math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
        + a * math.log(x) + b * math.log1p(-x)
    )
    bt = math.exp(log_bt)
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def chi2_sf(x: float, df: float) -> float:
    return gammaincc(df / 2.0, x / 2.0)


def t_sf_two_sided(t: float, df: float) -> float:
    """Two-sided p-value for a t statistic."""
    if df <= 0:
        return float("nan")
    x = df / (df + t * t)
    return betainc(df / 2.0, 0.5, x)


def f_sf(f: float, df1: float, df2: float) -> float:
    if f < 0 or df1 <= 0 or df2 <= 0:
        return float("nan")
    x = df2 / (df2 + df1 * f)
    return betainc(df2 / 2.0, df1 / 2.0, x)


# ---------------------------------------------------------------------------
# Small dense linear algebra
# ---------------------------------------------------------------------------


def mat_transpose(a):
    return [list(col) for col in zip(*a)]


def mat_mul(a, b):
    bt = mat_transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def mat_vec(a, v):
    return [sum(x * y for x, y in zip(row, v)) for row in a]


def mat_inverse(a):
    """Gauss-Jordan inverse with partial pivoting; None if singular."""
    n = len(a)
    aug = [list(map(float, a[i])) + [1.0 if i == j else 0.0 for j in range(n)]
           for i in range(n)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(aug[r][col]))
        if abs(aug[pivot][col]) < 1e-12:
            return None
        aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [v / scale for v in aug[col]]
        for row in range(n):
            if row != col and aug[row][col] != 0.0:
                factor = aug[row][col]
                aug[row] = [v - factor * p for v, p in zip(aug[row], aug[col])]
    return [row[n:] for row in aug]


def mat_determinant(a):
    """Determinant via LU with partial pivoting; 0.0 if singular."""
    n = len(a)
    m = [list(map(float, row)) for row in a]
    det = 1.0
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(m[r][col]))
        if abs(m[pivot][col]) < 1e-14:
            return 0.0
        if pivot != col:
            m[col], m[pivot] = m[pivot], m[col]
            det = -det
        det *= m[col][col]
        for row in range(col + 1, n):
            factor = m[row][col] / m[col][col]
            for k in range(col, n):
                m[row][k] -= factor * m[col][k]
    return det


def jacobi_eigen(a, tol=1e-12, max_sweeps=200):
    """Eigen-decomposition of a symmetric matrix by cyclic Jacobi rotation.

    Returns (eigenvalues, eigenvectors) sorted by descending eigenvalue;
    eigenvectors[i] is the unit vector for eigenvalues[i].
    """
    n = len(a)
    m = [list(map(float, row)) for row in a]
    v = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for _ in range(max_sweeps):
        off = math.sqrt(sum(m[i][j] ** 2 for i in range(n) for j in range(n) if i != j))
        if off < tol:
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                if abs(m[p][q]) < 1e-15:
                    continue
                theta = 0.5 * math.atan2(2.0 * m[p][q], m[q][q] - m[p][p]) \
                    if m[p][p] != m[q][q] else math.pi / 4.0
                # atan2 form above gives rotation zeroing m[p][q] when using
                # c=cos, s=sin with the update below; verify sign convention:
                # standard Jacobi uses tau = (aqq-app)/(2apq).
                tau = (m[q][q] - m[p][p]) / (2.0 * m[p][q])
                t = math.copysign(1.0, tau) / (abs(tau) + math.sqrt(1.0 + tau * tau)) \
                    if tau != 0 else 1.0
                c = 1.0 / math.sqrt(1.0 + t * t)
                s = t * c
                del theta
                for k in range(n):
                    mkp, mkq = m[k][p], m[k][q]
                    m[k][p] = c * mkp - s * mkq
                    m[k][q] = s * mkp + c * mkq
                for k in range(n):
                    mpk, mqk = m[p][k], m[q][k]
                    m[p][k] = c * mpk - s * mqk
                    m[q][k] = s * mpk + c * mqk
                for k in range(n):
                    vkp, vkq = v[k][p], v[k][q]
                    v[k][p] = c * vkp - s * vkq
                    v[k][q] = s * vkp + c * vkq
    order = sorted(range(n), key=lambda i: m[i][i], reverse=True)
    values = [m[i][i] for i in order]
    vectors = [[v[row][i] for row in range(n)] for i in order]
    return values, vectors


def varimax(loadings, tol=1e-9, max_iter=500):
    """Varimax rotation with Kaiser normalization. loadings: items x factors."""
    p = len(loadings)
    k = len(loadings[0]) if p else 0
    if k < 2:
        return [row[:] for row in loadings]
    communal = [math.sqrt(sum(x * x for x in row)) or 1.0 for row in loadings]
    norm = [[x / communal[i] for x in row] for i, row in enumerate(loadings)]
    for _ in range(max_iter):
        max_angle = 0.0
        for a in range(k - 1):
            for b in range(a + 1, k):
                u = [norm[i][a] ** 2 - norm[i][b] ** 2 for i in range(p)]
                w = [2.0 * norm[i][a] * norm[i][b] for i in range(p)]
                su, sw = sum(u), sum(w)
                num = 2.0 * sum(u[i] * w[i] for i in range(p)) - 2.0 * su * sw / p
                den = sum(u[i] ** 2 - w[i] ** 2 for i in range(p)) \
                    - (su * su - sw * sw) / p
                angle = 0.25 * math.atan2(num, den)
                max_angle = max(max_angle, abs(angle))
                if abs(angle) < 1e-12:
                    continue
                c, s = math.cos(angle), math.sin(angle)
                for i in range(p):
                    la, lb = norm[i][a], norm[i][b]
                    norm[i][a] = c * la + s * lb
                    norm[i][b] = -s * la + c * lb
        if max_angle < tol:
            break
    return [[x * communal[i] for x in row] for i, row in enumerate(norm)]


# ---------------------------------------------------------------------------
# Descriptive statistics
# ---------------------------------------------------------------------------


def mean(xs):
    return sum(xs) / len(xs)


def variance(xs):
    if len(xs) < 2:
        return float("nan")
    m = mean(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def quantile(sorted_xs, q):
    if not sorted_xs:
        return float("nan")
    pos = q * (len(sorted_xs) - 1)
    lo = math.floor(pos)
    hi = math.ceil(pos)
    if lo == hi:
        return sorted_xs[int(pos)]
    return sorted_xs[lo] * (hi - pos) + sorted_xs[hi] * (pos - lo)


def describe(xs, total):
    """xs: observed values; total: denominator for the missing rate."""
    n = len(xs)
    if n == 0:
        return {"n": 0, "mean": None, "sd": None, "median": None, "iqr": None,
                "skewness": None, "kurtosis": None,
                "missing_rate": 1.0 if total else None}
    s = sorted(xs)
    m = mean(xs)
    var = variance(xs)
    sd = math.sqrt(var) if var == var else None
    if n >= 3 and sd:
        m2 = sum((x - m) ** 2 for x in xs) / n
        m3 = sum((x - m) ** 3 for x in xs) / n
        m4 = sum((x - m) ** 4 for x in xs) / n
        skewness = m3 / m2 ** 1.5 if m2 > 0 else None
        kurtosis = m4 / m2 ** 2 - 3.0 if m2 > 0 else None
    else:
        skewness = kurtosis = None
    return {
        "n": n, "mean": m, "sd": sd, "median": quantile(s, 0.5),
        "iqr": quantile(s, 0.75) - quantile(s, 0.25),
        "skewness": skewness, "kurtosis": kurtosis,
        "missing_rate": (total - n) / total if total else None,
    }


def pearson(xs, ys):
    n = len(xs)
    if n < 3:
        return None
    mx, my = mean(xs), mean(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    if sxx <= 0 or syy <= 0:
        return None
    r = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / math.sqrt(sxx * syy)
    r = max(-1.0, min(1.0, r))
    if abs(r) >= 1.0:
        p = 0.0
    else:
        t = r * math.sqrt((n - 2) / (1.0 - r * r))
        p = t_sf_two_sided(t, n - 2)
    if n > 3 and abs(r) < 1.0:
        z = math.atanh(r)
        se = 1.0 / math.sqrt(n - 3)
        ci = (math.tanh(z - 1.959964 * se), math.tanh(z + 1.959964 * se))
    else:
        ci = (None, None)
    return {"r": r, "p": p, "n": n, "ci_low": ci[0], "ci_high": ci[1]}


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    out = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            out[order[k]] = avg
        i = j + 1
    return out


def spearman(xs, ys):
    if len(xs) < 3:
        return None
    return pearson(ranks(xs), ranks(ys))


# ---------------------------------------------------------------------------
# Input and cleaning
# ---------------------------------------------------------------------------


def read_csv_rows(path: Path):
    """Read CSV as UTF-8 (BOM tolerated), falling back to GB18030."""
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            text = raw.decode(encoding)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise ValueError(f"无法以 UTF-8 或 GB18030 解码 {path}")
    lines = text.splitlines()
    reader = csv.DictReader(lines)
    if not reader.fieldnames:
        raise ValueError("CSV 没有表头行")
    fieldnames = [name.strip() for name in reader.fieldnames]
    rows = []
    for record in reader:
        row = {}
        for original, clean in zip(reader.fieldnames, fieldnames):
            value = record.get(original)
            row[clean] = value.strip() if isinstance(value, str) else value
        rows.append(row)
    return fieldnames, rows


def parse_duration(value):
    if value is None or value == "":
        return None
    try:
        return float(str(value).replace("秒", "").strip())
    except ValueError:
        return None


class SurveyData:
    """Cleaned responses: recoded item values, dimension scores, groups."""

    def __init__(self, config, rows):
        self.config = config
        self.dimensions = config["dimensions"]  # name -> [item, ...]
        self.items = [item for items in self.dimensions.values() for item in items]
        scale = config.get("scale", {})
        self.scale_min = float(scale.get("min", 1))
        self.scale_max = float(scale.get("max", 5))
        self.labels = {str(k): float(v) for k, v in scale.get("labels", {}).items()}
        self.missing_labels = {str(x) for x in config.get("missing_labels", [])}
        self.reverse = set(config.get("reverse_items", []))
        self.group_variables = list(config.get("group_variables", []))
        self.raw_count = len(rows)
        self.kept = []       # dicts: id, groups, raw{}, recoded{}, scores{}
        self.excluded = []   # dicts: id, reasons[]
        self.out_of_range = 0
        self._clean(rows)

    def _parse_value(self, value):
        if value is None or value == "" or str(value) in self.missing_labels:
            return None
        if str(value) in self.labels:
            return self.labels[str(value)]
        try:
            number = float(value)
        except (TypeError, ValueError):
            return None
        if number < self.scale_min or number > self.scale_max:
            self.out_of_range += 1
            return None
        return number

    def _clean(self, rows):
        cfg = self.config
        id_column = cfg.get("id_column")
        duration_column = cfg.get("duration_column")
        min_duration = cfg.get("min_duration_seconds")
        straight_min = int(cfg.get("straight_line_min_items", 8))
        pairs = []
        for pair in cfg.get("contradiction_pairs", []):
            if isinstance(pair, dict):
                pairs.append((pair["a"], pair["b"],
                              float(pair.get("max_diff",
                                             0.75 * (self.scale_max - self.scale_min)))))
            else:
                pairs.append((pair[0], pair[1],
                              0.75 * (self.scale_max - self.scale_min)))
        for index, row in enumerate(rows, start=1):
            rid = str(row.get(id_column)) if id_column and row.get(id_column) \
                else str(index)
            raw = {item: self._parse_value(row.get(item)) for item in self.items}
            recoded = {}
            for item, value in raw.items():
                if value is None:
                    recoded[item] = None
                elif item in self.reverse:
                    recoded[item] = self.scale_min + self.scale_max - value
                else:
                    recoded[item] = value
            reasons = []
            if duration_column and min_duration is not None:
                duration = parse_duration(row.get(duration_column))
                if duration is not None and duration < float(min_duration):
                    reasons.append(
                        f"作答时长 {duration:g} 秒，低于预设下限 {min_duration:g} 秒")
            answered = [v for v in raw.values() if v is not None]
            if len(answered) >= straight_min and len(set(answered)) == 1:
                reasons.append(
                    f"全程直选同一选项（{len(answered)} 题均为 {answered[0]:g}）")
            for a, b, max_diff in pairs:
                va, vb = recoded.get(a), recoded.get(b)
                if va is not None and vb is not None and abs(va - vb) > max_diff:
                    reasons.append(
                        f"逻辑矛盾题对 {a}={va:g} 与 {b}={vb:g}，差值超过 {max_diff:g}")
            if reasons:
                self.excluded.append({"id": rid, "reasons": reasons})
                continue
            scores = {}
            for dim, items in self.dimensions.items():
                values = [recoded[i] for i in items if recoded[i] is not None]
                # Mean score; a dimension more than half missing is missing.
                scores[dim] = mean(values) if values and \
                    len(values) * 2 >= len(items) else None
            self.kept.append({
                "id": rid,
                "groups": {g: (row.get(g) or "") for g in self.group_variables},
                "raw": raw, "recoded": recoded, "scores": scores,
            })

    def item_values(self, item):
        return [r["recoded"][item] for r in self.kept if r["recoded"][item] is not None]

    def dimension_values(self, dim):
        return [r["scores"][dim] for r in self.kept if r["scores"][dim] is not None]

    def complete_cases(self, items):
        return [[r["recoded"][i] for i in items] for r in self.kept
                if all(r["recoded"][i] is not None for i in items)]


# ---------------------------------------------------------------------------
# Reliability and validity
# ---------------------------------------------------------------------------


def cronbach_alpha(matrix):
    """matrix: respondents x items, complete cases. None when undefined."""
    if len(matrix) < 3 or len(matrix[0]) < 2:
        return None
    k = len(matrix[0])
    item_vars = [variance([row[j] for row in matrix]) for j in range(k)]
    total_var = variance([sum(row) for row in matrix])
    if not total_var or total_var != total_var:
        return None
    return k / (k - 1) * (1.0 - sum(item_vars) / total_var)


def reliability(data: SurveyData):
    results = []
    for dim, items in data.dimensions.items():
        matrix = data.complete_cases(items)
        alpha = cronbach_alpha(matrix)
        item_rows = []
        for j, item in enumerate(items):
            rest = [sum(row) - row[j] for row in matrix]
            corr = pearson([row[j] for row in matrix], rest)
            reduced = [[row[t] for t in range(len(items)) if t != j]
                       for row in matrix]
            alpha_deleted = cronbach_alpha(reduced) if len(items) > 2 else None
            drags = bool(
                (alpha is not None and alpha_deleted is not None
                 and alpha_deleted > alpha)
                or (corr is not None and corr["r"] < 0.30))
            item_rows.append({
                "dimension": dim, "item": item, "n": len(matrix),
                "item_total_r": corr["r"] if corr else None,
                "alpha_if_deleted": alpha_deleted, "drags_reliability": drags,
            })
        results.append({"dimension": dim, "items": items, "n": len(matrix),
                        "alpha": alpha, "item_rows": item_rows})
    return results


def correlation_matrix(matrix):
    p = len(matrix[0])
    cols = [[row[j] for row in matrix] for j in range(p)]
    out = [[1.0] * p for _ in range(p)]
    for i in range(p):
        for j in range(i + 1, p):
            result = pearson(cols[i], cols[j])
            r = result["r"] if result else 0.0
            out[i][j] = out[j][i] = r
    return out


def kmo(matrix):
    """Overall KMO and per-item MSA from a correlation matrix."""
    inverse = mat_inverse(matrix)
    if inverse is None:
        return None, None
    p = len(matrix)
    partial = [[0.0] * p for _ in range(p)]
    for i in range(p):
        for j in range(p):
            if i != j:
                denom = math.sqrt(inverse[i][i] * inverse[j][j])
                partial[i][j] = -inverse[i][j] / denom if denom else 0.0
    def ratio(indices):
        r2 = sum(matrix[i][j] ** 2 for i in indices for j in range(p) if i != j)
        q2 = sum(partial[i][j] ** 2 for i in indices for j in range(p) if i != j)
        return r2 / (r2 + q2) if (r2 + q2) > 0 else None
    return ratio(range(p)), [ratio([i]) for i in range(p)]


def validity(data: SurveyData):
    """KMO/Bartlett/EFA with explicit degradation. Returns a dict."""
    items = data.items
    matrix = data.complete_cases(items)
    n, p = len(matrix), len(items)
    result = {"n": n, "p": p, "items": items, "notes": [],
              "kmo": None, "msa": None, "bartlett": None, "efa": None}
    min_per_item = float(data.config.get("min_cases_per_item_for_efa", 5))
    if n <= p:
        result["notes"].append(
            f"完整答卷 n={n} 不多于题项数 p={p}，相关矩阵不可靠，"
            "KMO、Bartlett 与因子分析全部跳过。")
        return result
    corr = correlation_matrix(matrix)
    result["kmo"], result["msa"] = kmo(corr)
    if result["kmo"] is None:
        result["notes"].append("相关矩阵奇异（题项间完全共线），KMO 无法计算。")
    det = mat_determinant(corr)
    if det > 0:
        chi2 = -(n - 1 - (2 * p + 5) / 6.0) * math.log(det)
        df = p * (p - 1) // 2
        result["bartlett"] = {"chi2": chi2, "df": df, "p": chi2_sf(chi2, df)}
    else:
        result["notes"].append("相关矩阵行列式不为正，Bartlett 球形检验无法计算。")
    if n < min_per_item * p:
        result["notes"].append(
            f"样本量 n={n} 低于每题 {min_per_item:g} 份的下限（需 {min_per_item * p:g} 份），"
            "探索性因子分析降级跳过；KMO 与 Bartlett 仅作参考。")
        return result
    if n < 10 * p:
        result["notes"].append(
            f"样本量 n={n} 未达每题 10 份的常用标准，因子结构只作探索参考，"
            "不能当作量表结构的验证性证据。")
    values, vectors = jacobi_eigen(corr)
    configured = data.config.get("factor_count")
    if configured:
        k = max(1, min(int(configured), p))
    else:
        k = max(1, sum(1 for v in values if v > 1.0))
    loadings = [[vectors[f][i] * math.sqrt(max(values[f], 0.0))
                 for f in range(k)] for i in range(p)]
    rotated = varimax(loadings)
    # Order rotated factors by explained variance, fix signs for readability.
    ss = [sum(rotated[i][f] ** 2 for i in range(p)) for f in range(k)]
    order = sorted(range(k), key=lambda f: ss[f], reverse=True)
    rotated = [[row[f] for f in order] for row in rotated]
    ss = [ss[f] for f in order]
    for f in range(k):
        pivot = max(range(p), key=lambda i: abs(rotated[i][f]))
        if rotated[pivot][f] < 0:
            for i in range(p):
                rotated[i][f] = -rotated[i][f]
    result["efa"] = {
        "eigenvalues": values, "factor_count": k, "loadings": rotated,
        "communalities": [sum(x * x for x in row) for row in rotated],
        "variance_explained": [s / p for s in ss],
    }
    return result


# ---------------------------------------------------------------------------
# Inference: regression and group differences
# ---------------------------------------------------------------------------


def ols(y, x_columns, names, _diagnostics=True):
    """OLS with intercept. x_columns: list of predictor columns."""
    n = len(y)
    k = len(x_columns)
    if n <= k + 2:
        return None
    design = [[1.0] + [col[i] for col in x_columns] for i in range(n)]
    xtx = mat_mul(mat_transpose(design), design)
    xtx_inv = mat_inverse(xtx)
    if xtx_inv is None:
        return None
    beta = mat_vec(xtx_inv, mat_vec(mat_transpose(design), y))
    fitted = mat_vec(design, beta)
    residuals = [y[i] - fitted[i] for i in range(n)]
    df_resid = n - k - 1
    sse = sum(e * e for e in residuals)
    sst = sum((v - mean(y)) ** 2 for v in y)
    mse = sse / df_resid
    r2 = 1.0 - sse / sst if sst > 0 else None
    adj_r2 = 1.0 - (1.0 - r2) * (n - 1) / df_resid if r2 is not None else None
    if r2 is not None and k > 0 and r2 < 1.0:
        f_stat = (r2 / k) / ((1.0 - r2) / df_resid)
        f_p = f_sf(f_stat, k, df_resid)
    elif r2 == 1.0:
        f_stat, f_p = float("inf"), 0.0
    else:
        f_stat = f_p = None
    sd_y = math.sqrt(variance(y)) if variance(y) == variance(y) else None
    rows = []
    for j, name in enumerate(["(截距)"] + names):
        se = math.sqrt(max(mse * xtx_inv[j][j], 0.0))
        t = beta[j] / se if se > 0 else None
        std_beta = None
        if j > 0 and sd_y:
            sd_x = math.sqrt(variance(x_columns[j - 1]))
            std_beta = beta[j] * sd_x / sd_y
        rows.append({"term": name, "coef": beta[j], "se": se, "t": t,
                     "p": t_sf_two_sided(t, df_resid) if t is not None else None,
                     "std_beta": std_beta, "vif": None})
    for j in range(k):
        others = [x_columns[t] for t in range(k) if t != j]
        if not others:
            rows[j + 1]["vif"] = 1.0
            continue
        aux = ols(x_columns[j], others, [names[t] for t in range(k) if t != j], _diagnostics=False)
        aux_r2 = aux["r2"] if aux else None
        rows[j + 1]["vif"] = 1.0 / (1.0 - aux_r2) \
            if aux_r2 is not None and aux_r2 < 1.0 else float("inf")
    # Residual rough checks: Jarque-Bera normality, Breusch-Pagan.
    desc = describe(residuals, n)
    jb = jb_p = None
    if desc["skewness"] is not None and desc["kurtosis"] is not None:
        jb = n / 6.0 * (desc["skewness"] ** 2 + desc["kurtosis"] ** 2 / 4.0)
        jb_p = chi2_sf(jb, 2)
    bp = bp_p = None
    aux = ols([e * e for e in residuals], x_columns, names, _diagnostics=False) if _diagnostics else None
    if aux and aux["r2"] is not None:
        bp = n * aux["r2"]
        bp_p = chi2_sf(bp, k)
    return {"n": n, "rows": rows, "r2": r2, "adj_r2": adj_r2,
            "f": f_stat, "f_p": f_p, "df_model": k, "df_resid": df_resid,
            "jb": jb, "jb_p": jb_p, "bp": bp, "bp_p": bp_p}


def welch_t(a, b):
    na, nb = len(a), len(b)
    if na < 2 or nb < 2:
        return None
    ma, mb = mean(a), mean(b)
    va, vb = variance(a), variance(b)
    se2 = va / na + vb / nb
    if se2 <= 0:
        return None
    t = (ma - mb) / math.sqrt(se2)
    df = se2 ** 2 / ((va / na) ** 2 / (na - 1) + (vb / nb) ** 2 / (nb - 1))
    pooled = math.sqrt(((na - 1) * va + (nb - 1) * vb) / (na + nb - 2))
    d = (ma - mb) / pooled if pooled > 0 else None
    return {"t": t, "df": df, "p": t_sf_two_sided(t, df), "cohens_d": d}


def one_way_anova(groups):
    """groups: list of value lists (each n >= 2)."""
    k = len(groups)
    n = sum(len(g) for g in groups)
    if k < 2 or n <= k:
        return None
    grand = mean([v for g in groups for v in g])
    ss_between = sum(len(g) * (mean(g) - grand) ** 2 for g in groups)
    ss_within = sum(sum((v - mean(g)) ** 2 for v in g) for g in groups)
    ss_total = ss_between + ss_within
    if ss_within <= 0 or ss_total <= 0:
        return None
    f_stat = (ss_between / (k - 1)) / (ss_within / (n - k))
    return {"f": f_stat, "df1": k - 1, "df2": n - k,
            "p": f_sf(f_stat, k - 1, n - k), "eta2": ss_between / ss_total}


def group_differences(data: SurveyData):
    rows = []
    for variable in data.group_variables:
        for dim in data.dimensions:
            buckets = {}
            for record in data.kept:
                score = record["scores"][dim]
                label = record["groups"].get(variable, "")
                if score is not None and label != "":
                    buckets.setdefault(label, []).append(score)
            usable = {label: vals for label, vals in sorted(buckets.items())
                      if len(vals) >= 2}
            dropped = [label for label in buckets if label not in usable]
            base = {"variable": variable, "dimension": dim,
                    "groups": "; ".join(
                        f"{label}(n={len(vals)}, M={mean(vals):.3f})"
                        for label, vals in usable.items()),
                    "n": sum(len(v) for v in usable.values()),
                    "note": ("样本量不足 2 的组别已排除：" + "、".join(dropped))
                    if dropped else ""}
            if len(usable) == 2:
                (la, a), (lb, b) = list(usable.items())
                test = welch_t(a, b)
                rows.append({**base, "test": f"Welch t（{la} vs {lb}）",
                             "statistic": test["t"] if test else None,
                             "df": test["df"] if test else None,
                             "p": test["p"] if test else None,
                             "effect": test["cohens_d"] if test else None,
                             "effect_name": "Cohen's d"})
            elif len(usable) > 2:
                test = one_way_anova(list(usable.values()))
                rows.append({**base, "test": "单因素方差分析",
                             "statistic": test["f"] if test else None,
                             "df": f"{test['df1']}, {test['df2']}" if test else None,
                             "p": test["p"] if test else None,
                             "effect": test["eta2"] if test else None,
                             "effect_name": "eta²"})
            else:
                rows.append({**base, "test": "未检验（有效组别不足 2 个）",
                             "statistic": None, "df": None, "p": None,
                             "effect": None, "effect_name": ""})
    return rows


# ---------------------------------------------------------------------------
# Dimension-level correlations and configured regression
# ---------------------------------------------------------------------------


def dimension_correlations(data: SurveyData):
    dims = list(data.dimensions)
    rows = []
    for i, a in enumerate(dims):
        for b in dims[i + 1:]:
            pairs = [(r["scores"][a], r["scores"][b]) for r in data.kept
                     if r["scores"][a] is not None and r["scores"][b] is not None]
            xs = [p[0] for p in pairs]
            ys = [p[1] for p in pairs]
            rows.append({"a": a, "b": b, "n": len(pairs),
                         "pearson": pearson(xs, ys),
                         "spearman": spearman(xs, ys)})
    return rows


def configured_regression(data: SurveyData):
    spec = data.config.get("regression")
    if not spec:
        return None, "配置未指定回归模型（regression），跳过回归分析。"
    dependent = spec["dependent"]
    predictors = list(spec["predictors"])

    def value(record, name):
        if name in data.dimensions:
            return record["scores"][name]
        return record["recoded"].get(name)

    rows = [r for r in data.kept
            if value(r, dependent) is not None
            and all(value(r, p) is not None for p in predictors)]
    y = [value(r, dependent) for r in rows]
    columns = [[value(r, p) for r in rows] for p in predictors]
    result = ols(y, columns, predictors)
    if result is None:
        return None, (f"回归样本量 n={len(rows)} 不足以估计 {len(predictors)} 个"
                      "自变量（或自变量完全共线），回归降级跳过。")
    result["dependent"] = dependent
    result["predictors"] = predictors
    return result, None


# ---------------------------------------------------------------------------
# Output helpers
# ---------------------------------------------------------------------------


def fmt(value, digits=3):
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "—"
    if isinstance(value, float) and math.isinf(value):
        return "∞"
    if isinstance(value, (int, float)):
        return f"{value:.{digits}f}"
    return str(value)


def fmt_p(p):
    if p is None or (isinstance(p, float) and math.isnan(p)):
        return "—"
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def write_csv(path: Path, fieldnames, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: ("" if row.get(key) is None else row.get(key))
                             for key in fieldnames})


def esc(text):
    return html.escape(str(text), quote=True)


def html_table(headers, rows):
    head = "".join(f"<th>{esc(h)}</th>" for h in headers)
    body = ""
    for row in rows:
        body += "<tr>" + "".join(f"<td>{esc(cell)}</td>" for cell in row) + "</tr>"
    return (f'<table class="three-line"><thead><tr>{head}</tr></thead>'
            f"<tbody>{body}</tbody></table>")


def alpha_band(alpha):
    if alpha is None:
        return "无法计算"
    if alpha >= 0.9:
        return "很高"
    if alpha >= 0.8:
        return "良好"
    if alpha >= 0.7:
        return "可接受"
    if alpha >= 0.6:
        return "偏低，需谨慎解释"
    return "不足，该维度得分不宜直接用于假设检验"


def kmo_band(kmo_value):
    if kmo_value is None:
        return "无法计算"
    if kmo_value >= 0.9:
        return "极适合"
    if kmo_value >= 0.8:
        return "适合"
    if kmo_value >= 0.7:
        return "尚可"
    if kmo_value >= 0.6:
        return "勉强"
    return "不适合做因子分析"


def build_report(data, descriptives_items, descriptives_dims, reliability_rows,
                 validity_result, correlations, regression, regression_note,
                 group_rows):
    cfg = data.config
    title = cfg.get("title", "问卷数据分析报告")
    parts = []
    parts.append("<!DOCTYPE html><html lang=\"zh-CN\"><head><meta charset=\"utf-8\">"
                 f"<title>{esc(title)}</title><style>"
                 "body{font-family:'Noto Sans SC','Microsoft YaHei',sans-serif;"
                 "max-width:960px;margin:2em auto;padding:0 1em;line-height:1.7;"
                 "color:#1a1a1a}h1{font-size:1.5em}h2{font-size:1.2em;margin-top:1.8em}"
                 "table.three-line{border-collapse:collapse;margin:0.8em 0;width:100%}"
                 "table.three-line th{border-top:2px solid #000;"
                 "border-bottom:1px solid #000;padding:0.35em 0.6em;text-align:left}"
                 "table.three-line td{padding:0.3em 0.6em}"
                 "table.three-line tbody tr:last-child td"
                 "{border-bottom:2px solid #000}"
                 ".note{color:#444}.warn{background:#fff4e0;border-left:4px solid "
                 "#e08a00;padding:0.6em 1em}.sim{background:#fde8e8;border-left:4px "
                 "solid #c00;padding:0.6em 1em;font-weight:bold}"
                 ".interp{margin:0.4em 0 1.2em}</style></head><body>")
    parts.append(f"<h1>{esc(title)}</h1>")
    if cfg.get("simulated"):
        parts.append('<p class="sim">注意：本报告基于模拟数据，仅用于检验分析流程，'
                     "不得作为研究结果引用。</p>")
    kept_n = len(data.kept)
    parts.append("<h2>样本与清洗</h2>")
    parts.append(
        f"<p>共回收答卷 {data.raw_count} 份。按配置中预先写明的规则剔除 "
        f"{len(data.excluded)} 份（逐条理由见 cleaning_log.csv），"
        f"有效答卷 {kept_n} 份，有效率 "
        f"{(kept_n / data.raw_count * 100 if data.raw_count else 0):.1f}%。"
        f"超出量表范围的取值 {data.out_of_range} 个已按缺失处理；"
        "「无法判断」类缺失选项按缺失处理，未按中间分计入；"
        f"反向题（{'、'.join(sorted(data.reverse)) or '无'}）已反向编码。</p>")
    if data.excluded:
        reason_counts = {}
        for entry in data.excluded:
            for reason in entry["reasons"]:
                key = reason.split("（")[0].split("，")[0]
                reason_counts[key] = reason_counts.get(key, 0) + 1
        rows = [[key, count] for key, count in sorted(reason_counts.items())]
        parts.append(html_table(["剔除原因", "份数"], rows))
        parts.append('<p class="interp">解读句式：剔除规则在查看结果前写定并机械执行，'
                     "各规则剔除份数如上表；未按结果显著与否增删答卷。</p>")

    parts.append("<h2>描述统计</h2>")
    rows = [[d["dimension"], d["n"], fmt(d["mean"]), fmt(d["sd"]),
             fmt(d["median"]), fmt(d["iqr"]), fmt(d["skewness"]),
             fmt(d["kurtosis"]), fmt(d["missing_rate"])]
            for d in descriptives_dims]
    parts.append(html_table(
        ["维度", "n", "均值", "标准差", "中位数", "四分位距", "偏度", "峰度", "缺失率"],
        rows))
    if descriptives_dims:
        top = max((d for d in descriptives_dims if d["mean"] is not None),
                  key=lambda d: d["mean"], default=None)
        if top:
            parts.append(
                f'<p class="interp">解读句式：各维度得分（{data.scale_min:g}–'
                f"{data.scale_max:g} 分）中，「{esc(top['dimension'])}」均值最高"
                f"（M={fmt(top['mean'])}，SD={fmt(top['sd'])}，n={top['n']}）；"
                "逐题描述统计见 descriptives_items.csv，接近量表上限的题项存在"
                "天花板效应，与其他变量的相关会被压缩。</p>")

    parts.append("<h2>信度（逐维度 Cronbach's alpha）</h2>")
    rows = []
    for rel in reliability_rows:
        drags = [r["item"] for r in rel["item_rows"] if r["drags_reliability"]]
        rows.append([rel["dimension"], len(rel["items"]), rel["n"],
                     fmt(rel["alpha"]), alpha_band(rel["alpha"]),
                     "、".join(drags) or "无"])
    parts.append(html_table(
        ["维度", "题数", "n（完整答卷）", "Cronbach's α", "判读", "拖累信度的题"], rows))
    sentences = []
    for rel in reliability_rows:
        sentences.append(
            f"「{esc(rel['dimension'])}」α={fmt(rel['alpha'])}（n={rel['n']}，"
            f"{alpha_band(rel['alpha'])}）")
    parts.append('<p class="interp">解读句式：' + "；".join(sentences)
                 + "。删题后 α 与校正题总相关见 reliability.csv；如删题，须同时"
                   "报告删除前后的 α，不逐题删除至 α 好看为止。</p>")

    parts.append("<h2>效度（KMO、Bartlett 与探索性因子分析）</h2>")
    for note in validity_result["notes"]:
        parts.append(f'<p class="warn">{esc(note)}</p>')
    if validity_result["kmo"] is not None or validity_result["bartlett"]:
        bart = validity_result["bartlett"]
        rows = [["KMO（总体）", fmt(validity_result["kmo"]),
                 kmo_band(validity_result["kmo"])],
                ["Bartlett 球形检验",
                 f"χ²={fmt(bart['chi2'], 2)}，df={bart['df']}，p={fmt_p(bart['p'])}"
                 if bart else "无法计算",
                 "显著则相关矩阵不是单位阵，可继续因子分析" if bart else "—"],
                ["完整答卷 n / 题项数 p",
                 f"{validity_result['n']} / {validity_result['p']}", ""]]
        parts.append(html_table(["指标", "数值", "判读"], rows))
        parts.append(
            f'<p class="interp">解读句式：KMO={fmt(validity_result["kmo"])}'
            f"（{kmo_band(validity_result['kmo'])}），Bartlett 球形检验"
            + (f"χ²({bart['df']})={fmt(bart['chi2'], 2)}，p={fmt_p(bart['p'])}，"
               if bart else "")
            + "逐题 MSA 见 validity.csv，MSA 低于 0.5 的题项应考虑移除并说明。</p>")
    efa = validity_result["efa"]
    if efa:
        headers = ["题项"] + [f"因子{f + 1}" for f in range(efa["factor_count"])] \
            + ["共同度"]
        rows = []
        for i, item in enumerate(validity_result["items"]):
            rows.append([item] + [fmt(v) for v in efa["loadings"][i]]
                        + [fmt(efa["communalities"][i])])
        parts.append(html_table(headers, rows))
        explained = "、".join(f"因子{f + 1} {v * 100:.1f}%"
                              for f, v in enumerate(efa["variance_explained"]))
        total = sum(efa["variance_explained"]) * 100
        parts.append(
            f'<p class="interp">解读句式：主成分提取、方差最大旋转共保留 '
            f"{efa['factor_count']} 个因子（特征值见 validity.csv），累计解释方差 "
            f"{total:.1f}%（{explained}）；载荷绝对值低于 0.4 或在多个因子上"
            "交叉载荷的题项需结合题意判断。探索性因子分析在同一样本上不能"
            "当作量表结构的验证性证据。</p>")

    parts.append("<h2>维度间相关</h2>")
    rows = []
    for corr in correlations:
        p_pearson, p_spearman = corr["pearson"], corr["spearman"]
        rows.append([
            f"{corr['a']} × {corr['b']}", corr["n"],
            fmt(p_pearson["r"]) if p_pearson else "—",
            fmt_p(p_pearson["p"]) if p_pearson else "—",
            (f"[{fmt(p_pearson['ci_low'])}, {fmt(p_pearson['ci_high'])}]"
             if p_pearson and p_pearson["ci_low"] is not None else "—"),
            fmt(p_spearman["r"]) if p_spearman else "—",
            fmt_p(p_spearman["p"]) if p_spearman else "—",
        ])
    parts.append(html_table(
        ["维度对", "n", "Pearson r", "p", "95% CI", "Spearman ρ", "p"], rows))
    significant = [c for c in correlations
                   if c["pearson"] and c["pearson"]["p"] < 0.05]
    if significant:
        desc = "；".join(
            f"「{esc(c['a'])}」与「{esc(c['b'])}」r={fmt(c['pearson']['r'])}"
            f"（p={fmt_p(c['pearson']['p'])}，n={c['n']}）" for c in significant)
        parts.append(f'<p class="interp">解读句式：{desc}。相关不等于因果；'
                     "未达显著的维度对同样完整报告于上表。</p>")
    else:
        parts.append('<p class="interp">解读句式：各维度间 Pearson 相关均未达 '
                     "0.05 显著水平，结果如上表完整报告。</p>")

    parts.append("<h2>多元线性回归</h2>")
    if regression is None:
        parts.append(f'<p class="warn">{esc(regression_note)}</p>')
    else:
        rows = [[r["term"], fmt(r["coef"]), fmt(r["se"]), fmt(r["t"]),
                 fmt_p(r["p"]), fmt(r["std_beta"]), fmt(r["vif"], 2)]
                for r in regression["rows"]]
        parts.append(html_table(
            ["变量", "B", "标准误", "t", "p", "标准化 β", "VIF"], rows))
        sig = [r for r in regression["rows"][1:]
               if r["p"] is not None and r["p"] < 0.05]
        sig_text = "；".join(
            f"「{esc(r['term'])}」β={fmt(r['std_beta'])}，p={fmt_p(r['p'])}"
            for r in sig) or "无自变量达 0.05 显著水平"
        parts.append(
            f'<p class="interp">解读句式：以「{esc(regression["dependent"])}」为'
            f"因变量（n={regression['n']}），模型 R²={fmt(regression['r2'])}，"
            f"调整 R²={fmt(regression['adj_r2'])}，"
            f"F({regression['df_model']}, {regression['df_resid']})="
            f"{fmt(regression['f'], 2)}，p={fmt_p(regression['f_p'])}；"
            f"显著预测变量：{sig_text}。VIF 大于 10 提示严重多重共线性；"
            f"残差正态粗检 Jarque-Bera p={fmt_p(regression['jb_p'])}，"
            f"异方差粗检 Breusch-Pagan p={fmt_p(regression['bp_p'])}，"
            "粗检不通过时应改用稳健标准误或变换并说明。横截面数据下回归"
            "系数是关联而非因果效应。</p>")

    if group_rows:
        parts.append("<h2>分组差异</h2>")
        rows = [[r["variable"], r["dimension"], r["groups"], r["n"], r["test"],
                 fmt(r["statistic"], 2), r["df"] if isinstance(r["df"], str)
                 else fmt(r["df"], 1), fmt_p(r["p"]),
                 f"{r['effect_name']}={fmt(r['effect'])}" if r["effect_name"]
                 else "—"]
                for r in group_rows]
        parts.append(html_table(
            ["分组变量", "维度", "各组（n, M）", "n", "检验", "统计量", "df", "p",
             "效应量"], rows))
        sig = [r for r in group_rows if r["p"] is not None and r["p"] < 0.05]
        if sig:
            desc = "；".join(
                f"{esc(r['variable'])}在「{esc(r['dimension'])}」上差异显著"
                f"（p={fmt_p(r['p'])}，{r['effect_name']}={fmt(r['effect'])}，"
                f"n={r['n']}）" for r in sig)
            parts.append(f'<p class="interp">解读句式：{desc}。两组比较用 Welch '
                         "校正 t 检验，多组用单因素方差分析；多组显著后须做带"
                         "多重比较校正的事后检验再下结论。</p>")
        else:
            parts.append('<p class="interp">解读句式：各分组差异均未达 0.05 显著'
                         "水平，效应量如上表；不显著不等于无差异，样本量小时"
                         "检验效能有限。</p>")

    parts.append("<h2>方法说明</h2>")
    parts.append(
        "<p>维度得分为该维度已答题项的均值，缺失过半的维度记为缺失；"
        "信度与效度用完整答卷（listwise），相关用成对完整答卷，"
        "每个分析的实际样本量均在表中报告。偏度与峰度为矩估计（峰度为超额峰度）。"
        "Cronbach's alpha 逐维度计算；KMO 由偏相关矩阵求得；Bartlett 检验的 "
        "p 值由不完全伽马函数计算；因子提取为主成分法加方差最大旋转，"
        "特征值用 Jacobi 迭代求解，未指定因子数时按特征值大于 1 保留。"
        "相关 p 值用 t 分布，95% 置信区间用 Fisher z 变换（Spearman 为近似）。"
        "回归为普通最小二乘，报告标准化系数与 VIF，残差以 Jarque-Bera 与 "
        "Breusch-Pagan 粗检。两组差异用 Welch t 检验与 Cohen's d，"
        "多组差异用单因素方差分析与 eta²。显著性水平取 0.05，未做多重比较校正，"
        "解读时应结合效应量与置信区间。</p>")
    parts.append("<h2>局限</h2>")
    parts.append(
        "<p>本工具不处理加权、聚类抽样与缺失值插补；量表题按等距变量处理，"
        "严格有序分类模型不在范围内。探索性因子分析与假设检验在同一样本上进行，"
        "结构结论需独立样本验证。横截面问卷不能确立因果关系，中介与调节结论"
        "需另行用自助法置信区间检验并谨慎表述。样本代表性、回收率与无应答偏差"
        "须在论文中另行交代。</p>")
    parts.append("</body></html>")
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Main pipeline
# ---------------------------------------------------------------------------


def analyze(csv_path: Path, config: dict, out_dir: Path):
    fieldnames, rows = read_csv_rows(csv_path)
    missing_columns = [item for items in config["dimensions"].values()
                       for item in items if item not in fieldnames]
    if missing_columns:
        raise ValueError("CSV 缺少配置中的题项列：" + "、".join(missing_columns))
    data = SurveyData(config, rows)
    if not data.kept:
        raise ValueError("清洗后没有有效答卷，停止分析（不硬算）")
    out_dir.mkdir(parents=True, exist_ok=True)
    kept_n = len(data.kept)

    write_csv(out_dir / "cleaning_log.csv", ["id", "reasons"],
              [{"id": e["id"], "reasons": "；".join(e["reasons"])}
               for e in data.excluded])
    cleaned_rows = []
    for record in data.kept:
        row = {"id": record["id"]}
        row.update(record["groups"])
        row.update(record["recoded"])
        for dim, score in record["scores"].items():
            row[f"{dim}_得分"] = score
        cleaned_rows.append(row)
    write_csv(out_dir / "cleaned.csv",
              ["id"] + data.group_variables + data.items
              + [f"{dim}_得分" for dim in data.dimensions], cleaned_rows)

    descriptives_items = []
    for dim, items in data.dimensions.items():
        for item in items:
            stats = describe(data.item_values(item), kept_n)
            descriptives_items.append({"dimension": dim, "item": item, **stats})
    descriptives_dims = [{"dimension": dim,
                          **describe(data.dimension_values(dim), kept_n)}
                         for dim in data.dimensions]
    stat_fields = ["n", "mean", "sd", "median", "iqr", "skewness", "kurtosis",
                   "missing_rate"]
    write_csv(out_dir / "descriptives_items.csv",
              ["dimension", "item"] + stat_fields, descriptives_items)
    write_csv(out_dir / "descriptives_dimensions.csv",
              ["dimension"] + stat_fields, descriptives_dims)

    reliability_rows = reliability(data)
    write_csv(out_dir / "reliability.csv",
              ["dimension", "item", "n", "dimension_alpha", "item_total_r",
               "alpha_if_deleted", "drags_reliability"],
              [{"dimension": rel["dimension"], "item": r["item"], "n": r["n"],
                "dimension_alpha": rel["alpha"],
                "item_total_r": r["item_total_r"],
                "alpha_if_deleted": r["alpha_if_deleted"],
                "drags_reliability": r["drags_reliability"]}
               for rel in reliability_rows for r in rel["item_rows"]])

    validity_result = validity(data)
    bart = validity_result["bartlett"]
    validity_rows = [
        {"indicator": "KMO_overall", "value": validity_result["kmo"],
         "n": validity_result["n"], "note": kmo_band(validity_result["kmo"])},
        {"indicator": "Bartlett_chi2", "value": bart["chi2"] if bart else None,
         "n": validity_result["n"],
         "note": f"df={bart['df']}, p={fmt_p(bart['p'])}" if bart else "无法计算"},
    ]
    if validity_result["msa"]:
        validity_rows += [{"indicator": f"MSA_{item}", "value": value,
                           "n": validity_result["n"], "note": ""}
                          for item, value in zip(validity_result["items"],
                                                 validity_result["msa"])]
    if validity_result["efa"]:
        validity_rows += [
            {"indicator": f"eigenvalue_{i + 1}", "value": value,
             "n": validity_result["n"], "note": ""}
            for i, value in enumerate(validity_result["efa"]["eigenvalues"])]
        factor_fields = [f"factor_{f + 1}"
                         for f in range(validity_result["efa"]["factor_count"])]
        write_csv(out_dir / "factor_loadings.csv",
                  ["item"] + factor_fields + ["communality", "n"],
                  [{"item": item,
                    **{factor_fields[f]: validity_result["efa"]["loadings"][i][f]
                       for f in range(len(factor_fields))},
                    "communality": validity_result["efa"]["communalities"][i],
                    "n": validity_result["n"]}
                   for i, item in enumerate(validity_result["items"])])
    write_csv(out_dir / "validity.csv", ["indicator", "value", "n", "note"],
              validity_rows)

    correlations = dimension_correlations(data)
    for method in ("pearson", "spearman"):
        write_csv(out_dir / f"correlations_{method}.csv",
                  ["dimension_a", "dimension_b", "n", "r", "p", "ci_low",
                   "ci_high"],
                  [{"dimension_a": c["a"], "dimension_b": c["b"], "n": c["n"],
                    "r": c[method]["r"] if c[method] else None,
                    "p": c[method]["p"] if c[method] else None,
                    "ci_low": c[method]["ci_low"] if c[method] else None,
                    "ci_high": c[method]["ci_high"] if c[method] else None}
                   for c in correlations])

    regression, regression_note = configured_regression(data)
    if regression:
        write_csv(out_dir / "regression.csv",
                  ["dependent", "term", "n", "coef", "se", "t", "p",
                   "std_beta", "vif"],
                  [{"dependent": regression["dependent"], "n": regression["n"],
                    **{k: r[k] for k in ("term", "coef", "se", "t", "p",
                                         "std_beta", "vif")}}
                   for r in regression["rows"]])

    group_rows = group_differences(data)
    if group_rows:
        write_csv(out_dir / "group_differences.csv",
                  ["variable", "dimension", "groups", "n", "test", "statistic",
                   "df", "p", "effect_name", "effect", "note"], group_rows)

    report = build_report(data, descriptives_items, descriptives_dims,
                          reliability_rows, validity_result, correlations,
                          regression, regression_note, group_rows)
    (out_dir / "report.html").write_text(report, encoding="utf-8")
    summary = {
        "raw_count": data.raw_count, "excluded": len(data.excluded),
        "kept": kept_n, "simulated": bool(config.get("simulated")),
        "alpha": {rel["dimension"]: rel["alpha"] for rel in reliability_rows},
        "kmo": validity_result["kmo"],
        "validity_notes": validity_result["notes"],
        "regression_r2": regression["r2"] if regression else None,
    }
    (out_dir / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="问卷数据分析引擎：清洗、信效度、相关、回归、分组差异与 HTML 报告")
    parser.add_argument("csv", type=Path, help="问卷导出 CSV（UTF-8 或 GB18030）")
    parser.add_argument("--config", type=Path, required=True, help="JSON 配置（编码表）")
    parser.add_argument("--out", type=Path, default=Path("report"),
                        help="输出目录（默认 report/）")
    args = parser.parse_args(argv)
    try:
        config = json.loads(args.config.read_text(encoding="utf-8"))
        summary = analyze(args.csv, config, args.out)
    except (OSError, ValueError, KeyError) as error:
        print(f"错误：{error}", file=sys.stderr)
        return 1
    print(f"回收 {summary['raw_count']} 份，剔除 {summary['excluded']} 份，"
          f"有效 {summary['kept']} 份。")
    for dim, alpha in summary["alpha"].items():
        print(f"  {dim} Cronbach's alpha = {fmt(alpha)}")
    print(f"  KMO = {fmt(summary['kmo'])}")
    for note in summary["validity_notes"]:
        print(f"  降级说明：{note}")
    print(f"报告已写入 {args.out}/report.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
