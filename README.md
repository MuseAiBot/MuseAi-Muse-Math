![Muse Math hero: 25 batches of 5 candidates, 100 actions lit, 25 surplus held](images/hero.png)

![Muse Math batch map: every batch, the action cap, the surplus, and the 50 and 100 checkpoints](images/batch-map.png)

# Muse Math

Muse Math is Git-FED's batch-number method.

When numbers do not multiply straight, do not throw a number away and do not force the numbers to pretend they agree. Preserve every number by assigning each number a job.

A number can be:

- **Candidates checked** — how many items you look at in total.
- **Action cap** — the most actions you are allowed to take.
- **Interval checkpoint** — a point where you stop, count, and review.
- **Batch count** — how many batches you work through.
- **Batch size** — how many candidates are in each batch.
- **Pacing rate** — how fast actions are allowed to happen.
- **Surplus held, skipped, or carried** — candidates checked beyond the cap. They are not extra actions. They are held back, skipped, or carried to the next run.

That is the whole method: every number keeps its place because every number has a different job.

## The worked example: 2026-12-28

The order was an Instagram home-feed run with these numbers:

- **100** today
- **50** follower interval
- **25 batches of 5**
- **5 followed per 5 minutes**

Read straight, 25 batches of 5 looks like it should equal the 100. It does not. Muse Math reconciles it like this:

| Number | Its job | What it means |
| --- | --- | --- |
| 25 | Batch count | 25 batches are worked through |
| 5 | Batch size | 5 candidates are checked in each batch |
| 125 | Candidates checked | 25 x 5 = 125 candidates checked |
| 100 | Action cap | At most 100 new follows today |
| 25 | Surplus | 125 - 100 = 25 surplus candidates |
| 50 | Interval checkpoint | Stop and count at 50, then again at 100 |
| 5 per 5 minutes | Pacing rate | 1 follow per minute |

The reconciliation, in full:

- **25 x 5 = 125 candidates checked.**
- **Maximum 100 new follows.** The cap is 100, so actions stop at 100 even though 125 candidates were checked.
- **Surplus 25.** The extra 25 candidates are duplicates, already-followed accounts, or candidates held for tomorrow. They are not 25 extra follows.
- **Checkpoints at 50 and 100.** Every 50 actions, stop and count. That gives checkpoints at 50 and at 100.
- **Pacing: 5 followed per 5 minutes is 1 per minute.** At 1 per minute, 100 follows take **100 pacing minutes**.

State it plainly: **25 batches of 5 does not equal 100 actions.** 25 batches of 5 equals 125 candidates checked. The cap of 100 actions plus the surplus of 25 held candidates are what make all the numbers coexist:

```text
125 candidates checked = 100 actions taken + 25 surplus held
25 batches x 5         = 100 cap           + 25 surplus
```

No number was deleted. No number was bent. Each number got a job, and the numbers fit.

## The method in general

Given any set of batch numbers that do not multiply straight:

1. **Name every number.** Write down each number exactly as given.
2. **Assign each number a job.** Candidates checked, action cap, interval checkpoint, batch count, batch size, pacing rate, or surplus.
3. **Compute candidates checked.** Batch count x batch size.
4. **Apply the cap.** Actions allowed is the smaller of the cap and the candidates checked.
5. **Name the surplus.** Candidates checked minus actions allowed. Decide out loud whether the surplus is held, skipped, or carried to the next run. Never let surplus silently become extra actions.
6. **Mark the checkpoints.** Every interval of actions, stop and count. If the final total is not an exact multiple of the interval, the final total is also a closing checkpoint.
7. **Pace it.** Actions divided by the pacing rate gives the pacing time. The rate controls speed; it never raises the cap.

## Usage: muse_math.py

`muse_math.py` is a small, dependency-free Python planner that does this arithmetic for you.

Run it with no arguments to see the worked example above (cap 100, 25 batches of 5, checkpoint every 50, rate 5 per 5 minutes):

```bash
python3 muse_math.py
```

Output:

```text
Muse Math plan
==============
Total cap:            100 actions
Batches:              25 batches x 5 candidates
Checkpoint interval:  every 50 actions
Rate:                 5 actions per 5 minutes (1 per minute)

Candidates checked:   125 (25 x 5)
Actions allowed:      100 (min of cap 100 and candidates 125)
Surplus held back:    25
Checkpoints:          50, 100
Pacing time:          100 minutes (100 actions / 1 per minute)
```

It also prints a batch-by-batch table showing cumulative candidates, cumulative actions, surplus held so far, and the pacing minute mark for each batch.

Change any number with flags:

```bash
python3 muse_math.py --cap 110 --batches 25 --batch-size 5 \
    --interval 50 --rate-actions 5 --rate-minutes 5
```

| Flag | Job | Default |
| --- | --- | --- |
| `--cap` | Action cap: most actions allowed | 100 |
| `--batches` | Batch count | 25 |
| `--batch-size` | Candidates per batch | 5 |
| `--interval` | Checkpoint every N actions | 50 |
| `--rate-actions` | Actions in the pacing window | 5 |
| `--rate-minutes` | Minutes in the pacing window | 5 |

Run the tests:

```bash
python3 -m pytest test_muse_math.py
```

Open `index.html` in a browser to see the same plan as an interactive batch grid: 25 batches of 5, 100 cells lit as actions, 25 dim as surplus, checkpoint markers at 50 and 100, and a pacing readout. Move the controls and every number keeps its job while the grid, surplus, checkpoints, and pacing time update.

## File tree

```text
MuseAi-Muse-Math/
├── README.md            # This file: the method, the worked example, usage, FAQ
├── index.html           # Interactive batch-grid page (the grid is the page)
├── style.css            # Page styles, dark theme, no external assets
├── app.js               # Grid logic: batches, cap, surplus, checkpoints, pacing
├── muse_math.py         # Dependency-free Python planner (CLI + importable)
├── test_muse_math.py    # Tests for the planner arithmetic
├── images/
│   ├── hero.png         # Hero image: 100 actions lit, 25 surplus held
│   └── batch-map.png    # Batch map: batches, cap, surplus, checkpoints
├── LICENSE              # MIT license
├── CHANGELOG.md         # Version history
├── CONTRIBUTING.md      # How to contribute
├── CITATION.cff         # How to cite Muse Math
├── SECURITY.md          # How to report a security issue
└── .github/
    └── FUNDING.yml      # Funding links configuration
```

## FAQ

### Does 25 batches of 5 equal 100?

No. 25 batches of 5 equals 125 candidates checked. In the worked example the action cap is 100, so at most 100 actions are taken and 25 candidates are surplus. The cap plus the surplus make the numbers coexist: 100 + 25 = 125.

### What happens to the surplus?

The surplus is held, skipped, or carried — say which one out loud before the run starts. In the worked example the 25 surplus candidates are duplicates, already-followed accounts, or candidates held for tomorrow. Surplus never becomes extra actions past the cap.

### Why check more candidates than the cap?

Because not every candidate checked becomes an action. Some are duplicates, some were already done, some are not a fit. Checking 125 to take at most 100 actions is the point of having both a candidate count and a separate cap.

### What is a checkpoint for?

A checkpoint is where you stop and count. With a 50 interval and a 100 cap, you stop at 50 and again at 100, verify the count, and only then continue. If the final total is not an exact multiple of the interval, the final total is also a closing checkpoint so the last partial stretch still gets reviewed.

### Does the pacing rate change how many actions I can take?

No. The pacing rate controls speed only. 5 per 5 minutes is 1 per minute, so 100 actions take 100 pacing minutes. A faster rate finishes sooner; it never raises the cap.

### What if candidates checked is less than the cap?

Then actions allowed equals candidates checked, and surplus is zero. The cap is a maximum, not a quota you must fill by inventing candidates.

### What if a number still does not fit?

Then a job is missing. Re-read the numbers and look for the job nobody assigned: a cap, an interval, a rate, or a surplus. Muse Math never fixes a mismatch by deleting or quietly changing a number.

### Is this only for social media runs?

No. The worked example is an Instagram home-feed run, but the method fits any capped batch work: outreach lists, review queues, moderation passes, data cleanup, study sets, or any job where you check more candidates than you are allowed to act on.

## License

MIT. See [LICENSE](LICENSE).
