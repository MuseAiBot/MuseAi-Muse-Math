# Contributing to Muse Math

Thanks for helping keep every number in its job.

## Ground rules

- **Preserve every number.** A contribution must never fix a mismatch by
  deleting, rounding away, or quietly changing a given number. If numbers do
  not multiply straight, assign each number a job: candidates checked,
  action cap, interval checkpoint, batch count, batch size, pacing rate, or
  surplus held/skipped/carried.
- **State the surplus out loud.** Any example or feature that produces
  surplus candidates must say whether the surplus is held, skipped, or
  carried. Surplus never silently becomes extra actions past the cap.
- **No credentials or personal data.** Do not commit tokens, passwords,
  private account names, or personal information in code, docs, examples,
  or images.
- **Plain words.** Explain the arithmetic so a first-time reader can check
  it by hand. Show the reconciliation, not just the answer.

## Making a change

1. Fork the repository and create a branch for your change.
2. Keep `muse_math.py` dependency-free (Python standard library only) and
   keep the page self-contained (`index.html`, `style.css`, `app.js`, no
   external CDN assets).
3. If you change the arithmetic, update all three places that state it:
   `muse_math.py`, `app.js`, and the README worked example. They must agree.
4. Add or update tests in `test_muse_math.py` for any arithmetic change,
   and run them:

   ```bash
   python3 -m pytest test_muse_math.py
   ```

5. Open `index.html` locally and confirm the grid still shows the default
   plan: 25 batches of 5 = 125 cells, 100 lit, 25 dim, checkpoints at
   50 and 100, 100 pacing minutes.
6. Add a line to `CHANGELOG.md` under `[Unreleased]`.
7. Open a pull request describing which number got which job and how you
   verified the counts.

## Reporting problems

- Arithmetic or documentation errors: open an issue with the numbers, the
  job you assigned each one, and the result you expected.
- Security issues: see [SECURITY.md](SECURITY.md). Do not open a public
  issue for a security report.
