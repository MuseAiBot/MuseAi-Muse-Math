#!/usr/bin/env python3
"""Muse Math planner.

Plans a capped batch workflow in plain numbers:

- You check candidates in batches (``batches`` x ``batch_size``).
- You may take at most ``cap`` actions in total.
- Candidates beyond the cap are surplus: checked, but held back.
- A checkpoint falls every ``interval`` actions.
- Actions are paced at a rate of ``rate_actions`` per ``rate_minutes``
  minutes (for example, 5 actions per 5 minutes = 1 action per minute).

Checkpoint decision
-------------------
Checkpoints are every ``interval`` actions up to the actions allowed.
If the final action total is not an exact multiple of ``interval``, the
final total is ALSO included as a closing checkpoint, so the last partial
stretch still gets a review point. Example: 110 actions at interval 50
gives checkpoints [50, 100, 110], not just [50, 100]. If no actions are
allowed, there are no checkpoints.

Worked example (the CLI defaults)
---------------------------------
cap=100, batches=25, batch_size=5, interval=50, rate=5 per 5 minutes:
    candidates checked = 25 * 5          = 125
    actions allowed    = min(100, 125)   = 100
    surplus held       = 125 - 100       = 25
    checkpoints        = [50, 100]
    pacing             = 100 / (5/5)     = 100 minutes

Usage:
    python3 muse_math.py
    python3 muse_math.py --cap 110 --batches 25 --batch-size 5 \
        --interval 50 --rate-actions 5 --rate-minutes 5
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass(frozen=True)
class BatchRow:
    """One row of the batch table."""

    batch: int                 # 1-based batch number
    candidates_in_batch: int   # candidates checked in this batch
    cumulative_candidates: int # candidates checked up to and incl. this batch
    cumulative_actions: int    # actions allowed up to and incl. this batch
    surplus_held: int          # surplus held back so far
    minute_mark: float         # pacing minute when this batch's actions finish


@dataclass(frozen=True)
class Plan:
    """The full computed plan."""

    cap: int
    batches: int
    batch_size: int
    interval: int
    rate_actions: float
    rate_minutes: float
    candidates_checked: int
    actions_allowed: int
    surplus: int
    checkpoints: list[int]
    rate_per_minute: float
    pacing_minutes: float
    batch_table: list[BatchRow]


def build_plan(
    cap: int = 100,
    batches: int = 25,
    batch_size: int = 5,
    interval: int = 50,
    rate_actions: float = 5,
    rate_minutes: float = 5,
) -> Plan:
    """Compute the plan. Raises ValueError on invalid inputs."""
    if cap < 0:
        raise ValueError("cap must be >= 0")
    if batches < 0:
        raise ValueError("batches must be >= 0")
    if batch_size <= 0:
        raise ValueError("batch_size must be > 0")
    if interval <= 0:
        raise ValueError("interval must be > 0")
    if rate_actions <= 0:
        raise ValueError("rate_actions must be > 0")
    if rate_minutes <= 0:
        raise ValueError("rate_minutes must be > 0")

    candidates_checked = batches * batch_size
    actions_allowed = min(cap, candidates_checked)
    surplus = candidates_checked - actions_allowed

    # Checkpoints every `interval` actions, plus the final total as a
    # closing checkpoint when it is not an exact multiple (see module
    # docstring). No actions -> no checkpoints.
    checkpoints = list(range(interval, actions_allowed + 1, interval))
    if actions_allowed > 0 and actions_allowed % interval != 0:
        checkpoints.append(actions_allowed)

    rate_per_minute = rate_actions / rate_minutes
    pacing_minutes = actions_allowed / rate_per_minute

    batch_table: list[BatchRow] = []
    for batch in range(1, batches + 1):
        cumulative_candidates = batch * batch_size
        cumulative_actions = min(cap, cumulative_candidates)
        batch_table.append(
            BatchRow(
                batch=batch,
                candidates_in_batch=batch_size,
                cumulative_candidates=cumulative_candidates,
                cumulative_actions=cumulative_actions,
                surplus_held=cumulative_candidates - cumulative_actions,
                minute_mark=cumulative_actions / rate_per_minute,
            )
        )

    return Plan(
        cap=cap,
        batches=batches,
        batch_size=batch_size,
        interval=interval,
        rate_actions=rate_actions,
        rate_minutes=rate_minutes,
        candidates_checked=candidates_checked,
        actions_allowed=actions_allowed,
        surplus=surplus,
        checkpoints=checkpoints,
        rate_per_minute=rate_per_minute,
        pacing_minutes=pacing_minutes,
        batch_table=batch_table,
    )


def _fmt_number(value: float) -> str:
    """Format a number without a trailing .0 when it is whole."""
    if float(value).is_integer():
        return str(int(value))
    return f"{value:g}"


def format_plan(plan: Plan) -> str:
    """Render the plan as plain text."""
    lines = [
        "Muse Math plan",
        "==============",
        f"Total cap:            {plan.cap} actions",
        f"Batches:              {plan.batches} batches x {plan.batch_size} candidates",
        f"Checkpoint interval:  every {plan.interval} actions",
        f"Rate:                 {_fmt_number(plan.rate_actions)} actions per "
        f"{_fmt_number(plan.rate_minutes)} minutes "
        f"({_fmt_number(plan.rate_per_minute)} per minute)",
        "",
        f"Candidates checked:   {plan.candidates_checked} "
        f"({plan.batches} x {plan.batch_size})",
        f"Actions allowed:      {plan.actions_allowed} "
        f"(min of cap {plan.cap} and candidates {plan.candidates_checked})",
        f"Surplus held back:    {plan.surplus}",
        "Checkpoints:          "
        + (", ".join(str(c) for c in plan.checkpoints) if plan.checkpoints else "none"),
        f"Pacing time:          {_fmt_number(plan.pacing_minutes)} minutes "
        f"({plan.actions_allowed} actions / {_fmt_number(plan.rate_per_minute)} per minute)",
        "",
        "Batch table",
        "-----------",
        f"{'Batch':>5}  {'In batch':>8}  {'Cum. candidates':>15}  "
        f"{'Cum. actions':>12}  {'Surplus held':>12}  {'Minute mark':>11}",
    ]
    for row in plan.batch_table:
        lines.append(
            f"{row.batch:>5}  {row.candidates_in_batch:>8}  "
            f"{row.cumulative_candidates:>15}  {row.cumulative_actions:>12}  "
            f"{row.surplus_held:>12}  {_fmt_number(row.minute_mark):>11}"
        )
    lines += [
        "",
        "Note: if the final action total is not an exact multiple of the",
        "interval, the final total is included as a closing checkpoint.",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Plan a capped batch workflow: candidates, actions, "
        "surplus, checkpoints, and pacing."
    )
    parser.add_argument("--cap", type=int, default=100,
                        help="total action cap (default: 100)")
    parser.add_argument("--batches", type=int, default=25,
                        help="number of batches (default: 25)")
    parser.add_argument("--batch-size", type=int, default=5,
                        help="candidates per batch (default: 5)")
    parser.add_argument("--interval", type=int, default=50,
                        help="checkpoint every N actions (default: 50)")
    parser.add_argument("--rate-actions", type=float, default=5,
                        help="actions in the rate window (default: 5)")
    parser.add_argument("--rate-minutes", type=float, default=5,
                        help="minutes in the rate window (default: 5, "
                        "so the default rate is 5 actions per 5 minutes)")
    args = parser.parse_args(argv)

    try:
        plan = build_plan(
            cap=args.cap,
            batches=args.batches,
            batch_size=args.batch_size,
            interval=args.interval,
            rate_actions=args.rate_actions,
            rate_minutes=args.rate_minutes,
        )
    except ValueError as exc:
        parser.error(str(exc))

    print(format_plan(plan))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
