# COGS 108 Lecture 01: Version Control with Git and GitHub

## What this lecture is about

Version control is a way to manage how a set of files changes over time, so that several people can work on one project without overwriting each other ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=4|S1.4]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=5|S1.5]]). Git is the version control system, and GitHub is the website where git projects live online ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=11|S1.11]]). It builds the basic cycle of clone, add, commit, push and pull, then extends it with commit history, branches, merges, forks, pull requests and issues. It ends with what git is and is not good for, and how this course uses it.

## Why version control?

Without version control, edits tend to produce another copy of the file. The classic mess is a file that grows through versions `v1`, `v2`, `v3`, `v4`, `FINAL` and `FINALfinal`, next to another file with `v1` to `v3` ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=7|S1.7]]).

> [!figure] Diagram: two files, each saved as a chain of renamed copies
> `File1_` has three copies (v1, v2, v3) joined by arrows. `File2_` has six (v1, v2, v3, v4, FINAL, FINALfinal). This is the mess that version control replaces. ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=7|S1.7]])

With a version control system you keep **one copy of each file**, and the system tracks the changes made over time ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=8|S1.8]]). Each person edits their own copy and chooses when to share changes, so one person's temporary or partial edits do not interfere with anyone else's work ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=4|S1.4]]).

> [!definition] Repository (repo)
> The set of files that version control manages is a repository, or repo. ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=9|S1.9]])

Git is by far the most used system in the survey chart. The shares ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=10|S1.10]]):

```mermaid
xychart-beta horizontal
    title "Version control systems (percent)"
    x-axis ["Git", "Subversion", "Team Foundation Server", "I don't use version control", "I use some other system", "Zip file back-ups", "Mercurial", "Copying and pasting files to network shares", "Visual Source Safe", "Rational ClearCase"]
    y-axis "Percent" 0 --> 80
    bar [69.2, 9.1, 7.3, 4.8, 3.0, 2.0, 1.9, 1.7, 0.6, 0.4]
```

Source: a Stack Overflow survey ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=10|S1.10]]). The chart has no title or axis labels of its own.

### Git versus GitHub

The two are different things ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=11|S1.11]]):

| | What it is | Analogy |
| --- | --- | --- |
| git | the version control system | Track Changes from Microsoft Word, "on steroids" ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=11\|S1.11]]) |
| GitHub | the home where your git-based projects live on the Internet (Bitbucket and GitLab do the same job) | Dropbox plus social media for programmers ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=11\|S1.11]]) |

### Four reasons to use git and GitHub

Four benefits ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=13|S1.13]]):

1. **Collaboration.** Everyone makes changes locally, on their own computer, while the project lives in a GitHub repository, much like working together in Google Docs ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=14|S1.14]]).
2. **Returning to a safe state.** You are free to try things out locally and only send changes to the repo when you are at a stable point, because a stable copy always exists ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=15|S1.15]]).
3. **Exposure for your work.** Public GitHub repos are "your coding social media" ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=16|S1.16]]). The reverse also works: you can search GitHub for code you need, which may help when thinking about class projects ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=17|S1.17]]).
4. **Tracking others' work.** Because GitHub is a social platform, you can see other people's work too ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=19|S1.19]]).

## The basic cycle: clone, add, commit, push, pull

### Remote and local

A GitHub repo holds all the files and folders for your project. GitHub is a **remote** host, so these files are geographically distant from the files on your computer ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=20|S1.20]]). The first time you copy the repo onto your own computer (your laptop), you **clone** it ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=21|S1.21]]). If a teammate clones at the same time, you both have identical copies ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=22|S1.22]]).

### Without git, you rename files

Suppose you change some text in the project. Without git you would likely save new files under new names, as here ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=26|S1.26]]):

| Original file | Content | New file | Content |
| --- | --- | --- | --- |
| car.txt | Car goes fast. Car goes beep. | car_new.txt | Car goes real fast. Car goes beep. [[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=26\|S1.26]] |
| prof.txt | Prof sleeps like a rock. | prof_new.txt | Prof sleeps like a rock. That's why she has so much energy in the AM.. [[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=26\|S1.26]] |

Git removes the need for this ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=27|S1.27]]).

### Staging and committing

Instead of renaming, you tell git which files to keep track of using `add`. This process is called **staging** ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=28|S1.28]]). The forms of `git add` ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=28|S1.28]]):

| Command | What it stages |
| --- | --- |
| `git add file` | the specified file (or folder) |
| `git add .` | new and modified files |
| `git add -u` | modified and deleted files |
| `git add -A` | new, modified, and deleted files |
| `git add *.csv` | any files with .csv extension |
| `git add *` | everything; use with caution |

Next you create a snapshot of your files at this point, called a **commit** ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=29|S1.29]]). A commit tracks who, what, and when ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=30|S1.30]]). You make a commit more informative with a commit message, as in `git commit -m 'fix typos in car and prof'` ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=31|S1.31]]).

A commit is stored as a **diff**, the lines that changed. The diff for the example commit by Shannon Ellis (3/28/21 3:28pm, message "fix typos in car and prof") reads ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=32|S1.32]]):

```
diff --git a/car.txt b/car.txt
index bfd4b76..152d982 100644
--- a/car.txt
+++ b/car.txt
@@ -1,2 +1,2 @@
-Car goes fast
+Car goes real fast
 Car goes beep
diff --git a/prof.txt b/prof.txt
index 1d5eb83..03a85e1 100644
--- a/prof.txt
+++ b/prof.txt
@@ -1 +1,2 @@
 Prof sleeps like a rock
+That's why she has so much energy in the AM..
```

The `-` and `+` prefixes mark the old and new versions of each changed line ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=32|S1.32]]).

### Push and pull

Your teammates need your changes, so you **push** them back to the remote ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=33|S1.33]]). A teammate who cloned earlier is still working with an out-of-date copy, which lacks your commit ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=34|S1.34]]). To catch up, the teammate **pulls** the changes from GitHub ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=35|S1.35]]). A pull transports a diff and applies it to the teammate's repo, so their local files now have the updated text ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=36|S1.36]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=37|S1.37]]).

> [!warning] Common confusion: push and pull go opposite ways
> Push sends your new commits to the remote. Pull brings new commits from the remote to your repo. Clone is only for the first time you get a repo ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=38|S1.38]]).

### Recap of terms

| Term | Meaning |
| --- | --- |
| repo | set of files and folders for a project |
| remote | where the repo lives |
| clone | get the repo from the remote for the first time |
| add | specify which files you want to stage (add to repo) |
| commit | snapshot of your files at a point in time |
| pull | get new commits to the repo from the remote |
| push | send your new commits to the remote |

All from [[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=38\|S1.38]].

```mermaid
flowchart LR
    R["remote host (repo)"] -- clone --> L["local host"]
    L -- push --> R
    R -- pull --> L
```

Cited: [[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=38|S1.38]].

### What it looks like on the command line

The whole workflow ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=40|S1.40]]):

```
$ git clone https://www.github.com/username/repo.git
$ git pull
[… edit some files, make changes …]
$ git add -A
$ git commit -m “informative commit message”
$ git push
```

### In-class exercises

**Exercise 1** ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=41|S1.41]]): log in to datahub.ucsd.edu and open a terminal; set your identity with `git config --global user.email “you@ucsd.edu”` and `git config --global user.name “Your Name”`; then run `git clone https://github.com/COGS108/Lectures-Wi26`. The fourth step asks how the command will look different when you want to update your lecture repo with next week's slides. The command workflow shows `git pull` as the command that follows `git clone` ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=40|S1.40]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=41|S1.41]]).

**Exercise 2, updating a repo** ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=42|S1.42]]):

1. Change directory to the new repo `Lectures-Wi26`.
2. `git status` shows what, if anything, is different from the last commit. ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=42|S1.42]])
3. Create a brand new file with `touch 007-new-movie.mov`.
4. Run `git status` again to see the difference.
5. Stage it with `git add 007-new-movie.mov`.
6. Commit it with `git commit -m “unreleased James Bond movie”`.
7. Question posed: what happens if you push to GitHub, and why? Not explained in lecture. ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=42|S1.42]])
8. Undo the unwanted change with `git reset --hard HEAD~1`.

## Commit history and time travel

Each commit records its author, date and message automatically ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=4|S2.4]]). An example history:

```mermaid
flowchart LR
    A["Kevin Malone, 3/26/18 9:10am, Initial commit"] --> B["Angela Martin, 3/26/21 11:11am, Included analysis files"]
    B --> C["Shannon Ellis, 3/28/21 3:28pm, fix typos in car and prof"]
    C --> D["Shannon Ellis, 3/28/21 5:08pm, edited to include survival analysis"]
```

Cited: [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=4|S2.4]].

Because you commit each time you make changes, git lets you "time travel" ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=5|S2.5]]). Each commit has a unique id called a **hash** ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=6|S2.6]]). You can return to the state of the repository at any commit. Future commits do not disappear; they just are not visible when you check out an older commit ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=7|S2.7]]).

Use `git log` to find the hash of the commit you want ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=8|S2.8]]).

> [!figure] Terminal output: `git log` and `git log --oneline`
> The long form lists each commit as a hash, an author, a date and a message, newest first, with `HEAD -> main, origin/main, origin/HEAD` marking the latest. The `--oneline` form shows a shortened hash (for example `08a2877`) and the message for each commit, ending with `Initial commit`. ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=8|S2.8]])

## Branches and merges

History is not always linear. When you want to try something and are not sure it will work, use a **branch** ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=9|S2.9]]). A branch is a good way to experiment, and it is easy to get rid of one later if you do not want its commits ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=10|S2.10]]). If you do want the changes, a **merge** combines the commits from the branch back into the main branch ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=11|S2.11]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=12|S2.12]]).

> [!figure] Diagram: a branch leaves main and merges back
> A green line labelled `main` has commits on it. A pink line labelled `try-something-cool` splits off from `main`, carries two commits, then rejoins `main`. A dashed callout reads "A merge allows you to combine the commits from a branch back into the main." ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=12|S2.12]])

## Working with other people's repos

| Action | When to use it | What happens |
| --- | --- | --- |
| fork | you want to play with someone else's repo | copies their repo onto your GitHub ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=13\|S2.13]]) |
| pull request (PR) | you found a bug or typo, or want to add a feature to their software | you submit your edits; the author reviews them and decides whether to merge ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=15\|S2.15]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=16\|S2.16]]) |
| issue | you find a bug or want to make a suggestion without submitting it in a PR | you file it on GitHub ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=17\|S2.17]]) |

After you fork, you can work however you want using the same workflow of clone, commit, push and pull ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=14|S2.14]]). Your pull request goes from your fork back to the original repo, where the author reviews your code and edits and decides whether to merge it ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=15|S2.15]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=16|S2.16]]).

Issues are bug trackers. They can hold bugs, but also feature requests, to-dos, "whatever you want", can be assigned to people, and can be closed once addressed or if the maintainer does not like the suggestion ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=18|S2.18]]). Issues can also coordinate a team, and this course uses them for grade feedback ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=19|S2.19]]).

> [!figure] Screenshot: a GitHub issue used for grade feedback
> A private group repo with the Issues tab open. The issue is titled Project Proposal Feedback, opened by the course's grader account. It shows a score and a Feedback table with columns Quality and Reasons, with rows such as Research question and Background, each rated Proficient. ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=19|S2.19]])

### Second recap

A final recap ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=20|S2.20]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=21|S2.21]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=22|S2.22]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=23|S2.23]]):

- Commits let you time travel because each one is assigned a unique hash ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=20|S2.20]]).
- Branches let you experiment; they can be abandoned or merged ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=21|S2.21]]).
- You can work on others' repos by first forking them onto your GitHub ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=22|S2.22]]).
- Pull requests make specific edits to others' repos; issues make general suggestions to your own or others' repos ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=23|S2.23]]).

> [!warning] Common confusion: pull request versus issue
> A pull request carries specific edits. An issue is a general suggestion ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=23|S2.23]]).

## What git is good for

| Category | Fits | Examples |
| --- | --- | --- |
| Good to Git | plain text files; under 100MB per file; total repository size under 5 GB [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=25\|S2.25]] | |
| Careful (easy to mess up) | metadata-rich text files that change over time | Jupyter Notebook `.ipynb`, word processor formats like `.docx`, JSON data [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=25\|S2.25]] |
| Don't Git | large text files; vast directory structures; binary files | a 648MB `.csv` file; 36,142,087 small text files in a nested subdirectory tree up to 14 levels deep; `.jpg`, `.mp4`, `.sql` [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=25\|S2.25]] |

All from [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=25\|S2.25]]. Git LFS can help with the "Don't Git" cases ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=25|S2.25]]).

Jupyter notebooks are awkward to version control ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=29|S2.29]]). ReviewNB is a GitHub app that offers visual diffing with an interface similar to the traditional Jupyter IDE. Because the outputs are visualized, the problems of committing binary blobs disappear ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=29|S2.29]]). NBDime gives ReviewNB-style diffs in your laptop's Jupyter notebook ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=33|S2.33]]).

> [!figure] Screenshots: ReviewNB visual diff of a notebook cell
> Two versions of the same cell side by side. The code differs in a few values (for example a different `alpha` value), and below each is its scatterplot output, a faint small plot on the left and a bold larger one on the right. The point is that changed code and changed output are both visible in one view. ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=29|S2.29]])

> [!figure] Screenshot: git inside Datahub (JupyterLab at UCSD)
> The Git panel on the left shows the current repository and branch (`main`) and lists changes under Staged, Changed and Untracked, with a Summary box for the commit message. The main pane compares `HEAD` with `WORKING` for `Project.ipynb`, highlighting a changed `title=` line and an added plot output. ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=30|S2.30]])

## Version control in this course

- Get a GitHub username; it is needed for many things in the class ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=26|S2.26]]).
- You practice git and GitHub in Discussion Lab 1 and Assignment 1, and you are expected to understand what you are doing in the assignment, even if that means googling, asking others and spending time on it ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=26|S2.26]]).
- Git and GitHub are how you get the course lectures and materials. Assignment 1 has you fork the Lectures and Project repos, and you can keep the lectures up to date through the quarter ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=26|S2.26]]).
- You will use GitHub for your final projects, and the username must be filled in on the quiz before the end of week 2 so that project repos can be created ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=26|S2.26]]).
- Reminder dates on the opening slides: Quiz 1 on Mon Jan 12th, pre-course survey on Wed Jan 14th, Discussion Lab 1 on Fri Jan 16th, plus a FinAid quiz on Canvas ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=1|S1.1]]). This week's discussion section is a tour of Datahub and an ungraded Python review notebook ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=1|S1.1]]).

### SSH authentication

You cannot write to or access private repos without authentication. The method is SSH: add a new SSH key to your GitHub account, following GitHub's instructions. You must do this on each local computer you use, for example on Datahub and again on your laptop ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=27|S2.27]]).

### A practice sequence with a merge conflict

The practice list covers branching, a clean merge and a conflict ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=31|S2.31]]):

1. Create a repo and a `file.md`.
2. Create a branch `my_work`.
3. On `my_work`, add a new file `prog.py` and change `file.md` by adding newlines. ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=31|S2.31]])
4. Switch to `master` and merge `my_work` into `master` (problem free).
5. On `master`, change the `file.md` header.
6. On `my_work`, change the `file.md` header in a way that conflicts with `master`. ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=31|S2.31]])
7. Switch to `master` and merge `my_work`.
8. Resolve the conflicts and finish the merge.

The first merge is described as problem free. The last is set up so that both branches change the file.md header ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=31|S2.31]]). How to resolve a conflict is not explained in lecture.

### Skills and further practice

The "Skills you can use" list names checking for difference from the last commit, branching patterns for keeping track of different projects, and "Rebasing?" with a blank fourth bullet; none is explained ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=28|S2.28]]). For more practice, a free 16-hour Coursera course by Google on common git usage patterns and the git-katas exercises are suggested as beginner to intermediate practice ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=32|S2.32]]). On a laptop you may want Git, NBDime, optionally a GUI such as GitHub Desktop or Sourcetree, VSCode with GitHub extensions, and Python and Jupyter via Anaconda ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=33|S2.33]]).

## Know for the exam

- [ ] Define version control and repository, and explain why one copy of each file plus tracked changes beats renamed copies ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=8|S1.8]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=9|S1.9]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=26|S1.26]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=27|S1.27]])
- [ ] Distinguish git (the version control system) from GitHub (the online home for git projects) ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=11|S1.11]])
- [ ] Name the four reasons for git and GitHub: collaboration, returning to a safe state, exposure for your work, tracking others' work ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=13|S1.13]])
- [ ] Define repo, remote, clone, add, commit, pull and push, and say which direction each moves changes ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=38|S1.38]])
- [ ] Explain staging and the variants of `git add` ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=28|S1.28]])
- [ ] Explain what a commit records and how it is stored (who, what, when; a diff) ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=30|S1.30]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=32|S1.32]])
- [ ] Write the basic command sequence: clone, pull, edit, add, commit, push ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 1.pdf#page=40|S1.40]])
- [ ] Explain the commit hash and how it lets you return to an earlier state ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=6|S2.6]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=7|S2.7]])
- [ ] Explain branches and merges and when to use a branch ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=9|S2.9]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=12|S2.12]])
- [ ] Explain fork, pull request and issue, and choose between a PR and an issue ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=13|S2.13]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=15|S2.15]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=17|S2.17]] [[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=23|S2.23]])
- [ ] Say which file types are good to git, which need care and which to avoid ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=25|S2.25]])
- [ ] Know how git and GitHub are used in this course ([[COGS 108 Lecture 01 Slides - Git and GitHub Part 2.pdf#page=26|S2.26]])
