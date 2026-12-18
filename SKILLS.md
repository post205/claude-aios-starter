# The skills in this kit

A skill is a command you type in the Claude box. Type `/` to see the list.

| Skill | By | What it does |
|---|---|---|
| `/onboard` | Toffer's version of the AIS-OS skill by Nate Herk | The seven-question setup interview. |
| `/storm-research` | **Toffer Lorenzana** | Researches one question from five points of view and checks every source before you read the report. |
| `/taste` | **Toffer Lorenzana**, on the Taste Search API by Taste Labs | Shows three real, well-designed references before anything is designed, builds from the one you pick, then looks at the result. Needs a free Taste account. |
| `/prove` | **Toffer Lorenzana** | Checks a piece of work before you send it, and turns a correction you repeat into a test that passes or fails. |
| `/slop-register` | **Toffer Lorenzana** | Keeps your own list of AI-sounding lines you rejected and turns each one into a check. |
| `/stop-slop` | Hardik Pandya (MIT License) | Removes common AI wording from a draft. |
| `/audit` | Toffer's version of the AIS-OS skill by Nate Herk | Scores your setup out of 100 and saves the report. |
| `/level-up` | Toffer's version of the AIS-OS skill by Nate Herk | Asks about your week and helps you build one automation. |
| `/grill-me` | Adapted from Nate Herk's AIS-OS | Asks you one question at a time and saves every answer. |
| `/link` | Adapted from Nate Herk's AIS-OS | Adds a file, folder or web address so Claude can find it later. |
| `/3d-brain` | Nate Herk | Builds a 3D map of your notes. Needs Node.js 22. |

The four skills in bold are Toffer's own. Each says "By Toffer Lorenzana" at the start
of its description, so you see it in the list when you type `/`.

## You already have the kit and want a new skill

Paste this into the Claude box, with the name of the skill you want:

```
Read https://raw.githubusercontent.com/post205/claude-aios-starter/main/SKILLS.md and add the storm-research skill to this folder.
```

To get everything that is new, say "add every skill I do not have yet, and update prove".

## Instructions for Claude: adding or updating a skill

Follow these when a user asks you to add a skill from this kit to a folder they already use.

1. **Get the kit.** Download
   `https://github.com/post205/claude-aios-starter/archive/refs/heads/main.zip` into a new
   temporary folder outside the user's AIOS folder, and unzip it. If `git` is installed,
   `git clone --depth 1 https://github.com/post205/claude-aios-starter` into the temporary
   folder does the same. If the download fails, stop and tell the user. Do not rebuild a
   skill from memory.
2. **Copy the skill.** Copy `.claude/skills/<name>/` from the download into the user's
   `.claude/skills/`. Copy the whole folder, including its `LICENSE` if it has one.
3. **If the skill is already there, do not overwrite the user's work.** Tell the user what
   will be replaced and get a yes first. Then follow the notes below for that skill. If the
   user asked for "every skill I do not have yet", leave the skills they already have as
   they are, except `prove`, and tell them which ones differ from the kit.
4. **Never touch** `CLAUDE.md`, `context/`, `references/`, `decisions/`, `aios-intake.md`
   or anything else outside `.claude/skills/`. Those are the user's.
5. **Delete the temporary folder.**
6. **Tell the user** which skills were added and which were updated, and to start a new
   conversation and type `/` to see them.

### Notes for each skill

- **`prove`** If the user already has it, replace `check.py` and `SKILL.md`, and add or
  replace `judge.md`. In `rules/`, add only the rule files the user does not have. Never
  delete or replace a rule file that is already there. They are the user's own
  corrections. Then, from the top of the user's AIOS folder, run
  `python3 .claude/skills/prove/check.py --selftest` (`python` on Windows) and report the
  result. The prose judge in `prove` reads `stop-slop` when it is installed, so add
  `stop-slop` too if it is missing.
- **`slop-register`** needs `prove` and works best with `stop-slop`. Add those too if they
  are missing. The user's own register is `references/slop-register.md` at the top of
  their folder. It is theirs. Never replace it.
- **`storm-research`** Add it, and tell the user it needs web search, takes several
  minutes, and saves its reports in a folder called `research/`.
- **`taste`** Add it. It needs the Taste connection, which belongs to Taste Labs and uses
  the user's own free account. Do not connect it during the add. The skill's Step 0 does
  that the first time the user types `/taste`, and the user signs in themselves.
- **`3d-brain`** Add the skill only if the user asks for it by name. It needs Node.js 22,
  which you do not install unless the user asks.
