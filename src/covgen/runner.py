import os
import shutil
import subprocess
import sys
from pathlib import Path

from covgen.io import SUBJECT, read_json, write_json


def run_suite(cases, destination, target=SUBJECT, measure=True, timeout=30):
    destination = Path(destination).resolve()
    destination.mkdir(parents=True, exist_ok=True)
    frozen_target = destination / "subject.py"
    if Path(target).resolve() != frozen_target:
        shutil.copyfile(target, frozen_target)
    suite = destination / "suite.json"
    write_json(suite, cases)
    command = [sys.executable, "-m", "covgen.worker", "--target", str(frozen_target),
               "--suite", str(suite), "--out", str(destination)]
    if not measure:
        command.append("--no-coverage")
    # A failed resumed worker must never reuse a previous execution report.
    (destination / "execution.json").unlink(missing_ok=True)
    env = dict(os.environ, PYTEST_DISABLE_PLUGIN_AUTOLOAD="1", PYTHONDONTWRITEBYTECODE="1")
    env.pop("PYTEST_ADDOPTS", None)
    env.pop("PYTEST_PLUGINS", None)
    with (destination / "pytest.log").open("w", encoding="utf-8") as log:
        try:
            completed = subprocess.run(command, cwd=destination, env=env,
                                       stdout=log, stderr=subprocess.STDOUT, timeout=timeout)
        except subprocess.TimeoutExpired:
            result = {"exit_code": None, "status": "timeout", "execution_time_s": timeout}
            write_json(destination / "execution.json", result)
            return result
    report = destination / "execution.json"
    if not report.exists():
        return {"exit_code": completed.returncode, "status": "worker_error"}
    result = read_json(report)
    result["status"] = "passed" if result["exit_code"] in (0, 5) else "failed"
    return result
