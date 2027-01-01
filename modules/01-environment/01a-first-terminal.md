# 1.1.1 · Open a terminal and read the prompt

By the end of this page you will be able to recognise when the computer is waiting for you, run a command and find out which folder you are in.

## Open one window

| Your current system | How to open the terminal |
|---|---|
| Ubuntu Desktop | Press **Ctrl+Alt+T**, or search for **Terminal** in Show Apps. |
| Windows with the Docker route | Open the Start menu, type **Git Bash** and open it. Leave PowerShell closed for now. |
| macOS with the Docker route | Press **Command+Space**, type **Terminal** and press Return. |
| Another Linux desktop | Open its Terminal app. |

A **terminal** is the window where you type text and read replies. A **shell** is the program inside it that reads your commands. We use a shell called **Bash**. Each time we say “run”, type the command into this window and press **Enter** (Return on a Mac).

A new terminal might show a line like this, with a blinking cursor at the end.

```text
ada@laptop:~$
```

This is the **prompt**. Here, `ada` is a username, `laptop` is the computer and `~` means the user's home folder. Your prompt can have different text, colours or a `%` in place of `$`. The terminal prints it for you.

**How to read every example.** Read the command and expected result first. Type only the command after the prompt. Press Enter once. Wait for the next prompt and compare your result with the example. Never type the output. The symbol `…` means we have left out some lines. A result marked `(no output)` means the prompt returns without a message. A result marked `(running silently)` means the program is still using the terminal. When reading the Markdown on GitHub, the first `$` and space stand for the prompt.

The terminal illustrations show a complete example, including the prompt. Compare the folder in the prompt before and after a command. When you see the cursor after a new prompt, the shell is ready again. Switch to **Text results** if you want to select the reply.

On the training page, select the command and use your usual copy shortcut. On Ubuntu, **Ctrl+Shift+V** pastes into the terminal. Read the line before pressing Enter. For longer selections, **Plain text** at the top of the lesson preserves the line breaks in the explanations and results. Keep those out of the terminal.

**Mac or a different Linux shell only.** Type the four letters `bash` and press Return. You may see a different prompt or a message about your default shell. Starting Bash this way affects only this window. Repeat when you open a fresh host terminal.

```console
$ bash
(no output)
```

## Get a reply you can predict

Everyone can start here. The command `echo` prints the text that follows it. The space separates the name of the command from its input. Type `echo hello`.

```console
$ echo hello
hello
```

Try a different word by pressing **↑** once to recall the last line. Use Backspace to replace `hello` with `robot`, then press Enter. What will appear between the two prompts?

```console
$ echo robot
robot
```

## Find your location

A **folder**, also called a **directory**, holds files and other folders. A terminal has a current folder, just like a file manager. `pwd` means **print working directory**. It prints the address of your current folder. That address is called a **path**.

```console
$ pwd
/home/ada
```

The example student is called Ada. A different name or starting folder is fine. Bash keeps the address of your personal home folder in a variable called `HOME`. A **variable** is a name that holds a value. This time the second dollar sign is part of the command. Type `echo "$HOME"`, including the quotes. Bash replaces `$HOME` with its value. The quotes keep a path with spaces together.

```console
$ echo "$HOME"
/home/ada
```

| Window | An example home folder |
|---|---|
| Ubuntu | `/home/ada` |
| Git Bash on Windows | `/c/Users/Ada` |
| Terminal on macOS | `/Users/ada` |
| Ubuntu container later in the course | `/home/vscode` |

Your two results can differ. `pwd` tells you where you **are**. `$HOME` identifies the folder you can always return to. Write down your own two answers.

## Recover from a typo

Try this deliberate mistake. Bash looks for a command named `pwwd` and cannot find one.

```console
$ pwwd
bash: pwwd: command not found
```

Ubuntu may also suggest another command. Use **↑**, move the cursor with **←**, remove the extra `w` and press Enter. You should recognise the result from earlier.

If you see a lone `>` after pressing Enter, you may have left a quote open. Press **Ctrl+C** to cancel that unfinished command. Ctrl+C also asks a running program to stop. To leave the current terminal open, wait for the prompt to come back.

**Try without the page.** Open a second terminal. Print your name, then the current folder. Explain which text you typed, which text came from Bash and which symbol tells you it is ready for another command.

[Ubuntu's illustrated command-line introduction](https://ubuntu.com/desktop/docs/en/latest/tutorial/the-linux-command-line-for-beginners/) covers these first steps.

---

[Module contents](README.md) · [Course overview](../../README.md)
