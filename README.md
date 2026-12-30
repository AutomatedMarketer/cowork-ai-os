# Personal AIOS

Build a personal AI operating system that knows how you write, where to find approved material and when to stop for review.

<a id="install"></a>

## Choose your download

| I use | Download | Read online |
| --- | --- | --- |
| Claude or Claude Code | [Download Claude ZIP](https://raw.githubusercontent.com/AutomatedMarketer/cowork-ai-os/main/downloads/personal-aios-claude.zip) | [Claude files](Claude/) |
| ChatGPT or Codex | [Download ChatGPT ZIP](https://raw.githubusercontent.com/AutomatedMarketer/cowork-ai-os/main/downloads/personal-aios-chatgpt.zip) | [ChatGPT files](ChatGPT/) |

Extract **one** ZIP and open **START HERE.txt**. Both editions cover the same 16 numbered prompts. Each file is written for the AI you chose. No registration or email required for these files.

- **Chat:** Open the Prompts folder and paste one text file at a time.
- **Code:** Follow the project skill instructions in START HERE. Each edition includes a SKILL.md and its own references.


<a id="the-9-phases"></a>

## Your first run

Start with the fictional bakery in START HERE. The first prompt asks one question at a time. Save the checkpoint after each phase. To continue later, paste the first prompt and your latest Progress.md.

| Phase | What you leave with |
| --- | --- |
| 1. Handbook | Handbook/Rules.md |
| 2. Personal | Handbook/Personal.md |
| 3. Business | Handbook/Business.md |
| 4. Voice and brand | Handbook/Voice.md |
| 5. Connections | Logins/Permissions.md |
| 6. Vault | Vault/Index.md |
| 7. Skills | SOPs/Workflow.md |
| 8. Schedule | Schedule/Routines.md |
| 9. Verify | Checks/Audit.md |

Use one Workspace per client. Keep the five handbook files (rules, personal, business, brand and voice) separate from the decisions log. Use the Vault for approved sources, SOPs for repeatable tasks, Logins for permission scopes only and Schedule for routines. Keep actual passwords out of these files.

A routine starts as a written plan. Automated runs need an available scheduler, explicit consent and verification. For a manual run, paste the prompt with the inputs you have.

## Meet Donna

Each ZIP has a **Donna** folder with two text files: the prompt for an AI coordinator and a set of fictional practice notes. Paste the prompt, then the notes. She turns them into a task list, draft messages and a Daily Brief. She works inside one chat and never sends anything.

## Prompt index

- 01  Start or resume the nine phases
- 02  Morning brief
- 03  Write in my voice
- 04  Audit the setup
- 05  Save a correction as a skill
- 06  Weekly tune-up
- 07  Review messages for the brief
- 08  Map available connections
- 09  Choose a skill
- 10  Choose the next improvement
- 11  Set up the daily brief
- 12  Set up filing rules
- 13  Preview a file tidy
- 14  Trim working context
- 15  Monday content plan
- 16  Friday sales report

## Troubleshooting

If a chat cannot see a file, paste its relevant text. To resume onboarding, include your latest checkpoint and only the approved sources for the current client. For an existing desktop plugin installation, see the [plugin guide](cowork-ai-os/README.md#install-about-10-minutes).

## Maintaining the downloads

From a Git checkout, review and stage all public template changes before running `python package_editions.py`. Keep private working copies outside the checkout. Run `python package_editions.py --check` to verify both archives, prompt numbering, platform separation and source matches. Never package your filled-in workspace.

[Existing Claude plugin instructions](cowork-ai-os/README.md) · [Prompt and model tools](https://github.com/AutomatedMarketer/claude-leverage-kit)
