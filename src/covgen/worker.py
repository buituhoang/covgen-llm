"""Subprocess entry point: render and execute a frozen suite against one source file."""

import argparse
import json
import sys
import time
from pathlib import Path

import coverage
import pytest

from covgen.cases import SIGNATURES
from covgen.io import read_json, write_json


def render(target, cases):
    header = (
        "import importlib.util\nimport pytest\n"
        f"spec = importlib.util.spec_from_file_location('experiment_subject', {str(target)!r})\n"
        "subject = importlib.util.module_from_spec(spec)\nspec.loader.exec_module(subject)\n\n"
    )
    tests = []
    for index, case in enumerate(cases):
        call = f"getattr(subject, {case['function']!r})(**{case['inputs']!r})"
        if "exception" in case["expected"]:
            body = f"    with pytest.raises(ValueError):\n        {call}\n"
        else:
            body = f"    assert {call} == {case['expected']['value']!r}\n"
        tests.append(f"def test_case_{index:04d}():\n{body}")
    return header + "\n".join(tests)


class Results:
    def __init__(self):
        self.tests = []

    def pytest_runtest_logreport(self, report):
        if report.when == "call" or report.failed:
            self.tests.append({"test": report.nodeid, "phase": report.when,
                               "outcome": report.outcome, "duration": report.duration})


def execute(target, suite, destination, measure):
    target, destination = Path(target).resolve(), Path(destination).resolve()
    destination.mkdir(parents=True, exist_ok=True)
    testfile = destination / "test_generated.py"
    testfile.write_text(render(target, read_json(suite)), encoding="utf-8")
    called = set()

    def profile(frame, event, arg):
        if event == "call" and frame.f_code.co_filename == str(target):
            name = frame.f_code.co_name
            if name in SIGNATURES:
                called.add(name)

    recorder = Results()
    cov = coverage.Coverage(branch=True, include=[str(target)],
                            data_file=str(destination / ".coverage"))
    if measure:
        cov.start()
    previous_profile = sys.getprofile()
    sys.setprofile(profile)
    started = time.perf_counter()
    try:
        code = int(pytest.main([str(testfile), "-q", "-p", "no:cacheprovider",
                               "--confcutdir", str(destination)], plugins=[recorder]))
    finally:
        elapsed = time.perf_counter() - started
        sys.setprofile(previous_profile)
        if measure:
            cov.stop()
            cov.save()
    result = {"exit_code": code, "execution_time_s": elapsed,
              "tests": recorder.tests, "called_functions": sorted(called),
              "function_coverage": 100 * len(called) / len(SIGNATURES)}
    if measure:
        cov.json_report(outfile=str(destination / "coverage.json"))
        cov.html_report(directory=str(destination / "htmlcov"))
        report = read_json(destination / "coverage.json")
        filedata = next(iter(report["files"].values()))
        summary = filedata["summary"]
        statements, branches = summary["num_statements"], summary["num_branches"]
        result.update(
            statement_coverage=100 * summary["covered_lines"] / statements if statements else 100,
            branch_coverage=100 * summary["covered_branches"] / branches if branches else 100,
            num_statements=statements, num_branches=branches,
            executed_lines=filedata["executed_lines"],
            missing_lines=filedata["missing_lines"],
            missing_branches=filedata["missing_branches"],
        )
    write_json(destination / "execution.json", result)
    return code


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", required=True)
    parser.add_argument("--suite", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--no-coverage", action="store_true")
    args = parser.parse_args()
    return execute(args.target, args.suite, args.out, not args.no_coverage)


if __name__ == "__main__":
    sys.exit(main())
