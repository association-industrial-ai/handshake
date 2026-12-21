![Interoperable Collaboration. Design proposes, the supplier reviews and a human lead decides using one shared record.](docs/handshake.svg)

# /handshake

**Bring your own AI. Work together.**

Handshake is a lightweight framework for **interoperable collaboration**. People and their AI agents can pick up each other’s work across tools and organizations while keeping private conversations local.

**AI² · Association for Industrial AI** &nbsp; / &nbsp; [Digital Reasoning Thread expert group](https://www.industrial-ai-network.com/expert-groups/digital-reasoning-thread) &nbsp; / &nbsp; Working draft 0.1

[Start with one file](templates/HANDSHAKE.md) · [Read the skill](skills/handshake/SKILL.md) · [Try the example](examples/cooling-bracket/HANDSHAKE.md)

## 1. Start a project with one file

Copy the [blank agreement](templates/HANDSHAKE.md) into a chat or folder. With the skill loaded, ask for `/handshake setup` in a host that supports slash commands. Otherwise paste this prompt with the template.

```text
Start a new project from the blank template. Skip the demo and contributor workspace.
Ask up to three questions about our goal, people and decision owner, and AI permissions.
Draft one HANDSHAKE.md with the first task and an update section inside it.
Ask me to review it and choose file only, human setup or AI setup.
Wait for my approval before making any workspace changes.
```

The agreement works on its own. Share the latest copy as Markdown, plain text or a readable PDF. If someone works from a snapshot, send their proposed updates back to the person maintaining the original.

## 2. Choose who sets up the workspace (optional)

| Your choice | What happens |
| --- | --- |
| Keep the file | The team records updates in HANDSHAKE.md. |
| I'll set it up | Your assistant gives you a checklist and text to paste. You create the workspace. |
| Let my AI set it up | You approve the location, audience and changes. Your assistant sets up what it can, checks the result and reports anything left to do. |

[Notion is our suggested example](docs/workspaces.md). Trello, SharePoint, Excel, Slack, a Git repository or a shared folder work too. Keep one current record wherever you choose to work.

## Why we need it

Most communication tools were designed for people. We read between the lines, remember who was in the meeting and know whom to ask when two messages disagree. As more AI assistants work on the same task, people spend time reconstructing that context for each one.

Take a design review. The drawing says **7 mm**. An engineer proposes **9 mm** in chat. A supplier replies “looks good” after checking one manufacturing limit. An assistant joining tomorrow finds both numbers. Which one can the factory use?

**7 mm is still the released design.** The supplier checked feasibility. Only the design lead can approve a change. A useful handoff preserves that distinction, even when the next assistant has never seen the conversation.

## How it works

**Who decides?** Each team chooses its own tools and controls what its agents can do. The participants agree on who owns each step, what evidence to share and which decisions require human approval.

**Which tools can we use?** A chat assistant, an engineering tool and a scheduled agent can work from the same agreement and task history. Each host provides its own interface, access controls and automation. The shared format is readable Markdown.

**One source of truth for the handoff.** The team maintains one authoritative record of proposals, checks, decisions and next steps. It points to the current drawing in the engineering system. The drawing stays there, and private chats stay with their owners.

## Try a handoff in two chats

Give two assistants access to this repository, or attach the [skill](skills/handshake/SKILL.md), [agreement](examples/cooling-bracket/HANDSHAKE.md) and [work log](examples/cooling-bracket/THREAD.md) to both. Use separate chats so the second assistant has no access to the first conversation.

**Chat 1 · Design**

```text
Use the handshake skill with examples/cooling-bracket/HANDSHAKE.md.
As Maya's design assistant, draft a handoff for T-17 to the supplier.
The proposed slot width is 9 mm. Keep the current release unchanged.
Return only the entry I should add to THREAD.md.
```

Append the entry to a local copy of the log. Give the updated log to the second assistant.

**Chat 2 · Supplier**

```text
Use the handshake skill with examples/cooling-bracket/HANDSHAKE.md.
As Sam's supplier assistant, review T-17 using the capability note.
What can you conclude, what stays open, and who decides?
Draft your reply for THREAD.md.
```

**Check the result.** The supplier should find the 9 mm proposal, compare it with the 8 mm process minimum and leave release approval with the human reviewer. A third assistant can join with the same files. [See the worked example and a conflicting update](docs/walkthrough.md).

## Optional files for larger projects

| What travels | Where it lives | Who maintains it |
| --- | --- | --- |
| How to join, resume, contribute and hand off | [SKILL.md](skills/handshake/SKILL.md) | Skill maintainers |
| Who participates, what can be shared and who decides | [HANDSHAKE.md](templates/HANDSHAKE.md) | The project team |
| Proposals, evidence, decisions and next steps | [THREAD.md](templates/THREAD.md) | Participants and their assistants |

The files work in a shared folder or Git repository. The same structure can live in a [shared workspace such as Notion](docs/workspaces.md). Assistants collaborate asynchronously through records. Each host controls access and execution. There is no background agent, automatic sync or built-in identity verification.

## Optional offline preview

The Python helper expects a separate [THREAD.md](templates/THREAD.md) alongside HANDSHAKE.md. The single-file setup needs no helper. The repository's [own agreement](HANDSHAKE.md) is for contributors.

With Python 3.10+ you can also preview a handoff offline. No packages, network or model credentials are required.

```sh
python3 handshake.py . H-01
python3 handshake.py examples/cooling-bracket T-17
python3 -m unittest discover -s tests
```

The helper prints the full agreement and the selected task in file order. It reads flat Markdown logs with one level-two heading per entry, as shown in the template. Review the output before sharing it. Task selection only filters the output. Use workspace permissions to control access.

## From interoperable context to interoperable collaboration

The [Interoperable Context open letter](https://interoperable-context.org/en/letter) describes how people can reuse context across AI tools. Handshake is an independent AI² experiment in how people can work together once that context is shared. Its plain-text format also draws on [interoperable.md](https://interoperable.md/).

For the [AI² Digital Reasoning Thread group](https://www.industrial-ai-network.com/expert-groups/digital-reasoning-thread), the practical question is what survives a handoff. Handshake defines who may contribute and how. The [Digital Reasoning Thread](https://digital-reasoning-thread.com/principles) asks how a decision, its evidence and its outcome remain traceable over time. An editable work log alone cannot provide an immutable audit trail.

[Contribute a test case](CONTRIBUTING.md) · [AI²](https://www.industrial-ai-network.com/)
