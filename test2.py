import json
import subprocess
from pathlib import Path

# Sample vulnerable Python code
VULN_CODE = '''
def run(user_input):
    import os
    os.system("echo " + user_input)  # Command injection
    return user_input

def untouched():
    eval("1+1")  # Should be filtered out
'''

# Write to temp file
tmp = Path("/tmp/test.py")
tmp.write_text(VULN_CODE)

# Run Semgrep with your rules
result = subprocess.run(
    ["semgrep", "scan", "--config", "rules/semgrep_python.yaml", "--json", str(tmp)],
    capture_output=True,
    text=True
)

# Parse and filter to changed function (lines 2-6 in this example)
findings = json.loads(result.stdout)
for finding in findings.get("results", []):
    line = finding["start"]["line"]
    if 2 <= line <= 6:  # Inside run() function
        print(f"✅ KEPT: {finding['check_id']} at line {line}")
    else:
        print(f"❌ FILTERED: {finding['check_id']} at line {line}")
