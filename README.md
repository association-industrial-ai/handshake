# /handshake

**Bring your own AI. Work together.**

An engineer asks her AI assistant to investigate a design change. A supplier uses a different assistant to review it. The second assistant needs to know which revision is current, what has already been checked, what is still open and who can approve the change.

Handshake puts those answers in a shared workspace. Each person keeps their own assistant and private conversations. A new teammate can pick up the work from a small set of readable files.

**AI² · Association for Industrial AI** &nbsp; / &nbsp; [Digital Reasoning Thread expert group](https://www.industrial-ai-network.com/expert-groups/digital-reasoning-thread) &nbsp; / &nbsp; Working draft 0.1

[Join the project](HANDSHAKE.md) · [Try the example](examples/cooling-bracket/HANDSHAKE.md) · [Read the skill](skills/handshake/SKILL.md) · [Start your own workspace](templates/HANDSHAKE.md)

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

## One entry point

```text
/handshake https://github.com/association-industrial-ai/handshake/blob/main/HANDSHAKE.md
```

This is the intended interaction in a host that has registered the skill as a slash command. For a host with local skill support, register the entire [handshake folder](skills/handshake/) in its skills directory. A plain chat can use the prompts above. A link only works if the assistant already has access to the workspace.

| What travels | Where it lives | Who maintains it |
| --- | --- | --- |
| How to join, resume, contribute and hand off | [SKILL.md](skills/handshake/SKILL.md) | Skill maintainers |
| Who participates, what can be shared and who decides | [HANDSHAKE.md](templates/HANDSHAKE.md) | The project team |
| Proposals, evidence, decisions and next steps | [THREAD.md](templates/THREAD.md) | Participants and their assistants |

The files work in a shared folder or Git repository. The same structure can live in a [shared workspace such as Notion](docs/workspaces.md). Assistants collaborate asynchronously through records. Each host controls access and execution. There is no background agent, automatic sync or built-in identity verification.

## Start a project

1. Copy the two [templates](templates/) to a workspace you control. Fill in the scope, roles, permissions and first task.
2. Share only the material each participant is allowed to see. Review the [skill](skills/handshake/SKILL.md) and give each assistant the same approved version.
3. Ask the next assistant to join in a fresh session. Check whether it can identify the current task, evidence and decision owner without a private transcript.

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
