---
name: grill-me
description: Use when someone says "grill me", wants a plan or idea stress-tested, wants to get what is in their head into a file, or wants to deepen what their AIOS knows about them and their business. Interviews one question at a time and saves every answer to disk before asking the next.
---

## What this skill does

`/onboard` is a snapshot of you on Day 1. Businesses move. `/grill-me` is how the Memory layer keeps up.

It interviews the user, one question at a time, about a plan, a decision, or a part of their business. Every answer is written to a file **before** the next question is asked. At the end there is a dated capture on disk that the AIOS can read months later.

**The file is the point, not the conversation.** Long interviews outgrow the conversation's memory. Anything held only in chat gets blurred, merged, or dropped. So the file is the source of truth from the first answer.

## Before the first question

1. Read `CLAUDE.md`, then only the context files and earlier captures that bear on the topic. Do not ask for anything already written down. Ask about gaps, changes, decisions and tradeoffs.
2. Get today's real date from the shell (`date +%F`). Never guess it.
3. Create `brainstorms/{YYYY-MM-DD}-{topic-slug}.md`. Create the `brainstorms/` folder if it is missing. All captures live there, whatever the topic. Do not scatter them into project folders.
4. Never overwrite a capture. If the name is taken, add a time suffix. Resume an old capture only when the user points at it, and read it first so the question numbering continues.
5. If there is no topic yet, name the file `untitled-discovery`, ask what they want to explore, and record the answer as the goal.
6. Write the header (see the structure below), tell the user in one line where it is being saved, then ask the first question.

## The checkpoint rule

This rule does not bend. After **every** answer, before the next question:

1. Append one entry to the file: what was asked, what they said (their words where the wording matters), and anything they could not answer plus who can.
2. If the answer changes something said earlier, keep the earlier entry, mark it superseded, and point to the new one. The reasoning has to stay traceable.
3. Update the running summary at the top.
4. Read the saved entry back. If the write failed, say so, keep the answer visible in chat, and do not pretend it was saved.

One answer, one write. Never batch.

## How to interview

- **One question at a time.** Never a list.
- **Decisions get a suggestion.** Offer the answer you would pick, grounded in their context, and label it as your suggestion.
- **Facts get a neutral question.** Never lead with an invented fact about their business, and never save your guess as their answer.
- **Settle upstream first.** Resolve the decision other decisions depend on before asking about those.
- **Look before you ask.** If a file in the folder answers the question, read it. If they hand over a document, read it and raise only what is new.
- **Unknowns become flags.** When they cannot answer, record the open item and who owns it, then move on.
- **Stop means stop.** When they say done or pause, do not add one more question. Near the natural end, ask once: "Anything we have not touched?"

Keep four things distinguishable in the file at all times: what the user confirmed, what is tentative, what you suggested, and what is unresolved.

## Capture structure

```
# {Topic}: discovery notes
Date: {date} · Goal: {one line}
Status: in progress / paused / complete
Read first: {context files used, if any}

## Summary and decisions
(running synthesis, updated as you go)

## Q&A log
### Q1 · {topic}
- Asked: {question}
- Confirmed: {facts and decisions, in their words where it matters}
- Tentative or suggested: {unconfirmed, clearly labeled}
- Flags: {open item -> owner}

## Open flags
- {item} -> {who can answer}
```

## At the end, or on pause

1. Read the whole capture for contradictions and gaps. Mark conflicts as conflicts. Do not pick a business fact on the user's behalf.
2. Set the status and write the resume point.
3. **If the session was about building AIOS context:** move the confirmed, durable facts into the right file under `context/`, each with a dated link back to the capture. Leave everything else in that file alone. Confirmed decisions go in `decisions/log.md` once, not twice. Tentative ideas and your own suggestions stay in the capture until the user confirms them.
4. **If it was a plan or design session:** the capture is the output. Do not touch `context/`. Mention `/link` if the result should be findable later, and `/level-up` if it surfaced something worth building. Run neither on your own.
5. If `CLAUDE.md` does not mention `brainstorms/`, add one line under "Where things live". Individual captures do not get their own line.
6. Close with a short recap: the capture path, which context files changed, the open flags, and the next step.

## Rules

1. **Local only.** Writes go to `brainstorms/`, and to `context/` and `decisions/log.md` when the session calls for it. Nothing is sent, posted or published.
2. **No secrets.** Never ask for or save passwords, keys or account numbers. Note that one exists and where it is kept.
3. **A capture is evidence with a date on it.** It is what was said that day. Current truth lives in `context/`.
4. **`brainstorms/` is gitignored** in this kit, because captures hold private detail.

## Verification (for the implementer)

- **Fresh session.** The file exists before the first question is asked.
- **Same-day collision.** A second session on the same topic creates a new file. The first is untouched.
- **Correction.** A later answer contradicts an earlier one. Both entries remain, the first is marked superseded.
- **Stop.** The user says "pause". No further question is asked and the file carries a resume point.
- **Unconfirmed idea.** A suggestion the user did not confirm never reaches `context/`.
