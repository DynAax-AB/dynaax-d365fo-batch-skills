# Install the skills

Pick the tool you use. Each skill is a folder under `skills/` with a
`SKILL.md` file, a `references/` or `assets/` folder, and for
`batch-job-analyzer` a `scripts/` folder with a small Python script.

<!-- REVIEW: Nurlin to walk through each method once and update the screen names if they've moved. -->

- [Claude on the web or desktop app](#claude-on-the-web-or-desktop-app)
- [Claude Code](#claude-code)
- [Microsoft Copilot Studio](#microsoft-copilot-studio)
- [Other AI assistants](#other-ai-assistants)

---

## Claude on the web or desktop app

Skills work in claude.ai and the Claude desktop app on plans where Skills are
available. Code execution and file creation must be turned on under
**Settings > Capabilities**; the analyzer uses it to run its script. On Team
and Enterprise plans, an owner controls this.

1. Download the skill zip files from the repository's **Releases** page, one
   per skill. Or build them yourself (see [Build the zip files](#build-the-zip-files)).
2. In Claude, open **Customize > Skills**.
3. Select **+**, then **+ Create skill**, then **Upload a skill**. Upload one
   zip at a time.
4. Turn each skill on from its row in the list.
5. Start a new chat, attach the files from `samples/` and ask: *"Our nightly
   confirmation job ended but 19 orders were not confirmed. What went
   wrong?"* Claude picks the right skill by itself.

Team and Enterprise admins can also add the skills for everyone in the
organization.

### Build the zip files

Each zip must contain the skill folder at the top level (for example
`batch-job-analyzer/SKILL.md`).

With Python 3 installed, from the repository folder:

```bash
python3 scripts/build_zips.py
```

The zips are written to `dist/`.

Without Python, on Windows PowerShell:

```powershell
Get-ChildItem skills -Directory | ForEach-Object {
  Compress-Archive -Path $_.FullName -DestinationPath "dist\$($_.Name).zip" -Force
}
```

(Create the `dist` folder first.)

---

## Claude Code

### As a plugin (recommended)

In Claude Code, run:

```text
/plugin marketplace add DynAax-AB/dynaax-d365fo-batch-skills
/plugin install d365fo-batch-skills@d365fo-batch-skills
```

Restart Claude Code if the skills don't show straight away.

Then open a folder with your job files in Claude Code and ask, for example:
*"Why did the job in batch-job-prod.json skip these orders?"* or *"Compare
test.json and prod.json."* Claude reads the files and may run the
analyzer's script with Python 3; it doesn't change any files unless you ask
it to write a report or runbook page.

### By copying the folders

Copy the folders under `skills/` to one of these places:

- `~/.claude/skills/` to use them in every project, or
- `.claude/skills/` inside a project folder to use them in that project only.

On Windows, `~` is your user folder, for example `C:\Users\you\.claude\skills\`.

---

## Microsoft Copilot Studio

Copilot Studio can [upload skill files](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-add-existing) directly on agents built with
the Microsoft Copilot harness. Using these agents can consume Copilot Credits.
If the agent can't run Python, the analyzer does its checks by reading the
files instead of running the script.

<!-- REVIEW: check whether Copilot Studio agents can run the bundled Python script. -->

The zips on the Releases page are built for Claude, with the skill inside a
folder. For Copilot Studio, make zips with `SKILL.md` at the top level. From
the repository folder on macOS or Linux:

```bash
mkdir -p dist && for s in skills/*/; do n=$(basename "$s"); (cd "$s" && zip -r "../../dist/$n-copilot.zip" . -x test-questions.md); done
```

On Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force dist | Out-Null
Get-ChildItem skills -Directory | ForEach-Object {
  $files = Get-ChildItem $_.FullName -Exclude test-questions.md
  Compress-Archive -Path $files.FullName -DestinationPath "dist\$($_.Name)-copilot.zip" -Force
}
```

Then add each skill to your agent:

1. Open your agent in Copilot Studio and select the **Build** tab.
2. In the components panel, select **Skills**.
3. In **Add skill**, select **Upload a skill**, then upload one zip.
4. Repeat for each skill, then test in the **Preview** tab with the
   questions in each skill's `test-questions.md` and the files in `samples/`.

### If your agent doesn't show Skills

Older agents can use the same files as knowledge:

1. In Copilot Studio, open the agent.
2. Under **Knowledge**, choose **Add knowledge > Files** and upload:
   - each `SKILL.md` (rename them so you can tell them apart, for example
     `batch-job-analyzer.md`), and
   - every file in each skill's `references/` and `assets/` folders.
   If your tenant doesn't accept `.md` files, rename them to `.txt`.
3. Paste the text below into the agent's **Instructions**.
4. Test with the questions in each skill's `test-questions.md`.

Instructions to paste:

```text
You help Dynamics 365 Finance and Supply Chain Management administrators
with batch jobs, working only from files and notes the user supplies.

Your knowledge files contain three guides: batch-job-analyzer (why a job
skipped records, failed, ran slowly or stopped), batch-job-comparison (two
job setups field by field) and batch-job-documentation (a runbook page for
one job). Pick the guide that fits and follow it: ask its "Ask these first"
questions when something is missing, follow "How to work through it", answer
in the format under "How to answer", and hand over to a person when "When to
hand over" applies.

Label every finding VERIFIED, HYPOTHESIS or MISSING EVIDENCE. Never invent
log lines, values or counts. Never change, copy or create a batch job. Any
change you suggest is for a person to make in a sandbox first, with
approval before production.
```

---

## Other AI assistants

Any assistant that accepts custom instructions or uploaded documents can use
the skills as knowledge: upload the `SKILL.md`, `references/` and `assets/`
files as documents, and paste the instructions above. If the assistant can
run Python, it can also use `skills/batch-job-analyzer/scripts/analyze-export.py`.

---

## Updating

When a new version is released, upload the new zip (Claude), pull the plugin
update (Claude Code: `/plugin marketplace update`), or use **Replace** on the
uploaded skill (Copilot Studio).
