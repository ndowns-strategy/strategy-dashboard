# Instructions for coding agents

These rules are for any AI coding agent working in this repo (Claude Code, Grok Build, Snowflake Cortex Code, OpenAI
Codex, Gemini CLI, GitHub Copilot, Cursor and others). This file is the single source: `CLAUDE.md` and `GEMINI.md` only
point here. Edit the rules here, not in those files.

## Source inputs: a markdown file alone is not enough

Before building or rebuilding a dashboard, look at what the user gave as the source.

**If the source is only a markdown file (`.md`), or other plain text that describes a dashboard, with no screenshot: stop.
Do not profile the dataset, write a spec or build anything.** Tell the user:

> A markdown file on its own isn't a usable source for a dashboard. It keeps the titles and notes but loses what the
> build depends on: chart types and orientation, sort order, values, colors, change columns and layout. Please send a
> screenshot of the dashboard (the full page, or one image per section) along with the markdown. The HTML or code that
> produced the page also works.

Then wait for the screenshot. Do not guess the visuals from headings and legend text.

**Why:** the helpers map what is *seen* to a visualization type (each catalog's "how to spot it in an image" table). On
2026-11-23 a dashboard built from a markdown export alone ("Advisor Sales and Opportunity Performance (v2)",
[examples/advisor-sales-v2.json](examples/advisor-sales-v2.json)) got every chart type by guesswork. "Sales by
producer level" came out as vertical bars in alphabetical order; the source was horizontal bars sorted by year to date
sales, with a change column.

**Inputs that are fine:**

| Input | Use |
|---|---|
| Screenshot(s) | Enough on its own. Read the values and layout off the image |
| Screenshot + markdown | Best of both: the markdown supplies exact wording for titles, subtitles and notes |
| HTML or code behind the page | Enough on its own: exact values, colors, sort and layout |
| Markdown only | **Not enough. Stop and ask for a screenshot** |

This applies to any request to build from a text description of an *existing* dashboard. A user who describes a new
dashboard in their own words ("a bar chart of sales by region, sorted descending") has given the visuals; go ahead.

## Sign-in and build path: Python builder first

**Default: `python3 -m sdc login` and the Python builder** ([README.md, Python builder](README.md#python-builder)). Do
not open Library in a browser and ask the user to sign in there just because the request says "log in to" the
environment. Start the login in a terminal the user can type into (it reads hidden input, so never through a tool that can't take the
user's keystrokes),
then `sdc check` and `sdc build` the spec. A spec's `project_id` overrides `SDC_PROJECT_ID` in `.env`.

**Switch to the browser and the JavaScript client only when** the dashboard needs a helper the Python builder doesn't
have yet. As of 2026-12-09 those are on-canvas and object selectors, Modern Grids with row or column sets (microcharts
included), heat map, Sankey, bubble, stacked bar and time attributes ([README.md](README.md), top: "not yet
ported"). When you switch, tell the user first, in one line, which helper forces it, and prefer the browser where
they're already signed in over a fresh one.

A mix is fine: build what the spec covers with `sdc build`, then add only the missing pieces from a script that drives
the same session (the side-panel selectors on Executive Overview - Profitability were built that way, 2026-12-01).

Reading a dashboard to study it (no edits) may use whichever signed-in session is already open.

**Why:** the repo offers both paths and doesn't rank them, so teammates got different flows for the same task: one was
asked to sign in through a terminal, another through a browser the agent opened. The Python path is repeatable (one spec
file, rebuildable, kept in `examples/`), checked offline before anything is built, and keeps its session across
commands. The browser path loses the client and token on any full page reload, and its code has to be pasted into the
page on every run.

## Everything else

See [README.md](README.md) (the spec, house rules, troubleshooting) and [reference/README.md](reference/README.md) (one
catalog per visualization).
