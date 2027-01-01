# CYB 410 Lab 7: add security checks to a project pipeline

50 points. Individual work. Due Monday, April 26, 2027, 11:59 PM Arizona time.
This is a short lab. Plan on no more than three hours, including reading.

## Background
A pipeline runs checks on every change, so nobody has to remember them. It also runs with access to the project, so a careless pipeline is itself a target. This small project keeps a list of web sites. Its one workflow, `.github/workflows/checks.yml`, checks very little and trusts too much. You will repair it, add checks, and show that they stop a bad change. Lectures 13 and 14 cover everything you need. Work only in your own copy.

## Setup
1. Create your own copy from the template repository. Set Visibility to Private, because GitHub starts with Public. Open your copy in Codespaces. The first start takes a few minutes. If asked whether you trust the folder, choose Trust Folder & Continue.
2. Run `make install`, then `make test`. All four tests pass.
3. Run `make scan` and `make audit`. Each one reports a problem that the pipeline never looks for. Both end with `Error 1`. That is normal here.
4. Make a branch for your work: `git switch -c harden`.

## Part 1: harden the workflow (16 points)
The workflow has four weaknesses, worth 4 points each. Three concern what the workflow trusts or may do. The fourth means that a failing check does not stop anything. Repair each one, and in `WRITEUP.md` give the original line, what could go wrong, and your repair.

To find the commit behind a version tag, ask GitHub:

    git ls-remote --tags https://github.com/actions/checkout v7 "v7^{}"

If one line ends in `^{}`, use the hash on that line. Keep the version in a comment, so that people can read it.

## Part 2: add the checks (14 points)
1. Make the pipeline run Bandit and pip-audit. Use the commands behind `make scan` and `make audit`, and install `bandit==1.9.4` and `pip-audit==2.10.1` in the workflow first. (4 points)
2. Repair the finding in `sites.py`, and add a test that fails on the old code. (4 points)
3. Move `idna` to a version that `make audit` accepts. (2 points)
4. Give the requirement a hash, and make the pipeline install it with `--require-hashes`. (4 points)

These commands print the hash. Put your version in place of `VERSION`:

    pip3 download --no-deps -d /tmp/pkg idna==VERSION
    pip3 hash /tmp/pkg/*

The requirement then looks like this, on one line: `idna==VERSION --hash=sha256:...`

## Part 3: show that it works (10 points)
1. Commit, push your branch, and open a pull request in your own repository. The run should pass. (3 points)
2. On the same branch, push one change that should be stopped, such as the old version of `idna` or the old line in `sites.py`. The run should fail. (4 points)
3. Undo that change and push again. The run should pass. Then merge. (3 points)

For each of the three runs, add a screenshot. Links to the runs are optional. For the failed run, copy the line of the log that says why.

## Part 4: explain (10 points)
In `WRITEUP.md`, in your own words (about 200 words):

1. The pull request page shows a green check mark. List three security problems that this pipeline would still miss, and name a role that should own each one. (6 points)
2. Your pinned action and your hashed package are exactly the ones you chose. What does that not tell you? (2 points)
3. Your check failed, but could someone still merge? Say what must change in the repository settings to make the check a gate. (2 points)

## Submit in Canvas
A zip of `checks.yml`, `sites.py`, `test_sites.py`, `requirements.txt`, your three screenshots and `WRITEUP.md`. The zip is what gets graded; a link to your repository is optional. If you used generative AI, name the tool and say how you used it. You must be able to explain everything you submit.
