"""Keep the page's content security policy in step with its script.

The app is one file with one inline <script>, and the policy allows only that exact script, by
its SHA-256 hash. Any edit to the script changes the hash, so after editing index.html run:

  python tests/csp.py --fix

run_tests.py calls check() and fails if the hash is stale (the app would refuse to run).
"""
import base64, hashlib, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(ROOT, 'index.html')
META = re.compile(r'(<meta http-equiv="Content-Security-Policy" content="[^"]*script-src )\'sha256-[A-Za-z0-9+/=]*\'')

def script_hash(html):
    scripts = re.findall(r'<script>(.*?)</script>', html, re.S)
    if len(scripts) != 1: raise SystemExit(f'expected exactly one inline <script>, found {len(scripts)}')
    return 'sha256-' + base64.b64encode(hashlib.sha256(scripts[0].encode('utf-8')).digest()).decode()

def check():
    """Returns an error message, or '' if the policy matches the script."""
    with open(PAGE, encoding='utf-8') as f: html = f.read()
    m = META.search(html)
    if not m: return 'index.html has no content security policy with a script hash'
    want = script_hash(html)
    if f"'{want}'" not in m.group(0): return 'the content security policy has a stale script hash. Run: python tests/csp.py --fix'
    return ''

if __name__ == '__main__':
    if '--fix' in sys.argv:
        with open(PAGE, encoding='utf-8') as f: html = f.read()
        new, n = META.subn(lambda m: m.group(1) + f"'{script_hash(html)}'", html)
        if n != 1: raise SystemExit('could not find the content security policy <meta> tag')
        with open(PAGE, 'w', encoding='utf-8') as f: f.write(new)
        print('Script hash updated:', script_hash(html))
    else:
        err = check(); print(err or 'Content security policy matches the script'); sys.exit(1 if err else 0)
