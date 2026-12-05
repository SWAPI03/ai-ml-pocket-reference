from common import E

C = 'git'
CARDS = [
# ---------- Mental model and setup ----------
E(C, "How Git works: the four places your code lives",
  "Desk, box, shelf, warehouse: the picture that makes every git command make sense.",
  k="git basics working directory staging area index repository remote head mental model snapshot",
  w="Git saves your project as a chain of snapshots called commits. Your changes move between four places: the working directory (the files you edit), the staging area (changes chosen for the next commit), the local repository (your commit history, kept in the hidden .git folder) and the remote (a shared copy, usually on GitHub).",
  an="Think of packing parcels. Your desk is the working directory, where you make things. The open box is the staging area: you choose what goes in. Sealing and labelling the box is a commit, and it goes onto your shelf (the local repository) in order. The warehouse the whole team uses is the remote. HEAD is a 'you are here' marker on your shelf.",
  h="Every command either moves changes between these places or reads one of them. add moves desk to box, commit moves box to shelf, push moves shelf to warehouse; fetch and pull bring things back. Once you can say which places a command touches, you can predict what it will do.",
  u="Every git question at work or in an interview becomes easier once you can point to these four places.",
  d='gitmap',
  x=r'''
edit model.py            -> changed on your desk     (working directory)
git add model.py         -> packed in the box        (staging area)
git commit -m "..."      -> sealed, on your shelf    (local repository)
git push                 -> sent to the warehouse    (remote, e.g. GitHub)
''',
  m="Desk, box, shelf, warehouse: add, commit, push.",
  q="What is the staging area for?",
  a="It lets you choose exactly what goes into the next commit. You might change five files but commit only the two that belong to one fix, which keeps history clean and easy to review or undo."),

E(C, "git config",
  "Tell git who you are and set your defaults, once per machine.",
  k="config user.name user.email global default branch editor alias setup",
  w="Sets git options. --global applies to every repository for your user account; without it, the setting applies only to the current repository.",
  an="Writing your name and return address on your parcel labels once, so every box you seal shows who sent it.",
  u="The first thing you do on a new laptop, or setting a work email for one company repository.",
  x=r'''
git config --global user.name "Asha Verma"
git config --global user.email "asha@example.com"
git config --global init.defaultBranch main
git config --global core.editor "code --wait"
git config --global alias.lg "log --oneline --graph --all"   # now 'git lg' works
git config --list                                           # see all settings
git config user.email "asha@company.com"                    # this repository only
''',
  m="config = your label template.",
  q="Your commits on GitHub don't show your profile. Why?",
  a="The email in user.email doesn't match any email on your GitHub account. Set the right email, or add that email to GitHub.",
  p="Each commit stores the name and email set at the time; changing config later doesn't change old commits."),

E(C, "git init",
  "Turn an ordinary folder into a git repository.",
  k="init new repository .git create start project",
  w="Creates the hidden .git folder that will hold all history and settings. Nothing is tracked until you add and commit files.",
  an="Putting up an empty shelf in your room. It's ready, but there's nothing on it yet.",
  u="Starting a new project on your laptop before pushing it to GitHub.",
  x=r'''
mkdir churn-model && cd churn-model
git init
# Initialized empty Git repository in .../churn-model/.git/
git status
# On branch main
# No commits yet
# nothing to commit (create/copy files and use "git add" to track)
''',
  m="init = put up the shelf.",
  q="What happens if you delete the .git folder?",
  a="The project becomes a plain folder: all history, branches and settings are gone. Your current files stay, but past commits are lost unless they exist on a remote.",
  p="Don't run git init inside a folder that's already part of a repository; nested repositories cause confusing behaviour."),

E(C, "git clone",
  "Download a full copy of a remote repository, history included.",
  k="clone copy download repository https ssh depth origin",
  w="Copies a remote repository into a new folder, names that remote 'origin', and checks out its default branch.",
  an="Getting your own complete copy of the warehouse shelf, every box included, delivered to your room.",
  u="Joining a project at work, or starting a contribution to an open-source project.",
  x=r'''
git clone https://github.com/acme/fraud-model.git
cd fraud-model
git remote -v
# origin  https://github.com/acme/fraud-model.git (fetch)
# origin  https://github.com/acme/fraud-model.git (push)
git clone --depth 1 https://github.com/acme/huge-repo.git   # latest snapshot only, much faster
''',
  m="clone = copy the whole shelf.",
  q="What's the difference between a fork and a clone?",
  a="A fork is a GitHub feature: a copy of someone else's repository under your GitHub account. A clone is a copy on your own machine. For open source you usually fork first, then clone your fork."),

# ---------- Saving snapshots ----------
E(C, "git status",
  "See what has changed, what's staged, and which branch you're on.",
  k="status changes staged unstaged untracked modified branch short",
  w="Shows the current branch, files staged for the next commit, files changed but not staged, and untracked (new) files.",
  an="Looking at your desk and your open box: what's been changed, what's already packed, and what's brand new.",
  u="Run it before every add and every commit. It's the command you'll type most.",
  x=r'''
git status
# On branch feature/smote
# Changes to be committed:
#   modified:   train.py            <- staged (in the box)
# Changes not staged for commit:
#   modified:   features.py         <- edited, not staged
# Untracked files:
#   notebooks/eda.ipynb             <- new, git isn't tracking it yet

git status -s
# M  train.py        (M in the 1st column = staged)
#  M features.py     (M in the 2nd column = not staged)
# ?? notebooks/eda.ipynb
''',
  m="status = look before you leap.",
  q="What's an untracked file?",
  a="A file in your folder that git has never been told to track. It's left out of commits until you git add it, or you can list it in .gitignore to hide it permanently."),

E(C, "git add",
  "Choose which changes go into the next commit.",
  k="add stage staging index -p patch -A all",
  w="Copies the current content of files into the staging area. Edits you make afterwards aren't included unless you add again.",
  an="Putting items into the parcel box. Only what's in the box gets sealed.",
  u="You fixed a bug in features.py and also tweaked a notebook. Add only features.py, so the commit is just the bug fix.",
  x=r'''
git add features.py        # one file
git add src/               # a whole folder
git add -A                 # everything: new, changed and deleted files
git add -p train.py        # go chunk by chunk, answering y or n for each
git status -s
# M  features.py           <- now staged
''',
  m="add = pack the box.",
  q="You run git add file.py, edit file.py again, then commit. What gets committed?",
  a="The version from the moment you ran git add. The later edits are still unstaged; run git add again to include them.",
  p="git add -A can stage huge data files or a .env with secrets; set up .gitignore before your first add."),

E(C, "git commit",
  "Save a snapshot of the staged changes, with a message.",
  k="commit message snapshot -m -am hash save point",
  w="Creates a commit: a permanent snapshot of the staging area, with a message, author, time and a link to the previous commit. Each commit gets a unique id (hash) such as 3f9c2ab.",
  an="Sealing the box, labelling it and putting it on the shelf. It's a save point in a video game: you can always come back to it.",
  u="Each time you finish one logical change, such as 'Add SMOTE to the training pipeline'.",
  x=r'''
git commit -m "Add SMOTE oversampling to training"
# [feature/smote 3f9c2ab] Add SMOTE oversampling to training
#  1 file changed, 12 insertions(+), 2 deletions(-)

git commit -am "Fix typo in README"   # add + commit, tracked files only
git commit                            # opens your editor for a longer message
''',
  m="commit = seal, label, shelve.",
  q="What makes a good commit message?",
  a="A short summary in the imperative under about 50 characters ('Fix leakage in time split'), then optionally a blank line and a body explaining why. One logical change per commit makes review and undo easy.",
  p="git commit -am skips brand-new files; git add them first."),

E(C, "git diff",
  "See exactly what changed, line by line.",
  k="diff changes compare staged branches commits lines",
  w="Shows line-by-line differences. By default it compares the working directory with the staging area; --staged compares the staging area with the last commit; you can also compare any two commits or branches.",
  an="Comparing your desk with what's in the box, or two boxes on the shelf, item by item.",
  u="Checking what you're about to commit, or what a branch would change before you merge it.",
  x=r'''
git diff                          # edited but not yet staged
git diff --staged                 # staged: what the next commit will contain
git diff main..feature/smote      # everything the branch changes compared with main
git diff HEAD~1 -- train.py       # this file now vs one commit ago
# -test_size = 0.2                 <- line removed
# +test_size = 0.15                <- line added
''',
  m="diff = spot the difference.",
  q="git status shows a modified file, but git diff shows nothing. Why?",
  a="The change is already staged. Plain git diff compares the working directory with the staging area; use git diff --staged to see staged changes."),

E(C, "git log",
  "Browse the history of commits.",
  k="log history oneline graph author since grep -S search pickaxe",
  w="Lists commits from newest to oldest with their hash, author, date and message. Options filter and reshape the output.",
  an="Reading the labels on the boxes on your shelf, newest first.",
  u="Finding when a feature arrived, who changed the training script, or what's on a branch.",
  x=r'''
git log --oneline --graph --all -10
# * 3f9c2ab (HEAD -> feature/smote) Add SMOTE oversampling
# * a1b2c3d (origin/main, main) Time-based split
# * 9e8f7a6 Initial pipeline

git log --author="Asha" --since="2 weeks ago"
git log --grep="leak"          # commits whose message mentions 'leak'
git log -S "test_size"         # commits that added or removed this text
git log -p -- train.py         # every change ever made to one file
''',
  m="log = read the shelf labels.",
  q="How would you find the commit that introduced a particular line of code?",
  a="git log -S \"that code\" finds commits that added or removed it; git blame shows the last commit to touch each line; git bisect finds which commit introduced a bug when you don't know which code is responsible."),

E(C, "git show",
  "Inspect one commit: its message and exactly what it changed.",
  k="show commit details old version file at commit stat",
  w="Displays a commit's details and its diff. It can also print any file as it was in any commit.",
  an="Taking one box off the shelf and opening it.",
  u="Reviewing what a teammate's commit really did, or recovering an old version of a file.",
  x=r'''
git show 3f9c2ab                          # message + full diff
git show HEAD~2 --stat                    # files changed two commits ago
git show main:config/params.yaml          # the file as it is on main
git show a1b2c3d:train.py > old_train.py  # save an old version to a new file
''',
  m="show = open one box."),

E(C, ".gitignore",
  "List the files git should never track: data, secrets, environments, outputs.",
  k="gitignore ignore untracked env secrets data venv pycache rm --cached",
  w="A text file of patterns. Matching files are ignored by git status and git add. It only affects untracked files; anything already committed stays tracked.",
  an="A 'do not pack' list taped to the box: git won't put those items in, however hard you grab.",
  u="Every ML repository: keep out data/, .venv/, __pycache__/, model weights, .env files with API keys, and notebook checkpoints.",
  x=r'''
# .gitignore
.venv/
__pycache__/
*.pyc
.env
data/
models/*.keras
.ipynb_checkpoints/
mlruns/

# committed something by mistake? stop tracking it, keep the file:
git rm --cached .env
git commit -m "Stop tracking .env"
''',
  m="gitignore = the do-not-pack list.",
  q="You committed an API key last week. Does adding it to .gitignore fix the problem?",
  a="No. The key is still in history and on the remote. Revoke and rotate the key immediately, then remove it from history (git filter-repo or BFG) if you need to. .gitignore only stops future tracking.",
  p="Rotating a leaked key matters more than rewriting history: assume anything pushed has been seen."),

E(C, "git rm and git mv",
  "Delete or rename files so git records the change properly.",
  k="rm mv remove rename move delete cached untrack",
  w="git rm deletes a file and stages the deletion; git rm --cached stops tracking a file but keeps it on disk. git mv renames or moves a file and stages the change.",
  an="Crossing an item off the packing list (rm), or relabelling it (mv), so the next sealed box reflects the change.",
  u="Renaming utils.py to features.py, or untracking a large file you committed by mistake.",
  x=r'''
git mv utils.py src/features.py
git rm old_experiment.py
git rm --cached data/big.csv     # untrack, keep the file on disk
git status -s
# R  utils.py -> src/features.py
# D  old_experiment.py
# D  data/big.csv
''',
  m="rm = remove from git, mv = rename in git."),

# ---------- Branching and merging ----------
E(C, "git branch",
  "Create, list, rename and delete branches.",
  k="branch create list delete rename -d -D -a pointer",
  w="A branch is a movable pointer to a commit. git branch lists, creates, renames or deletes these pointers. Creating one is instant; no files are copied.",
  an="A sticky note on the shelf saying 'the SMOTE experiment continues from here'. Each new commit moves the note forward. Several notes let you run parallel storylines, like save slots in a game.",
  u="Trying a risky change, such as a new model, without breaking main.",
  x=r'''
git branch                        # local branches; * marks the current one
git branch -a                     # include remote branches
git branch feature/rerank         # create (but don't switch)
git branch -m old-name new-name   # rename
git branch -d feature/rerank      # delete, only if already merged
git branch -D feature/rerank      # force delete, even if not merged
''',
  m="branch = a sticky note on a commit.",
  q="Why are branches cheap in git?",
  a="A branch is just a small reference holding a commit hash. Creating one copies no files, so you can make as many as you like."),

E(C, "git switch and git checkout",
  "Move to another branch, or create one and move to it.",
  k="switch checkout change branch -c -b detached head",
  w="Updates your files to the branch's latest commit and moves HEAD there. git checkout is the older command that does this and several other jobs; git switch only switches branches, which is clearer.",
  an="Walking over to a different save slot and loading it: your desk now shows that storyline's files.",
  u="Starting a feature from main, or jumping to a teammate's branch to review it.",
  x=r'''
git switch main
git switch -c feature/smote             # create and switch
git switch -c fix/bug origin/fix/bug    # local branch that tracks a remote one
git switch -                            # back to the previous branch
# older equivalents:
git checkout main
git checkout -b feature/smote
''',
  m="switch = load another save slot.",
  q="What is a detached HEAD?",
  a="HEAD points straight at a commit instead of a branch, for example after git checkout 3f9c2ab. You can look around and even commit, but those commits belong to no branch; run git switch -c new-name before leaving or they're easy to lose.",
  p="Git refuses to switch if your uncommitted changes would be overwritten. Commit or stash them first."),

E(C, "git merge",
  "Bring another branch's work into the current branch.",
  k="merge fast-forward merge commit three-way no-ff combine",
  w="Brings the commits from another branch into the current one. If the current branch hasn't moved since they split, git just slides its pointer forward (fast-forward). If both moved, git creates a merge commit with two parents.",
  an="Two storylines join into one. If only one side moved on, you simply move the sticky note forward. If both moved, you add a box labelled 'joined these two lines'.",
  u="Finishing a feature: switch to main and merge the feature branch.",
  x=r'''
git switch main
git merge feature/smote
# Updating a1b2c3d..3f9c2ab
# Fast-forward                      <- main hadn't moved
git merge --no-ff feature/smote     # always record a merge commit
# when both branches moved:
# Merge made by the 'ort' strategy. <- a new merge commit
''',
  m="merge = join two storylines.",
  q="Fast-forward merge vs merge commit?",
  a="A fast-forward happens when the target branch has no new commits: git moves its pointer and history stays a straight line. When both branches have new commits, git creates a merge commit with two parents to join them."),

E(C, "Merge conflicts",
  "What to do when two branches changed the same lines.",
  k="merge conflict resolve markers abort conflict markers both changed",
  w="A conflict happens when git can't decide automatically which change to keep. It pauses and marks the competing versions inside the file.",
  an="Two people edited the same sentence in a shared document. Someone has to read both versions and write the final one.",
  u="You and a teammate both changed the test_size line in the same config file.",
  x=r'''
git merge feature/split
# CONFLICT (content): Merge conflict in params.yaml
# params.yaml now contains:
<<<<<<< HEAD
test_size: 0.2
=======
test_size: 0.15
>>>>>>> feature/split
# 1. edit the file to the correct final version, delete the three marker lines
# 2. git add params.yaml
# 3. git commit                 (or git merge --continue)
git merge --abort               # give up and return to before the merge
''',
  m="Read both, keep the truth, delete the markers, add, commit.",
  q="How do you resolve a merge conflict?",
  a="Open each conflicted file, decide the correct final content (often a mix of both sides), remove the <<<<<<<, ======= and >>>>>>> markers, run the tests, then git add the files and commit. If it gets messy, git merge --abort restores the state before the merge."),

E(C, "git rebase",
  "Replay your commits on top of another branch for a straight history.",
  k="rebase onto linear history upstream main continue abort replay",
  w="Takes the commits on your branch that aren't on the target and re-applies them one by one on top of the target's latest commit. The replayed commits get new hashes.",
  an="Re-recording your part of the story as if you'd started after the latest chapter was written, instead of tying the two stories together with a knot.",
  u="Your feature branch is behind main. Rebase it onto main before opening a pull request, so it applies cleanly.",
  x=r'''
# before:  main:     A - B - C
#          feature:      \- X - Y
git switch feature/rerank
git fetch origin
git rebase origin/main
# after:   main:     A - B - C
#          feature:          \- X' - Y'   (same changes, new hashes)
# on a conflict: fix the files, git add, git rebase --continue   (or --abort)
''',
  m="rebase = replay my commits on top of the latest.",
  q="Merge or rebase?",
  a="Both integrate changes. Merge keeps the real history and adds a merge commit. Rebase rewrites your commits onto the new base for a straight line. Rebase your own unshared branches; don't rebase commits other people have already pulled.",
  p="The golden rule: never rebase a shared branch like main that others build on."),

# ---------- Sharing with remotes ----------
E(C, "git remote",
  "Manage the named addresses of other copies of the repository.",
  k="remote origin upstream add -v set-url remove",
  w="A remote is a short name for another copy's URL. 'origin' is the default name for where you cloned from; 'upstream' is the usual name for the original project when you work on a fork.",
  an="Your address book of warehouses: 'origin' is your own warehouse, 'upstream' is the main company warehouse.",
  u="Connecting a new local project to GitHub, or adding the original repository when you work on a fork.",
  x=r'''
git remote -v
git remote add origin https://github.com/asha/churn-model.git
git remote add upstream https://github.com/acme/churn-model.git
git remote set-url origin git@github.com:asha/churn-model.git   # switch to SSH
git remote remove upstream
''',
  m="remote = the warehouse address book."),

E(C, "git fetch",
  "Download new commits from the remote without touching your work.",
  k="fetch download remote tracking origin/main prune update",
  w="Updates your remote-tracking branches (such as origin/main) with the remote's latest commits. Your own branches and files don't change.",
  an="Checking the warehouse to see which new boxes have arrived and noting them down, without bringing anything to your desk.",
  u="Seeing what teammates pushed before deciding whether to merge or rebase.",
  x=r'''
git fetch origin
#    a1b2c3d..7d4e5f6  main -> origin/main
git log --oneline main..origin/main    # commits on the remote you don't have yet
git fetch --prune                      # forget branches deleted on GitHub
''',
  m="fetch = check the mailbox, don't open the letters.",
  q="git fetch vs git pull?",
  a="fetch only downloads new commits into remote-tracking branches; your branch and files stay the same. pull is fetch plus integrate (merge, or rebase with --rebase) into your current branch, so your files change."),

E(C, "git pull",
  "Fetch remote changes and integrate them into your current branch.",
  k="pull fetch merge rebase update latest",
  w="Runs git fetch, then merges the remote branch into your current branch (or rebases onto it with --rebase).",
  an="Bringing the new letters inside and opening them: fetch plus merge.",
  u="Starting your day by getting the latest main before creating a branch.",
  x=r'''
git switch main
git pull                                 # fetch + merge
git pull --rebase                        # fetch + rebase your local commits on top
git config --global pull.rebase true     # make --rebase the default
# Updating a1b2c3d..7d4e5f6
# Fast-forward
#  train.py | 8 +++++---
''',
  m="pull = fetch + merge.",
  p="Commit or stash local changes before pulling, so a conflict doesn't get mixed up with half-finished work."),

E(C, "git push",
  "Upload your commits to the remote.",
  k="push upload -u set upstream force-with-lease delete branch rejected",
  w="Sends your local commits to a branch on the remote. -u links your local branch to the remote one, so afterwards a plain git push works.",
  an="Shipping your sealed boxes to the warehouse so the whole team can see them.",
  u="Sharing your feature branch so you can open a pull request.",
  x=r'''
git push -u origin feature/smote       # first push of a new branch
git push                               # every push after that
#  ! [rejected]   main -> main (fetch first)   <- someone pushed before you
git pull --rebase && git push          # integrate their work, then push
git push --force-with-lease            # after rebasing YOUR OWN branch
git push origin --delete feature/smote # delete the branch on GitHub
''',
  m="push = ship the boxes.",
  q="Your push is rejected with 'fetch first'. What happened, and what do you do?",
  a="The remote has commits you don't have. Pull (fetch plus merge or rebase), fix any conflicts, run the tests, then push again. Never force-push over other people's work.",
  p="Use --force-with-lease rather than --force: it refuses to overwrite remote commits you haven't seen."),

E(C, "Fork and pull request workflow",
  "How you contribute to repositories you don't own.",
  k="fork pull request pr upstream origin open source gh pr create review sync",
  w="Fork the repository on GitHub, clone your fork, add the original as 'upstream', work on a branch, push it to your fork, and open a pull request asking the maintainers to merge it.",
  an="You can't put boxes in the company warehouse yourself, so you build the change in your own copy and send the company a request to take it.",
  u="Open-source contributions, and most company workflows (with branches instead of forks).",
  x=r'''
git clone https://github.com/<you>/<repo>.git && cd <repo>
git remote add upstream https://github.com/<org>/<repo>.git
git fetch upstream
git switch -c fix/windows-crash upstream/main
# ...change code, add a test...
git commit -am "Fix crash on Windows restart"
git push -u origin fix/windows-crash
gh pr create --fill                       # or open the PR on GitHub
# review asks for changes: commit and push again; the PR updates itself
git fetch upstream && git rebase upstream/main && git push --force-with-lease
''',
  m="Fork, branch, push, pull request, iterate.",
  q="How do you keep your fork up to date with the original repository?",
  a="Add the original as upstream, run git fetch upstream, then merge or rebase upstream/main into your branch and push to your fork. GitHub's 'Sync fork' button does the same for main."),

# ---------- Undoing mistakes ----------
E(C, "Which undo command do I need?",
  "Pick the right undo by asking where the change is now, and whether it's been pushed.",
  k="undo which command decision guide discard unstage uncommit revert reset restore cheat sheet",
  w="Git has several undo commands because 'undo' means different things depending on where the change is: on your desk, in the box, on your shelf, or already in the warehouse.",
  an="Before fixing a parcel mistake, ask where the parcel is: still on your desk, packed in the box, sealed on your shelf, or already shipped.",
  x=r'''
Situation                                      Command
Discard edits to a file (not staged)           git restore file
Unstage a file, keep the edits                 git restore --staged file
Fix the last commit (not pushed)               git commit --amend
Undo last commit, keep changes (not pushed)    git reset --soft HEAD~1
Throw away local commits (not pushed)          git reset --hard <hash>
Undo a commit that's already pushed            git revert <hash>
Put work aside for a while                     git stash
Recover after a bad reset or rebase            git reflog, then git reset --hard <hash>
Delete untracked junk files                    git clean -n, then git clean -fd
''',
  m="Not pushed: amend or reset. Pushed: revert.",
  q="A teammate force-pushed and your commits vanished from main. What can you do?",
  a="If you had those commits locally, they still exist in your branches or reflog. Find them with git reflog, put them on a branch, and push them back through a pull request. Then turn on branch protection so main can't be force-pushed."),

E(C, "git restore",
  "Throw away local edits to a file, or unstage it.",
  k="restore discard unstage staged source checkout reset head",
  w="git restore file replaces the file in your working directory with the staged version, discarding your edits. git restore --staged file unstages it but keeps your edits.",
  an="Putting an item back exactly as it was (discard), or taking it out of the box without throwing it away (unstage).",
  u="You experimented in train.py and want the clean version back, or you staged a file by mistake.",
  x=r'''
git restore train.py                  # discard unstaged edits (gone for good)
git restore --staged train.py         # unstage, keep the edits
git restore --source=HEAD~2 train.py  # the file as it was two commits ago
# older equivalents: git checkout -- train.py   and   git reset HEAD train.py
''',
  m="restore = put it back (from the box or from the shelf).",
  p="git restore file permanently discards uncommitted edits. There's no undo for work that was never committed or stashed."),

E(C, "git reset",
  "Move your branch back to an earlier commit, with three levels of what happens to your changes.",
  k="reset soft mixed hard head~1 undo commit uncommit",
  w="Moves the current branch to another commit. --soft keeps the undone changes staged; --mixed (the default) keeps them as unstaged edits; --hard deletes them.",
  an="Moving the 'latest' sticky note back down the shelf. Soft: the skipped boxes are unpacked into your box. Mixed: they're spread on your desk. Hard: they go in the bin.",
  u="You committed too early and want to redo the last commit, or you want to wipe a failed local experiment.",
  x=r'''
# history: A - B - C (HEAD)
git reset --soft HEAD~1     # HEAD at B; C's changes are staged
git reset HEAD~1            # HEAD at B; C's changes are unstaged edits (--mixed)
git reset --hard HEAD~1     # HEAD at B; C's changes are deleted
git reset --hard origin/main   # make local main exactly match the remote
''',
  m="Soft = still packed, mixed = on your desk, hard = in the bin.",
  q="git reset --soft vs --mixed vs --hard?",
  a="All three move the branch back. --soft keeps the changes staged, --mixed keeps them as unstaged edits, --hard discards them. Only --hard loses work.",
  p="Don't reset commits you've already pushed to a shared branch; use git revert instead."),

E(C, "git revert",
  "Undo a commit safely by adding a new commit that reverses it.",
  k="revert undo pushed commit safe shared history inverse",
  w="Creates a new commit that applies the exact opposite of an earlier commit. History isn't rewritten, so it's safe on shared branches.",
  an="In an accounts ledger you never rub out an entry; you add a correcting entry. revert is that correction.",
  u="A merged change broke the production pipeline. Undo it on main without rewriting anyone's history.",
  x=r'''
git log --oneline
# 7d4e5f6 Switch to new tokenizer     <- this broke things
# a1b2c3d Time-based split
git revert 7d4e5f6
# [main 8e9f0a1] Revert "Switch to new tokenizer"
git push
git revert -m 1 <merge-hash>          # revert a merge commit, keeping parent 1
''',
  m="revert = add a correcting entry.",
  q="When would you use revert instead of reset?",
  a="When the commit is already pushed and others may have it. revert adds a new commit that undoes it and keeps history intact; reset rewrites history, which breaks teammates' copies."),

E(C, "git commit --amend",
  "Fix the last commit: its message, or files you forgot.",
  k="amend fix last commit message forgot file no-edit",
  w="Replaces the last commit with a new one built from the current staging area, optionally with a new message.",
  an="Reopening the box you just sealed, adding what you forgot, and resealing it with a corrected label.",
  u="You committed but forgot the test file, or made a typo in the message.",
  x=r'''
git commit -m "Add calibration step"
# forgot the test file:
git add tests/test_calibration.py
git commit --amend --no-edit                          # same message, test included
git commit --amend -m "Add isotonic calibration step"  # new message
''',
  m="amend = reopen the last box.",
  p="Amending creates a new hash. If you've already pushed, you'd need --force-with-lease, so amend mainly before pushing."),

E(C, "git stash",
  "Put unfinished work aside, get a clean desk, and bring it back later.",
  k="stash pop apply list drop push -u work in progress",
  w="Saves your uncommitted changes (staged and unstaged) on a stack and resets your files to the last commit.",
  an="Sweeping your half-finished work into a drawer so the desk is free for something urgent, then taking it back out.",
  u="You're halfway through a feature when an urgent bug comes in on main.",
  x=r'''
git stash push -m "half-done reranker"   # add -u to include new files
git switch main && git switch -c hotfix/null-check
# ...fix, commit, push...
git switch feature/rerank
git stash list
# stash@{0}: On feature/rerank: half-done reranker
git stash pop          # re-apply and remove it from the stash
git stash apply        # re-apply but keep a copy in the stash
git stash drop stash@{0}
''',
  m="stash = the drawer.",
  p="New untracked files aren't stashed unless you add -u."),

E(C, "git reflog",
  "Git's flight recorder: recover commits you thought you'd lost.",
  k="reflog recover lost commits undo reset hard rebase history of head",
  w="Records every position HEAD has been at (commits, switches, resets, rebases). Entries are kept for 30 to 90 days by default, so you can return to any of them.",
  an="CCTV footage of every move you made on the shelf. Even after a bad reset, you can rewind the tape and find the box.",
  u="You ran git reset --hard and lost commits, or a rebase went wrong.",
  x=r'''
git reset --hard HEAD~3        # oops
git reflog
# 9e8f7a6 HEAD@{0}: reset: moving to HEAD~3
# 3f9c2ab HEAD@{1}: commit: Add SMOTE oversampling     <- the lost work
git reset --hard 3f9c2ab       # back to where you were
git branch rescue 3f9c2ab      # or keep it safe on a new branch
''',
  m="reflog = rewind the CCTV.",
  q="You accidentally ran git reset --hard. Can you get the commits back?",
  a="Committed work, yes: git reflog shows where HEAD was before, and git reset --hard (or git branch) to that hash restores it. Changes that were never committed or stashed are gone."),

E(C, "git clean",
  "Delete untracked files and folders.",
  k="clean untracked delete -n -f -d -x dry run",
  w="Removes files git doesn't track. -n shows what would be deleted, -f deletes, -d includes folders, and -x also deletes ignored files.",
  an="Clearing everything off your desk that was never on the packing list.",
  u="Removing generated outputs and scratch files to get a truly clean folder.",
  x=r'''
git clean -n       # dry run: list what would be deleted
# Would remove outputs/
# Would remove scratch.py
git clean -fd      # delete untracked files and folders
git clean -fdx     # also delete ignored files (.venv, data/ ...)
''',
  m="clean = clear the desk (dry run first).",
  p="Always run -n first: -x also deletes ignored folders like data/ and .venv."),

# ---------- Investigating history ----------
E(C, "git blame",
  "See who last changed each line, and in which commit.",
  k="blame annotate who changed line author history why",
  w="Annotates every line of a file with the commit, author and date of its last change.",
  an="The tracked-changes view in a shared document: point at a sentence and see who wrote it and when.",
  u="Finding out why a threshold is 0.37, so you can read the commit message or ask the author.",
  x=r'''
git blame -L 40,42 src/evaluate.py
# a1b2c3d4 (Asha Verma 2026-10-02 14:31) THRESHOLD = 0.37   # review capacity
git show a1b2c3d4          # read the reasoning in the commit message
git blame -w file.py       # ignore whitespace-only changes
''',
  m="blame = who wrote this line, and why.",
  p="It shows the last change to each line, not the original author; reformatting commits can hide the real history."),

E(C, "git bisect",
  "Binary-search the history to find the commit that introduced a bug.",
  k="bisect binary search bug regression good bad run",
  w="You mark one commit as good and one as bad. Git checks out the commit halfway between; you test it and mark it good or bad; the range halves each time until git names the first bad commit.",
  an="Finding the day the milk went bad by checking the middle day first, then the middle of the remaining half, and so on.",
  u="Model accuracy dropped somewhere in the last 200 commits; bisect finds the cause in about 8 tests.",
  x=r'''
git bisect start
git bisect bad                  # the current commit is broken
git bisect good v1.2            # this release was fine
# git checks out a commit halfway; test it, then:
git bisect good                 # or: git bisect bad
# ...repeat until: 7d4e5f6 is the first bad commit
git bisect reset
# fully automatic: git bisect run pytest tests/test_accuracy.py
''',
  m="bisect = halve the suspects each time.",
  q="Roughly how many tests does git bisect need across 1,000 commits?",
  a="About 10, because each test halves the range and 2^10 = 1,024."),

E(C, "git tag",
  "Give a commit a permanent, readable name such as v1.0.",
  k="tag release version annotated lightweight push tags",
  w="A tag is a fixed label on one commit, usually a release. Annotated tags (-a) also store a message, author and date.",
  an="A permanent label on one box: 'v1.0, shipped to customers'. Unlike a branch's sticky note, it never moves.",
  u="Marking the exact code behind the model version running in production.",
  x=r'''
git tag -a v1.3.0 -m "Model v1.3: adds reranker"
git tag                        # list tags
git show v1.3.0
git push origin v1.3.0         # tags aren't pushed unless you ask
git switch --detach v1.2.0     # look at an old release
''',
  m="tag = a label that never moves.",
  q="Branch vs tag?",
  a="Both point at commits. A branch moves forward as you commit; a tag stays fixed on one commit, which is why it's used to mark releases."),

# ---------- Power tools ----------
E(C, "git cherry-pick",
  "Copy one specific commit from another branch onto the current one.",
  k="cherry-pick copy commit hotfix backport",
  w="Applies the changes from a chosen commit as a new commit on your current branch.",
  an="Taking a copy of one box from someone else's shelf, without bringing the whole shelf.",
  u="A bug fix landed on a feature branch, and the release branch needs just that fix today.",
  x=r'''
git switch release/1.3
git cherry-pick 4c5d6e7
# [release/1.3 b8a9c0d] Fix null check in preprocessing
# on a conflict: fix, git add, git cherry-pick --continue
''',
  m="cherry-pick = copy one box.",
  p="Cherry-picking many commits creates duplicates with different hashes; merge when you need a whole branch."),

E(C, "Interactive rebase (git rebase -i)",
  "Tidy your branch's commits before sharing: squash, reword, reorder, drop.",
  k="interactive rebase -i squash fixup reword drop clean history",
  w="git rebase -i opens a list of recent commits, oldest first, with an action for each: pick (keep), reword (change the message), squash (merge into the previous commit), fixup (squash and drop the message), drop (delete).",
  an="Before handing in a notebook, you tidy it: merge three rough drafts into one clean page and fix the headings.",
  u="Your branch has 'wip', 'fix typo' and 'fix again' commits; squash them into one clear commit before the pull request.",
  x=r'''
git rebase -i HEAD~4
# your editor opens with:
pick   1a2b3c4 Add reranker
fixup  5d6e7f8 wip
fixup  9a8b7c6 fix typo
reword 3c2d1e0 add tests
# save and close: four messy commits become two clean ones
git push --force-with-lease      # only on your own branch
''',
  m="rebase -i = tidy the notebook before handing it in.",
  p="Only rewrite commits that nobody else has pulled."),

E(C, "Git LFS",
  "Keep large files such as model weights out of normal git history.",
  k="lfs large file storage model weights binary gitattributes hugging face",
  w="Git LFS replaces large files in the repository with small pointer files and stores the real content on a separate server.",
  an="Instead of putting a heavy machine in every parcel, you put a claim ticket in the box and keep the machine in a storage unit.",
  u="Committing a 300 MB model file to a GitHub or Hugging Face repository.",
  x=r'''
git lfs install
git lfs track "*.keras" "*.onnx"        # writes rules to .gitattributes
git add .gitattributes model.keras
git commit -m "Add model weights via LFS"
git push
git lfs ls-files                         # files stored in LFS
''',
  m="LFS = a claim ticket for heavy files.",
  p="GitHub blocks normal files over 100 MB and limits LFS storage. For datasets and experiment versions, DVC is usually the better tool."),

# ---------- Putting it together ----------
E(C, "A day of git on a team",
  "The full loop you'll repeat every working day, in order.",
  k="workflow daily feature branch pull request routine team",
  w="Most teams use short-lived feature branches that join main through pull requests.",
  an="Morning: collect the mail (pull). Work at your own desk (branch). Pack and seal small boxes as you go (add, commit). Ship them for review (push, pull request). After approval they join the main shelf (merge).",
  u="Your first week at any software or ML job.",
  x=r'''
git switch main && git pull
git switch -c feature/drift-alerts
# ...edit code...
git status && git diff
git add -p && git commit -m "Add PSI drift alert"
git fetch origin && git rebase origin/main     # stay up to date
git push -u origin feature/drift-alerts
gh pr create --fill
# after review and merge:
git switch main && git pull && git branch -d feature/drift-alerts
''',
  m="Pull, branch, commit small, rebase, push, PR, merge, delete.",
  q="Walk me through your git workflow.",
  a="I pull the latest main, create a feature branch, commit small logical changes with clear messages, rebase on main to stay current, push and open a pull request, respond to review, and delete the branch after it's merged."),
]
