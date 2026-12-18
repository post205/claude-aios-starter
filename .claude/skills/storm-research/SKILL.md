---
name: storm-research
description: By Toffer Lorenzana. Researches one question from five points of view, shows where the sources disagree, and checks every source before you read the report. Use when someone says "storm research", "storm this", "research this properly", "give me a briefing on X", or is about to decide something that rests on facts they have not checked. Writes one report you open in a browser. Too heavy for a quick lookup.
argument-hint: "[the question to research]"
metadata:
  author: Toffer Lorenzana (https://toffspot.com)
---

# Storm Research

Made by Toffer Lorenzana.

The method is STORM, from Stanford's OVAL lab: research a subject by asking questions from
several points of view, then write from what was found (Shao and others, 2024,
github.com/stanford-oval/storm). Nate Herk's video on STORM is where Toffer first saw it
used with Claude. The steps, briefs and report page in this folder are Toffer's.

One answer from one point of view misses things and repeats whatever is most often said
online. This skill sends five researchers who each look from a different seat, compares
what they bring back, and then has new reviewers open every source to see whether it says
what the report claims.

## Before you start

Tell the user two things, then go:

- It takes several minutes and starts about ten helpers, so it uses much more of their
  Claude plan than a normal question.
- It needs web search. If web search is not available in this session, stop and say so.

## Step 1. Agree the question

1. Take the question from what the user typed after the command. If there is none, ask.
2. Read `context/about-me.md`, `context/about-business.md` and `context/priorities.md` if
   they exist. They tell you who is asking and what decision this is for.
3. Say back in one line: the question as you understand it, and what the user will decide
   with the answer. Ask a question of your own only if two readings would send the research
   in different directions.
4. Make a short file name from the question, lower case with hyphens.

## Step 2. Choose the five seats

Pick five points of view for this question. Three are always in:

- **The one who does it.** Someone who works with this every day and knows where it breaks.
- **The one who doubts it.** Someone who thinks the common view is overstated and can say why.
- **The one who follows the money.** Who earns from the current story, and what it costs.

Choose the other two to fit the question. A few that often fit: the customer, the
regulator, the researcher who measures it, the competitor, the person who watched the last
version of this happen, the person on the ground in the user's own country or city.

Tell the user the five seats in one line.

## Step 3. Send the five researchers

Start five helpers in a single message so they work at the same time (the Agent tool,
`general-purpose`). Each one gets the same question and its own seat. Send this brief, with
the blanks filled in:

```
Research this question from one point of view.

QUESTION: {the question, and the decision it is for}
YOUR SEAT: {the seat, and one line on what this person cares about}

Search the web and read the sources yourself. Prefer the original over a summary of it:
the study over the article about the study, the official page over the blog post, the
company's own filing over a news report. Prefer recent sources and give the date of each.

Return exactly this, in under 400 words:

POSITION
Two sentences. What someone in this seat believes about the question.

FINDINGS
Three to five. Each one is a single claim, then the source's name, its date, its web
address, and the exact figure or the exact words it rests on. A claim with no source you
opened does not go in.

ONLY FROM THIS SEAT
One thing this person knows that the others are likely to miss.

COULD NOT FIND
What you looked for and did not find. Say so plainly. Do not fill the gap with a guess.
```

When all five are back, tell the user in two or three lines where they agree and where the
sharpest disagreement is. Do not paste the five reports into the chat.

If the Agent tool is not available, do the five seats yourself, one after another, and say
in the report that one researcher did all five.

## Step 4. Compare them

Work from the five reports only. Write down:

1. **Disagreements.** Where two seats claim opposite things. Name both claims and both sources.
2. **What all five accept.** Even the doubter. This is the most reliable finding.
3. **How strong each claim is.** Rank the evidence in this order: a published study or an
   official record, then a company's own filing or official data, then a single survey, then
   a news report, then someone's opinion.
4. **What nobody covered.** The gap that no seat looked at.
5. **The settling question.** The one fact that would end the biggest disagreement if
   someone had it.

## Step 5. Write the report

1. Read `report-template.html` in this folder. Copy it and fill it in. Keep its styles.
2. Fill every section:
   - **The short answer.** What is settled first, then what is still argued. A busy reader
     should be able to stop here.
   - **What we know.** Up to five findings, most reliable first. Each one has a confidence
     label (High, Medium or Low), which seats support it and which seat challenges it.
   - **Where the sources disagree.** From step 4.
   - **What nobody covered.**
   - **What to do.** Three to six actions written for this user and their decision.
   - **What you can say.** Three lists: safe to say, say with a caveat, do not say.
   - **Sources.** Every source, with its date and address.
3. Save it as `research/{file-name}.html` in the current folder. Create `research/` if it
   is not there.

## Step 6. Check every source

Whoever wrote the report rates it too kindly, so new reviewers do this step. Do not skip it.

Group the sources into four to six batches. Start one helper per batch, in a single
message. Each gets the brief below.

If the Agent tool is not available, ask the user to open a new conversation, paste the
brief and one batch at a time, and bring back the verdicts. If they would rather not, check
the sources yourself and change the last section of the report to say that the same
researcher wrote and checked it.

```
Check these claims against their original sources. Assume nothing. A summary on someone
else's site is not the original.

{for each claim: the claim as the report states it, the figure or quote, the source's
name and address}

For each one, open the original and answer:
- Does the source exist at that address, and is the title, author and date right?
- Does it say what the claim says? Give the figure or the words as the source has them.
- Is it a published study, an official record, a company's own claim, a survey, a news
  report or an opinion?
- If the claim is disputed, name the strongest source that disagrees.

Give each one a verdict:
CONFIRMED - the source says this.
CORRECTED - the source says something close. Give the right figure or wording.
NOT FOUND - you could not open the source or could not find the claim in it.
WRONG - the source says something else, or does not exist.

Under 300 words in all.
```

Then change the report:

- Fix every CORRECTED figure, title and date.
- Take out every WRONG claim and its source. Move every NOT FOUND claim to the "Not
  confirmed" section. If that section ends up empty, write "None" in it.
- Lower the confidence label of any finding that lost a source.
- Mark each source in the list with its verdict.
- Fill in the count at the top of the report: how many sources were checked, and how many
  were confirmed, corrected, not found and wrong. The count must be true.
- Rewrite "What you can say" from the verdicts.

## Step 7. Hand it over

1. Open the report for the user: `open` on a Mac, `xdg-open` on Linux. On Windows use
   `start "" "the-file"` in Command Prompt or `Invoke-Item` in PowerShell. If none works,
   give the path.
2. In the chat give: where the file is, the count from step 6, the short answer in two
   lines, and what is not safe to say.

## Rules

- **No invented sources.** Every claim traces to a page a helper opened. If a figure cannot
  be checked, it comes out or moves to "Not confirmed".
- **Say how it was made.** The five seats were chosen by Claude. When they agree, that is a
  strong lead. It is not the same as five independent experts agreeing. The report says
  this in its last section.
- **Confidence means evidence.** High needs a published study or an official record that
  was confirmed in step 6. A claim that many sites repeat is not High.
- **A report with no step 6 is not finished.** Do not hand over the version from step 5.
- **Five seats, no more.** More helpers cost more and do not make the report better.
