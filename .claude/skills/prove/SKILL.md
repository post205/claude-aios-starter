---
name: prove
description: By Toffer Lorenzana. Use before saying any piece of work is finished, and before anything is sent, published, paid or deleted. Also use when someone says "prove it", "check it", "is it really done", "make sure it will not fail", or corrects the same thing a second time ("I told you", "again", "stop doing that"). Five steps - say what the proof is, use the thing as a real person would, have a fresh reviewer grade it, stop at one-way doors, and turn a repeated correction into a pass/fail check in rules/.
metadata:
  author: Toffer Lorenzana (https://toffspot.com)
---

# Prove

Made by Toffer Lorenzana. The five steps come from a December 2026 talk by Lauren Tan, as
reported by Nate Herk.

Building with AI is cheap now. Checking is where the effort goes. This skill is how work
gets checked before it is called done.

It has code in it. `check.py` holds the owner's repeated corrections as tests that pass or
fail. A rule written in `CLAUDE.md` can be read and skipped. A check cannot.

## The five steps

Do them in order. In the final report, say which ones you did and how.

### 1. Say what the proof is, then produce it

Before starting, name the evidence that would show the work is right. Agree it with the
user if it is not obvious. "It looks right" is not evidence.

- An email or a document: every name, date and number matched to where it came from.
- A report or a sheet: every total traced to its source rows.
- A web page: the page opened and looked at, on a phone-size screen too.
- A slide deck: every slide looked at.
- An automation: one real example taken all the way through.

### 2. Use it the way a real person would

Open it. Click the buttons. Follow the links. Fill in the form. Do the steps a first-timer
would do, in the order they are written.

### 3. The builder does not grade

Whoever wrote the work rates it too kindly. Before anything is published or sent, start a
fresh reviewer that has not seen this conversation (the Agent tool). Give it the work and
what it is for. Do not give it your conclusion. Fix what it finds, or say why you did not.

If no Agent tool is available, tell the user to open a new conversation, paste the work,
and ask "what is wrong with this?"

**For writing, the reviewer is the prose judge.** Anything written in the user's voice goes
through `judge.md` in this folder before the user sees it as finished. It is a new reviewer
that reads the user's slop register and the draft, and returns the lines that fail. Run
`check.py` first. The judge is for what a pattern cannot see.

### 4. Stop at one-way doors

Sending, paying, deleting and publishing cannot be taken back. Each one needs the user's
yes in the conversation, for that specific action. A yes for one send is not a yes for the
next. Anything that can be undone, do without asking.

### 5. Run the checks, and add one when a correction repeats

Run the checks on every file you changed. Use `python3` on a Mac and `python` on Windows:

```
python3 .claude/skills/prove/check.py FILE [FILE...]
python3 .claude/skills/prove/check.py --dir some/folder
```

If Python is not installed, read each file in `rules/` and search the changed files for
its `pattern` yourself. Say that you did it that way.

A failure is a correction the user has already made. Fix it. If the hit is wrong for this
file, ask the user. A file waives one rule with the text `checks-allow: <rule-id>` in a comment.

**When the user corrects the same thing a second time, write a check that day.**

**When the user calls a line slop, do it the first time.** Use the `slop-register` skill:
record the line, write the check, prove the check works.

1. Add `rules/<id>.json`:
   - `id`, `added` (the date), `why` (the user's words)
   - `files` (name patterns such as `*.md`), optional `not_files`, optional `paths` / `not_paths` (parts of the full path)
   - `target`: `raw` (the file as written), `text` (what a reader sees on an HTML page), `prose` (a page's visible text, or a document without its front matter, code, links and quoted lines), or `headings` (the text of every h1 and h2)
   - optional `doc_paths`: a page is checked anywhere, but a `.md` or `.txt` file only inside these folders
   - `pattern` (a regular expression), optional `flags`
   - `message` (what to do about it)
   - `fails`: the exact thing the user rejected. `passes`: what replaced it.
2. Run `python3 .claude/skills/prove/check.py --selftest`. The rule must catch its `fails` and leave its `passes` alone.
3. Run it on the file that prompted the correction. It should fail, then pass after the fix.
4. Tell the user the rule's name and what it catches.

A rule that belongs to one project only can go in that project's `.claude/checks/` folder instead, in the same format.

Only write a check for something a pattern can see, such as a banned word, a missing
field or a key in a file. A judgment call stays a written rule in `CLAUDE.md`.

## What ships in rules/

Five rules. `check.py --list` shows them.

- `no-secrets-in-files` catches a password or key written into a file.
- Four `slop-*` rules catch common AI wording: stock words, "it's not X, it's Y", setup
  phrases and chatbot phrases. They are a starting point. If you write that way yourself,
  delete the rule file.

The rest are yours to add. The `slop-register` skill adds one each time you reject a line.

## Checking every file automatically (optional)

`check.py --hook` is built to be called by a Claude Code hook after each file is written.
Set it up only if the user asks, and only after confirming Python is installed. Add this to
`hooks` in `.claude/settings.json`, keeping whatever is already there:

```json
"PostToolUse": [
  {
    "matcher": "Edit|Write|MultiEdit|NotebookEdit",
    "hooks": [
      { "type": "command", "command": "python3 .claude/skills/prove/check.py --hook", "timeout": 10 }
    ]
  }
]
```

It reports only what an edit adds. Problems already in a committed file are left alone.

## What the checks cannot do

They catch known mistakes in files. They do not tell you the work is right. Steps 1 to 4
are still yours to do.
