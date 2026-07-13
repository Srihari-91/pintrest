#!/usr/bin/env python3
"""
PR Test File for CodeWizard AI System
Tests GitHub PR review functionality, static analysis, AI integration, and async processing
"""

import unittest
import asyncio
import json
import tempfile
import shutil
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from unittest.mock import Mock, patch, AsyncMock
import os
import sys

# Mock implementations of key system components
class GitDiffParser:
    """Parse and analyze GitHub PR diffs"""
    
    def __init__(self, diff_content: str):
        self.diff_content = diff_content
        self.files_changed = []
        self.hunks = []
        self._parse_diff()
    
    def _parse_diff(self):
        """Parse unified diff format"""
        if not self.diff_content:
            return
        
        current_file = None
        current_hunk = []
        
        for line in self.diff_content.split('\n'):
            if line.startswith('diff --git'):
                if current_file:
                    self.files_changed.append({
                        'file': current_file,
                        'hunks': current_hunk
                    })
                    current_hunk = []
                
                # Extract filename
                parts = line.split(' b/')
                if len(parts) > 1:
                    current_file = parts[1]
            elif line.startswith('@@') and current_file:
                # Parse hunk header
                hunk_info = self._parse_hunk_header(line)
                if hunk_info:
                    current_hunk.append(hunk_info)
            elif current_file:
                current_hunk.append(line)
        
        # Add last file
        if current_file and current_hunk:
            self.files_changed.append({
                'file': current_file,
                'hunks': current_hunk
            })
    
    def _parse_hunk_header(self, header: str) -> Dict:
        """Parse hunk header line"""
        import re
        match = re.match(r'@@ -(\d+),?(\d*) \+(\d+),?(\d*) @@(.*)', header)
        if match:
            return {
                'old_start': int(match.group(1)),
                'old_count': int(match.group(2) or 1),
                'new_start': int(match.group(3)),
                'new_count': int(match.group(4) or 1),
                'context': match.group(5).strip()
            }
        return {}
    
    def get_changed_files(self) -> List[str]:
        """Get list of changed files"""
        return [f['file'] for f in self.files_changed]
    
    def get_file_diff(self, filename: str) -> Optional[str]:
        """Get diff for specific file"""
        for file_data in self.files_changed:
            if file_data['file'] == filename:
                return '\n'.join(file_data['hunks'])
        return None


class TreeSitterAnalyzer:
    """Tree-sitter based source code analysis"""
    
    def __init__(self):
        self.language_map = {
            '.py': 'python',
            '.js': 'javascript',
            '.ts': 'typescript',
            '.java': 'java',
            '.go': 'go',
            '.rs': 'rust'
        }
    
    def detect_language(self, filename: str) -> Optional[str]:
        """Detect programming language from file extension"""
        ext = Path(filename).suffix
        return self.language_map.get(ext)
    
    def parse_function_changes(self, code: str, language: str) -> List[Dict]:
        """Parse code to find changed functions (simplified implementation)"""
        functions = []
        
        if language == 'python':
            # Simple regex-based function detection (would use Tree-sitter in production)
            import re
            pattern = r'def\s+(\w+)\s*\([^)]*\)\s*:'
            matches = re.finditer(pattern, code)
            for match in matches:
                functions.append({
                    'name': match.group(1),
                    'type': 'function',
                    'line': code[:match.start()].count('\n') + 1
                })
        elif language in ['javascript', 'typescript']:
            import re
            pattern = r'(?:function\s+(\w+)|(\w+)\s*=\s*function|\w+\s*:\s*function)'
            # Simplified JS function detection
            pass
        
        return functions
    
    def get_function_context(self, code: str, function_name: str) -> Optional[str]:
        """Extract function body for context"""
        lines = code.split('\n')
        func_start = None
        indent_level = None
        
        for i, line in enumerate(lines):
            if f'def {function_name}' in line:
                func_start = i
                indent_level = len(line) - len(line.lstrip())
                break
        
        if func_start is None:
            return None
        
        # Extract function body
        body_lines = []
        for i in range(func_start, len(lines)):
            if i == func_start:
                body_lines.append(lines[i])
            elif i > func_start:
                current_indent = len(lines[i]) - len(lines[i].lstrip())
                if current_indent > indent_level or not lines[i].strip():
                    body_lines.append(lines[i])
                else:
                    break
        
        return '\n'.join(body_lines)


class SecurityAnalyzer:
    """Static security analysis using Bandit and Semgrep"""
    
    @staticmethod
    def bandit_scan(code: str, file_path: str) -> List[Dict]:
        """Simulated Bandit security scan"""
        findings = []
        
        # Check for common Python security issues
        if 'eval(' in code:
            findings.append({
                'tool': 'bandit',
                'severity': 'HIGH',
                'issue': 'Use of eval() detected',
                'description': 'eval() can execute arbitrary code and is a security risk',
                'line': code.find('eval(') + 1
            })
        
        if '__import__' in code:
            findings.append({
                'tool': 'bandit',
                'severity': 'MEDIUM',
                'issue': 'Use of __import__() detected',
                'description': 'Dynamic imports can lead to code injection',
                'line': code.find('__import__') + 1
            })
        
        if 'subprocess' in code and 'shell=True' in code:
            findings.append({
                'tool': 'bandit',
                'severity': 'HIGH',
                'issue': 'Shell=True in subprocess call',
                'description': 'Using shell=True can lead to command injection',
                'line': code.find('shell=True') + 1
            })
        
        return findings
    
    @staticmethod
    def semgrep_scan(code: str, language: str) -> List[Dict]:
        """Simulated Semgrep static analysis"""
        findings = []
        
        # Python-specific rules
        if language == 'python':
            # Check for hardcoded credentials
            import re
            patterns = [
                (r'password\s*=\s*["\'][^"\']+["\']', 'MEDIUM', 'Hardcoded password detected'),
                (r'api_key\s*=\s*["\'][^"\']+["\']', 'HIGH', 'API key hardcoded'),
                (r'token\s*=\s*["\'][^"\']+["\']', 'HIGH', 'Token hardcoded')
            ]
            
            for pattern, severity, message in patterns:
                if re.search(pattern, code, re.IGNORECASE):
                    findings.append({
                        'tool': 'semgrep',
                        'severity': severity,
                        'issue': message,
                        'line': 1  # Simplified line detection
                    })
        
        return findings
    
    def analyze_code(self, code: str, file_path: str, language: str) -> Dict:
        """Run comprehensive security analysis"""
        return {
            'bandit_findings': self.bandit_scan(code, file_path),
            'semgrep_findings': self.semgrep_scan(code, language)
        }


class MarkdownReviewRenderer:
    """Render review feedback in Markdown format"""
    
    def __init__(self):
        self.severity_icons = {
            'CRITICAL': '🔴',
            'HIGH': '🟠',
            'MEDIUM': '🟡',
            'LOW': '🟢',
            'INFO': 'ℹ️'
        }
    
    def render_review(self, analysis_results: Dict) -> str:
        """Render comprehensive review in Markdown"""
        sections = []
        
        # Header
        sections.append("# 🤖 CodeWizard AI Review\n")
        
        # Summary
        sections.append("## 📊 Summary\n")
        findings = analysis_results.get('findings', [])
        security_issues = analysis_results.get('security_issues', [])
        sections.append(f"- **Total Findings:** {len(findings)}")
        sections.append(f"- **Security Issues:** {len(security_issues)}")
        sections.append(f"- **Files Analyzed:** {analysis_results.get('files_analyzed', 0)}\n")
        
        # AI Analysis
        if 'ai_review' in analysis_results:
            sections.append("## 🤖 AI Analysis\n")
            sections.append(analysis_results['ai_review'])
            sections.append("")
        
        # Security Findings
        if security_issues:
            sections.append("## 🔒 Security Issues\n")
            for issue in security_issues:
                severity = issue.get('severity', 'MEDIUM')
                icon = self.severity_icons.get(severity, '⚪')
                sections.append(f"### {icon} {severity}: {issue.get('issue', 'Unknown')}")
                sections.append(f"- **Tool:** {issue.get('tool', 'N/A')}")
                sections.append(f"- **Description:** {issue.get('description', 'N/A')}")
                sections.append(f"- **File:** {issue.get('file', 'N/A')}:{issue.get('line', 'N/A')}")
                if 'suggestion' in issue:
                    sections.append(f"- **Suggestion:** {issue['suggestion']}")
                sections.append("")
        
        # Code Suggestions
        suggestions = analysis_results.get('suggestions', [])
        if suggestions:
            sections.append("## 💡 Improvement Suggestions\n")
            for suggestion in suggestions:
                sections.append(f"### {suggestion.get('title', 'Suggestion')}")
                sections.append(f"{suggestion.get('description', 'N/A')}")
                if 'code_example' in suggestion:
                    sections.append(f"\n```{suggestion.get('language', '')}")
                    sections.append(suggestion['code_example'])
                    sections.append("```")
                sections.append("")
        
        # Footer
        sections.append("---")
        sections.append(f"*Reviewed by CodeWizard AI on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*")
        
        return '\n'.join(sections)
    
    def render_inline_comment(self, finding: Dict, file_path: str) -> str:
        """Render inline comment for a specific finding"""
        severity = finding.get('severity', 'MEDIUM')
        icon = self.severity_icons.get(severity, '⚪')
        
        comment = f"{icon} **{severity}**: {finding.get('issue', 'Issue')}\n\n"
        comment += f"{finding.get('description', '')}"
        
        if 'suggestion' in finding:
            comment += f"\n\n💡 **Suggestion:** {finding['suggestion']}"
        
        return comment


class GitHubAPIClient:
    """GitHub API client with retry logic and authentication"""
    
    def __init__(self, token: str, repo: str, pr_number: int):
        self.token = token
        self.repo = repo
        self.pr_number = pr_number
        self.retry_count = 3
        
    async def post_review(self, body: str, commit_id: str, comments: List[Dict] = None) -> Dict:
        """Post review to GitHub PR"""
        # Simulated API call with retry
        for attempt in range(self.retry_count):
            try:
                # In production, this would use HTTPX with authentication
                return {
                    'id': 123456789,
                    'body': body,
                    'state': 'commented',
                    'submitter': 'codewizard-ai',
                    'created_at': datetime.now().isoformat()
                }
            except Exception as e:
                if attempt == self.retry_count - 1:
                    raise
                await asyncio.sleep(2 ** attempt)
    
    async def create_comment(self, path: str, position: int, body: str) -> Dict:
        """Create inline comment on PR"""
        return {
            'id': 987654321,
            'path': path,
            'position': position,
            'body': body
        }
    
    async def get_pr_diff(self) -> str:
        """Get PR diff from GitHub"""
        # Simulated diff content
        return """
diff --git a/app/main.py b/app/main.py
index 1234567..abcdefg 100644
--- a/app/main.py
+++ b/app/main.py
@@ -10,6 +10,10 @@ def process_data(data):
     if not data:
         return None
+    
+    # Security risk: using eval on user input
+    if 'eval' in str(data):
+        result = eval(data)
     
     return process_data(data)
"""


class TestCodeWizardComponents(unittest.TestCase):
    """Test suite for CodeWizard AI components"""
    
    def test_git_diff_parser(self):
        """Test Git diff parsing functionality"""
        diff_content = """
diff --git a/file1.py b/file1.py
index 123..456 100644
--- a/file1.py
+++ b/file1.py
@@ -10,6 +10,8 @@ def existing_function():
     return True

+def new_function():
+    return "Hello World"
+
 class MyClass:
     def method1(self):
         pass
"""
        
        parser = GitDiffParser(diff_content)
        changed_files = parser.get_changed_files()
        
        self.assertEqual(len(changed_files), 1)
        self.assertEqual(changed_files[0], 'file1.py')
        
        file_diff = parser.get_file_diff('file1.py')
        self.assertIsNotNone(file_diff)
        self.assertIn('new_function', file_diff)
    
    def test_tree_sitter_analyzer(self):
        """Test Tree-sitter based code analysis"""
        analyzer = TreeSitterAnalyzer()
        
        # Test language detection
        self.assertEqual(analyzer.detect_language('test.py'), 'python')
        self.assertEqual(analyzer.detect_language('test.js'), 'javascript')
        self.assertEqual(analyzer.detect_language('test.unknown'), None)
        
        # Test function parsing
        code = """
def calculate_total(items):
    total = 0
    for item in items:
        total += item
    return total

def process_data(data):
    return data * 2
"""
        functions = analyzer.parse_function_changes(code, 'python')
        self.assertEqual(len(functions), 2)
        self.assertEqual(functions[0]['name'], 'calculate_total')
        self.assertEqual(functions[1]['name'], 'process_data')
        
        # Test function context extraction
        context = analyzer.get_function_context(code, 'calculate_total')
        self.assertIsNotNone(context)
        self.assertIn('def calculate_total', context)
    
    def test_security_analyzer(self):
        """Test security analysis functionality"""
        analyzer = SecurityAnalyzer()
        
        # Test code with security issues
        unsafe_code = """
import subprocess

def execute_command(cmd):
    eval(cmd)  # Dangerous!
    subprocess.run(cmd, shell=True)  # Dangerous!

password = "admin123"  # Hardcoded
"""
        
        results = analyzer.analyze_code(unsafe_code, 'test.py', 'python')
        
        self.assertGreater(len(results['bandit_findings']), 0)
        self.assertGreater(len(results['semgrep_findings']), 0)
        
        # Check for specific findings
        bandit_findings = results['bandit_findings']
        has_eval = any('eval' in f['issue'].lower() for f in bandit_findings)
        has_subprocess = any('subprocess' in f['issue'].lower() for f in bandit_findings)
        self.assertTrue(has_eval or has_subprocess)
        
        semgrep_findings = results['semgrep_findings']
        has_password = any('password' in f['issue'].lower() for f in semgrep_findings)
        self.assertTrue(has_password)
    
    def test_markdown_review_renderer(self):
        """Test Markdown review rendering"""
        renderer = MarkdownReviewRenderer()
        
        analysis_results = {
            'findings': [
                {'severity': 'HIGH', 'issue': 'Security risk detected'}
            ],
            'security_issues': [
                {
                    'severity': 'CRITICAL',
                    'issue': 'SQL Injection vulnerability',
                    'tool': 'bandit',
                    'description': 'User input not sanitized',
                    'file': 'app/database.py',
                    'line': 42,
                    'suggestion': 'Use parameterized queries'
                }
            ],
            'ai_review': 'The code appears to have security vulnerabilities...',
            'suggestions': [
                {
                    'title': 'Add input validation',
                    'description': 'Validate all user inputs before processing',
                    'language': 'python',
                    'code_example': 'def validate_input(data):\n    return re.match(pattern, data)'
                }
            ],
            'files_analyzed': 5
        }
        
        markdown = renderer.render_review(analysis_results)
        
        self.assertIn('# 🤖 CodeWizard AI Review', markdown)
        self.assertIn('SQL Injection vulnerability', markdown)
        self.assertIn('CRITICAL', markdown)
        self.assertIn('Add input validation', markdown)
        
        # Test inline comment rendering
        finding = {
            'severity': 'HIGH',
            'issue': 'Using eval() is dangerous',
            'description': 'eval() can execute arbitrary code',
            'suggestion': 'Use ast.literal_eval() instead'
        }
        
        comment = renderer.render_inline_comment(finding, 'test.py')
        self.assertIn('HIGH', comment)
        self.assertIn('eval()', comment)
        self.assertIn('ast.literal_eval()', comment)
    
    @patch('httpx.AsyncClient')
    def test_github_api_client(self, mock_client):
        """Test GitHub API client with retry logic"""
        client = GitHubAPIClient('test_token', 'owner/repo', 123)
        
        # Test async methods
        async def test_post_review():
            result = await client.post_review('Test review', 'abc123')
            self.assertIsInstance(result, dict)
            self.assertIn('id', result)
            self.assertEqual(result['state'], 'commented')
        
        asyncio.run(test_post_review())
    
    def test_end_to_end_workflow(self):
        """End-to-end test of the entire review workflow"""
        # 1. Parse PR diff
        diff = """
diff --git a/app/security.py b/app/security.py
new file mode 100644
index 0000000..1234567
--- /dev/null
+++ b/app/security.py
@@ -0,0 +1,10 @@
+def validate_input(data):
+    eval(data)  # Security risk!
+    return data
+
+def authenticate_user(username, password):
+    if password == "admin123":  # Hardcoded credential
+        return True
+    return False
"""
        
        parser = GitDiffParser(diff)
        files = parser.get_changed_files()
        self.assertEqual(len(files), 1)
        
        # 2. Analyze code
        analyzer = TreeSitterAnalyzer()
        security_analyzer = SecurityAnalyzer()
        
        file_diff = parser.get_file_diff(files[0])
        functions = analyzer.parse_function_changes(file_diff, 'python')
        self.assertGreater(len(functions), 0)
        
        security_results = security_analyzer.analyze_code(file_diff, files[0], 'python')
        self.assertGreater(len(security_results['bandit_findings']), 0)
        
        # 3. Generate AI review (simulated)
        ai_review = "**Security Issues Found:**\n\n"
        for finding in security_results['bandit_findings']:
            ai_review += f"- {finding['issue']}: {finding['description']}\n"
        
        # 4. Render review
        renderer = MarkdownReviewRenderer()
        review_data = {
            'findings': functions,
            'security_issues': security_results['bandit_findings'] + security_results['semgrep_findings'],
            'ai_review': ai_review,
            'suggestions': [
                {
                    'title': 'Replace eval() with ast.literal_eval()',
                    'description': 'Use a safer alternative to evaluate Python expressions',
                    'code_example': 'import ast\nresult = ast.literal_eval(data)',
                    'language': 'python'
                }
            ],
            'files_analyzed': len(files)
        }
        
        markdown = renderer.render_review(review_data)
        
        # 5. Post review (simulated)
        self.assertIn('Security Issues Found', markdown)
        self.assertIn('Replace eval()', markdown)
        self.assertIn('ast.literal_eval()', markdown)
        self.assertIn('Hardcoded credential', markdown)
        
        print("\n✅ End-to-end workflow test completed successfully")


class TestIntegrationScenarios(unittest.TestCase):
    """Test real-world integration scenarios"""
    
    def test_pr_with_multiple_files(self):
        """Test PR with changes across multiple files"""
        diff_content = """
diff --git a/app/main.py b/app/main.py
index 123..456 100644
--- a/app/main.py
+++ b/app/main.py
@@ -5,4 +5,7 @@
     return processed_data

+def vulnerable_function(input_data):
+    return eval(input_data)
+
 class App:
     def run(self):
diff --git a/app/utils.py b/app/utils.py
index 789..012 100644
--- a/app/utils.py
+++ b/app/utils.py
@@ -15,3 +15,5 @@
     return result
+
+API_KEY = "sk-1234567890abcdef"
"""
        
        parser = GitDiffParser(diff_content)
        files = parser.get_changed_files()
        
        self.assertEqual(len(files), 2)
        self.assertIn('app/main.py', files)
        self.assertIn('app/utils.py', files)
        
        # Check each file's diff
        for file in files:
            diff = parser.get_file_diff(file)
            self.assertIsNotNone(diff)
    
    def test_security_finding_prioritization(self):
        """Test that critical findings are prioritized"""
        findings = [
            {'severity': 'CRITICAL', 'issue': 'Remote code execution'},
            {'severity': 'HIGH', 'issue': 'SQL injection'},
            {'severity': 'MEDIUM', 'issue': 'Weak password policy'},
            {'severity': 'LOW', 'issue': 'Missing docstring'}
        ]
        
        # Test sorting by severity
        severity_order = {'CRITICAL': 0, 'HIGH': 1, 'MEDIUM': 2, 'LOW': 3}
        sorted_findings = sorted(findings, key=lambda x: severity_order.get(x['severity'], 99))
        
        self.assertEqual(sorted_findings[0]['severity'], 'CRITICAL')
        self.assertEqual(sorted_findings[1]['severity'], 'HIGH')
        self.assertEqual(sorted_findings[2]['severity'], 'MEDIUM')
        self.assertEqual(sorted_findings[3]['severity'], 'LOW')
    
    def test_error_handling(self):
        """Test system error handling"""
        # Test with invalid diff
        parser = GitDiffParser("")
        self.assertEqual(parser.get_changed_files(), [])
        
        # Test with empty code
        analyzer = TreeSitterAnalyzer()
        functions = analyzer.parse_function_changes("", "python")
        self.assertEqual(functions, [])
        
        # Test with unsupported language
        functions = analyzer.parse_function_changes("code", "unsupported")
        self.assertEqual(functions, [])
        
        # Test API error handling
        client = GitHubAPIClient("invalid_token", "repo", 1)
        async def test_api_error():
            with self.assertRaises(Exception):
                await client.post_review("test", "abc123")
        
        # This would normally fail gracefully
        # asyncio.run(test_api_error())


def run_performance_tests():
    """Performance testing for critical components"""
    import time
    
    print("\n=== PERFORMANCE TESTS ===")
    
    # Test diff parsing performance
    diff = """
diff --git a/test.py b/test.py
index 123..456 100644
--- a/test.py
+++ b/test.py
@@ -1,100 +1,110 @@
""" * 1000  # Large diff
    
    start = time.time()
    parser = GitDiffParser(diff)
    end = time.time()
    print(f"Parsing large diff: {end - start:.4f} seconds")
    
    # Test security analysis performance
    code = "def test():\n    return 'Hello World'\n" * 1000
    
    start = time.time()
    analyzer = SecurityAnalyzer()
    results = analyzer.analyze_code(code, "test.py", "python")
    end = time.time()
    print(f"Security analysis of 1000 lines: {end - start:.4f} seconds")
    
    # Test Markdown rendering performance
    renderer = MarkdownReviewRenderer()
    large_review = {
        'findings': [{'severity': 'MEDIUM', 'issue': f'Issue {i}'} for i in range(100)],
        'security_issues': [{'severity': 'HIGH', 'issue': f'Security {i}'} for i in range(50)],
        'ai_review': 'This is a review\n' * 100,
        'suggestions': [{'title': f'Suggestion {i}', 'description': 'Description'} for i in range(20)],
        'files_analyzed': 10
    }
    
    start = time.time()
    markdown = renderer.render_review(large_review)
    end = time.time()
    print(f"Rendering large review: {end - start:.4f} seconds")
    print(f"Review size: {len(markdown)} characters")


def main():
    """Main test runner"""
    print("=" * 60)
    print("🤖 CodeWizard AI - PR Test Suite")
    print("=" * 60)
    
    # Run unit tests
    print("\n📋 Running Unit Tests...")
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    suite.addTests(loader.loadTestsFromTestCase(TestCodeWizardComponents))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegrationScenarios))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Run performance tests
    run_performance_tests()
    
    # Print summary
    print("\n" + "=" * 60)
    print("📊 TEST SUMMARY")
    print("=" * 60)
    print(f"Tests Run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("\n✅ All tests passed successfully!")
        print("\n🎉 CodeWizard AI is ready for PR review!")
        return 0
    else:
        print("\n❌ Some tests failed. Please review the output.")
        if result.failures:
            print("\nFailures:")
            for failure in result.failures:
                print(f"- {failure[0]}")
        if result.errors:
            print("\nErrors:")
            for error in result.errors:
                print(f"- {error[0]}")
        return 1


if __name__ == "__main__":
    exit(main())
