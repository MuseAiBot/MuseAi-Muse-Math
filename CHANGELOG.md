# Changelog

All notable changes to Muse Math are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2026-12-28

### Added

- Muse Math defined: Git-FED's batch-number method. When numbers do not
  multiply straight, preserve every number by assigning each a job —
  candidates checked, action cap, interval checkpoint, batch count,
  batch size, pacing rate, surplus held/skipped/carried.
- Worked example from 2026-12-28: 100 today, 50 follower interval,
  25 batches of 5, 5 followed per 5 minutes. Reconciliation:
  25 x 5 = 125 candidates checked, maximum 100 new follows, surplus 25,
  checkpoints at 50 and 100, 1 per minute, 100 pacing minutes.
- `muse_math.py`: dependency-free Python planner with a batch-by-batch table.
- `index.html`, `style.css`, `app.js`: interactive batch grid —
  25 batches of 5 = 125 cells, 100 lit as actions, 25 dim as surplus,
  checkpoint markers at 50 and 100, pacing readout.
- `images/hero.png` and `images/batch-map.png`.
- README with usage, visual file tree, and FAQ; MIT LICENSE;
  CONTRIBUTING, CITATION.cff, and SECURITY documents.
