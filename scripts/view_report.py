#!/usr/bin/env python3
"""
Script to view test report in a readable format.

Usage:
    python scripts/view_report.py [--json-file reports/report.json]
"""

import json
import sys
from pathlib import Path
from datetime import datetime
from typing import Dict, Any


def load_report(json_file: str = "reports/report.json") -> Dict[str, Any]:
    """Load the JSON test report."""
    report_path = Path(json_file)
    if not report_path.exists():
        print(f"❌ Error: Report file not found: {json_file}")
        sys.exit(1)
    
    with open(report_path, 'r') as f:
        return json.load(f)


def format_duration(seconds: float) -> str:
    """Format duration in a readable way."""
    if seconds < 1:
        return f"{seconds * 1000:.0f}ms"
    return f"{seconds:.2f}s"


def print_summary(report: Dict[str, Any]) -> None:
    """Print test summary."""
    summary = report.get('summary', {})
    
    total = summary.get('total', 0)
    passed = summary.get('passed', 0)
    failed = summary.get('failed', 0)
    skipped = summary.get('skipped', 0)
    duration = summary.get('duration', 0)
    
    print("=" * 70)
    print("📊 TEST REPORT SUMMARY")
    print("=" * 70)
    print(f"\nTotal Tests:    {total}")
    print(f"✅ Passed:      {passed} ({passed/total*100:.1f}%)" if total > 0 else "✅ Passed:      0")
    print(f"❌ Failed:      {failed} ({failed/total*100:.1f}%)" if total > 0 else "❌ Failed:      0")
    print(f"⏭️  Skipped:     {skipped}")
    print(f"⏱️  Duration:    {format_duration(duration)}")
    print("\n" + "=" * 70)


def print_failed_tests(report: Dict[str, Any], limit: int = 10) -> None:
    """Print details of failed tests."""
    tests = report.get('tests', [])
    failed = [t for t in tests if t.get('outcome') == 'failed']
    
    if not failed:
        return
    
    print(f"\n❌ FAILED TESTS ({len(failed)} total)")
    print("=" * 70)
    
    for i, test in enumerate(failed[:limit], 1):
        nodeid = test.get('nodeid', 'Unknown')
        duration = test.get('duration', 0)
        
        print(f"\n{i}. {nodeid}")
        print(f"   Duration: {format_duration(duration)}")
        
        # Get error details
        if 'call' in test and 'longrepr' in test['call']:
            error = test['call']['longrepr']
            # Show first few lines of error
            error_lines = error.split('\n')[:3]
            for line in error_lines:
                if line.strip():
                    print(f"   {line[:65]}")
        
        if 'setup' in test and test['setup'].get('outcome') == 'failed':
            print("   ⚠️  Setup failed")
    
    if len(failed) > limit:
        print(f"\n... and {len(failed) - limit} more failed tests")


def print_passed_tests(report: Dict[str, Any], limit: int = 5) -> None:
    """Print summary of passed tests."""
    tests = report.get('tests', [])
    passed = [t for t in tests if t.get('outcome') == 'passed']
    
    if not passed:
        return
    
    print(f"\n✅ PASSED TESTS ({len(passed)} total)")
    print("=" * 70)
    
    for i, test in enumerate(passed[:limit], 1):
        nodeid = test.get('nodeid', 'Unknown')
        duration = test.get('duration', 0)
        print(f"{i}. {nodeid} ({format_duration(duration)})")
    
    if len(passed) > limit:
        print(f"\n... and {len(passed) - limit} more passed tests")


def main():
    """Main function."""
    json_file = "reports/report.json"
    
    if len(sys.argv) > 1:
        if sys.argv[1] in ['-h', '--help']:
            print(__doc__)
            sys.exit(0)
        json_file = sys.argv[1]
    
    try:
        report = load_report(json_file)
        
        print_summary(report)
        print_failed_tests(report)
        print_passed_tests(report)
        
        print("\n" + "=" * 70)
        print("💡 Tip: Use 'make test-html' to generate HTML report")
        print("=" * 70)
        
    except json.JSONDecodeError as e:
        print(f"❌ Error: Invalid JSON in report file: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

