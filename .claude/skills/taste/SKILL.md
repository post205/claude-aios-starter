---
name: taste
description: By Toffer Lorenzana. Look at real, well-designed references before designing anything, so the page does not come out looking like every other AI page. Searches the Taste design library, shows three references with what is worth taking from each, waits for a pick, builds from that pick, then opens the result and fixes what is cut off or overlapping. Use when the user types /taste, asks for a website, landing page, poster, slide or app screen, says "make it look good", "find me references", "give it taste", or complains that a design looks generic or AI-made. Needs the free Taste connection (the skill sets it up if it is missing).
metadata:
  author: Toffer Lorenzana
  credits: Built on the Taste Search API by Taste Labs (tastelabs.com). Setup steps follow the AI Automation Society guide "Give Claude Design Taste".
---

# /taste

By Toffer Lorenzana. The design library, its search and its tools belong to Taste Labs. This
skill is the routine I use around them: search cheap, show the references first, build from
the one that was picked, then look at the page.

Claude designing from memory gives everyone the same page. Claude designing from a reference
that a person picked gives a page with a point of view. So no design starts before the user
has seen references and chosen one.

## Step 0. Check the connection

Look for the Taste tools in this conversation. They come from a connection named
`taste-engine` and include a tool named `search`.

If they are there, go to Step 1.

If they are missing, do not design from memory and call it Taste. Set it up:

1. Tell the user what it is: a design library by Taste Labs, free to start with 200
   credits, where a search costs 1 credit. Ask for a yes, then connect it:
   `claude mcp add --scope user --transport http taste-engine https://mcp.tastelabs.com/mcp`
2. Tell the user, in these words: "Type /mcp, choose taste-engine, and sign in. Your browser
   opens so you can make a free account. Then start a new conversation and type /taste again."
3. Stop. The tools appear only in a new conversation.

The account is the user's. Never sign up or sign in for them, and never type their email
into anything.

## Step 1. Read the brief

- Who is it for, and what is the page or piece supposed to get them to do? If `context/`
  has files about the business, read them first.
- What already belongs to the client? A logo, brand colors, fonts, photos and their own
  words are used as given. A logo is never redrawn, recolored or retyped in a similar font.
- What kind of thing is it? A web page, a screen inside an app, a slide, or a poster or
  social post. That decides which shelf to search.

If the brief is one line, ask one question at most. Then start.

## Step 2. Search, and only search

A search costs 1 credit. Pulling the full design out of a site costs 20, and a brand check
costs 10 to 30. An account the user signs up for starts with 200 credits. So:

- **Use searches only.** Do not start an extraction or a brand check unless the user says
  yes after hearing what it costs.
- **One search is often enough. Three is the ceiling.** Ask for six results each time
  (`top_k: 6`). Say so if you need more than three searches.
- Before the first search, read the credit balance if the connection has an account tool,
  so you can say at the end what the task used. If it has none, count your own calls.
- Do the first search alone and wait for it. It returns a `session_id`. Pass that to every
  later Taste call in the same task.

How to write the search:

- Say what the user asked for and nothing more. "A website for a dental clinic" becomes
  `dental clinic`. A mood or style the user named stays in: "a warm, vintage coffee shop"
  becomes `warm, vintage coffee shop`. Do not add colors or moods of your own. The
  references are supposed to decide those.
- Set the shelf with `media_type`: `website`, `graphic_asset` (posters, covers, lettering),
  `slides`, or `webapp_flow` (screens inside an app).
- For a web page, add the page type filter, for example `homepage` or `pricing`.
- Look at every result before you search again. Open the full-page screenshot of each one
  when the result has it. The small screenshot shows only the first screen and is sometimes
  covered by a popup.
- To find more like one result, search again from that result (the tool takes its id as the
  reference) with the client's field as the words. Check the tool's own description for the
  exact name of that field.

If the `taste-search` skill by Taste Labs is installed, read it before the first search. It
has the full detail on each shelf.

## Step 3. Show three and wait

Show three references that are different from each other. Three versions of the same look
is not a choice. For each one give:

- the name and the link
- the screenshot, saved in `research/refs/`. Give the file's full path so the user can
  open it, and open the three for them if you can.
- one sentence naming the thing you can see that is worth taking. "Good typography" names
  nothing. "Menu set as the whole first screen in one large serif" names something.
- one sentence on what would not suit this client

List them in the order the search returned them. Do not recommend one unless the user
asks which you would choose.

Then ask: "Which one? You can also mix, for example the layout of the first and the colors
of the third." Stop and wait for the answer.

If nothing fits, say so and search again with other words. Do not push a weak reference.

## Step 4. Build from the pick

- Take colors, type and style from the reference the user picked. Take the layout too if
  they said so.
- The client's own material wins over the reference wherever both speak. Their brand colors
  stay their brand colors.
- The words are the client's. If they gave copy, use that copy. If they gave none, write
  placeholder copy for their business and label it as placeholder when you hand over.
- It is inspired by the reference. It is not a copy. Give it its own name, words and
  images. Give it its own layout too, unless the user asked for the reference's layout.
  Even then, the sections and their order come from what this client has to say. Do not
  download the reference site's photos, logo or font files into the build.
- If the client gave no photos, do not borrow any. Draw a simple illustration, or leave a
  labeled empty frame where their photo will go, and say so when you hand over.
- A search gives colors as exact codes. It does not name the fonts. Match the type by eye
  from the screenshot with a font you are allowed to load, and report it as a match by eye.
- Follow any design rules written in `CLAUDE.md`.

## Step 5. Open it and look

A page that was never opened is not finished.

1. Open the page in a browser at phone width (about 390 wide) and at desktop width (about
   1440 wide).
2. Take a full-page screenshot of each and look at the image.
3. At phone width, check that the page does not scroll sideways.
4. Fix anything cut off, overlapping, running off the page, or unreadable against its
   background. Then screenshot again.
5. Open the reference screenshot and yours one after the other. If a stranger would say it is the same
   site, change it until they would not.

If you have no way to open a browser, say so in plain words when you hand over, and ask
the user to open the page on their phone and tell you what looks wrong.

If `/prove` is installed, finish with it.

## Step 6. Hand over

Tell the user, in a few lines:

- the reference it was built from, with the link
- how many Taste credits the task used
- anything that is placeholder (copy, photos) or swapped (fonts)
- anything you could not check

## When to use the Taste Labs skills

Taste Labs publish three free skills of their own: `taste-search`, `taste-director` and
`brand-adherence`. They go deeper and spend more credits. One full `taste-director` build
used 85 credits in the guide's test. Use them when the user asks for the full treatment or
wants a new page that matches an existing site exactly. Install with
`npx skills add Taste-AI/skills`, which needs Node.js.

## Credits and prices

Prices were read on 18 December 2026 from the Taste account page: search 1, extraction 20,
brand check 10 fast or 30 full. Check `docs.tastelabs.com` before quoting them to anyone.
