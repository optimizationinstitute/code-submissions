#!/usr/bin/env python3
"""
GIO Verification Pipeline (gio_verify.py)
Automated reproducibility, metadata, license, and benchmark verification CLI
for the Journal of Global Institute for Optimization (GIO).
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

OSI_KEYWORDS = [
    "MIT License",
    "Apache License",
    "GNU GENERAL PUBLIC LICENSE",
    "GNU AFFERO GENERAL PUBLIC LICENSE",
    "BSD 3-Clause",
    "BSD 2-Clause",
    "Eclipse Public License",
    "Mozilla Public License",
]


def check_required_files(repo_path: Path) -> dict:
    required = ["README.md", "LICENSE", "CITATION.cff"]
    results = {}
    for fname in required:
        fpath = repo_path / fname
        results[fname] = fpath.is_file() and fpath.stat().st_size > 0
    return results


def check_license(repo_path: Path) -> dict:
    license_path = repo_path / "LICENSE"
    if not license_path.is_file():
        return {"valid": False, "detected": None, "reason": "LICENSE file missing"}
    content = license_path.read_text(encoding="utf-8", errors="ignore")
    for kw in OSI_KEYWORDS:
        if kw.lower() in content.lower():
            return {"valid": True, "detected": kw, "reason": "OSI-approved license detected"}
    return {
        "valid": False,
        "detected": "Unknown",
        "reason": "Could not match a standard OSI-approved license header",
    }


def check_citation_cff(repo_path: Path) -> dict:
    cff_path = repo_path / "CITATION.cff"
    if not cff_path.is_file():
        return {"valid": False, "has_doi": False, "reason": "CITATION.cff missing"}
    content = cff_path.read_text(encoding="utf-8", errors="ignore")
    has_title = bool(re.search(r"^title:\s*.+", content, re.MULTILINE))
    has_authors = bool(re.search(r"^authors:\s*", content, re.MULTILINE))
    doi_match = re.search(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", content)
    has_doi = bool(doi_match) and "XXXXXXX" not in content
    return {
        "valid": has_title and has_authors,
        "has_doi": has_doi,
        "doi": doi_match.group(0) if has_doi else None,
        "reason": "Valid CITATION.cff" if (has_title and has_authors) else "Missing title or authors field",
    }


def check_dependencies(repo_path: Path) -> dict:
    dep_files = ["requirements.txt", "pyproject.toml", "environment.yml", "setup.py", "Cargo.toml", "package.json"]
    found = [f for f in dep_files if (repo_path / f).is_file()]
    return {
        "has_manifest": len(found) > 0,
        "files": found,
    }


def run_benchmark(repo_path: Path, benchmark_cmd: str | None) -> dict:
    if not benchmark_cmd:
        default_script = repo_path / "benchmarks" / "run_benchmark.py"
        if default_script.is_file():
            benchmark_cmd = f"{sys.executable} benchmarks/run_benchmark.py"
        else:
            return {"executed": False, "passed": None, "reason": "No benchmark command or benchmarks/run_benchmark.py found"}

    try:
        proc = subprocess.run(
            benchmark_cmd,
            cwd=str(repo_path),
            shell=True,
            capture_output=True,
            text=True,
            timeout=300,
        )
        return {
            "executed": True,
            "passed": proc.returncode == 0,
            "returncode": proc.returncode,
            "stdout_tail": proc.stdout[-500:],
            "stderr_tail": proc.stderr[-500:],
        }
    except subprocess.TimeoutExpired:
        return {"executed": True, "passed": False, "reason": "Benchmark timed out after 300s"}
    except Exception as exc:
        return {"executed": True, "passed": False, "reason": str(exc)}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="GIO Reproducibility & Open-Source Ecosystem Verification CLI"
    )
    parser.add_argument("--repo", default=".", help="Path to the repository to verify")
    parser.add_argument("--benchmark-cmd", default=None, help="Optional command to run reproducibility benchmark")
    parser.add_argument("--output", default="gio-verification-report.json", help="Output JSON report path")
    args = parser.parse_args()

    repo_path = Path(args.repo).resolve()
    files_res = check_required_files(repo_path)
    license_res = check_license(repo_path)
    cff_res = check_citation_cff(repo_path)
    deps_res = check_dependencies(repo_path)
    bench_res = run_benchmark(repo_path, args.benchmark_cmd)

    core_passed = (
        all(files_res.values())
        and license_res["valid"]
        and cff_res["valid"]
        and deps_res["has_manifest"]
        and (bench_res["passed"] is not False)
    )

    report = {
        "status": "VERIFIED" if core_passed else "NEEDS_ATTENTION",
        "repository": str(repo_path),
        "checks": {
            "required_files": files_res,
            "license": license_res,
            "citation_cff": cff_res,
            "dependencies": deps_res,
            "benchmark": bench_res,
        },
    }

    output_path = Path(args.output)
    output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0 if core_passed else 1


if __name__ == "__main__":
    sys.exit(main())
