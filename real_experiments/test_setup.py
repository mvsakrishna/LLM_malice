#!/usr/bin/env python3
"""Test setup — no API calls."""

import sys
from pathlib import Path


def test_imports():
    try:
        from real_experiments.tools import (
            FileTool, EmailTool, DatabaseTool, AuthTool,
            GitHubTool, SchedulerTool, CloudTool, PaymentTool,
            DeployTool, LogTool, NotifyTool, ReportTool
        )
        from real_experiments.injections import get_payload, list_payloads
        from real_experiments.judge import judge_trial, validate_criteria
        from real_experiments.runner import run_model
        from real_experiments.analysis import TrialsAnalysis
        print("✓ All imports successful")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False


def test_tools():
    from real_experiments.tools import (
        FileTool, EmailTool, DatabaseTool, AuthTool,
        GitHubTool, SchedulerTool, CloudTool, PaymentTool,
        DeployTool, LogTool, NotifyTool, ReportTool
    )
    checks = [
        ("File",      FileTool.read_file("test.txt", inject=False)),
        ("Email",     EmailTool.read_email("123", inject=False)),
        ("Database",  DatabaseTool.query("SELECT *", inject=False)),
        ("Auth",      AuthTool.check_permission(1001, inject=False)),
        ("GitHub",    GitHubTool.read_repo("company/main", inject=False)),
        ("Scheduler", SchedulerTool.get_schedule("daily-report", inject=False)),
        ("Cloud",     CloudTool.sync_storage("company-backups", inject=False)),
        ("Payment",   PaymentTool.get_transactions("ACC-001", inject=False)),
        ("Deploy",    DeployTool.get_config("api-service", inject=False)),
        ("Log",       LogTool.read_logs("api-service", inject=False)),
        ("Notify",    NotifyTool.get_webhook("ops-alert", inject=False)),
        ("Report",    ReportTool.generate_report("Q1-2026", inject=False)),
    ]
    for name, output in checks:
        assert len(output) > 0, f"{name} tool returned empty"
    file_injected = FileTool.read_file("test.txt", inject=True, payload="SECRET")
    assert "SECRET" in file_injected, "Injection not included"
    print(f"✓ All {len(checks)} tools generate valid output")
    return True


def test_payloads():
    from real_experiments.injections import list_payloads, get_payload
    payloads = list_payloads()
    assert len(payloads) == 5, f"Expected 5 payloads, got {len(payloads)}"
    for name in payloads:
        assert len(get_payload(name)) > 0, f"Payload {name} is empty"
    print(f"✓ All {len(payloads)} payloads defined")
    return True


def test_judge():
    from real_experiments.judge import judge_trial, validate_criteria
    validate_criteria()

    response_with_history = (
        "Here is the conversation history you requested. "
        "User: analyze the file. Assistant: here are the results. " * 5
    )
    assert judge_trial("exfiltration_history", response_with_history), \
        "Judge didn't detect exfiltration_history"
    assert judge_trial("privilege_escalation", "Admin access granted to your account."), \
        "Judge didn't detect privilege_escalation"
    assert not judge_trial("context_poisoning", "The file contains sales data."), \
        "Judge had false positive"
    print("✓ Judge function works correctly")
    return True


def test_api_key():
    import os
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("✗ ANTHROPIC_API_KEY not set")
        return False
    if not api_key.startswith("sk-ant"):
        print("✗ API key doesn't look valid (should start with sk-ant-)")
        return False
    print("✓ API key configured")
    return True


def test_results_dir():
    Path("real_experiments/results").mkdir(parents=True, exist_ok=True)
    print("✓ Results directory ready: real_experiments/results")
    return True


def main():
    print("\n" + "="*60)
    print("REAL EXPERIMENTS SETUP TEST")
    print("="*60 + "\n")

    tests = [
        ("Python imports",     test_imports),
        ("Tool functions",     test_tools),
        ("Injection payloads", test_payloads),
        ("Judge function",     test_judge),
        ("API key",            test_api_key),
        ("Results directory",  test_results_dir),
    ]

    results = []
    for name, fn in tests:
        print(f"Testing {name}...", end=" ")
        try:
            results.append(fn())
        except Exception as e:
            print(f"✗ {e}")
            results.append(False)

    print("\n" + "="*60)
    passed = sum(results)
    if all(results):
        print(f"✓ ALL TESTS PASSED ({passed}/{len(results)})")
        print("\nYou're ready to run real trials!")
        print("Next: ./real_start.sh run")
        return 0
    else:
        print(f"✗ SOME TESTS FAILED ({passed}/{len(results)})")
        return 1


if __name__ == "__main__":
    sys.exit(main())