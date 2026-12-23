# Git branching, conflict resolution, pull requests and releases

## Branch model

- `main`: reviewed, releasable code only.
- `feature/<short-scope>`: one task or cohesive feature, branched from `main`.
- `fix/<short-scope>`: isolated bug fixes.
- `docs/<short-scope>`: documentation-only work.

## Standard workflow

```bash
git switch main
git pull --ff-only origin main
git switch -c feature/ten-software-engineering-track
# make one logical change at a time
git add .
git commit -m "feat(api): add modular resume analysis service"
git push -u origin feature/ten-software-engineering-track
```

Open a pull request from the feature branch into `main`. Include purpose, implementation notes, test output, screenshots, migration notes, and known limitations. Do not commit `.env`, uploaded resumes, generated reports, build folders, or executables.

## Reproducible merge-conflict exercise

Create two temporary branches from the same base and edit the same line in `docs/conflict-lab.txt` differently. Commit both edits, merge one branch into the other, and resolve the `<<<<<<<`, `=======`, and `>>>>>>>` markers by choosing the intended combined result. Run tests, stage the resolved file, and finish with a merge commit. Never resolve conflicts by blindly accepting all incoming or current changes.

```bash
git switch main
git switch -c lab/conflict-a
printf "Review policy: human review required.\n" > docs/conflict-lab.txt
git add docs/conflict-lab.txt && git commit -m "test(git): first conflict change"
git switch main
git switch -c lab/conflict-b
printf "Review policy: evidence must be documented.\n" > docs/conflict-lab.txt
git add docs/conflict-lab.txt && git commit -m "test(git): second conflict change"
git merge lab/conflict-a
# resolve docs/conflict-lab.txt, then:
git add docs/conflict-lab.txt
git commit -m "chore(git): resolve documented merge conflict"
```

Clean up the lab branches after recording the exercise: `git branch -d lab/conflict-a lab/conflict-b`.

## Pull request checklist

- [ ] The PR has one clear purpose and a descriptive title.
- [ ] No secrets, personal resume files, generated binaries, or local database files are included.
- [ ] Validation is performed at the request boundary; errors are understandable.
- [ ] Automated tests pass locally and in GitHub Actions.
- [ ] API contract and UML docs are updated when behavior changes.
- [ ] Screenshots show the real running client, not a mockup.
- [ ] Human-review / non-automated hiring disclaimer remains visible.
- [ ] Reviewer questions are resolved before merge.

## Semantic versioning

Use `MAJOR.MINOR.PATCH`:

- `1.0.0`: first stable contract release.
- `1.1.0`: backward-compatible endpoint or feature addition.
- `1.1.1`: backward-compatible bug fix.
- `2.0.0`: incompatible API or data contract change.

Example release after tests and PR merge:

```bash
git switch main
git pull --ff-only origin main
git tag -a v1.0.0 -m "Resume Analyzer API 1.0.0"
git push origin v1.0.0
```

Do not tag a release before its target commit has passed CI and review.
