#!/usr/bin/env python3
"""Tests for muse_math.build_plan.

Run from this directory:
    python3 -m unittest test_muse_math -v
"""

import unittest

from muse_math import build_plan, format_plan


class TestWorkedExample(unittest.TestCase):
    """(a) cap 100, 25 batches x 5, interval 50, rate 5 per 5 minutes."""

    def setUp(self):
        self.plan = build_plan(
            cap=100, batches=25, batch_size=5, interval=50,
            rate_actions=5, rate_minutes=5,
        )

    def test_candidates_checked(self):
        self.assertEqual(self.plan.candidates_checked, 125)

    def test_actions_allowed(self):
        self.assertEqual(self.plan.actions_allowed, 100)

    def test_surplus(self):
        self.assertEqual(self.plan.surplus, 25)

    def test_checkpoints(self):
        self.assertEqual(self.plan.checkpoints, [50, 100])

    def test_pacing_minutes(self):
        # 5 per 5 minutes = 1 per minute, so 100 actions = 100 minutes.
        self.assertEqual(self.plan.rate_per_minute, 1)
        self.assertEqual(self.plan.pacing_minutes, 100)

    def test_batch_table_shape_and_ends(self):
        self.assertEqual(len(self.plan.batch_table), 25)
        first = self.plan.batch_table[0]
        self.assertEqual(
            (first.batch, first.candidates_in_batch,
             first.cumulative_candidates, first.cumulative_actions,
             first.surplus_held, first.minute_mark),
            (1, 5, 5, 5, 0, 5),
        )
        # Batch 20 reaches the cap exactly: 100 candidates, 100 actions.
        twentieth = self.plan.batch_table[19]
        self.assertEqual(
            (twentieth.cumulative_candidates, twentieth.cumulative_actions,
             twentieth.surplus_held, twentieth.minute_mark),
            (100, 100, 0, 100),
        )
        # Batches 21-25 only add surplus; actions and minute mark stay put.
        last = self.plan.batch_table[-1]
        self.assertEqual(
            (last.batch, last.cumulative_candidates,
             last.cumulative_actions, last.surplus_held, last.minute_mark),
            (25, 125, 100, 25, 100),
        )


class TestBelowCap(unittest.TestCase):
    """(b) Batches multiply to below the cap: nothing is held back."""

    def setUp(self):
        # 10 batches x 5 = 50 candidates, cap 100.
        self.plan = build_plan(
            cap=100, batches=10, batch_size=5, interval=50,
            rate_actions=5, rate_minutes=5,
        )

    def test_totals(self):
        self.assertEqual(self.plan.candidates_checked, 50)
        self.assertEqual(self.plan.actions_allowed, 50)
        self.assertEqual(self.plan.surplus, 0)

    def test_checkpoints_and_pacing(self):
        self.assertEqual(self.plan.checkpoints, [50])
        self.assertEqual(self.plan.pacing_minutes, 50)

    def test_batch_table_never_holds_surplus(self):
        self.assertTrue(all(row.surplus_held == 0
                            for row in self.plan.batch_table))
        last = self.plan.batch_table[-1]
        self.assertEqual(
            (last.cumulative_candidates, last.cumulative_actions,
             last.minute_mark),
            (50, 50, 50),
        )


class TestIntervalDoesNotDivideCap(unittest.TestCase):
    """(c) Interval 50 does not divide cap 110 evenly.

    Documented decision: the final total (110) is included as a closing
    checkpoint after the regular 50 and 100 marks.
    """

    def setUp(self):
        # 25 batches x 5 = 125 candidates, cap 110, interval 50.
        self.plan = build_plan(
            cap=110, batches=25, batch_size=5, interval=50,
            rate_actions=5, rate_minutes=5,
        )

    def test_totals(self):
        self.assertEqual(self.plan.candidates_checked, 125)
        self.assertEqual(self.plan.actions_allowed, 110)
        self.assertEqual(self.plan.surplus, 15)

    def test_checkpoints_include_final_total(self):
        self.assertEqual(self.plan.checkpoints, [50, 100, 110])

    def test_pacing_minutes(self):
        self.assertEqual(self.plan.pacing_minutes, 110)


class TestValidationAndOutput(unittest.TestCase):
    def test_invalid_inputs_raise(self):
        with self.assertRaises(ValueError):
            build_plan(cap=-1)
        with self.assertRaises(ValueError):
            build_plan(batch_size=0)
        with self.assertRaises(ValueError):
            build_plan(interval=0)
        with self.assertRaises(ValueError):
            build_plan(rate_actions=0)
        with self.assertRaises(ValueError):
            build_plan(rate_minutes=0)

    def test_zero_actions_has_no_checkpoints(self):
        plan = build_plan(cap=0, batches=25, batch_size=5, interval=50,
                          rate_actions=5, rate_minutes=5)
        self.assertEqual(plan.actions_allowed, 0)
        self.assertEqual(plan.checkpoints, [])
        self.assertEqual(plan.pacing_minutes, 0)

    def test_plain_text_output_has_key_numbers(self):
        text = format_plan(build_plan())
        for expected in ("125", "100", "25", "50, 100", "100 minutes"):
            self.assertIn(expected, text)


if __name__ == "__main__":
    unittest.main()
