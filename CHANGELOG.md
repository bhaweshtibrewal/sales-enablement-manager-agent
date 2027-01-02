# Changelog

All notable changes to Sales Enablement Manager Agent are listed here. Versions follow semantic versioning.

## v0.5.5

- Fixed: a saved answer from `.crew/` won over an option that you typed in its short form. Typing the start of an option now counts the same as typing it in full.

## v0.5.4

Run the name check again on pages that passed before: it finds names now that it missed.

- Fixed: `name_guard.py` missed a name that is written another way in the text: a curly apostrophe (O’Brien), an accent saved in two pieces, `&amp;` and `&nbsp;` in a web page, a hidden character inside the name and a name in _italics_.
- Fixed: it looked at the first greeting of a line only. In a table with "Hello Team" in one column and "Hi Priya" in the next the second went through.
- Fixed: a greeting with an accent (Hi André) or a capital in the middle (Hey McKenna) was not seen.
- Fixed: `count_questions.py` did not know the curly apostrophe that phones type, so "What’s included" was in none of the twenty questions.

## v0.5.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.2

- The page has a new title: "Sales Enablement Manager: better answers to the questions buyers ask most". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

- Fixed: `count_questions.py` stopped on a chat whose only dates were like 12/12/2026 and called them unclear. Day and month are the same there, so it reads them. 03/04/2026 still asks for `--dates`.
- Fixed: `name_guard.py` missed the first name of a list saved by Excel and a name that wraps over two lines. If you relied on "0 finding(s)", run it again.
- Fixed: `name_guard.py` said "0 finding(s)" when no file was given or the names list was empty. It now stops with exit code 2 and says how many files and names it checked. "Hello World" is no longer a person.

## v0.5.0

- New: `references/reply-template-library.md` has twenty written replies, each for chat and for email. Before, it held two
  unfinished rows.
- New: `scripts/count_questions.py` reads exported chats and shows which questions come up, how long people wait and after
  which answer they go silent. It prints no names and no messages. Tests included.
- Fixed: `scripts/name_guard.py` missed gaps longer than 40 characters.
- Changed: a founder who sells alone is the default. Reps, field tests and the meeting kit are there when you have them.
- `SKILL.md` is shorter and gives a first result before it asks anything.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `sales-enablement-manager-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
