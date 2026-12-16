# Personal AIOS • Desktop plugin installation

This guide covers the existing Claude plugin. The [Claude and ChatGPT downloads](../../../README.md) work independently. Older screenshots may show different labels. Keep an existing working folder in place when upgrading.


This is the exact click path from the install video, with screenshots. Works on Windows and Mac. Budget 10 minutes for the install, then 30–90 minutes for the onboarding conversation.

**Before you start, you need:**

- A computer. Use the Claude desktop app for this optional plugin setup.
- An account with plugin access. For the paste-in edition, use the downloads on the repository homepage.

---

## Part 1 — Get Claude Desktop on your computer

Skip to Part 2 if you already have the Claude Desktop app installed.

**1. Sign in at claude.ai.** Open your browser, go to `claude.ai`, and sign in.

**2. Open the downloads page.** Click your initials in the bottom-left corner → **Get apps and extensions**.

![Account menu → Get apps and extensions](images/01-account-menu.png)

**3. Download the Desktop app.** Scroll to the **Desktop** card and click **Download for Windows** (on a Mac it says **Download for Mac**).

![Desktop card → Download for Windows](images/02-download-desktop.png)

**4. Run the installer.** It lands in your Downloads folder as `Claude Setup.exe` (Windows) or a `.dmg` (Mac). Open it. If Windows asks "Do you want to allow this app to make changes?", click **Yes**. Claude installs and opens itself.

**5. Find the app.** Look for the orange asterisk icon in your taskbar (Windows) or Dock (Mac). Double-click it. You'll land on the **Chat** tab.

**6. Check for updates.** Top-left menu (☰) → **Help** → **Check for Updates**. The app updates often; do this now.

**7. Review permissions.** Keep existing restrictions in place. Start with sample files in a dedicated project. Only approve the specific sources needed for a task. Leave shared instructions unchanged while testing.

---

## Part 2 — Create the folder Claude desktop will work in

Claude desktop works best inside one folder. Everything it creates lives there.

**8. Make a folder called `Personal AIOS`.** Put it wherever you keep your files: your Desktop, your Documents, or a storage drive. Location doesn't matter — you just need to be able to find it again.

- Windows: open **File Explorer**, go to the place you want, right-click an empty area → **New** → **Folder** → name it `Personal AIOS`.
- Mac: open **Finder**, go to the place you want, **File** → **New Folder** → name it `Personal AIOS`.

**9. Point Claude desktop at it.** Back in the Claude app, open the project workspace. Under the text box, click the **Work in a project ▾** dropdown → **Choose a different folder**.

![Claude desktop → Work in a project → Choose a different folder](images/04-work-in-a-project.png)

**10. Select the folder.** In the file dialog, find your `Personal AIOS` folder, click it once, then click **Select Folder** (Mac: **Open**).

![Add folders to this session → Select Folder](images/05-select-folder-dialog.png)

The dropdown under the text box now shows your folder path. That's Part 2 done.

---

## Part 3 — Install the Personal AIOS plugin

**11. Open Customize.** In the project workspace, click **Customize** in the left sidebar. You'll see **Skills**, **Connectors**, and **Personal plugins** with a small **+** next to it.

![Customize → Personal plugins +](images/06-customize-personal-plugins.png)

**12. Add the marketplace.** Click the **+** next to **Personal plugins** → hover **Create plugin ▸** → click **Add marketplace**.

![+ → Create plugin → Add marketplace](images/07-create-plugin-add-marketplace.png)

**13. Paste the repo name.** In the **URL** box type exactly:

```
AutomatedMarketer/cowork-ai-os
```

Then click **Sync**. Give it a few seconds. (The red warning is standard for every third-party plugin.)

![Add marketplace → AutomatedMarketer/cowork-ai-os → Sync](images/08-add-marketplace-dialog.png)

**14. Install it.** The **Directory** window opens. Click the **Personal** tab at the top, then the **cowork-ai-os** sub-tab. Look for the plugin by Nuno Tavares. Click the **+** on the right side of the card.

![Directory → Personal → cowork-ai-os → +](images/09-directory-personal-plus.png)

**15. Confirm it installed.** Check that the plugin with the identifier `cowork-ai-os` appears under Personal plugins and is enabled. Close the Directory window.

![Installed toast + cogwheel](images/10-installed-toast.png)

> **If the Directory window didn't open after Sync:** click the **+** next to Personal plugins again → **Browse plugins** → **Personal** tab → **cowork-ai-os**. A **cogwheel** on the card means it's already installed. A **+** means it isn't — click it.
>
> ![Cogwheel = installed](images/11-cogwheel-means-installed.png)

---

## Part 4 — Start the onboarding

**16. Go back to a new task.** Click **New task** in the left sidebar. Check that the folder dropdown still shows your `Personal AIOS` folder.

**17. Set it to ask first.** Click the **Ask ▾** dropdown and make sure **Ask before acting** is ticked. Claude will pause and ask before it changes anything.

![Ask → Ask before acting](images/12-ask-before-acting.png)

**18. Pick a cheaper model.** Click the model name on the right (it usually says Opus) and choose **Sonnet**. It's more than enough for onboarding and costs far less of your plan.

![Model → Sonnet](images/13-model-sonnet.png)

**19. Type the start command.** In the text box type:

```
start onboarding
```

and press the orange **↑** send button (or Ctrl+Enter).

![start onboarding](images/14-start-onboarding.png)

**20. Answer the questions.** Claude pulls in the plugin's instructions and walks you through nine short phases: handbook, who you are, your business, your voice + memory, connectors, folders, skills, cadence, verify. Answer with real, current information — the better you answer, the better it works. You can stop at any phase and type `start onboarding` again later to resume where you left off.

---

## Things to know

- **Second device.** Verify which files, plugins and connections are available before repeating any steps.
- **Connector permissions.** Start with the smallest approved read scope. Require confirmation for writes, sending and deletion.
- **Scheduled jobs.** Confirm which environment runs each routine and verify a test run before relying on it.
- **Model selection.** Choose from the models available to you. Start with a routine draft before trying expensive work.
- **Running onboarding a second time in the same folder** shows "What already exists…" and picks up from the last completed phase. That's expected.

---

## Links

- **Personal AIOS on GitHub:** https://github.com/AutomatedMarketer/cowork-ai-os
- What each bundled skill does: [../../README.md](../../README.md)
- Connector guide: [../../CONNECTORS.md](../../CONNECTORS.md)
