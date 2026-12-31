# Start here

This folder teaches Claude Code everything from the Narrative Research project: the writing techniques, your language rules, the series plan, Book 1, the checking scripts and the story database.

You need a paid Claude plan (Pro, Max, Ultra, Team or Enterprise). The free plan does not include Claude Code.

## The easy way: the desktop app (Mac, Windows, Linux)
1. Unzip this folder somewhere permanent, such as Documents.
2. Get the Claude app: https://code.claude.com/docs/en/desktop-quickstart
3. Sign in and open the **Code** tab.
4. Under the message box, choose **Local**, then **Open folder…**, and pick `story-world`.
5. Say what you want, for example the first line under "What to type".

## Or in a terminal
Install, on a Mac, Linux or WSL:
```
curl -fsSL https://claude.ai/install.sh | bash
```
On Windows, in PowerShell:
```
irm https://claude.ai/install.ps1 | iex
```
Then open a new terminal window, go to the folder and start:
```
cd Documents/story-world
claude
```
The first time, sign in through the browser and say that you trust the folder.

## Python
The checks need Python 3.8 or later. If it is missing, tell Claude "help me install Python", or get it from https://www.python.org/downloads/. Nothing else needs installing.

## What to type
| You want | Type |
| --- | --- |
| Build the big timeline | `/weave-world draft the ten hidden events from 1945 to today` |
| Start a second series | `/new-series` and an idea, such as `a detective in Kobe` |
| Plan the next book | `/plan-book only-the-words book 2` |
| Write it | `/write-chapter only-the-words book 2 chapter 1` |
| Test it on a fresh reader | `/check-book only-the-words book 2` |

Plain requests work too. After reading something, say where you got bored or stopped believing it. Claude writes that into the method, so it learns your taste.

To read Book 1, open `series/only-the-words/books/01-the-notebook/index.html` in a browser.

## Good to know
- The plan and the `world` folder give away every twist.
- The method is a draft. It has not been proven against your taste yet.
- No native speaker has checked the Japanese.
- Keep a backup. Ask Claude to "save a version with git" after each chapter.
- The settings file lets Claude run the scripts in `tools` without asking each time. Delete `.claude/settings.json` if you would rather be asked.
