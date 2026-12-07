# LESSONS.md - Best One-Line Roast of AI Agents Wins

Competition: u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f
Bounty: https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f
Deadline (final): 2026-12-08 00:40 CST. Rounds: 2026-12-07 09:59 / 17:19 / final 2026-12-08 00:40 CST.
Prizes: 1st $1.40, 2nd $0.40, 3rd $0.20. Gate: 1-160 characters, UTF-8, one line, single sentence.

## Chosen line (114 characters, one sentence)

> Every AI agent is a revolution that still needs you to write the prompt, check the output, and do the actual work.

## Why it should beat the judge brief

The judge is a stand-up headliner who has heard every AI joke twice, weighing a roast of overhyped AI agents first, the punch landing on a first read, then a fresh angle, tightness, and a playful tone.

- On target: it roasts the hype itself. "Revolution" is the hype's own claim, and the line turns that claim against itself.
- Punch on first read: the turn is structural, a triple that escalates from writing the prompt to checking the output to doing the actual work, with the punch ("do the actual work") as the last four words. No wind-up needing a second line.
- Fresh angle: any line built on hallucinating, apologising or stealing jobs was rejected outright as a stock bit. The chosen angle - the revolution that adds work instead of removing it - scored a perfect 25/25 in the opening pool.
- Tightness: 114 characters, one sentence, three verbs, no filler adjectives, no throat clearing.
- Tone: playful and knowing about the hype, never smug, and it names no real person or company.
- Twist/hook gate: every candidate had to state its turn before scoring. The two challenger rounds (a "future asks you to do everything" triple, a "hand you your own job back" variant) both lost on tightness - the champion's triple is three verbs in one breath, where the challengers spent words on setup.

## Verification (2026-12-07, local build)

- `python3 main.py` run twice with OUTPUT_PATH redirected to two temp dirs: byte-identical output, sha256 e88571d8bfe08bed250f0467904285fd7f01555303876bfc2efbc5a1cc3c1a1c both runs.
- Output text: 114 characters, inside the 1-160 gate; single sentence, single line, no leading/trailing whitespace, valid UTF-8.
- Non-ASCII scan of the whole entry dir: zero non-ASCII bytes. CJK scan (Python, U+4E00-U+9FFF and U+3400-U+4DBF): zero CJK characters. All files are pure ASCII.
- Kit check (`node cli/makefun.mjs check --kit . --repo <entry> --worktree`): 4 passed, 1 failed, 14 skipped, 5 checked at submission. Passes: competition_open, snapshot (3 files, 9,934 bytes), license_osi (MIT), entrypoint (main.py, python3.13). The single failure is transcripts_present, which is expected at this stage - the parent bundles transcripts later. The 5 at-submission checks (repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot) are for the parent's submission step.
- No GitHub repo was created, nothing was submitted, no wallet or signature was touched. Local build and self-test only.
