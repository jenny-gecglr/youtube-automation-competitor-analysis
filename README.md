# YouTube Automation Competitor Analysis

![YouTube Automation Competitor Analysis](assets/banner.jpg)

> Build a faceless YouTube automation channel from the ground up. One end-to-end workflow takes you from a competitor's link to a channel setup, an audited master prompt and the script of your first video. A script collects the data, cheap tools do the heavy reading, and every cheap-tool job is checked by code or by an independent strong-model pass, with unchecked claims labeled as such.

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Claude Code skill](https://img.shields.io/badge/Claude%20Code-skill-blueviolet)
![Checks: code + independent checker](https://img.shields.io/badge/checks-code%20%2B%20independent%20checker-informational)

**Contents:** [Two modes](#two-modes-quick-or-deep) · [Why](#why-this-exists) · [What makes it different](#what-makes-it-different) · [How it works](#how-it-works) · [What you get](#what-you-get) · [Helper scripts](#helper-scripts) · [Reference](#reference) · [Requirements](#requirements) · [Install](#install) · [Example prompts](#example-prompts) · [Example conversation](#example-conversation) · [FAQ](#faq) · [Limitations](#limitations) · [Credits](#credits) · [License](#license)

## What's new in v2.3.0

- **Your own identity decisions go into the master too.** A 12-question form written for a complete beginner (`reference/identity-questions.json`) asks about tone, narrator voice, visual style, colours, subtitles, a fixed character and place, thumbnails, things you never do, opening and closing signature, music and the channel name. Each question says what it is, gives an example and says why it matters; "Help me choose" gets 3 suggestions. The answers form a separate section of the master. Optional, and the gate does not check it.

## What's new in v2.2.1

- **Optional section for our own additions and clashes.** The pattern list may end with rules of our own that the competitor does not have, and with clashes between our own rules. If there are none the section says "none"; nothing is required and the gate does not check it.

## What's new in v2.2.0

- **No pattern gets lost.** A mandatory flow for both modes: every analysis step writes its findings into one pattern question list, nothing is eliminated before you are asked, and the master is written only from your answers.
- **Choose-and-fill forms, built by code.** One section at a time, with Take / Merge / Skip buttons, a note field, a counter and "Copy result". Python builds the form from the list, so the model never writes it by hand; any tidying of the list goes to the cheapest model and Python checks the result. The next section is not sent before the answer is recorded.
- **A Python gate.** `check_pattern_coverage.py` fails while a row is unanswered, an accepted row is missing from the master or a skipped row leaked into it.
- **Quick mode has no cap on rule candidates**, and the earlier one-page yes/no form is replaced by the section forms.
- **B1d: a keyword check before any video order.** Every video's keyword is checked on the vidIQ web screen in Chrome, confirming that no credits were lost, before an order is presented.
- **The master is never proposed early.** While one step or sub-step of a deep analysis is unfinished, the skill suggests that step instead.

## What's new in v2.1.0

- **A14: rules and patterns as soon as the analysis is finished.** The assistant measures the competitor's videos with Python (the skill asks for all of them; the data script collects the 15 most and 3 least viewed unless you raise `--count`), makes three lists (rules we take, gaps, what we add to stand out), gets your approval on the rule table, writes the rules into the master and the Python checker, and has the master checked once. After that the competitor is not analyzed again for every video, and a fit score comes only from the Python checker generated for your channel.
- **Python first in the check budget:** anything measurable is checked by Python, an agent looks only at what cannot be measured.

## What's new in v2.0.1

- **A check budget for the deep mode.** Every job gets one chain: a small tool does it, ONE independent check by a different low-level tool, and the main session's final check once. A new check round opens only for a critical finding, non-critical findings go to a "later" list, a revision of the master does not get its own audit, and after 2 independent checks with a critical finding still open the skill stops and asks you. This stops the long chains of repeated checks.

## What's new in v2.0.0

- **One skill, two modes, chosen first.** The workflow now starts by asking: quick analysis (about 30-40 minutes) or deep analysis? Quick mode fetches the 15 most viewed videos, measures them with code, has ONE agent read them, gives you a one-page yes/no form and writes only your approved rules into the master. Deep mode is the full workflow described below. You can move from quick to deep at any time without starting over; the data already collected is kept.
- **Two new helper scripts** for quick mode: `measure_title_duration.py` (title patterns, durations and views) and `make_quick_form.py` (the yes/no/note form).
- **Deep mode brought up to date:** a ranked candidate list you choose from (A1b), common and different features across channels (A2d), measurement traps (A2e), the 7 main art-style clusters of thumbnails (A5c), Gemini usage lessons (A5e), a final scan of the master against the analysis (A13), a model rule (small tool does, a different tool checks, the strongest model only with your approval), a rule that the master is not written until the analysis is complete, a credit-free keyword route, and a closeness scan against the competitor.

## What's new in v1.3.1

- **A5 verification step.** After the thumbnail analysis, a small Claude model compares at least 8 thumbnails with the real images, the strong model recomputes counts and checks the date order, findings are written as observations with a support level, and color codes are not turned into rules.

## What's new in v1.3.0

- **Thumbnail analysis grows to 20 items (A5).** Gemini inspects the thumbnails in detail, a small Claude model spot-checks, and the analysis adds a hand test, a text test, a table of measurable fields, a chronological style-repetition analysis and a title-to-thumbnail-text mapping table that yields formulas for deriving thumbnail text from a title.
- **Producing your own thumbnails from the report (A5b).** Gemini designs at least 6 concepts, the strong model checks them, ChatGPT produces them in one conversation, and nothing is decided before the user has seen it and done the hand test.

## What's new in v1.2.0

- **Rules from the minute-by-minute analysis (A6d).** A mandatory step before the master is written: every finding is sorted into three boxes (already in the master and confirmed, disproved, a new mechanism), the user picks which rule candidates to keep, only the mechanism is taken (never the competitor's visuals or wording), and approved rules go into the master with tags.

## What's new in v1.1.0

- **Minute-by-minute video analysis (A6c).** Watch the competitor's most viewed video locally with Gemini CLI (no vidIQ needed): the video is downloaded at 480p, split into pieces of about 4:20, and each piece is turned into a table of time, narration, on-screen content and transition. A three-tier check (frame comparison, sound measured by code, a full read by the strong model) guards it, and the known limits are written down.

## Two modes: quick or deep

The skill asks you first and waits for your answer before it collects anything.

| | Quick | Deep |
|---|---|---|
| Time | about 30-40 minutes | the full workflow |
| Data | the 15 most viewed videos | the 15 most viewed and 3 least viewed, plus thumbnails, scripts, video watching |
| Reading | ONE agent, checked by a different tool | identity card, 20-item thumbnail analysis, minute-by-minute video watching, reading level, CTAs, language gap, topic scoring |
| You decide with | Take / Merge / Skip forms with notes, one section at a time | the same forms for every pattern, plus approval gates at every major step |
| Ends with | a master written from your answers, checked by the pattern gate | an audited master prompt (one independent audit, a second check only for a critical finding) and the channel setup |

Not sure? Start with quick; it is cheap and shows whether a deeper look is worth it. If you say "go deep" later, the data already collected is reused.

## Why this exists

Studying a competitor channel by hand means opening dozens of videos, copying titles into a sheet, guessing at thumbnails and writing a prompt from memory. Worse, if you scan before you understand the channel, you collect the wrong competitors (in a trial on a physics explainer channel, school and exam channels were counted as rivals because the channel was mistaken for a lesson channel). This skill fixes that order: in deep mode it identifies the channel first; in both modes it collects the data itself, measures what can be counted, and only then derives the questions for your master prompt.

| By hand | With this skill |
|---|---|
| Open videos one by one, copy titles and numbers | One script collects the 15 most viewed and 3 least viewed videos: titles, exact views, descriptions, chapters, thumbnails, verbatim transcripts (yt-dlp subtitles as a fallback; gaps are listed, never filled in) |
| Guess the channel's type from a few videos | In deep mode, a channel identity card with a genre guess (Evergreen, Cashcow, Trend, Hype), evidence, a confidence level and counter-evidence, approved by you before the scans and the data pack |
| Trust a summary | Everything countable is counted by code; every cheap-tool job is checked by the strong model with a minimum sample and a written "Verification" section |
| Write a master prompt from memory | The master's questions are pulled out of the competitor's measured values, then the master is written and audited once by an independent zero-context checker (a second check only for a critical finding, then it asks you) |

## What makes it different

These are the author's own rules, found by running this analysis on real channels:

- **Know the channel first (deep mode).** No language scan, competitor search or full data pack starts before the identity card and your approval.
- **Adapt the mechanism, never copy the wording.** The competitor's text, sentences and visuals are never copied one to one; its method and style are understood and applied. Style and palette direction can be followed, but no one-to-one image or text is produced, and the skill states the risk of resembling one competitor too closely.
- **No pattern gets lost.** Every finding, including weakly supported ones and the ones suggested to be left out, goes into one question list and is asked. Nothing is dropped silently.
- **Forms built by code, one section at a time.** Python turns a section of the list into a choose-and-fill HTML form, so no model has to write it.
- **A gate in code.** Every accepted row must carry its `[PR-<No>]` tag in the master and no skipped row may, or `check_pattern_coverage.py` fails.
- **Search before order.** No video order is presented before each video's keyword has been checked on the vidIQ web screen.
- **Outlier and VPH, not views.** Topics and competitor videos are ranked by Outlier score and views per hour; raw views never decide.
- **Two-tier checking saves tokens.** A different cheap tool (Gemini or ChatGPT) or code does the first check from raw data without seeing the claim; the strong model compares a short report instead of reading raw output.
- **The producer is never the checker.** A pass mark comes only from code output or an independent checker. One wrong sample makes the whole job unreliable.
- **Transcripts come from NotebookLM, not from paid credits.** A persistent notebook per competitor gives the verbatim text with no model in between.
- **The master is audited like a script.** The skill tells Claude to build a Python checker calibrated on the competitor's own videos, with a mandatory self-test (the checker is generated per channel, not shipped as a file), and the master is audited once, with a new zero-context checker only for a critical finding that is still open (at most 2 checks, then it asks you).
- **Two methods for the video, never one.** The minute-by-minute watch is checked against real frames and a sound measurement by code. In the first run, one tool's "music and sound effects" claim was disproved by the measurement.
- **You keep the creative links.** Titles, thumbnails and hooks stay yours; the agent never rewrites them, and nothing enters the master without approval.

## How it works

The skill always starts by asking you one question and waits for your answer: **quick or deep?** Purple diamonds are your decisions and approval gates: nothing moves on without your answer. A green diamond is an automatic check.

### Step 0: choose the mode

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Georgia, serif","primaryColor":"#1F3026","primaryTextColor":"#C7B3A3","primaryBorderColor":"#8F8E66","lineColor":"#8F8E66","tertiaryTextColor":"#C7B3A3","edgeLabelBackground":"#1F3026"}}}%%
flowchart TD
    S0["Start: you give a competitor link and the channel language"] --> Q{"Quick (about 30-40 minutes) or deep?"}
    Q -- "quick" --> QM["Quick mode: 6 steps, ends with a master written from your answers"]
    Q -- "deep" --> DM["Deep mode: part A, then part B"]
    QM -- "you say: go deep" --> DM
    QM --> OUTQ["Master with only the rules you accepted"]
    DM --> OUTD["Audited master prompt and channel setup"]
    classDef cBase fill:#1F3026,stroke:#8F8E66,color:#C7B3A3,stroke-width:1.5px
    classDef cGate fill:#582377,stroke:#A3787B,color:#E6D9CC,stroke-width:1.5px
    classDef cTool fill:#C7B3A3,stroke:#8F8E66,color:#1D0C15,stroke-width:1.5px
    classDef cOut fill:#77732C,stroke:#C7B3A3,color:#F2E8DD,stroke-width:1.5px
    class S0,QM,DM cBase
    class Q cGate
    class OUTQ,OUTD cOut
```

### Quick mode: about 30-40 minutes

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Georgia, serif","primaryColor":"#1F3026","primaryTextColor":"#C7B3A3","primaryBorderColor":"#8F8E66","lineColor":"#8F8E66","tertiaryTextColor":"#C7B3A3","edgeLabelBackground":"#1F3026"}}}%%
flowchart TD
    Q1["1 Fetch data by script: the 15 most viewed videos, transcripts, thumbnails"] --> Q2["2 Measure with code: identity, genre curve, title patterns, durations"]
    Q2 --> Q3["3 ONE agent reads: common and different features, why it worked, all rule candidates"]
    Q3 --> Q4["4 Section forms built by code: Take, Merge, Skip or a note"]
    Q4 --> G{"You decide and paste the result"}
    G --> Q5["5 The strong model writes only your accepted rows into the master"]
    Q5 --> Q6["6 Pattern gate, ONE independent check by a different tool, then a final check by code"]
    Q6 --> OUT["Master with accepted rules, plus a Later list"]
    CHECK["Code and a different tool check every agent job"] -.-> Q3
    CHECK -.-> Q6
    classDef cBase fill:#1F3026,stroke:#8F8E66,color:#C7B3A3,stroke-width:1.5px
    classDef cGate fill:#582377,stroke:#A3787B,color:#E6D9CC,stroke-width:1.5px
    classDef cTool fill:#C7B3A3,stroke:#8F8E66,color:#1D0C15,stroke-width:1.5px
    classDef cOut fill:#77732C,stroke:#C7B3A3,color:#F2E8DD,stroke-width:1.5px
    class Q1,Q2,Q3,Q4,Q5,Q6 cBase
    class G cGate
    class OUT cOut
    class CHECK cTool
```

### Deep mode: part A and part B
The deep mode has two parts. **Part A** analyzes the competitor, **part B** turns the analysis into an audited master prompt.

### Part A: analyze the competitor

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Georgia, serif","primaryColor":"#1F3026","primaryTextColor":"#C7B3A3","primaryBorderColor":"#8F8E66","lineColor":"#8F8E66","tertiaryTextColor":"#C7B3A3","edgeLabelBackground":"#1F3026"}}}%%
flowchart TD
    A1["A1 Channel link, target language, scope"] --> A2["A2 Know the channel first: most viewed transcript, reading, code measurement"]
    A2 --> CARD["Channel identity card + genre guess + competitor definition"]
    CARD --> G1{"You approve the card?"}
    G1 -- "no, corrected" --> CARD
    G1 -- "yes" --> A2B["A2b Data pack by script: 15 most + 3 least viewed, transcripts via NotebookLM, thumbnails"]
    A2B --> CURVE["Genre confirmed by the views-versus-age curve"]
    CURVE --> A3["A3 Three layers: own analysis, then NexLev, then vidIQ"]
    A3 --> LANG["A3b Language and niche: scan, keyword measurement, translated-title test"]
    LANG --> G2{"You choose the language"}
    G2 --> DEEP["A4 to A9 Titles, thumbnails, scripts, in-video look, reading level, CTAs, comparison"]
    DEEP --> RULES["A11 and A14: rules and pattern list, each pattern asked in section forms"]
    RULES --> G3{"You approve the rules list?"}
    G3 -- "yes" --> PART_B["Part B"]
    CHECK["Every cheap-tool job: first check by a different tool or code, final check by the strong model"] -.-> A2B
    CHECK -.-> LANG
    CHECK -.-> DEEP
    classDef cBase fill:#1F3026,stroke:#8F8E66,color:#C7B3A3,stroke-width:1.5px
    classDef cGate fill:#582377,stroke:#A3787B,color:#E6D9CC,stroke-width:1.5px
    classDef cTool fill:#C7B3A3,stroke:#8F8E66,color:#1D0C15,stroke-width:1.5px
    classDef cOut fill:#77732C,stroke:#C7B3A3,color:#F2E8DD,stroke-width:1.5px
    class A1,A2,A2B,CURVE,A3,LANG,DEEP,RULES cBase
    class G1,G2,G3 cGate
    class CARD,PART_B cOut
    class CHECK cTool
```

### Part B: from analysis to an audited master prompt

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Georgia, serif","primaryColor":"#1F3026","primaryTextColor":"#C7B3A3","primaryBorderColor":"#8F8E66","lineColor":"#8F8E66","tertiaryTextColor":"#C7B3A3","edgeLabelBackground":"#1F3026"}}}%%
flowchart TD
    B1["B1 Rules list and genre approved, language decided"] --> B1B["B1b Topics and competitor videos ranked by Outlier and VPH"]
    B1B --> B1C["B1c Main-concept keyword measurement"]
    B1C --> B1D["B1d Keyword check on the vidIQ web screen before any video order"]
    B1D --> G4{"You approve the titles and the order?"}
    G4 --> B2["B2 Question form filled from the competitor: measured value, suggestion, your decision"]
    B2 --> G5{"You fill in the form"}
    G5 --> B2B["B2b Optional: your own identity decisions, asked with an explained form"]
    B2B --> B3["B3 Master prompt written by the strong model from your answers"]
    B3 --> B5["B5 Rules written into checker tools generated per channel + rule matrix + self-test"]
    B5 --> R["B6 Audit: Python master check + ONE independent zero-context checker"]
    R --> FIX["Fix findings"]
    FIX --> R2{"CRITICAL finding still open?"}
    R2 -- "yes, one more check, then ask you" --> R
    R2 -- "no" --> PG["Pattern gate: check_pattern_coverage.py exits with 0"]
    PG --> G6{"You approve the open points"}
    G6 --> M["Master prompt ready"]
    classDef cBase fill:#1F3026,stroke:#8F8E66,color:#C7B3A3,stroke-width:1.5px
    classDef cGate fill:#582377,stroke:#A3787B,color:#E6D9CC,stroke-width:1.5px
    classDef cOut fill:#77732C,stroke:#C7B3A3,color:#F2E8DD,stroke-width:1.5px
    class B1,B1B,B1C,B1D,B2,B2B,B3,B5,R,R2,FIX,PG cBase
    class G4,G5,G6 cGate
    class M cOut
```

### Inside the master: the script quality loop

Every script written under the master goes through this loop (B3):

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Georgia, serif","primaryColor":"#1F3026","primaryTextColor":"#C7B3A3","primaryBorderColor":"#8F8E66","lineColor":"#8F8E66","tertiaryTextColor":"#C7B3A3","edgeLabelBackground":"#1F3026"}}}%%
flowchart LR
    H["Hook"] --> HK{"You say hook ok"}
    HK --> W["1 Script written by the strong model"]
    W --> C1["2 Python check"]
    C1 --> C2["3 Zero-context compliance check"]
    C2 --> F["4 Surgical fix"]
    F --> C3["5 Re-check only for a critical finding, stop and ask after 2 checks"]
    C3 --> O["6 Originality: overlap with earlier scripts and competitor"]
    O --> J["7 Final judge runs the code itself: OK or RED"]
    J --> U{"You approve the script with the check report"}
    classDef cBase fill:#1F3026,stroke:#8F8E66,color:#C7B3A3,stroke-width:1.5px
    classDef cGate fill:#582377,stroke:#A3787B,color:#E6D9CC,stroke-width:1.5px
    class H,W,C1,C2,F,C3,O,J cBase
    class HK,U cGate
```

## What you get

| Step | Output |
|---|---|
| A2 Channel identity | `channel-identity.md`: one-sentence result, evidence, genre guess, competitor definition |
| A2b Data pack | titles, exact views, descriptions, chapters, thumbnails, verbatim transcripts, an UNAVAILABLE list |
| Mandatory flow | one pattern question list, one choose-and-fill form per section, a decision table, `[PR-<No>]` tags and the coverage gate |
| A3 to A9 Analysis | title formula and ratios, a 20-item thumbnail analysis and a step for producing your own thumbnails, script structure, reading level (CEFR plus measured ratios), CTA table, comparison with your channel |
| A3b Language and niche | a language-gap scan, keyword measurements (Monthly searches, competition color, Keyword Score) and a translated-title test |
| A10 Channel setup | 10 channel names checked for overlap, a keyword-based description, logo and banner prompts, a video timeline |
| B1b Topic scoring | topics and competitor videos ranked by Outlier and VPH |
| B1d Keyword check | monthly searches, competition and Overall score for every video's keyword, before the order |
| B2 to B8 Master prompt | a question form with measured competitor values, an optional explained form for your own identity decisions (B2b), the master's structure, a CTA matrix, a rule-matrix template and a ready prompt for generating a per-channel Python checker with a self-test, an SEO section |

## Helper scripts

The skill ships nine scripts in `scripts/`. Run them with `python -I -X utf8`.

| Script | What it does |
|---|---|
| `fetch_competitor_data.py` | Lists a channel's most viewed videos with yt-dlp, saves metadata, descriptions, chapters and thumbnails, measures thumbnails with Pillow, and gets verbatim transcripts from a persistent NotebookLM notebook (falls back to yt-dlp subtitles) |
| `measure_channel_identity.py` | Measures a transcript for the identity card: unique-word ratio, pronoun density, marker densities (lesson, story, analogy, curiosity, caveat), CTA positions in percent, a hook sample and a 10-slice rhythm |
| `measure_genre_curve.py` | Measures upload frequency, views per day by age, the newer-to-older ratio and the single-video share that hint at the channel's genre |
| `verify_punctuation_repair.py` | Proves by code that a punctuation repair of a NotebookLM transcript changed no word (the word sequences must be identical) |
| `measure_title_duration.py` | Quick mode: measures title patterns (digits, "you" address, questions, word and character counts, separators, "how to"), the most common first words and word pairs, and the duration and views distribution |
| `make_section_form.py` | Builds the HTML form of one section of the pattern question list (without a section number it lists the sections and question counts) and compares the row count; has a `--selftest` |
| `make_quick_form.py` | The form builder: option buttons (default Take / Merge / Skip, set with `options`), a note field per row, an answered counter, "Copy result" with the row ids, choices kept in the browser |
| `check_pattern_coverage.py` | The gate: every listed row answered (Take, Merge, Note, Skip), every accepted row tagged `[PR-<No>]` in the master, no skipped row tagged; has a `--selftest` |
| `measure_reading_level.py` | On the punctuated transcript: sentence-length ratios, average and longest sentence, unique-word ratio, repeated words and an approximate readability formula (Flesch for English, Wiener Sachtextformel for German) |

Example:

```bash
python -I -X utf8 scripts/fetch_competitor_data.py https://www.youtube.com/@channel data/channel --count 15 --least 3 --lang en --name "Channel"
python -I -X utf8 scripts/make_section_form.py pattern-list.md 1 form-section-1.html
python -I -X utf8 scripts/check_pattern_coverage.py pattern-list.md decisions.md master.txt
```

## Reference

Two long-form files in `reference/` hold the working method behind the skill:

- [reference/method-and-rules.md](reference/method-and-rules.md): the philosophy, the standard questions, what to collect, the thumbnail detail list (the skill extends it to 20 items), the CTA rules, how to validate a master's rules against the competitor, the common mistakes and the reasons behind each rule.
- [reference/ready-made-prompts.md](reference/ready-made-prompts.md): the prompts the author really used, for running the steps by hand or in another assistant.

## Requirements

Everything below is checked on the first run; the skill asks before installing anything.

| Needed | For | How it is set up |
|---|---|---|
| Python 3, `yt-dlp`, Pillow | The data pack and measurements | `pip install yt-dlp pillow` |
| Node.js | yt-dlp's JavaScript runtime | Install from nodejs.org |
| NotebookLM CLI (`nlm`) | Verbatim transcripts in a persistent notebook per competitor | `uv tool install notebooklm-mcp-cli` (or `pipx install notebooklm-mcp-cli`), then `nlm login` |
| vidIQ MCP | Outlier, VPH, keyword research, channel search, video watching | Add the vidIQ MCP server to Claude Code and sign in. Without it, those steps ask you for vidIQ screenshots |
| NexLev MCP (optional) | A second source for outliers | Add the NexLev MCP server and sign in |
| Claude in Chrome | Required for B1d, the keyword check on the vidIQ web screen before any video order; also how ChatGPT is used for thumbnails (A5b) | Install the Claude in Chrome extension from the Chrome Web Store, sign in with your Claude account and start Claude Code with `claude --chrome` (or run `/chrome`). You sign in to vidIQ in that Chrome yourself. Without it, B1d stays open and no video order is presented |
| ChatGPT in Chrome | Producing your own thumbnails (A5b), all concepts in one conversation | Sign in to ChatGPT in that Chrome yourself; image limits depend on your plan. Without it, A5b stays open |
| NotebookLM Chrome extension (optional) | Fallback when the script cannot get a transcript | A third-party extension from the Chrome Web Store that adds a YouTube video to a notebook; pick one you trust and install it only if needed |
| Gemini CLI or Codex CLI (optional) | Cheap first checks and drafts; Gemini CLI also watches a local video file for the minute-by-minute analysis | Install and sign in. Without them, a small Claude model does the drafts and checks. A small Claude model does not replace the local video watch: that step then needs vidIQ video watching (credits) or NexLev (paid plan), after asking |
| ffmpeg (when needed) | Splitting a local video and measuring sound for the minute-by-minute analysis; also fallback transcripts (with Whisper) | Installed only if needed, after asking |

## Install

```bash
git clone https://github.com/jenny-gecglr/youtube-automation-competitor-analysis.git ~/.claude/skills/youtube-automation-competitor-analysis
```

Or download the folder and place it at `~/.claude/skills/youtube-automation-competitor-analysis`.

## Example prompts

- "Analyze this competitor: https://www.youtube.com/@channel" (the skill asks: quick or deep?)
- "Quick analysis of this competitor."
- "New channel analysis, then prepare a master prompt from it."
- "Which language has a gap for this channel's format?"
- "Score my topic list by Outlier and VPH against this competitor."

## Example conversation

```text
You:    Analyze this competitor: https://www.youtube.com/@channel
Claude: Quick analysis (about 30-40 minutes) or deep analysis? Not sure? Start
        with quick, you can go deep later without fetching again.
You:    Deep.
Claude: First the identity card, before any scan. I fetched the most viewed
        video's transcript with NotebookLM, read it, and measured it with code:
        the channel looks like a popular-science narrator, not a lesson
        channel, with a guess of mostly Cashcow. Confidence is medium, and the
        counter-evidence is that the channel is young. School and exam
        channels are excluded from the competitor definition. Is the channel
        this?
You:    Yes.
Claude: Collecting the 15 most viewed and 3 least viewed videos now. When the
        data pack is done I will measure the curve to confirm the genre, then
        move on to titles, thumbnails and scripts.
```

## FAQ

**Do I have to download anything by hand?** No. The skill builds the data pack itself; you provide the channel link and the decisions.

**Why does it check so much?** A cheap tool can be fast and wrong. Every cheap-tool job is sampled by the strong model, and one wrong sample marks the whole job unreliable.

**Does it copy the competitor?** No. The competitor's text, sentences and visuals are never copied one to one; its method and style are understood and applied in your own work. Style and palette direction can be followed, but no one-to-one image or text is produced, and the skill tells you about the risk of resembling one competitor too closely.

**Quick or deep?** The skill asks first. Quick takes about 30-40 minutes and ends with a master written from your answers; deep is the full workflow. You can switch from quick to deep later and the collected data is reused.

**Can I skip the master prompt?** Yes. Part A (the analysis) stands on its own; part B (the master prompt) starts when you approve the rules list.

**Do I have to answer every pattern?** Yes, if you want the master to count as complete. The questions come one section at a time, and Skip is always an answer.

## Limitations

- The language scan is a rough first elimination, not decision evidence; the translated-title test decides.
- NotebookLM's verbatim transcripts have no punctuation. The skill repairs the punctuation automatically (a cheap tool adds only punctuation, `verify_punctuation_repair.py` proves no word changed) before it measures sentence lengths, and the readability formulas use estimated syllables, so they are approximate.
- CTR, average view duration and first-30-second retention cannot be seen on a competitor channel, only on your own.
- Outlier, VPH, keyword and language-scan steps need a vidIQ account; some video-watching features need a paid plan.
- The marker and call-to-action lists in `measure_channel_identity.py` and the "you" and "how to" title patterns in `measure_title_duration.py` are written for English; edit them for other languages. `measure_reading_level.py` supports English and German.
- The minute-by-minute analysis is approximate: at 1 frame per second a hard cut cannot be told from a fade, and cut counts and dB figures are rough, and transitions on a piece boundary are counted twice. It covers one video.
- Quick mode rests on one agent reading and a short check, so it gives first signs, not conclusions; the deep mode exists for decisions that need more evidence.
- The pattern gate checks whether the tags are there; it does not read the text around a tag, so the independent checker of the master still has to.
- Form choices are stored in the browser that opened the file; paste the copied result into the chat to keep it.
- Genre counts are rough markers, not verdicts.
- It is a method for Claude Code, not a hosted service, and tool names such as vidIQ and NexLev may change.

## Credits

The visual identity of this repository (its color palette and art direction) is the author's own. The banner illustration was generated with Google Flow (Nano Banana) from original prompts, and the lettering was added afterwards. The title is set in Cinzel Decorative, the script line in Pinyon Script and the subtitle in Cormorant Garamond, all under the SIL Open Font License.

## License

MIT. See [LICENSE](LICENSE).
