---
name: slop-register
description: By Toffer Lorenzana. Your own list of AI-sounding lines you have rejected, each one turned into a check so it does not come back. Use when the user says a line "sounds like AI", "is slop", "is not how I write", "too salesy", "I would never say that", rewrites a sentence Claude wrote, or asks to add something to their slop register. Also read `references/slop-register.md` before writing anything in the user's voice.
metadata:
  author: Toffer Lorenzana (https://toffspot.com)
---

# Slop register

Made by Toffer Lorenzana. This is the blank version of the register he keeps for his own
writing.

A slop register is a list of real sentences the owner of this folder read and rejected.
Each entry has the sentence, the owner's reason, and what replaced it. General advice about
AI writing lives in the `stop-slop` skill. This file is different: it is only what this one
person has refused, in their words.

The register lives in `references/slop-register.md`. If that file does not exist, create it
from `register-template.md` in this folder.

## When the user rejects a line

Do all three before the conversation moves on.

### 1. Record it

Add an entry to `references/slop-register.md`:

- **The line**, copied exactly as it was written.
- **Why**, in the user's own words. If they did not say why, ask once: "What is wrong with
  it for you?" Write down their answer, not your reading of it.
- **What replaced it.** If the fix was to delete the line, write "cut".
- **The date**, and where it was (the email, the page, the post).

Label anything that is your interpretation as yours.

### 2. Turn it into a check

If a pattern can see the problem, such as a word, a phrase or a sentence shape, add a rule
to the `prove` skill. Follow step 5 of `.claude/skills/prove/SKILL.md`:

- the rejected line goes under `fails`
- the replacement goes under `passes`
- use `"target": "prose"` and the same `files`, `not_files` and `not_paths` as the
  `slop-*.json` rules that came with the kit

Add the search pattern under the entry in the register too, so the user can see what is
being looked for.

If no pattern can see it ("this paragraph feels arranged"), leave it as a register entry.
The prose judge in the `prove` skill reads the register and applies it.

### 3. Prove the check works

```
python3 .claude/skills/prove/check.py --selftest
python3 .claude/skills/prove/check.py THE-FILE
```

On Windows, type `python` where this says `python3`. The rule must catch the rejected line
and leave the replacement alone. Tell the user the
rule's name and what it catches.

## Before writing in the user's voice

1. Read `references/slop-register.md` and `references/voice.md`.
2. Write the draft.
3. Run `check.py` on it and fix what fails.
4. Send it to the prose judge (`.claude/skills/prove/judge.md`).
5. Then show the user.

## Rules for keeping the register

- **Only lines the user rejected.** Never add a guess about what they might dislike.
- **Their choice beats the register.** If they write a word the register bans, the word
  stays. Update the entry.
- **Check their own writing before cutting a word.** If it appears in `references/voice.md`
  or in something they wrote, it is their voice.
- **Do not call a detail invented.** If a concrete detail looks placed for effect, ask the
  user whether it is true. You do not know what they do all day.
- **One entry per line rejected.** Do not merge entries into general advice. The exact
  sentence is what makes the register useful.
- **A rule the user states once becomes a check, not a memory.** Banned phrases come back
  when a draft is being simplified, because stock phrasing is what "simple" reaches for.

## What this cannot do

It stops slop the user has already named. A new kind still has to be seen by a person once.
The register is how once is enough.
