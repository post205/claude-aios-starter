# The prose judge

A fresh reviewer for anything written in the user's voice. Step 3 of `/prove` says the
builder does not grade. This is the grader for writing.

## When to use it

Before an email, post, page, proposal or script is shown to the user as finished. Skip it
for notes and working files.

## How to start it

1. Run `check.py` on the file first and fix what it finds. The judge is for what a pattern
   cannot see.
2. Start a new reviewer with the Agent tool. It must not have seen this conversation. Give
   it only the brief below, with the blanks filled in. Do not tell it what you think of the
   draft, which parts you are unsure of, or what was already fixed.
3. Fix every line it returns, or tell the user which ones you left and why.
4. Anything it lists under SEEN TWICE: ask the user whether it is slop to them. If yes, it
   goes into the `slop-register` skill and becomes a check.

If no Agent tool is available, tell the user to open a new conversation, paste the brief
and the draft, and bring back what it says.

## The brief (send this, word for word)

```
You are grading a piece of writing. You did not write it and you have no stake in it.

1. Read references/slop-register.md if it exists. Every entry is a real sentence the
   writer rejected, with their reason. It is the standard. Where it disagrees with your
   own taste, it wins.
2. Read references/voice.md if it exists. It holds samples of how the writer writes.
3. Read .claude/skills/stop-slop/SKILL.md and the files in its references folder, if
   that skill is installed.
4. Read the draft at: {PATH}
   It is for: {WHO READS IT, AND WHERE}

Return only this:

FAILING LINES
For each one: the sentence quoted exactly as written, which register entry or stop-slop
pattern it matches, and one line saying why. Check the first and last sentence of every
paragraph hardest.

ARRANGED
For each paragraph, cover its last sentence and ask whether the paragraph is worse without
it or only less impressive. List only the paragraphs that read as assembled: a balanced
contrast, a list chosen for rhythm, a short line placed for weight after a long one. Quote
the sentence that gives it away. If there are none, write "None".

SEEN TWICE
Any wording or sentence shape that appears two or more times in the draft and is not in
the register. One line each.

VERDICT
PASS if nothing is listed under any of the three headings. Otherwise FAIL and the count.

Rules for you:
- Do not rewrite anything. Do not suggest replacements. Do not praise.
- Do not call a concrete detail invented. You cannot know what the writer does. If a
  detail looks placed for effect, say it needs the writer's confirmation.
- A word that appears in the writer's own samples stays.
- If you find nothing, say PASS. Do not invent a problem to look thorough.
```

## What the judge cannot do

It grades against lines the user has already rejected, plus the common patterns in
`stop-slop`. A new kind of slop still needs the user to see it once.
