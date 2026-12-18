#!/usr/bin/env python3
"""Checks: your corrections as pass/fail tests.

Each rule in rules/*.json is one correction you have made more than once. A rule
in a file can be read and skipped. These cannot: a file either passes or fails.

  check.py FILE [FILE...]     check files; exit 1 if any rule fails
  check.py --dir DIR          check every text file under DIR
  check.py --selftest         prove every rule catches its own bad example
  check.py --list             list the rules
  check.py --hook             read a Claude Code PostToolUse event on stdin,
                              check the file that was written, exit 2 with the
                              failures on stderr so Claude has to fix them

A project can add its own rules in <project>/.claude/checks/*.json.
A file can waive one rule by containing the text:  checks-allow: <rule-id>
"""
import fnmatch
import html
import json
import os
import re
import subprocess
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP_DIRS = {'node_modules', '.git', '.netlify', 'vendor', 'dist', 'build', '.next', '__pycache__', '.venv'}
SKIP_NAMES = ('*.min.js', '*.min.css', '*.map', '*.lock', 'package-lock.json')
MAX_BYTES = 2_000_000
BROKEN = []   # rule files that could not be loaded: (file, reason)


def load_rules(for_path=None):
    dirs = [os.path.join(HERE, 'rules')]
    if for_path:
        root = project_root(for_path)
        if root:
            dirs.append(os.path.join(root, '.claude', 'checks'))
    rules = []
    for d in dirs:
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            if not name.endswith('.json'):
                continue
            full = os.path.join(d, name)
            try:
                with open(full, encoding='utf-8') as f:
                    rule = json.load(f)
                if not isinstance(rule, dict):
                    raise ValueError('the file must hold one JSON object')
                for key in ('id', 'pattern', 'message'):
                    if not isinstance(rule.get(key), str) or not rule[key]:
                        raise ValueError('"%s" is missing' % key)
                for key in ('files', 'not_files', 'paths', 'not_paths', 'doc_paths', 'fails', 'passes'):
                    if isinstance(rule.get(key), str):
                        rule[key] = [rule[key]]
                rule['_re'] = re.compile(rule['pattern'], flags_of(str(rule.get('flags', ''))))
            except Exception as e:
                if (full, str(e)) not in BROKEN:
                    BROKEN.append((full, str(e)))
                    print('BROKEN RULE FILE  %s  (%s). It is being skipped.' % (full, e), file=sys.stderr)
                continue
            rule['_file'] = full
            rules.append(rule)
    return rules


def flags_of(s):
    f = 0
    if 'i' in s:
        f |= re.I
    if 'm' in s:
        f |= re.M
    if 's' in s:
        f |= re.S
    return f


def project_root(path):
    d = os.path.dirname(os.path.abspath(path))
    while True:
        if os.path.isdir(os.path.join(d, '.git')) or os.path.isdir(os.path.join(d, '.claude')):
            return d
        up = os.path.dirname(d)
        if up == d:          # the top of the disk, on Mac, Linux and Windows
            return None
        d = up


def visible_text(src):
    """What a reader sees on an HTML page: no scripts, styles, comments or tags."""
    s = re.sub(r'<!--.*?-->', ' ', src, flags=re.S)
    s = re.sub(r'<(script|style|template|svg|code|pre)\b.*?</\1>', ' ', s, flags=re.S | re.I)
    s = re.sub(r'<[^>]+>', ' ', s)
    return html.unescape(s)


def prose(src):
    """Sentences a reader reads: a page's visible text, or a document without its
    front matter, code, links and quoted lines."""
    s = src.replace('\r\n', '\n').replace('\r', '\n')
    # A page has closing tags. A document with one stray <br> or "<10k" does not.
    is_page = re.search(r'<!doctype|<html\b|<body\b|</[a-z][a-z0-9]*\s*>', s, re.I)
    if is_page:
        s = re.sub(r'<blockquote\b.*?</blockquote>', ' ', s, flags=re.S | re.I)
        s = visible_text(s)
    else:
        s = re.sub(r'\A\s*---\n.*?\n---\n', ' ', s, flags=re.S)
        s = re.sub(r'```.*?```', ' ', s, flags=re.S)
        s = re.sub(r'`[^`\n]*`', ' ', s)
        s = re.sub(r'(?m)^[ \t]*>.*$', ' ', s)
    s = re.sub(r'https?://\S+', ' ', s)
    # Curly quotes and wrapped lines must not hide a phrase.
    s = s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
    s = re.sub(r'[ \t\xa0]+', ' ', s)
    s = re.sub(r'(?<=\S) ?\n ?(?=\S)', ' ', s)
    return s


def headings(src):
    """The text of every h1 and h2, children included."""
    s = re.sub(r'<!--.*?-->', ' ', src, flags=re.S)
    s = re.sub(r'<(script|style|template)\b.*?</\1>', ' ', s, flags=re.S | re.I)
    out = []
    for m in re.finditer(r'<(h[12])\b[^>]*>(.*?)</\1>', s, flags=re.S | re.I):
        out.append(' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', m.group(2))).split()))
    return out


def applies(rule, path):
    name = os.path.basename(path)
    full = os.path.abspath(path).replace('\\', '/')
    if not any(fnmatch.fnmatch(name, g) for g in rule.get('files', ['*'])):
        return False
    if any(fnmatch.fnmatch(name, g) for g in rule.get('not_files', [])):
        return False
    paths = rule.get('paths')
    if paths and not any(p in full for p in paths):
        return False
    if any(p in full for p in rule.get('not_paths', [])):
        return False
    # doc_paths: a page is checked anywhere, but a document (.md, .txt) only in these folders.
    doc_paths = rule.get('doc_paths')
    if doc_paths and name.lower().endswith(('.md', '.txt', '.markdown')) and not any(p in full for p in doc_paths):
        return False
    return True


def check_text(rule, src):
    """Return [(what matched, a short line showing where)], one per failure."""
    target = rule.get('target', 'raw')
    hits = []
    if target == 'headings':
        for h in headings(src):
            if rule['_re'].search(h):
                hits.append((h, h[:90]))
    else:
        text = visible_text(src) if target == 'text' else prose(src) if target == 'prose' else src
        for m in rule['_re'].finditer(text):
            a = max(0, m.start() - 35)
            hits.append((m.group(0), ' '.join(text[a:m.end() + 35].split())[:110]))
    return hits


def skip_file(path):
    name = os.path.basename(path)
    if any(fnmatch.fnmatch(name, g) for g in SKIP_NAMES):
        return True
    parts = set(os.path.abspath(path).split(os.sep))
    if parts & SKIP_DIRS:
        return True
    # The rule files, the skills and the memory notes quote the bad examples on purpose.
    full = os.path.abspath(path).replace('\\', '/')
    if '/.claude/skills/' in full or '/.claude/projects/' in full or '/.claude/checks/' in full:
        return True
    try:
        if os.path.getsize(path) > MAX_BYTES:
            return True
    except OSError:
        return True
    return False


def read_text(path):
    """The file as text, or None if it cannot be read or is not text."""
    try:
        with open(path, 'rb') as f:
            data = f.read()
    except OSError:
        return None
    if b'\x00' in data:
        return None
    try:
        return data.decode('utf-8')
    except UnicodeDecodeError:
        return data.decode('latin-1')


def check_file(path):
    """Return [(rule, [hits])] for one file, or None if the file was not checked."""
    if skip_file(path):
        return None
    src = read_text(path)
    if src is None:
        return None
    out = []
    for rule in load_rules(path):
        if not applies(rule, path):
            continue
        if ('checks-allow: ' + rule['id']) in src:
            continue
        hits = check_text(rule, src)
        if hits:
            out.append((rule, hits))
    return out


def committed_version(path):
    """The file as last committed, or None if it is new or not in a git repo."""
    d = os.path.dirname(os.path.abspath(path))
    try:
        top = subprocess.run(['git', '-C', d, 'rev-parse', '--show-toplevel'], capture_output=True, text=True, timeout=5)
        if top.returncode != 0:
            return None
        rel = os.path.relpath(os.path.realpath(path), os.path.realpath(top.stdout.strip())).replace(os.sep, '/')
        out = subprocess.run(['git', '-C', d, 'show', 'HEAD:' + rel], capture_output=True, timeout=5)
        return out.stdout.decode('utf-8', 'replace') if out.returncode == 0 else None
    except Exception:
        return None


def new_failures(path):
    """Failures this edit added. Old problems in an old file are not this edit's fault."""
    failures = check_file(path)
    if not failures:
        return failures
    before = committed_version(path)
    if before is None:
        return failures
    out = []
    for rule, hits in failures:
        old = Counter(key for key, _ in check_text(rule, before))
        fresh = []
        for key, line in hits:
            if old[key] > 0:
                old[key] -= 1
            else:
                fresh.append((key, line))
        if fresh:
            out.append((rule, fresh))
    return out


def report(path, failures, stream):
    for rule, hits in failures:
        print('FAIL  %s  [%s]' % (path, rule['id']), file=stream)
        print('      %s' % rule['message'], file=stream)
        for _, line in hits[:5]:
            print('      > %s' % line, file=stream)
        if len(hits) > 5:
            print('      > and %d more' % (len(hits) - 5), file=stream)


def selftest():
    rules = load_rules(os.path.join(os.getcwd(), 'x'))
    bad = len(BROKEN)
    for rule in rules:
        for ex in rule.get('fails', []):
            if not check_text(rule, ex):
                bad += 1
                print('BROKEN  %s did not catch: %r' % (rule['id'], ex))
        for ex in rule.get('passes', []):
            if check_text(rule, ex):
                bad += 1
                print('BROKEN  %s wrongly caught: %r' % (rule['id'], ex))
        if not rule.get('fails'):
            bad += 1
            print('BROKEN  %s has no failing example' % rule['id'])
    print('%d rules, %d problems' % (len(rules), bad))
    return 1 if bad else 0


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--list' in argv:
        for r in load_rules(os.path.join(os.getcwd(), 'x')):
            print('%-24s %s' % (r['id'], r['message']))
        return 0
    if '--hook' in argv:
        try:
            event = json.load(sys.stdin)
            path = (event.get('tool_input') or {}).get('file_path')
        except Exception:
            return 0
        if not path or not os.path.isfile(path):
            return 0
        failures = new_failures(path)
        if failures is None:
            return 0
        if failures:
            report(path, failures, sys.stderr)
            print('These are corrections the owner of this project has already made. Fix them, or ask.', file=sys.stderr)
            return 2
        return 0
    files = []
    if '--dir' in argv:
        i = argv.index('--dir') + 1
        if i >= len(argv) or not os.path.isdir(argv[i]):
            print('Give --dir a folder that exists.')
            return 2
        base = argv[i]
        for root, dirs, names in os.walk(base):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            files += [os.path.join(root, n) for n in names]
    else:
        files = [a for a in argv if not a.startswith('--')]
    if not files:
        print(__doc__)
        return 2
    failed = checked = missing = 0
    for path in files:
        if not os.path.isfile(path):
            missing += 1
            print('MISSING  %s' % path)
            continue
        failures = check_file(path)
        if failures is None:
            continue
        checked += 1
        if failures:
            failed += 1
            report(path, failures, sys.stdout)
    skipped = len(files) - checked - missing
    print('%d files checked, %d failed' % (checked, failed)
          + (', %d skipped (not text, too big, or left out on purpose)' % skipped if skipped else '')
          + (', %d missing' % missing if missing else ''))
    if BROKEN:
        print('%d rule files are broken and were skipped. Run --selftest.' % len(BROKEN))
    return 1 if (failed or missing or BROKEN) else 0


if __name__ == '__main__':
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors='replace')   # a peso sign must not crash a Windows console
        except Exception:
            pass
    sys.exit(main(sys.argv[1:]))
