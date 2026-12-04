# COGS 108 — Lecture 01: Git and GitHub Parts 1 & 2

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This study guide synthesizes the core principles and mechanical workflows of version control systems (VCS) using Git and GitHub, as introduced in **COGS 108 (Data Science in Practice)**. Version control manages the evolutionary trajectory of project files without destructive renaming or redundant local copies. Through Git (the local command-line tracking engine) and GitHub (the remote web-hosted repository hub), developers execute distributed collaboration, secure local experimentation via branching, point-in-time state recovery via cryptographic commit hashes, and structured peer review via forks, pull requests, and issue tracking. Mastering these tools is foundational for reproducible data science workflows, academic code repositories, and collaborative quarter-long projects `(Part 1 Slides 1–42, Part 2 Slides 1–33)`.

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Fundamentals of Version Control & The Git vs. GitHub Paradigm
- **Definition & Purpose of Version Control:** Version control is a systematic methodology for managing the evolution of a set of files. Rather than manually creating duplicate files with ad-hoc suffixes (`File1_v1`, `File1_v2`, `File1_FINAL_final`), a version control system maintains a single canonical copy of each file while tracking every historical modification made over time `(Part 1 Slides 4–8)`.
- **Repository Definition:** The complete collection of files and folders associated with a specific project is referred to as a **repository** (abbreviated as **repo**) `(Part 1 Slide 9)`.
- **Core Motivations for Version Control:**
  - **Collaboration:** Enables multiple individuals to edit their independent local copies simultaneously and synchronize contributions without overwriting or interfering with teammates' work `(Part 1 Slides 4, 14)`.
  - **Safe State Recovery:** Provides freedom to experiment locally while knowing a stable, functioning snapshot exists as a fallback `(Part 1 Slide 15)`.
  - **Work Exposure & Portfolio:** Public repositories function as professional coding social media, showcasing technical capabilities and facilitating the discovery of open-source data science tools `(Part 1 Slides 16–17)`.
  - **Tracking External Contributions:** Allows developers to inspect, follow, and integrate updates from peers and maintainers `(Part 1 Slide 19)`.
- **Git vs. GitHub Distinction:**
  - **Git:** The local version control tracking engine (analogous to "Microsoft Word Track Changes on steroids"). It operates locally on a machine, recording diffs and managing history `(Part 1 Slide 11)`.
  - **GitHub (Remote Hosts):** Web-based hosting services (including GitHub, Bitbucket, and GitLab) where git repositories live on the internet, functioning analogously to "Dropbox plus social media for programmers" `(Part 1 Slide 11)`.

### Core Local Workflow & Command-Line Mechanics
- **Cloning (`git clone`):** The initial operation of copying a remote repository from a distant host server to a local computer (e.g., a laptop or Datahub environment), creating an identical working directory `(Part 1 Slides 21–22)`.
- **Staging (`git add`):** The process of explicitly telling Git which modified or new files to track and prepare for the next snapshot. Staging filters working directory changes before they are permanently recorded:
  - `git add <file>`: Stages a specific specified file or folder `(Part 1 Slide 28)`.
  - `git add .`: Stages all new and modified files in the current directory `(Part 1 Slide 28)`.
  - `git add -u`: Stages modified and deleted files `(Part 1 Slide 28)`.
  - `git add -A`: Stages all changes across the entire working tree (new, modified, and deleted files) `(Part 1 Slide 28)`.
  - `git add *.csv`: Stages any files matching a specific extension (e.g., `.csv`) `(Part 1 Slide 28)`.
  - `git add *`: Stages everything (use with caution) `(Part 1 Slide 28)`.
- **Committing (`git commit`):** Creating a permanent, immutable snapshot of the staged files at a specific point in time. A commit records metadata tracking *who* made the change, *what* changed, and *when* it occurred. Commits are annotated with informative commit messages using the `-m` flag (e.g., `git commit -m 'fix typos in car and prof'`) `(Part 1 Slides 29–31)`. Internally, a commit is stored as a **diff** (differential patch) and assigned a unique cryptographic identifier called a **hash** `(Part 1 Slide 32, Part 2 Slide 6)`.
- **Pushing (`git push`):** Transmitting local commits from the local host repository up to the remote GitHub repository so teammates can access them `(Part 1 Slide 33)`.
- **Pulling (`git pull`):** Transporting remote commits from the GitHub repository down to the local host and applying the diff to update the local working copy `(Part 1 Slides 35–37)`.

### Advanced Git Mechanics: Time Travel, Branching, and Merging
- **Cryptographic Commit Hashes:** Each commit is stamped with a unique SHA-1 or SHA-256 identifier string (e.g., `377dfcd00dd057542b112cf13be6cf1380b292ad`). These hashes allow developers to "time travel" by checking out historical commit states without destroying subsequent work (future commits remain intact though temporarily invisible when viewing older states) `(Part 2 Slides 4–8)`.
- **Branching (`git branch` & Checkout):**
  - Linear development on the primary line (`main` or `master`) can be risky when testing experimental features. A **branch** creates an isolated parallel line of development (`try-something-cool`) where modifications can be tested safely `(Part 2 Slides 9–10)`.
  - Branches can be easily abandoned and discarded if experiments fail, or integrated back into the main line if successful `(Part 2 Slides 10–11)`.
- **Merging (`git merge`):** The operation of combining commits from an experimental branch back into the main production branch `(Part 2 Slide 12)`. When concurrent edits alter identical lines of code across branches, merge conflicts occur and must be resolved manually before the merge can finalize `(Part 1 Slide 31)`.

### Social Coding, Forks, Pull Requests, and Issues
- **Forking (`fork`):** Creating a personal server-side copy of someone else's public repository on your own GitHub account, enabling independent experimentation and contribution `(Part 2 Slides 13–14)`
- **Pull Requests (PR):** The mechanism by which a developer who has forked and modified an external repository requests that the original repository author review their code, edits, bug fixes, or new features and merge them into the upstream project `(Part 2 Slides 15–16)`.
- **Issues:** GitHub's built-in bug tracking and project management system. Issues function beyond simple bug reports, accommodating feature requests, to-do lists, assignment feedback, and team coordination tasks. They can be assigned to specific collaborators and closed once resolved `(Part 2 Slides 17–19)`.

### File Suitability & Best Practices for Version Control
- **Optimal Git Use Cases:** Plain text files (`.py`, `.md`, `.txt`, `.R`), scripts, and source code under strict size constraints (< 100 MB per individual file limit; total repository size < 5 GB) `(Part 2 Slide 25)`.
- **Problematic / Unsupported File Types:**
  - **Large Binary & Data Files:** Large CSV files (e.g., 648 MB `.csv`), compiled binaries, images (`.jpg`), videos (`.mp4`), and databases (`.sql`) severely bloat repository size. Large files require specialized extensions like **Git LFS (Large File Storage)** `(Part 2 Slide 25)`.
  - **Metadata-Rich & Complex Formats:** Word processor documents (`.docx`), JSON data blobs, and vast nested directory structures (e.g., > 36,000 small text files across 14 subdirectory levels) create maintenance friction `(Part 2 Slide 25)`.
  - **Jupyter Notebooks (`.ipynb`):** Notebooks store execution outputs, rich metadata, and JSON structural elements alongside code, resulting in noisy, complex diffs that are notoriously difficult to version control cleanly. Tools like **NBDime** or ReviewNB diff renderers are recommended `(Part 2 Slides 25, 29, 33)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Repository (Repo)** | The complete collection of all project files, folders, and historical tracking metadata stored together for a given software or data science project `(Part 1 Slide 9)`. |
| **Remote Host** | A geographically distant server hosting the central repository on the internet (e.g., GitHub, GitLab, Bitbucket) accessible to all project collaborators `(Part 1 Slide 20)`. |
| **Local Host** | The working environment residing physically on an individual developer's computer or remote compute instance (e.g., Datahub or laptop) where local edits occur `(Part 1 Slide 38)`. |
| **Clone** | The initial download operation (`git clone <url>`) that copies an entire remote repository to a local machine for the first time, establishing an identical local clone `(Part 1 Slide 21)`. |
| **Stage (`git add`)** | The preparatory command that registers specific modified or new files into Git's staging area (`index`), signaling which changes will be bundled into the next snapshot `(Part 1 Slide 28)`. |
| **Commit (`git commit`)** | An immutable snapshot of the staged repository files at a precise point in time, tagged with metadata (author, timestamp, and a custom `-m` message) and a unique hash `(Part 1 Slides 29–31, Part 2 Slide 6)`. |
| **Push (`git push`)** | The network transmission operation that uploads local commits from the local host up to the remote repository on GitHub `(Part 1 Slide 33)`. |
| **Pull (`git pull`)** | The network retrieval operation that fetches new commits from the remote GitHub repository down to the local host and applies the differential patch `(Part 1 Slides 35–37)`. |
| **Commit Hash** | A unique cryptographic identifier string assigned to every commit, enabling developers to reference, inspect, or revert to exact historical states (`git checkout`) `(Part 2 Slide 6)`. |
| **Branch** | An independent, isolated line of development diverging from the main production code, allowing risk-free experimentation without destabilizing the primary codebase `(Part 2 Slides 9–10)`. |
| **Merge** | The integration procedure that combines historical commits from an experimental branch back into the main production branch `(Part 2 Slide 12)`. |
| **Fork** | A server-side duplication of another user's repository hosted under your own personal GitHub account, enabling independent modification and contribution `(Part 2 Slides 13–14)`. |
| **Pull Request (PR)** | A formal proposal submitted to a repository maintainer requesting that they review code changes made in a forked repo and merge them into their upstream project `(Part 2 Slides 15–16)`. |
| **GitHub Issue** | A built-in GitHub bug tracker and project management tool utilized for tracking software bugs, feature requests, to-dos, team coordination, and grading feedback `(Part 2 Slides 18–19)`. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Remote GitHub Repository"] -->|"git clone (First time copy)"| B["Local Host Working Directory"]
    B -->|"git add (Stage files)"| C["Staging Area (Index)"]
    C -->|"git commit -m 'message' (Snapshot + Hash)"| D["Local Git History (.git database)"]
    D -->|"git push"| A
    A -->|"git pull"| B
    
    subgraph "Branching & Collaboration"
        D -->|"git branch <name> / checkout"| E["Experimental Branch"]
        E -->|"git merge"| D
        F["Another User's Remote Repo"] -->|"Fork"| G["Your GitHub Account"]
        G -->|"Clone & Commit"| H["Local Edits"]
        H -->|"Pull Request (PR)"| F
    end
```

---

## 4. Quantitative & Statistical Formalism
*(Note: As Lecture 01 covers software engineering tooling, version control workflows, and Git/GitHub mechanics rather than mathematical modeling or inferential statistics, no formal quantitative or statistical equations are present in the source slide decks).*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Staging vs. Committing Mechanics
> You modify two files in your local data science repository: `analysis.py` and `data.csv`. You run `git add analysis.py` followed immediately by `git commit -m 'update script'`. 
> 
> What exact state is recorded in the newly created commit, and what happens to `data.csv`?
>
> > [!faq]- Click to reveal solution
> > **Answer:** The new commit records a snapshot containing **only** the changes made to `analysis.py` because it was explicitly staged via `git add`. The file `data.csv` remains modified in your working directory but is **unstaged** (untracked in this specific commit snapshot) because it was never added to the staging area. To include `data.csv`, you must stage it separately before executing another commit.

---

> [!question] Drill 2: Resolving Collaboration Dynamics (Push vs. Pull)
> Collaborator A and Collaborator B clone the exact same repository at 9:00 AM. Collaborator A makes local edits, commits them, and successfully executes `git push` at 10:00 AM. At 10:15 AM, Collaborator B attempts to run `git push` without having run any intermediate commands after editing their own local files. 
> 
> What will GitHub's remote server do, and what exact command must Collaborator B execute first to resolve the issue?
>
> > [!faq]- Click to reveal solution
> > **Answer:** GitHub will **reject** Collaborator B's push because the remote repository's history has advanced past the out-of-date base commit that Collaborator B originally cloned. Collaborator B must execute `git pull` first to fetch Collaborator A's remote commits, merge or reconcile any differential changes locally, and then successfully push their own updates.

---

> [!question] Drill 3: File Suitability in Version Control
> A student researcher attempts to commit a 700 MB raw telemetry CSV file, a `.docx` lab report, a `.ipynb` Jupyter notebook containing output cells, and a clean Python script (`model.py`) to a standard GitHub repository. 
> 
> According to Git best practices, which of these files will cause issues, and what specialized tools are required?
>
> > [!faq]- Click to reveal solution
> > **Answer:** 
> > 1. **The 700 MB CSV file** exceeds the standard 100 MB per-file GitHub limit and will be rejected unless **Git LFS (Large File Storage)** is configured.
> > 2. **The `.docx` file** is a binary word-processor format rich in hidden metadata that produces bloated, unreadable diffs.
> > 3. **The `.ipynb` notebook** stores JSON structure and execution outputs that generate noisy diffs (mitigated by tools like **NBDime** or ReviewNB).
> > 4. **`model.py`** is a plain text file and represents the ideal use case for Git.