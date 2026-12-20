"""Deterministic, single-edit mutation set; no automatic equivalence claims.

Offsets preserve lines so not-covered checks refer to the original coverage map.
This intentionally small engine is auditable and is not a replacement for PIT.
"""

import ast
import hashlib
import re
from pathlib import Path

from covgen.io import SUBJECT, digest, read_json, write_json
from covgen.runner import run_suite


def generate_mutants(source):
    lines = source.splitlines(keepends=True)
    offsets = [0]
    for line in lines:
        offsets.append(offsets[-1] + len(line))

    def position(node, end=False):
        line = node.end_lineno if end else node.lineno
        column = node.end_col_offset if end else node.col_offset
        # AST columns are UTF-8 byte offsets; string slices use code points.
        return offsets[line - 1] + len(lines[line - 1].encode()[:column].decode())

    operators = {ast.Gt: (">", ">="), ast.GtE: (">=", ">"),
                 ast.Lt: ("<", "<="), ast.LtE: ("<=", "<"),
                 ast.Eq: ("==", "!="), ast.NotEq: ("!=", "=="),
                 ast.Add: ("+", "-"), ast.Sub: ("-", "+"),
                 ast.Mult: ("*", "+"), ast.FloorDiv: ("//", "*"),
                 ast.And: ("and", "or"), ast.Or: ("or", "and")}
    edits = set()
    for node in ast.walk(ast.parse(source)):
        left = right = operator = None
        if isinstance(node, ast.Compare) and len(node.ops) == 1:
            left, right, operator = node.left, node.comparators[0], node.ops[0]
        elif isinstance(node, ast.BinOp):
            left, right, operator = node.left, node.right, node.op
        elif isinstance(node, ast.BoolOp):
            left, right, operator = node.values[0], node.values[1], node.op
        if type(operator) in operators:
            old, new = operators[type(operator)]
            start, end = position(left, True), position(right)
            match = re.search(re.escape(old), source[start:end])
            if match:
                edits.add((start + match.start(), start + match.end(), new,
                           node.lineno, type(operator).__name__))
        if isinstance(node, ast.Constant) and type(node.value) is int:
            edits.add((position(node), position(node, True), str(node.value + 1),
                       node.lineno, "IntegerBoundary"))
        if isinstance(node, ast.Constant) and type(node.value) is bool:
            edits.add((position(node), position(node, True), str(not node.value),
                       node.lineno, "BooleanLiteral"))
        if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.Return,
                             ast.Raise, ast.Assert, ast.Delete, ast.Break, ast.Continue)) or (
                isinstance(node, ast.Expr) and not isinstance(node.value, ast.Constant)):
            start, end = position(node), position(node, True)
            # Keep original line numbers even for a multiline statement.
            replacement = "pass" + "\n" * source[start:end].count("\n")
            edits.add((start, end, replacement,
                       node.lineno, "StatementDeletion"))

    mutants = []
    for start, end, replacement, line, operator in sorted(edits):
        modified = source[:start] + replacement + source[end:]
        mutant_id = hashlib.sha256(modified.encode()).hexdigest()[:12]
        mutants.append({"id": mutant_id, "line": line, "operator": operator,
                        "original": source[start:end], "replacement": replacement,
                        "source": modified})
    return mutants


def evaluate(cases, baseline, destination, timeout=30, review_path=None):
    if baseline.get("status") != "passed":
        raise ValueError("mutation requires a passing original suite")
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=True)
    mutants = generate_mutants(SUBJECT.read_text(encoding="utf-8"))
    source_hash = digest(SUBJECT)
    review = read_json(review_path) if review_path else {"source_sha256": source_hash, "equivalent": {}}
    if review.get("source_sha256") != source_hash:
        raise ValueError("mutation review belongs to another source revision")
    equivalent = review.get("equivalent", {})
    ids = {m["id"] for m in mutants}
    if set(equivalent) - ids or any(not isinstance(note, str) or not note.strip()
                                  for note in equivalent.values()):
        raise ValueError("equivalence decisions require known mutant IDs and explanations")
    rows = []
    for mutant in mutants:
        row = {k: v for k, v in mutant.items() if k != "source"}
        path = destination / mutant["id"] / "subject.py"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(mutant["source"], encoding="utf-8")
        try:
            compile(mutant["source"], str(path), "exec")
        except SyntaxError:
            row["status"] = "invalid"
        else:
            if mutant["id"] in equivalent:
                row.update(status="equivalent", rationale=equivalent[mutant["id"]])
            elif mutant["line"] not in baseline["executed_lines"]:
                row["status"] = "not_covered"
            else:
                result = run_suite(cases, path.parent, target=path, measure=False, timeout=timeout)
                if result["status"] == "timeout":
                    row["status"] = "timeout"
                elif result["exit_code"] == 0:
                    row["status"] = "survived"
                elif result["exit_code"] == 1:
                    row["status"] = "killed"
                    row["killing_tests"] = [t["test"] for t in result.get("tests", [])
                                            if t["outcome"] == "failed"]
                else:
                    row["status"] = "execution_error"
        rows.append(row)
    counts = {status: sum(r["status"] == status for r in rows)
              for status in ("killed", "survived", "not_covered", "equivalent", "invalid",
                             "timeout", "execution_error")}
    denominator = len(rows) - counts["invalid"] - counts["equivalent"]
    # Unknown equivalence remains in the denominator; timeout/error never count as kills.
    score = 100 * counts["killed"] / denominator if denominator else None
    result = {"source_sha256": source_hash, "mutant_count": len(rows), "counts": counts,
              "mutation_score_conservative": score,
              "score_policy": "killed / (all syntactically valid - reviewed equivalent); "
                              "unreviewed equivalence may underestimate score; timeout/error are not kills",
              "mutants": rows}
    write_json(destination / "mutation.json", result)
    return result
