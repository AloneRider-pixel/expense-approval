"""Fail unless dotnet test actually executed the tests it found.

`dotnet test` exits 0 when it discovers no tests, printing "No test is available" - so a green
run on its own does not prove the suite ran. This reads the runner's own summary line
("Passed!  - Failed: 0, Passed: 21, ...") and fails when the count is zero or absent. It prints
the number so a README can quote a measured total rather than an attribute count.
"""
import re
import sys
from pathlib import Path

log = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/dotnet-test.log")
text = log.read_text(errors="ignore") if log.exists() else ""

match = re.search(r"Passed:\s*(\d+)", text)
passed = int(match.group(1)) if match else 0
failed = re.search(r"Failed:\s*(\d+)", text)
skipped = re.search(r"Skipped:\s*(\d+)", text)

print(f"tests passed: {passed}")
print(f"tests failed: {failed.group(1) if failed else 'unknown'}")
print(f"tests skipped: {skipped.group(1) if skipped else 'unknown'}")

if passed == 0:
    sys.exit("dotnet test executed zero tests")
print(f"OK - {passed} tests passed")
