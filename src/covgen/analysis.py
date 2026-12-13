"""Aggregate compatible completed runs; unknown values remain blank, never zero."""

import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path

from covgen.io import read_json, write_json


METRICS = ["test_count", "statement_coverage", "branch_coverage", "function_coverage",
           "mutation_score_conservative", "generation_time_s", "final_execution_time_s",
           "total_execution_time_s", "cost_usd", "estimated_cost_usd", "input_tokens", "output_tokens"]


def summarize(root, destination, phase):
    root, destination = Path(root).resolve(), Path(destination).resolve()
    results = [read_json(p) for p in sorted(root.glob("*/seed-*/result.json"))]
    results = [r for r in results if r.get("status") == "complete" and r["phase"] == phase]
    if not results:
        raise ValueError(f"no completed {phase} runs under {root}")
    revisions = {json.dumps(r["revision"], sort_keys=True) for r in results}
    if len(revisions) != 1:
        raise ValueError("cannot aggregate different source/environment revisions")
    if any("pipeline_test" in r["origins"] for r in results):
        raise ValueError("pipeline-test fixtures cannot enter research comparison tables")
    destination.mkdir(parents=True, exist_ok=True)
    with (destination / "runs.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["method", "seed", "phase"] + METRICS)
        writer.writeheader()
        for result in results:
            writer.writerow({key: result.get(key) for key in writer.fieldnames})
    grouped = defaultdict(list)
    for result in results:
        grouped[result["method"]].append(result)
    # A method's seeds are replicates only when budgets and model settings match.
    for method, runs in grouped.items():
        configs, models = set(), set()
        for result in runs:
            manifest = read_json(root / method / f"seed-{result['seed']}" / "manifest.json")
            config = {k: v for k, v in manifest["config"].items() if k not in ("seed", "responses")}
            configs.add(json.dumps(config, sort_keys=True))
            models.add(json.dumps([{k: m.get(k) for k in ("model", "resolved_model", "model_config")}
                                   for m in result["model_metadata"][:1]], sort_keys=True))
        if len(configs) != 1 or len(models) != 1:
            raise ValueError(f"cannot aggregate {method} runs with different budgets or model settings")
    summary = {}
    for method, runs in grouped.items():
        summary[method] = {"run_count": len(runs)}
        for metric in METRICS:
            values = [r[metric] for r in runs if r.get(metric) is not None]
            summary[method][metric] = {
                "known_count": len(values),
                "mean": statistics.mean(values) if values else None,
                "median": statistics.median(values) if values else None,
                "stdev": statistics.stdev(values) if len(values) > 1 else None,
            }
    direct = {r["seed"]: r for r in grouped.get("direct", [])}
    pairs = []
    for guided in grouped.get("guided", []):
        if guided["seed"] in direct:
            base = direct[guided["seed"]]
            base_dir = root / "direct" / f"seed-{guided['seed']}" / "round-0"
            guided_dir = root / "guided" / f"seed-{guided['seed']}" / "round-0"
            if read_json(base_dir / "response.json") != read_json(guided_dir / "response.json"):
                raise ValueError("paired direct/guided runs have different initial responses")
            pairs.append({"seed": guided["seed"], **{
                metric + "_delta": guided[metric] - base[metric]
                if guided.get(metric) is not None and base.get(metric) is not None else None
                for metric in ("branch_coverage", "statement_coverage", "mutation_score_conservative")}})
    write_json(destination / "summary.json", {"phase": phase, "methods": summary,
                                              "paired_deltas": pairs, "revision": results[0]["revision"]})
    lines = [f"# Comparison ({phase})", "", "Actual measured runs only; missing values mean unknown/not measured.",
             "Manual is currently an assistant-authored draft, not an independently authored human baseline.", "",
             "| Method | n | Tests (mean) | SC % | BC % | FC % | Mutation conservative % |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    for method, row in summary.items():
        def fmt(metric):
            value = row[metric]["mean"]
            return f"{value:.2f}" if value is not None else "—"
        lines.append(f"| {method} | {row['run_count']} | " + " | ".join(fmt(m) for m in METRICS[:5]) + " |")
    lines += ["", "Mutation score includes unreviewed possible equivalents in its denominator; "
              "it is a conservative estimate pending equivalence review.", ""]
    (destination / "comparison.md").write_text("\n".join(lines), encoding="utf-8")
    _write_svg(results, destination / "coverage.svg")
    return summary


def _write_svg(results, path):
    # Standalone SVG: no plotting dependencies; labels are fixed method identifiers.
    rows = defaultdict(list)
    for result in results:
        rows[result["method"]].append(result["branch_coverage"])
    height = 70 + 55 * len(rows)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="700" height="{height}" viewBox="0 0 700 {height}">',
             '<rect width="100%" height="100%" fill="white"/>',
             '<text x="20" y="25" font-family="sans-serif" font-size="18">Branch coverage (mean, %)</text>']
    for index, (method, values) in enumerate(sorted(rows.items())):
        y = 55 + index * 55
        mean = statistics.mean(values)
        parts.extend([f'<text x="20" y="{y+20}" font-family="sans-serif">{method}</text>',
                      f'<rect x="120" y="{y}" width="{mean*4.8:.2f}" height="28" fill="#2879ad"/>',
                      f'<text x="{130+mean*4.8:.2f}" y="{y+20}" font-family="sans-serif">{mean:.2f}</text>'])
    parts.append("</svg>")
    path.write_text("\n".join(parts), encoding="utf-8")
